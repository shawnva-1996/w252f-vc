"""One-off: track every M05/M06 photo slot through the WHOLE animation (entry, hold, exit).

Muse's ledger only gives the box at the hold frame, but the "PHOTO SLOT n" labels are baked into
every frame, so photos must follow the frames as they fly in. This writes per-frame rotated
rectangles of the dark inner plate plus a visibility (0-1) for fades.

Method: cream inner border mask -> contour holes = inner plates (exact when the frame is fully on
screen). When a ring is cut by the screen edge or fading, fall back to translation-only template
matching of the ring mask from the nearest frame where it was detected.
Output is deterministic data about Muse's assets (no people, no private media).

  python3 tools/track_slots.py <M05.mp4> <M06.mp4> <out.json>
"""
import json
import sys

import cv2
import numpy as np

LEDGER = {
    'M05': {'hold': 135, 'boxes': [(143, 346, 520, 390), (700, 343, 520, 390), (1257, 346, 520, 390)]},
    'M06': {'hold': 165, 'boxes': [(115, 110, 394, 304), (556, 78, 574, 439), (1231, 100, 472, 361),
                                   (168, 608, 477, 369), (756, 654, 390, 298), (1278, 590, 574, 439)]},
}
PAD = 700


def cream(f):
    b, g, r = f[:, :, 0].astype(np.int16), f[:, :, 1].astype(np.int16), f[:, :, 2].astype(np.int16)
    return ((r > 225) & (g > 215) & (b > 170) & (r - b < 90)).astype(np.uint8) * 255


def plates(mask):
    cs, hier = cv2.findContours(mask, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    out = []
    if hier is None:
        return out
    for c, h in zip(cs, hier[0]):
        if h[3] < 0:  # not a hole
            continue
        a = cv2.contourArea(c)
        if a < 12000:
            continue
        (cx, cy), (w, hh), ang = cv2.minAreaRect(c)
        if w < hh * 0.9:  # normalise so w is the long side
            w, hh, ang = hh, w, ang - 90
        while ang > 45:
            ang -= 90
        while ang < -45:
            ang += 90
        fill = a / max(1.0, w * hh)
        if fill > 0.85:
            out.append([cx, cy, w, hh, ang])
    return out


def track(path, name):
    led = LEDGER[name]
    cap = cv2.VideoCapture(path)
    frames = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        frames.append(f)
    n = len(frames)
    masks = [cream(f) for f in frames]
    det = [plates(m) for m in masks]
    hold = led['hold']
    centers = [(x + w / 2, y + h / 2) for x, y, w, h in led['boxes']]
    S = len(centers)
    res = [[None] * n for _ in range(S)]
    # seed at hold frame
    for s, (cx, cy) in enumerate(centers):
        best = min(det[hold], key=lambda p: (p[0] - cx) ** 2 + (p[1] - cy) ** 2)
        assert (best[0] - cx) ** 2 + (best[1] - cy) ** 2 < 40 ** 2, (name, s, best, cx, cy)
        res[s][hold] = best + [1.0, 'det']
    ring_ref = {}
    for direction in (-1, 1):
        rng = range(hold - 1, -1, -1) if direction < 0 else range(hold + 1, n)
        for s in range(S):
            prev = res[s][hold]
            for i in rng:
                cand = [p for p in det[i] if (p[0] - prev[0]) ** 2 + (p[1] - prev[1]) ** 2 < 90 ** 2
                        and abs(p[2] - prev[2]) < 0.2 * prev[2] + 8]
                if cand:
                    p = min(cand, key=lambda q: (q[0] - prev[0]) ** 2 + (q[1] - prev[1]) ** 2)
                    res[s][i] = p + [1.0, 'det']
                else:
                    res[s][i] = match(masks[i], masks, res[s], i, direction, prev)
                prev = res[s][i]
    for s in range(S):
        fill_lost(res[s])
        for i in range(n):
            res[s][i][5] = ring_alpha(frames[i], res[s][i])
        a = np.array([r[5] for r in res[s]])
        sm = np.array([np.median(a[max(0, i - 2):i + 3]) for i in range(n)])
        for i in range(n):
            res[s][i][5] = float(sm[i])
    out = []
    for s in range(S):
        out.append([[round(v, 2) if isinstance(v, float) else v for v in r] for r in res[s]])
    # usable range: never show a half-faded slot (its label would ghost through a photo)
    if name == 'M06':
        ok = [all(res[s][i][6] == 'det' and res[s][i][5] >= 0.78 for s in range(S)) for i in range(n)]
        best, cur = (0, -1), None
        for i, v in enumerate(ok + [False]):
            if v and cur is None:
                cur = i
            if not v and cur is not None:
                if i - 1 - cur > best[1] - best[0]:
                    best = (cur, i - 1)
                cur = None
        usable = list(best)
    else:
        # M05 slides in without fading: start once every slot is tracked (detected or matched at the edge)
        start = max(next(i for i, r in enumerate(res[s]) if r[6] in ('det', 'match')) for s in range(S))
        usable = [start, n - 1]
        for s in range(S):
            for i in range(n):
                res[s][i][5] = 1.0
    return {'frames': n, 'hold': hold, 'usable': usable, 'fields': ['cx', 'cy', 'w', 'h', 'angle_deg', 'visibility', 'how'],
            'slots': out}


def fill_lost(tr):
    """Extrapolate lost frames from the nearest known motion (slides keep moving, fades stay put)."""
    known = [i for i, r in enumerate(tr) if r[6] != 'lost']
    first, last = known[0], known[-1]
    for edge, rng, nb in ((first, range(first - 1, -1, -1), known[:4]), (last, range(last + 1, len(tr)), known[-4:])):
        v = [(tr[nb[-1]][0] - tr[nb[0]][0]) / max(1, nb[-1] - nb[0]), (tr[nb[-1]][1] - tr[nb[0]][1]) / max(1, nb[-1] - nb[0])]
        if abs(v[0]) + abs(v[1]) < 3:
            v = [0, 0]
        for i in rng:
            k = i - edge
            r = tr[edge]
            tr[i] = [r[0] + v[0] * k, r[1] + v[1] * k, r[2], r[3], r[4], 0.0, 'extrap']
    for i in range(first, last + 1):
        if tr[i][6] == 'lost':
            tr[i] = list(tr[i - 1][:5]) + [0.0, 'hold']


def band(rect, grow_a, grow_b, shape):
    cx, cy, w, h, ang = rect[:5]
    m = np.zeros(shape, np.uint8)
    outer = cv2.boxPoints(((cx, cy), (w + 2 * grow_b, h + 2 * grow_b), ang)).astype(np.int32)
    inner = cv2.boxPoints(((cx, cy), (w + 2 * grow_a, h + 2 * grow_a), ang)).astype(np.int32)
    cv2.fillPoly(m, [outer], 1)
    cv2.fillPoly(m, [inner], 0)
    return m.astype(bool)


def ring_alpha(f, rect):
    """Opacity of the slot. Primary: dark plate interior (G ~ 15) vs local background; the inner band avoids
    the label. Fallback: cream border band (G ~ 247)."""
    g = f[:, :, 1].astype(np.float32)
    inner, bg = band(rect, -40, -8, g.shape), band(rect, 30, 44, g.shape)
    if inner.sum() > 200 and bg.sum() > 200:
        iv, bv = float(np.median(g[inner])), float(np.median(g[bg]))
        if bv - 15 > 40:
            return float(np.clip((bv - iv) / (bv - 15), 0, 1))
    ring = band(rect, 3, 8, g.shape)
    if ring.sum() < 50 or bg.sum() < 50:
        return 0.0
    rv, bv = float(np.median(g[ring])), float(np.median(g[bg]))
    if 247 - bv < 25:
        return 1.0 if rv > 235 else 0.0
    return float(np.clip((rv - bv) / (247 - bv), 0, 1))


def match(mask, masks, track_s, i, direction, prev):
    """Translation-only template match of the ring from the last known frame (handles screen edges)."""
    j = i - direction
    cx, cy, w, h, ang = prev[:5]
    ref = masks[j]
    half_w, half_h = int(w / 2 + 40), int(h / 2 + 40)
    padded_ref = cv2.copyMakeBorder(ref, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT, 0)
    x0, y0 = int(cx) + PAD - half_w, int(cy) + PAD - half_h
    tpl = padded_ref[y0:y0 + 2 * half_h, x0:x0 + 2 * half_w]
    if tpl.sum() < 255 * 200:
        return [cx, cy, w, h, ang, 0.0, 'lost']
    padded = cv2.copyMakeBorder(mask, PAD, PAD, PAD, PAD, cv2.BORDER_CONSTANT, 0)
    R = 260
    sx0, sy0 = max(0, x0 - R), max(0, y0 - R)
    win = padded[sy0:y0 + 2 * half_h + R, sx0:x0 + 2 * half_w + R]
    if win.shape[0] < tpl.shape[0] or win.shape[1] < tpl.shape[1] or win.sum() < 255 * 100:
        return [cx, cy, w, h, ang, 0.0, 'lost']
    m = cv2.matchTemplate(win.astype(np.float32), tpl.astype(np.float32), cv2.TM_CCORR_NORMED)
    _, score, _, loc = cv2.minMaxLoc(m)
    dx, dy = sx0 + loc[0] - x0, sy0 + loc[1] - y0
    vis = float(min(1.0, mask.sum() and win.sum() / max(1, tpl.sum())))
    return [cx + dx, cy + dy, w, h, ang, round(min(1.0, score), 3), 'match']


if __name__ == '__main__':
    m05, m06, out = sys.argv[1:4]
    data = {'M05': track(m05, 'M05'), 'M06': track(m06, 'M06')}
    with open(out, 'w') as f:
        json.dump(data, f)
    for k, v in data.items():
        for s, tr in enumerate(v['slots']):
            how = [r[6] for r in tr]
            print(k, s + 1, 'det', how.count('det'), 'match', how.count('match'), 'lost', how.count('lost'))
