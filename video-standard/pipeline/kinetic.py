"""Kinetic lyric engine for the W252F birthday MV.
Each sung word lands at its measured time with a motion-blurred entry, holds with slow drift, and blurs out at line end.
Three looks that are mixed per section: A 'lalim' (bold caps, slide-in with motion blur), B 'fiesta' (stickers/bursts,
zoom-pop), C 'neon' (glowing script/caps, rise-in with blur). In scenes with a person, the hero word is placed BEHIND the
person (cutout mask) at a spot where >=55% of it stays visible, and no word ever overlaps the face box.
Ideas borrowed from open-source work: pycaps (MIT) word-state styling, lyric-3d-video (MIT) hit timing, rembg (MIT) cutouts."""
import math, random, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1920, 1080
GOLD = (255, 201, 60); CREAM = (255, 244, 222); INK = (28, 14, 20); RED = (232, 60, 70); TEAL = (63, 182, 168); PINK = (228, 111, 168)
CYAN = (120, 240, 255); NPINK = (255, 90, 140)
FD = None; _fc = {}
def F(n, s):
    k = (n, s)
    if k not in _fc:
        _fc[k] = ImageFont.truetype(str(FD / {"anton": "Anton-Regular.ttf", "pop": "Poppins-ExtraBold.ttf", "semi": "Poppins-SemiBold.ttf",
                                              "script": "Pacifico-Regular.ttf", "serif": "DMSerifDisplay-Regular.ttf"}[n]), s)
    return _fc[k]
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)
def back(x, s=1.7): x = max(0.0, min(1.0, x)); x -= 1; return x * x * ((s + 1) * x + s) + 1

# ---------------------------------------------------------------- sprites
def _word(s, f, fill, stroke=0, sf=INK, pad=30):
    b = f.getbbox(s, stroke_width=stroke); w, h = b[2] - b[0] + 2 * pad, b[3] - b[1] + 2 * pad
    L = Image.new("RGBA", (w, h)); ImageDraw.Draw(L).text((pad - b[0], pad - b[1]), s, font=f, fill=fill + (255,), stroke_width=stroke, stroke_fill=sf + (255,)); return L
def _glow(L, r=14, k=2):
    g = L.filter(ImageFilter.GaussianBlur(r)); o = Image.new("RGBA", L.size)
    for _ in range(k): o.alpha_composite(g)
    o.alpha_composite(L); return o
def _shadow(L, dx=8, dy=10, a=150):
    sh = Image.new("RGBA", L.size, INK + (0,)); sh.putalpha(L.split()[3].point(lambda v: int(v * a / 255)))
    o = Image.new("RGBA", (L.width + dx, L.height + dy)); o.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)), (dx, dy)); o.alpha_composite(L); return o
def _burst(w, h, col):
    s = Image.new("RGBA", (w, h)); cx, cy = w / 2, h / 2; n = 14
    pts = [(cx + (w / 2 if i % 2 == 0 else w / 2.7) * math.cos(math.pi * i / n), cy + (h / 2 if i % 2 == 0 else h / 2.7) * math.sin(math.pi * i / n)) for i in range(2 * n)]
    ImageDraw.Draw(s).polygon(pts, fill=col + (255,)); return s
def _sticker(s, f, ink, col, kind):
    b = f.getbbox(s); tw, th = b[2] - b[0], b[3] - b[1]
    if kind == "bubble":
        r = int(max(tw, th) / 2 + 46); L = Image.new("RGBA", (2 * r + 40, 2 * r + 40)); d = ImageDraw.Draw(L)
        d.ellipse([26, 28, 26 + 2 * r, 28 + 2 * r], fill=(0, 0, 0, 100)); d.ellipse([20, 20, 20 + 2 * r, 20 + 2 * r], fill=col + (255,), outline=(255, 255, 255, 255), width=7)
        d.text((20 + r - tw / 2 - b[0], 20 + r - th / 2 - b[1]), s, font=f, fill=ink + (255,)); return L
    px, py = (40, 22); w, h = tw + 2 * px, th + 2 * py; L = Image.new("RGBA", (w + 40, h + 40)); d = ImageDraw.Draw(L); rr = h // 2 if kind == "pill" else 18
    d.rounded_rectangle([26, 28, 26 + w, 28 + h], rr, fill=(0, 0, 0, 100)); d.rounded_rectangle([20, 20, 20 + w, 20 + h], rr, fill=col + (255,), outline=(255, 255, 255, 255), width=7)
    d.text((20 + px - b[0], 20 + py - b[1]), s, font=f, fill=ink + (255,)); return L
_sc = {}
def sprite(style, s, size, role, i):
    k = (style, s, size, role, i % 4)
    if k in _sc: return _sc[k]
    if style == "A":
        if role == "hero": L = _word(s.upper(), F("anton", size), GOLD)
        elif role == "meta": L = _sticker(s, F("semi", size), CREAM, INK, "tag")
        else: L = _shadow(_word(s, F("anton", size), [CREAM, GOLD, CREAM, (255, 255, 255)][i % 4], stroke=4))
    elif style == "B":
        cols = [RED, TEAL, PINK, GOLD]; c = cols[i % 4]; ink = INK if c == GOLD else (255, 255, 255)
        if role == "hero":
            t = _word(s.upper(), F("anton", size), GOLD if c != GOLD else (255, 255, 255), stroke=8, sf=INK)
            L = _burst(int(t.width * 1.28), int(t.height * 1.42), c if c != GOLD else RED); L.alpha_composite(t, ((L.width - t.width) // 2, (L.height - t.height) // 2))
        elif role == "meta": L = _sticker(s, F("semi", size), INK, (255, 255, 255), "tag")
        else: L = _sticker(s, F("pop", size), ink, c, ["pill", "tag", "bubble", "pill"][i % 4] if len(s) <= 12 else "pill")
    else:
        if role == "hero": L = _glow(_word(s, F("script", size), NPINK, pad=50), 22, 3)
        elif role == "meta": L = _sticker(s, F("semi", size), CYAN, (8, 6, 20), "tag")
        else: L = _glow(_word(s, F("pop", size), [CYAN, NPINK, CYAN, (255, 220, 120)][i % 4], pad=34), 12, 2)
    if len(_sc) > 400: _sc.clear()
    _sc[k] = L; return L

def mblur(L, length, angle):
    if length < 3: return L
    a = np.asarray(L).astype(np.float32); pm = a[..., :3] * a[..., 3:] / 255; al = a[..., 3]
    p = int(length); pm = cv2.copyMakeBorder(pm, p, p, p, p, cv2.BORDER_CONSTANT); al = cv2.copyMakeBorder(al, p, p, p, p, cv2.BORDER_CONSTANT)
    n = int(length) | 1; k = np.zeros((n, n), np.float32); k[n // 2, :] = 1
    k = cv2.warpAffine(k, cv2.getRotationMatrix2D((n / 2 - .5, n / 2 - .5), angle, 1), (n, n)); k /= max(k.sum(), 1e-6)
    pm = cv2.filter2D(pm, -1, k); al = cv2.filter2D(al, -1, k); rgb = np.where(al[..., None] > 0, pm * 255 / np.maximum(al[..., None], 1e-3), 0)
    return Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype(np.uint8))
def zblur(L, amt):
    if amt < 0.02: return L
    a = np.asarray(L).astype(np.float32); pm = np.dstack([a[..., :3] * a[..., 3:] / 255, a[..., 3]]); h, w = pm.shape[:2]; acc = np.zeros_like(pm); wt = 0
    for i in range(8):
        s = 1 + amt * i / 7; M = np.float32([[s, 0, w / 2 * (1 - s)], [0, s, h / 2 * (1 - s)]]); g = 1.0 if i == 0 else 0.5 * (1 - i / 8)
        acc += cv2.warpAffine(pm, M, (w, h)) * g; wt += g
    acc /= wt; al = acc[..., 3:]; rgb = np.where(al > 0, acc[..., :3] * 255 / np.maximum(al, 1e-3), 0)
    return Image.fromarray(np.dstack([rgb, al]).clip(0, 255).astype(np.uint8))
def put(img, L, cx, cy, rot=0.0, sc=1.0, alpha=1.0):
    if sc != 1: L = L.resize((max(1, int(L.width * sc)), max(1, int(L.height * sc))), Image.BILINEAR)
    if abs(rot) > 0.3: L = L.rotate(rot, expand=True, resample=Image.BICUBIC)
    if alpha < 0.999: L = L.copy(); L.putalpha(L.split()[3].point(lambda v: int(v * alpha)))
    img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))

# ---------------------------------------------------------------- layout
HOT = {"biyaya", "birthday", "happy", "blessing", "blessings", "pamilya", "diyos", "wonderful", "love", "singapore", "tahanan", "kaibigan",
       "celebrate", "special", "flow", "full", "know", "god", "regalo", "sama-sama", "ipagdiwang", "forever", "grow", "november", "december", "blessed"}
def clean(w): return w.strip(",.!?").lower()
def pick_hero(ws, names):
    for i, (w, _) in enumerate(ws):
        for n in names:
            parts = n.lower().split()
            if clean(w) == parts[0]:
                span = len(parts); return i, span
    best = max(range(len(ws)), key=lambda i: (clean(ws[i][0]) in HOT, len(clean(ws[i][0]))))
    return best, 1

def rects_overlap(a, b): return not (a[2] <= b[0] or a[0] >= b[2] or a[3] <= b[1] or a[1] >= b[3])
def layout(ws, style, seed, zones, face=None, mask=None, names=(), meta=None):
    """zones: list of free rects (x0,y0,x1,y1) for non-hero words, biggest first. face: (x0,y0,x1,y1) or None. mask: L image (person) or None."""
    rnd = random.Random(seed); hi, span = pick_hero(ws, names)
    hero_txt = " ".join(w for w, _ in ws[hi:hi + span]).strip(",.!?")
    items = []
    # hero
    if face is not None:
        fx0, fy0, fx1, fy1 = face; fw, fh = fx1 - fx0, fy1 - fy0; best = None
        for size in (360, 300, 250, 210, 170):
            L = sprite(style, hero_txt, size, "hero", 0)
            cands = [((fx0 + fx1) / 2, fy0 - fh * 0.15), ((fx0 + fx1) / 2, fy0 - fh * 0.35), (fx0 - L.width * 0.42, (fy0 + fy1) / 2 - fh * 0.2),
                     (fx1 + L.width * 0.42, (fy0 + fy1) / 2 - fh * 0.2), ((fx0 + fx1) / 2, fy1 + fh * 0.9),
                     (fx0 - L.width * 0.3, fy0 - fh * 0.1), (fx1 + L.width * 0.3, fy0 - fh * 0.1), (fx0 - L.width * 0.35, fy1 + fh * 0.2), (fx1 + L.width * 0.35, fy1 + fh * 0.2)]
            for cx, cy in cands:
                box = (cx - L.width / 2, cy - L.height / 2, cx + L.width / 2, cy + L.height / 2)
                if box[0] < 20 or box[2] > W - 20 or box[1] < 115 or box[3] > H - 10: continue
                a = np.asarray(L.split()[3]) > 40; tot = a.sum()
                if tot == 0: continue
                xs, ys = int(box[0]), int(box[1]); m = np.zeros_like(a)
                X0, Y0, X1, Y1 = max(0, xs), max(0, ys), min(W, xs + L.width), min(H, ys + L.height)
                if mask is not None and X1 > X0 and Y1 > Y0:
                    mm = np.asarray(mask.crop((X0, Y0, X1, Y1))) > 128; m[Y0 - ys:Y1 - ys, X0 - xs:X1 - xs] = mm
                vis = 1 - (a & m).sum() / tot
                inframe = (np.clip(np.arange(L.width) + xs, 0, W - 1) == np.arange(L.width) + xs).mean()
                score = vis * inframe
                if score >= 0.92 and (best is None or size > best[0] or (size == best[0] and score > best[3])): best = (size, cx, cy, score, box)
            if best: break
        behind = True
        if best is None:
            z = zones[0]; size = 220
            while size > 80 and (sprite(style, hero_txt, size, "hero", 0).width > (z[2] - z[0]) * 0.95 or sprite(style, hero_txt, size, "hero", 0).height > (z[3] - z[1]) * 0.4): size -= 10
            Lh = sprite(style, hero_txt, size, "hero", 0); best = (size, (z[0] + z[2]) / 2, z[1] + Lh.height / 2, 1, None); behind = False
        hero = dict(i=hi, txt=hero_txt, size=best[0], x=best[1], y=best[2], behind=behind, rot=(rnd.uniform(-5, 5) if style != "A" else 0))
        L = sprite(style, hero_txt, best[0], "hero", 0); hb = (best[1] - L.width / 2, best[2] - L.height / 2, best[1] + L.width / 2, best[2] + L.height / 2)
        taken = [hb, (fx0 - fw * 0.15, fy0 - fh * 0.35, fx1 + fw * 0.15, fy1 + fh * 0.12)]
    else:
        hero = None; taken = []
    if hero: hero["role"] = "hero"; items.append(hero)
    # other words: reading-order flow (rows, left to right) inside the zones, stepping around taken rects
    others = [(i, w) for i, (w, _) in enumerate(ws) if (not hero or not (hi <= i < hi + span))]
    if meta: others.append((None, meta))
    base = {"A": 96, "B": 70, "C": 80}[style]
    for shrink in (1.0, 0.85, 0.72, 0.6, 0.5):
        out = []; zi = 0; ok = True
        z = zones[zi]; x = z[0]; y = z[1]; rowh = 0; row = []; rows = []
        def flush():
            if row: rows.append((zi, list(row)))
        for j, (i, w) in enumerate(others):
            role = "meta" if i is None else ("hero" if (not hero and i == hi) else "word")
            size = int(base * shrink * (0.5 if role == "meta" else 2.0 if role == "hero" else (1.22 if clean(w) in HOT else 1.0)))
            if role == "hero":
                while size > 30 and sprite(style, w, size, "hero", 0).height > (zones[0][3] - zones[0][1]) * 0.95: size -= 8
                w = w if style == "B" else w
            L = sprite(style, w, size, role, j); ww, hh = L.width * (1.08 if role == 'hero' else 0.97), L.height * (1.0 if role == 'hero' else 0.86)
            while True:
                if x + ww > z[2]:
                    if ww > z[2] - z[0]: y = z[3] + 1  # wider than this zone: try the next zone
                    else:
                        flush(); row = []; x = z[0]; y += (rowh or hh * 0.5); rowh = 0; continue
                if y + hh > z[3]:
                    flush(); row = []; zi += 1
                    if zi >= len(zones): ok = False; break
                    z = zones[zi]; x = z[0]; y = z[1]; rowh = 0; continue
                r = (x + 6, y + 6, x + ww - 6, y + hh - 6)
                hit = [t for t in taken if rects_overlap(r, t)]
                if hit: x = max(t[2] for t in hit) + 4; continue
                break
            if not ok: break
            row.append([i, w, size, role, j, x + ww / 2, y + hh / 2, ww]); x += ww + 4; rowh = max(rowh, hh)
        flush()
        if ok: break
    # align each row (random left/centre/right within its zone) without crossing taken rects
    for zi_, rw in rows:
        z = zones[zi_]; used = rw[-1][5] + rw[-1][7] / 2 - (rw[0][5] - rw[0][7] / 2); slack = (z[2] - z[0]) - used
        sh = slack * rnd.choice([0.0, 0.5, 1.0]) * 0.9
        rects = [(c[5] - c[7] / 2 + sh, c[6] - 30, c[5] + c[7] / 2 + sh, c[6] + 30) for c in rw]
        right = max(c[5] + c[7] / 2 for c in rw); sh = max(0, min(sh, z[2] - right))
        rects = [(c[5] - c[7] / 2 + sh, c[6] - 30, c[5] + c[7] / 2 + sh, c[6] + 30) for c in rw]
        if any(rects_overlap(r, t) for r in rects for t in taken): sh = 0
        for c in rw:
            i, w, size, role, j, cx, cy, ww = c
            items.append(dict(i=i, txt=w, size=size, x=cx + sh, y=cy + rnd.uniform(-6, 6), behind=False, role=role, j=j,
                              rot=((rnd.uniform(-3, 3) if role == 'hero' else rnd.uniform(-7, 7)) if style == "B" else rnd.uniform(-2, 2) if style == "C" else 0)))
    for k, it in enumerate(items):
        it["dir"] = rnd.choice([(-1, 0), (1, 0), (0, 1), (0, -1)]) if style != "C" else (0, 1)
        it["drift"] = (rnd.uniform(-1, 1) * 28, rnd.uniform(-1, 1) * 14)
    return items

def draw(img_back, img_front, items, ws, t, end, style):
    """img_back: layer under the person; img_front: over the person."""
    n = len(ws); dur = max(0.5, end - ws[0][1])
    for k, it in enumerate(items):
        st = ws[it["i"]][1] if it["i"] is not None else ws[0][1] + 0.15
        lt = t - st; ex = t - end
        if lt < -0.02 or ex > 0.25: continue
        role = it.get("role", "hero" if k == 0 else "word")
        L = sprite(style, it["txt"], it["size"], role, it.get("j", 0))
        p = min(1.0, max(0.0, lt / 0.24)); q = ease(ex / 0.22) if ex > 0 else 0
        hold = max(0.0, t - st) / dur
        x = it["x"] + it["drift"][0] * hold; y = it["y"] + it["drift"][1] * hold; sc = 1.0; a = 1.0; dx, dy = it["dir"]
        if style == "A":
            off = (1 - ease(p)) * (520 if k == 0 else 340); x -= dx * off; y -= dy * off
            spd = (1 - p) * (130 if k == 0 else 90); L2 = mblur(L, spd, 0 if dx else 90) if spd > 3 else L
            if k == 0: sc = 1.0 + 0.03 * hold
        elif style == "B":
            sc = max(0.05, back(p)); L2 = zblur(L, 0.45 * (1 - p)) if p < 1 else L
        else:
            off = (1 - ease(p)) * 160; y += off; a = ease(p * 1.4)
            L2 = mblur(L, (1 - p) * 70, 90) if p < 1 else L
            if k == 0: a *= 0.85 + 0.15 * math.sin(t * 9)
        if ex > 0:
            a *= 1 - q; L2 = mblur(L2, q * 90, 0 if style == "A" else 90); 
            if style == "B": sc *= 1 + 0.4 * q
            else: y -= q * 60
        put(img_back if it["behind"] else img_front, L2, x, y, it["rot"], sc, a)
