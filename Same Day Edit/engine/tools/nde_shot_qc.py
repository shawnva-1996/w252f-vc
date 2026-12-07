"""Shot QC for the NDE timeline: camera pans and broken (blocky) frames in the SOURCE windows.

  ~/SDE/venv/bin/python tools/nde_shot_qc.py report            # measure every footage shot in the current timeline
  ~/SDE/venv/bin/python tools/nde_shot_qc.py fixes             # + nearest steady, clean window in the same clip

Why: the event-day working copies (camera loop, hevc_videotoolbox 6 Mbps) break frames during camera moves
(found 7 Dec at 2:10.9 of the NDE). Owner 7 Dec: avoid panning shots.
Pan = median global motion (phase correlation) in px/frame at 1920 width. Blocky = gradient energy on a 16/32 px grid
relative to the mean (clean ~1.0-1.2, broken 1.4-2.0). Per-clip measurements are cached in ~/SDE/nde_job/qa/cache.
"""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import nde_d2 as N  # noqa: E402

CACHE = N.NJ / 'qa' / 'cache'
PAN_MAX = 6.0      # px/frame at 1920 wide (~180 px/s): above this the shot reads as a pan (handheld drift is 2-5)
BLOCK_MAX = 1.30
PAN_EXEMPT = {'c1b6980b'}  # owner-requested arrival fast-forward (motion is the point); still checked for broken frames
SEARCH = 25.0      # seconds either side of the chosen in-point


def measure(mid, t0, t1):
    """Per-frame (time, pan px/frame@1920, blockiness) for media mid over [t0, t1).
    The whole clip is decoded once from frame 0 (cached), so every caller sees the same clock: decoding from an -ss
    point pads duplicate frames at the start and shifted times by up to ~0.4 s (found 7 Dec)."""
    e = N.media(mid)
    CACHE.mkdir(parents=True, exist_ok=True)
    key = CACHE / f'{e["media_id"]}_full.npy'
    if key.exists():
        a = np.load(key)
    else:
        import cv2
        W, H = 640, 360
        fps = float(eval(subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=avg_frame_rate',
                                         '-of', 'csv=p=0', str(N.JOB / e['file'])], capture_output=True, text=True).stdout.strip().strip(',').split(',')[0] or '30'))
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', str(N.JOB / e['file']), '-vf', f'scale={W}:{H},format=gray',
                              '-fps_mode', 'passthrough', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
        win = cv2.createHanningWindow((320, 180), cv2.CV_32F)
        out, prev, i = [], None, 0
        while True:
            buf = p.stdout.read(W * H)
            if len(buf) < W * H:
                break
            x = np.frombuffer(buf, np.uint8).reshape(H, W).astype(np.float32)
            gx = np.abs(np.diff(x, axis=1)); gy = np.abs(np.diff(x, axis=0)); m = gx.mean() + gy.mean() + 1e-3
            blk = max((gx[:, 15::16].mean() + gy[15::16, :].mean()) / m, (gx[:, 31::32].mean() + gy[31::32, :].mean()) / m)
            small = cv2.resize(x, (320, 180))
            pan = 0.0
            if prev is not None:
                (dx, dy), _ = cv2.phaseCorrelate(prev, small, win)
                pan = float(np.hypot(dx, dy)) * 6.0 * (fps / 30.0)  # 320 -> 1920 px, per source frame -> per 1/30 s
            prev = small
            out.append((i / fps, pan, blk)); i += 1
        p.wait()
        a = np.array(out, np.float32)
        np.save(key, a)
    return a[(a[:, 0] >= t0 - 1e-6) & (a[:, 0] < t1)]


def window_stats(a, s, d):
    w = a[(a[:, 0] >= s) & (a[:, 0] < s + d)]
    if len(w) < 3:
        return None
    return float(np.median(w[1:, 1])), float(np.percentile(w[1:, 1], 90)), float(w[:, 2].max())


def ok(st, mid=''):
    if st and mid in PAN_EXEMPT:
        return st[2] <= BLOCK_MAX
    return st and st[0] <= PAN_MAX and st[1] <= 2.5 * PAN_MAX and st[2] <= BLOCK_MAX


def shots():
    S, _ = N.build_timeline()
    for s in S:
        if s['type'] == 'clip':
            yield s, [('clip', s['media'], s['src_in'])]
        elif s['type'] == 'split':
            yield s, [('a', *s['a']), ('b', *s['b'])]
        elif s['type'] == 'strip5':
            yield s, [(f'c{k}', m, si) for k, (m, si) in enumerate(s['clips'])]


def best_window(mid, src_in, d):
    e = N.media(mid)
    dur = e.get('duration') or 0
    t0, t1 = max(0.0, src_in - SEARCH), min(dur - 0.05, src_in + d + SEARCH)
    a = measure(mid, round(t0, 1), round(t1, 1))
    cands = []
    for s in np.arange(t0, t1 - d, 0.1):
        st = window_stats(a, s, d)
        if ok(st, mid[:8]):
            cands.append((abs(s - src_in), round(float(s), 2), st))
    return min(cands) if cands else None


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else 'report'
    bad, fixes = 0, {}
    for s, parts in shots():
        d = s['frames'] / N.FPS
        for slot, mid, si in parts:
            e = N.media(mid)
            a = measure(mid, round(max(0.0, si - 0.2), 1), round(min((e.get('duration') or 0) - 0.05, si + d + 0.2), 1))
            st = window_stats(a, si, d)
            flag = '' if ok(st, mid[:8]) else ('PAN ' if st and (st[0] > PAN_MAX or st[1] > 2.5 * PAN_MAX) else '') + \
                   ('BLOCKY' if st and st[2] > BLOCK_MAX else '')
            line = f'{s["t"]:7.2f} {slot:4s} {mid} @{si:7.2f} {d:4.1f}s pan med {st[0]:4.1f} p90 {st[1]:4.1f} blk {st[2]:.2f} {flag}' if st \
                else f'{s["t"]:7.2f} {slot} {mid} no data'
            if flag:
                bad += 1
                if mode == 'fixes':
                    bw = best_window(mid, si, d)
                    fixes[f'{s["t"]:.2f}|{slot}|{mid}'] = bw[1] if bw else None
                    line += f'  -> {"@%.2f (moved %.1fs) pan %.1f blk %.2f" % (bw[1], bw[0], bw[2][0], bw[2][2]) if bw else "NO CLEAN WINDOW: replace the shot"}'
            print(line, flush=True)
    print('flagged', bad)
    if mode == 'fixes':
        json.dump(fixes, open(N.NJ / 'qa' / 'shot_fixes.json', 'w'), indent=1)


if __name__ == '__main__' and (len(sys.argv) < 2 or sys.argv[1] != 'solve'):
    main()


# ---------------------------------------------------------------- solve: pick steady, clean windows (owner 7 Dec)
# alternatives per flagged shot (keyed by v3 output time): (media, centre s, radius s). Same moment of the day.
# never use these clips for these slots (owner rules, checked by eye 7 Dec): empty chairs, dark blur, look-alike repeats
BAN = {
    '38.39': {'3130c938'},                 # empty chairs
    '42.52': {'f5c05328', '3130c938'},     # hall of chairs, not gifts
    '123.19': {'671d77a4'},                # dark motion blur on the keyboard
    '266.99': {'03b83111'},                # same crowd angle as 258.72
}
ALT = {
    '38.39': [('a47742c2', 43, 4), ('9b76b7f4', 13, 4), ('b9962044', 10, 4)],      # decorating
    '123.19': [('e94f2fc8', 25, 25), ('a8dc0727', 39, 5)],                         # congregation praying (bridge)
    '23.90': [('cd0fc81e', 8, 6), ('307100c5', 6, 4), ('b3fe685e', 6, 6)],               # backdrop reveal
    '42.52': [('a47742c2', 10, 5), ('9b76b7f4', 8.6, 8.7), ('10c87d86', 1.2, 1.2)],                                  # gifts being stacked
    '46.65': [('66a5a2f8', 1.4, 1.4), ('53ca287a', 7, 7), ('9e644a8d', 3, 3), ('b0569845', 8, 8)],  # waving
    '50.81': [('66a5a2f8', 1.4, 1.4), ('979763f9', 2, 2), ('aa0e4dab', 3.5, 3.5), ('0948b95a', 7, 5), ('9e644a8d', 9, 9), ('5acc7eea', 3, 3), ('53ca287a', 7, 7), ('db78739a', 3, 3)],
    '59.59': [('9f96f27d', 150, 15), ('92f8b222', 240, 20), ('2028df5d', 52, 12)],        # raised hands
    '88.54': [('9f96f27d', 150, 22), ('92f8b222', 240, 25), ('2028df5d', 56, 20)],
    '119.05': [('92dcb814', 12, 8), ('f2d47078', 10, 5), ('2f8de86b', 5, 5), ('13532f03', 12, 12)],  # candles
    '126.81': [('f2d47078', 10, 5), ('92dcb814', 20, 10), ('2f8de86b', 5, 5), ('de0f39bb', 21, 21)],
    '246.30': [('ea961aec', 5, 5), ('da100ab5', 9, 9), ('dbc9a4a1', 20, 20), ('10c6f98a', 6, 6)],  # gift line
    '252.52': [('a2795a1f', 12, 12), ('60915db1', 33, 33), ('4d86600f', 4, 4)],           # cakes
    '258.72': [('03b83111', 51, 7.5), ('4d86600f', 19, 19.5), ('cbef1461', 13.5, 13.7), ('a2795a1f', 12.5, 12.6), ('82715a22', 4, 4), ('86c00572', 6.5, 6.5), ('3c825975', 3, 3)],                               # prayer over celebrants
    '262.86': [('cbef1461', 13.5, 13.7), ('4d86600f', 19, 19.5), ('a2795a1f', 12.5, 12.6), ('82715a22', 4, 4), ('60915db1', 33, 33)],
    '266.99': [('a2795a1f', 12, 12), ('60915db1', 50, 16), ('0f1ebacf', 2.4, 2.4), ('789811a5', 4, 4), ('872b34cf', 19, 3), ('a8752e93', 5.5, 2.2), ('38454958', 3, 3), ('26dea2f3', 5.5, 3), ('8d8f9516', 6, 3.6), ('d05ac4e8', 4, 4)],
    '256.65': [('872b34cf', 19, 3), ('0f1ebacf', 2.4, 2.4), ('a8752e93', 5.5, 2.2), ('0d69b757', 1.9, 1.9), ('872b34cf', 10, 10)],
    '271.14': [('0f1ebacf', 2.4, 2.4), ('789811a5', 4, 4), ('872b34cf', 19, 3)],          # group photo
    '283.67': [('a8752e93', 3.8, 3.8)],                                                   # hero
}


def best_in(mid, centre, radius, d, used, prefer=None):
    e = N.media(mid)
    dur = e.get('duration') or 0
    t0, t1 = max(0.0, centre - radius), min(dur - 0.05, centre + radius + d)
    if t1 - t0 < d:
        return None
    a = measure(mid, round(t0, 1), round(t1, 1))
    best = None
    for s0 in np.arange(t0, t1 - d + 1e-6, 0.1):
        if any(not (s0 + d <= u0 or s0 >= u1) for u0, u1 in used.get(mid, [])):
            continue
        st = window_stats(a, s0, d)
        if not ok(st, mid[:8]) or not ok(window_stats(a, max(t0, s0 - 0.15), min(d + 0.3, t1 - max(t0, s0 - 0.15))), mid[:8]):
            continue  # 0.15 s steady margin each side: frame timing differs a little between decodes
        score = st[0] + 0.25 * abs(s0 - (prefer if prefer is not None else centre)) + 20 * max(0, st[2] - 1.2)
        if best is None or score < best[0]:
            best = (score, round(float(s0), 2), st)
    return best


def solve():
    os.environ['NDE_NO_OVERRIDES'] = '1'
    allshots = list(shots())
    used = {}
    flagged = []
    for s, parts in allshots:
        d = s['frames'] / N.FPS
        for slot, mid, si in parts:
            e = N.media(mid)
            a = measure(mid, round(max(0.0, si - 0.2), 1), round(min((e.get('duration') or 0) - 0.05, si + d + 0.2), 1))
            st = window_stats(a, si, d)
            if ok(st, mid[:8]):
                used.setdefault(e['media_id'], []).append((si, si + d))
            else:
                flagged.append((s, slot, e['media_id'], si, d, st))
    over, report = {}, []
    for s, slot, mid, si, d, st in flagged:
        key = f'{s["t"]:.2f}'
        ban = BAN.get(key, set())
        cands = ([] if mid[:8] in ban else [(mid, si, SEARCH, si)]) + \
                [(N.media(m)['media_id'], c, r, None) for m, c, r in ALT.get(key, []) if m not in ban]
        pick = None
        for m, c, r, pref in cands:
            b = best_in(m, c, r, d, used, prefer=pref)
            if b and (pick is None or (m == mid and pick[1] != mid and b[2][0] <= PAN_MAX)):
                pick = (b, m)
                if m == mid:
                    break
        why = ('pan %.1f' % st[0] if st and st[0] > PAN_MAX else '') + (' blocky %.2f' % st[2] if st and st[2] > BLOCK_MAX else '')
        if pick:
            (sc, s0, st2), m = pick
            used.setdefault(m, []).append((s0, s0 + d))
            over[f'{key}|{slot}'] = dict(media=m[:8], src_in=s0, why=f'{why.strip()} -> pan {st2[0]:.1f} blk {st2[2]:.2f}', was=f'{mid[:8]}@{si}')
            report.append(f'{key:>7} {slot:4s} {mid[:8]}@{si:<7} ({why.strip()}) -> {m[:8]}@{s0} pan {st2[0]:.1f} blk {st2[2]:.2f}')
        else:
            report.append(f'{key:>7} {slot:4s} {mid[:8]}@{si} ({why.strip()}) -> UNSOLVED')
    out = N.ENGINE / 'music_maps/nde_d2_shot_overrides.json'
    json.dump(dict(note='Shot QC 7 Dec (owner: no pans, no glitches). Keys: v3 output time|slot. PAN_MAX %.1f px/frame@1920, BLOCK_MAX %.2f'
                   % (PAN_MAX, BLOCK_MAX), overrides=over), open(out, 'w'), indent=1)
    print('\n'.join(report)); print('solved', len(over), 'of', len(flagged))


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'solve':
    solve()
