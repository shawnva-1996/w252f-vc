#!/usr/bin/env python3
"""W252F Nov/Dec birthday music video, review cut. Song: "Biyaya Ka!" (104.4 s).
Timings measured from the audio (faster-whisper medium word timestamps), not guessed.
  python3 render_mv.py <seq_dir> <audio.mp3> <out.mp4> [--from S --to S] [--workers 4]
seq_dir/Bxx/001.jpg.. = 1920x1080 30fps frames of each celebrant's approved (face-swapped where needed) 5 s clip."""
import sys, json, math, random, pathlib, subprocess, argparse, os
from multiprocessing import Pool
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from design_kit import parol, star_pts, FD
import kinetic as K, bgfx
import os
K.FD = FD
import numpy as np

ap = argparse.ArgumentParser(); ap.add_argument("seq"); ap.add_argument("audio"); ap.add_argument("out")
ap.add_argument("--from", dest="t0", type=float, default=0); ap.add_argument("--to", dest="t1", type=float, default=None)
ap.add_argument("--workers", type=int, default=4); ap.add_argument("--masks", required=True); ap.add_argument("--faces", required=True); ap.add_argument("--stills", default=None)
ap.add_argument("--at", default=""); ap.add_argument("--bg", default=""); A = ap.parse_args(); STILL_T = [float(x) for x in A.at.split(",") if x]
W, H, FPS = 1920, 1080, 30; SX, SY = 144, 81; DUR = 106.43
SEQ = pathlib.Path(A.seq); MASKS = pathlib.Path(A.masks); FACES = json.load(open(A.faces))
cast = json.load(open(pathlib.Path(__file__).parent.parent / "cast.json"))
C = {c["id"]: c for c in cast["celebrants"]}; IDS = [c["id"] for c in cast["celebrants"]]; LAB = cast["group_labels"]
GCOL = {k: tuple(int(v[i:i+2], 16) for i in (1, 3, 5)) for k, v in cast["groups"].items()}
GOLD = (240, 196, 98); IVORY = (252, 246, 232); INK = (22, 16, 14)

_fc = {}
def F(name, size):
    k = (name, size)
    if k not in _fc:
        m = {"serif": "DMSerifDisplay-Regular.ttf", "play": "PlayfairDisplay.ttf", "anton": "Anton-Regular.ttf",
             "pop": "Poppins-ExtraBold.ttf", "semi": "Poppins-SemiBold.ttf", "script": "Pacifico-Regular.ttf"}
        _fc[k] = ImageFont.truetype(str(FD / m[name]), size)
    return _fc[k]
def fit(t, name, size, maxw):
    while size > 20 and F(name, size).getlength(t) > maxw: size -= 2
    return F(name, size)
def ease(x): x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)

# ------------------------------------------------------------------ lyrics (measured)
# (line text, [(word, start)], line_end). Word end = next word start (or line end).
L = []
def line(words, end): L.append((words, end))
line([("Sinong", 1.52), ("birthday?", 2.48), ("Birthday", 3.64), ("mo", 4.14), ("na!", 4.40)], 5.3)
line([("Sinong", 5.48), ("blessed?", 5.80), ("Ikaw", 6.78), ("yun,", 6.98), ("kapatid!", 7.68)], 9.0)
line([("Come", 9.64), ("on,", 9.84), ("everybody!", 10.22)], 11.4)
line([("Biyaya", 11.64), ("ka!", 12.56), ("Biyaya", 13.66), ("ka!", 14.62)], 15.2)
line([("Regalo", 15.24), ("ka", 15.76), ("ng", 16.24), ("Diyos", 16.54), ("sa", 16.98), ("ating", 17.56), ("pamilya.", 18.46)], 19.6)
line([("Ngayong", 19.70), ("birthday", 19.90), ("mo,", 20.64), ("sama-sama.", 22.24)], 23.2)
line([("Happy", 23.26), ("birthday!", 23.90), ("Ipagdiwang", 26.30), ("ka!", 26.90)], 27.4)
NAME_LINES = [
 ("B01", [("Para", 27.46), ("kay", 27.70), ("Naung,", 27.96), ("happy", 28.96), ("birthday!", 29.10)], 29.62),
 ("B02", [("Para", 29.62), ("kay", 29.76), ("Sabel,", 30.04), ("happy", 31.02), ("birthday!", 31.18)], 31.72),
 ("B03", [("Para", 31.72), ("kay", 31.84), ("Charie,", 32.10), ("happy", 32.90), ("birthday!", 33.24)], 33.88),
 ("B04", [("Sheinna", 33.88), ("May,", 34.42), ("it's", 34.74), ("your", 34.78), ("special", 34.96), ("day!", 35.40)], 36.14),
 ("B05", [("Ate", 36.14), ("Joy,", 36.44), ("more", 37.10), ("blessings!", 37.50)], 38.46),
 ("B06", [("Rea,", 38.46), ("more", 39.08), ("blessings!", 39.56)], 40.66),
 ("B07", [("Ally,", 40.66), ("more", 41.14), ("blessings!", 41.64)], 42.28),
 ("B08", [("Juvelyn,", 42.28), ("let", 43.02), ("the", 43.10), ("blessings", 43.30), ("flow!", 43.64)], 44.94),
 ("B09", [("Catherine,", 44.94), ("this", 45.50), ("one's", 45.80), ("for", 46.10), ("you!", 46.22)], 46.94),
 ("B10", [("Doc", 46.94), ("Bing,", 47.10), ("we", 47.20), ("celebrate", 47.46), ("you", 47.92), ("too!", 48.46)], 49.10),
 ("B11", [("Susie,", 49.10), ("may", 49.42), ("your", 49.62), ("heart", 49.80), ("be", 50.12), ("full!", 50.40)], 50.82),
 ("B12", [("Kuya", 50.82), ("John,", 51.04), ("God", 51.46), ("is", 51.80), ("wonderful!", 52.02)], 52.66),
 ("B13", [("Hanny,", 52.66), ("let", 53.74), ("the", 53.98), ("whole", 54.24), ("world", 54.68), ("know!", 54.98)], 56.70),
]
for _, w, e in NAME_LINES: line(w, e)
line([("In", 56.78), ("His", 56.92), ("love", 57.22), ("we'll", 57.74), ("always", 58.58), ("grow!", 59.24)], 60.4)
line([("Sa", 60.52), ("Singapore,", 60.82), ("malayo", 62.34), ("sa", 62.80), ("bayan,", 63.18)], 64.7)
line([("nagtagpuan", 64.82), ("natin", 65.78), ("ng", 66.52), ("isang", 66.78), ("tahanan.", 67.34)], 67.7)
line([("Hindi", 67.75), ("lang", 68.83), ("kaibigan,", 69.05), ("kundi", 70.71), ("pamilya.", 71.15)], 72.6)
line([("Pinagtagpo", 72.71), ("tayo", 73.51), ("ng", 74.29), ("kanyang", 74.51), ("Biyaya!", 75.33)], 77.2)
line([("Biyaya", 79.85), ("ka!", 80.85), ("Biyaya", 81.87), ("ka!", 82.87)], 83.45)
line([("Regalo", 83.51), ("ka", 84.03), ("ng", 84.51), ("Diyos", 84.79), ("sa", 85.23), ("ating", 85.67), ("pamilya.", 86.69)], 87.9)
line([("November,", 88.01), ("December,", 89.03), ("sama-sama.", 90.49)], 91.7)
line([("Happy", 91.85), ("birthday!", 92.19), ("Ipagdiwang", 94.11), ("ka!", 95.11)], 95.45)
line([("God", 95.51), ("is", 96.23), ("blessing", 96.53), ("you", 96.87), ("now.", 97.37)], 97.62)
line([("God", 97.67), ("is", 98.19), ("blessing", 98.53), ("you", 98.99), ("now.", 99.49)], 100.2)
line([("Yesterday,", 100.27), ("today,", 100.95), ("forever.", 101.60)], 102.40)
line([("God", 102.45), ("is", 102.51), ("blessing", 102.71), ("you", 103.11), ("now.", 103.57)], 104.2)

def karaoke(img, t, y=H - SY - 6, size=58, dim=IVORY, hot=GOLD, band=True):
    cur = None
    for ws, end in L:
        if ws[0][1] - 0.25 <= t < end + 0.15: cur = (ws, end)
    if not cur: return
    ws, end = cur; f = fit(" ".join(w for w, _ in ws), "pop", size, W - 2 * SX - 40)
    total = f.getlength(" ".join(w for w, _ in ws)); x = (W - total) / 2
    a = ease((t - ws[0][1] + 0.25) / 0.2) * (1 - ease((t - end) / 0.15))
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    if band:
        bh = f.size + 44; d.rounded_rectangle([x - 36, y - f.size - 18, x + total + 36, y + 26], bh // 2, fill=(10, 6, 8, int(170 * a)))
    for i, (w, st) in enumerate(ws):
        sung = t >= st
        d.text((x, y), w, font=f, fill=(hot if sung else dim) + (int(255 * a),), anchor="ls", stroke_width=4, stroke_fill=(0, 0, 0, int(200 * a)))
        x += f.getlength(w + " ")
    img.alpha_composite(lay)

# ------------------------------------------------------------------ assets
_frames = {}
BRIGHT = {"B12": 1.28}  # per-person brightness lift (Kuya John)
def _lift(cid, im):
    b = BRIGHT.get(cid)
    if not b: return im
    from PIL import ImageEnhance
    return ImageEnhance.Contrast(ImageEnhance.Brightness(im).enhance(b)).enhance(1.04)
def clip_frame(cid, k):
    k = max(1, min(150, int(k)))
    key = (cid, k)
    if key not in _frames:
        if len(_frames) > 60: _frames.clear()
        _frames[key] = _lift(cid, Image.open(SEQ / cid / f"{k:03d}.jpg").convert("RGB"))
    return _frames[key]
_face = {}
import json as _j
_E = _j.load(open(pathlib.Path(A.faces).parent / 'ear3.json')) if (pathlib.Path(A.faces).parent / 'ear3.json').exists() else {}
THUMB_K = {c: max(v, key=lambda x: x[1] or 0)[0] for c, v in _E.items()}  # widest-open-eye frame per person
THUMB_K["B13"] = 20  # Hanny: sunglasses, keep the framed shot
def face(cid, side):
    if (cid, side) not in _face:
        im = clip_frame(cid, THUMB_K.get(cid, 20)); w, h = im.size; s = int(h * 0.78)
        x0 = (w - s) // 2; _face[(cid, side)] = im.crop((x0, 0, x0 + s, s)).resize((side, side), Image.LANCZOS)
    return _face[(cid, side)]
K3D = os.environ.get("K3D", ""); REC = {}; ITEMS = {}
_HOTC = {"A": ["ivory", "gold", "ivory", "white"], "B": ["red", "teal", "pink", "gold"], "C": ["ncyan", "npink", "ncyan", "nyellow"]}
def k3d_record(li, key, ws, end, style, items):
    ks = f"{li}|{key}"; REC["key"] = ks
    if ks in ITEMS: return
    out = []
    for k, it in enumerate(items):
        role = it.get("role", "hero" if k == 0 else "word"); st = ws[it["i"]][1] if it["i"] is not None else ws[0][1] + 0.15
        txt3 = it["txt"].upper() if (role == "hero" or style == "A") else it["txt"]
        font = "anton" if (role == "hero" or style == "A") else "pop"
        size = it["size"] if role != "meta" else int(it["size"] * 0.9)
        tw = F(font, int(size)).getlength(txt3)
        mat = "gold" if role == "hero" else ("ivory" if role == "meta" else _HOTC[style][it.get("j", k) % 4])
        out.append(dict(id=f"{ks}#{k}", txt=txt3, font=font, mat=mat, tw=tw, x=it["x"], y=it["y"], rot=it.get("rot", 0), layer="back" if it["behind"] else "front",
                        t=st, end=end, dir=list(it.get("dir", (1, 0))), role=role))
    ITEMS[ks] = out
_STK = {}
STK_DIR = os.environ.get("STK_DIR", "")
def sticker(img, cid, cx, cy, side, p=1.0):
    if cid not in _STK: _STK[cid] = Image.open(os.path.join(STK_DIR, cid + ".png")).convert("RGBA")
    s = max(8, int(side * 1.28)); L = _STK[cid].resize((s, s), Image.LANCZOS)
    rot = ((int(cid[1:]) * 37) % 11 - 5) * 0.9
    L = L.rotate(rot, resample=Image.BICUBIC, expand=True)
    if p < 1: L.putalpha(L.split()[3].point(lambda v: int(v * p)))
    img.alpha_composite(L, (int(cx - L.width / 2), int(cy - L.height / 2)))
def cmask(side):
    m = Image.new("L", (side * 3, side * 3), 0); ImageDraw.Draw(m).ellipse([0, 0, side * 3, side * 3], fill=255)
    return m.resize((side, side), Image.LANCZOS)
def rmask(size, r):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, size[0] - 1, size[1] - 1], r, fill=255); return m
def txt(img, xy, t, f, fill, anchor="mm", glow=None, stroke=0, sf=(0, 0, 0), alpha=255):
    lay = Image.new("RGBA", img.size, (0, 0, 0, 0))
    if glow:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(g).text(xy, t, font=f, fill=glow[:3] + (int(glow[3] * alpha / 255),), anchor=anchor, stroke_width=6)
        lay.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    ImageDraw.Draw(lay).text(xy, t, font=f, fill=fill + (alpha,), anchor=anchor, stroke_width=stroke, stroke_fill=sf + (alpha,))
    img.alpha_composite(lay)

_bg = {}
CUR = {'t': 0.0}
def night_bg(kind="wine"):
    if A.bg == "muse" and kind == "cream" and 79.85 <= CUR['t'] < 88.0 and os.path.isdir(os.path.join(bgfx.MUSE_DIR, "BG5")):
        return bgfx.muse("BG5", CUR['t'], 79.85, dim=1.0, centre=0.0, sparkle=False)
    if A.bg and kind != "cream":
        t = CUR['t']
        if A.bg == "muse":
            has3 = os.path.isdir(os.path.join(bgfx.MUSE_DIR, "BG3"))
            if t < 11.64: return bgfx.muse("BG1", t, 0.0)
            if t < 23.26: return bgfx.muse("BG2", t, 11.64, dim=0.55)
            if 23.26 <= t < 27.46 and os.path.isdir(os.path.join(bgfx.MUSE_DIR, "BG4")): return bgfx.muse("BG4", t, 23.26, dim=0.75, centre=0.3)
            if 56.70 <= t < 60.52: return bgfx.muse("BG2", t, 50.0, dim=0.55)
            if 88.0 <= t < 95.51 and has3: return bgfx.muse("BG3", t, 88.0, dim=0.6)
            if t >= 95.51: return bgfx.muse("BG1", t, 3.0)
        if A.bg in ("mix", "muse"): k = "fireworks" if (t < 11.64 or t >= 95.51) else "tunnel" if t >= 88.0 else "sunburst"
        else: k = A.bg
        return bgfx.make(k, t, kind)
    if kind not in _bg:
        top, bot = {"wine": ((92, 12, 30), (18, 4, 10)), "navy": ((12, 18, 44), (40, 10, 30)), "cream": ((250, 242, 226), (236, 220, 192))}[kind]
        g = Image.new("RGB", (1, 256))
        for i in range(256): g.putpixel((0, i), tuple(int(top[c] + (bot[c] - top[c]) * i / 255) for c in range(3)))
        _bg[kind] = g.resize((W, H), Image.BILINEAR).convert("RGBA")
    return _bg[kind].copy()
def bokeh(img, t, seed=5, n=60, cream=False):
    if A.bg and not cream: return
    rnd = random.Random(seed); lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    for i in range(n):
        x0, y0, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(10, 55); sp = rnd.uniform(6, 22); ph = rnd.uniform(0, 6.28)
        x = (x0 + math.sin(t * 0.4 + ph) * 25) % W; y = (y0 - t * sp) % (H + 120) - 60
        c = rnd.choice([(255, 200, 110), (255, 130, 90), (255, 235, 180)]) if not cream else rnd.choice([(226, 190, 130), (240, 170, 140)])
        a = int(rnd.uniform(40, 110) * (0.75 + 0.25 * math.sin(t * 1.3 + ph)))
        d.ellipse([x - r, y - r, x + r, y + r], fill=c + (a,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(5)))
def confetti(img, t, t_start, n=90, seed=9):
    dt = t - t_start
    if dt < 0 or dt > 4: return
    rnd = random.Random(seed); d = ImageDraw.Draw(img)
    for i in range(n):
        x = rnd.uniform(0, W) + math.sin(dt * 3 + i) * 30; y = -40 + dt * rnd.uniform(220, 420) + rnd.uniform(-200, 0)
        c = rnd.choice([(255, 201, 71), (196, 30, 58), (63, 182, 168), (228, 111, 168), (255, 255, 255)])
        s = rnd.uniform(8, 16); a = rnd.uniform(0, 6.28) + dt * 4
        pts = [(x + s * math.cos(a + k * 1.57), y + s * 0.6 * math.sin(a + k * 1.57)) for k in range(4)]
        d.polygon(pts, fill=c + (int(255 * (1 - ease((dt - 3) / 1))),))

# ------------------------------------------------------------------ scenes
def s_opener(t):
    img = night_bg("wine"); bokeh(img, t)
    pass
    a1 = ease((t - 0.4) / 0.8); txt(img, (W / 2, 450), "November & December", F("script", 80), GOLD, alpha=int(255 * a1))
    a2 = ease((t - 1.4) / 0.6); sc = 1 + 0.25 * (1 - a2)
    txt(img, (W / 2, 600), "HAPPY BIRTHDAY!", F("anton", int(210 * sc)), IVORY, glow=(255, 160, 60, 170), alpha=int(255 * a2))
    a3 = ease((t - 3.0) / 0.8)
    txt(img, (W / 2, 770), "W2  •  N4  •  SUNDAY HOPE  •  SUNDAY LOVE", F("semi", 42), GOLD, alpha=int(255 * a3))
    if t > 10.6: img.alpha_composite(Image.new("RGBA", (W, H), (10, 4, 8, int(255 * ease((t - 10.6) / 1.0)))))
    return img

def grid_pos(n_cols=5, side=210, gap=34, top=300):
    pos = []; rows = [5, 4, 4]; k = 0
    for r, cnt in enumerate(rows):
        x0 = (W - (cnt * side + (cnt - 1) * gap)) / 2
        for c in range(cnt): pos.append((x0 + c * (side + gap), top + r * (side + 70))); k += 1
    return pos
def s_chorus1(t):  # 11.64 - 23.26 faces pop in, "Biyaya ka!"
    img = night_bg("navy"); bokeh(img, t, seed=11)
    lt = t - 11.64
    pass
    side = 150
    for i, (cid, (x, y)) in enumerate(zip(IDS, grid_pos(side=side, top=405))):
        st = 0.6 + i * 0.55; p = ease((lt - st) / 0.35)
        if p <= 0: continue
        s = int(side * (0.6 + 0.4 * p)); cx, cy = x + side / 2, y + side / 2
        sticker(img, cid, cx, cy - 6, s, p)
        txt(img, (cx, y + side + 26), C[cid]["name"], F("semi", 28), IVORY, stroke=3, alpha=int(255 * p))
    return img

def s_hb(t):  # 23.26 - 27.46 big HAPPY BIRTHDAY with confetti, faces behind
    img = night_bg("wine"); bokeh(img, t, seed=3)
    lt = t - 23.26; p = ease(lt / 0.35); sc = 1.25 - 0.25 * p
    txt(img, (W / 2, 440), "HAPPY", F("anton", int(230 * sc)), IVORY, glow=(255, 160, 60, 180), alpha=int(255 * p))
    txt(img, (W / 2, 640), "BIRTHDAY!", F("anton", int(230 * sc)), GOLD, glow=(255, 160, 60, 180), alpha=int(255 * p))
    p2 = ease((lt - 2.9) / 0.5); txt(img, (W / 2, 800), "Ipagdiwang ka!", F("script", 70), IVORY, alpha=int(255 * p2))
    confetti(img, t, 23.26)
    return img

def name_card(t, cid, st, en, prev_end=None):
    lt = t - st; k = 1 + lt * FPS  # clip plays from its start
    fr = clip_frame(cid, k)
    z = 1.0 + 0.05 * (lt / max(0.1, en - st)); punch = 1 + 0.06 * (1 - ease(lt / 0.25)); z *= punch
    w2, h2 = int(W * z), int(H * z); im = fr.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 3, (w2 - W) // 2 + W, (h2 - H) // 3 + H))
    img = ImageEnhance.Color(im).enhance(0.9).convert("RGBA")
    img.alpha_composite(_shade())
    c = C[cid]; p = ease((lt - 0.05) / 0.3)
    yb = H - 320 + int(30 * (1 - p))
    txt(img, (W / 2, yb - 78), "MALIGAYANG KAARAWAN", F("semi", 32), GOLD, alpha=int(255 * p))
    txt(img, (W / 2, yb + 14), c["name"], fit(c["name"], "serif", 150, W - 2 * SX - 100), IVORY, glow=(255, 190, 90, 150), alpha=int(255 * p))
    sub = f"{c['date'].upper()}   •   {LAB[c['group']].upper()}"
    txt(img, (W / 2, yb + 112), sub, F("semi", 38), GCOL[c["group"]] if c["group"] != "N4" else GOLD, stroke=2, alpha=int(255 * p))
    return img
_sh = []
def _shade():
    if not _sh:
        g = Image.new("L", (1, 256)); [g.putpixel((0, i), int(250 * ease((i - 120) / 136) ** 1.2)) for i in range(256)]
        m = g.resize((W, H), Image.BILINEAR); lay = Image.new("RGBA", (W, H), (8, 4, 6, 255)); lay.putalpha(m)
        v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse([-260, -240, W + 260, H + 300], fill=255)
        v = v.filter(ImageFilter.GaussianBlur(160)); vig = Image.new("RGBA", (W, H), (8, 4, 6, 255)); vig.putalpha(v.point(lambda p: int((255 - p) * 0.75)))
        lay.alpha_composite(vig); _sh.append(lay)
    return _sh[0]

def s_names(t):
    for i, (cid, ws, en) in enumerate(NAME_LINES):
        st = ws[0][1] if i else 27.46
        if t < en or i == len(NAME_LINES) - 1: return name_card(t, cid, st, en)

def s_family(t):  # 56.78 - 60.52 group mosaic
    img = night_bg("wine"); bokeh(img, t, seed=21); lt = t - 56.70
    groups = [("N4", [c for c in IDS if C[c]["group"] == "N4"]), ("W2", [c for c in IDS if C[c]["group"] == "W2"]),
              ("Hope", [c for c in IDS if C[c]["group"] == "Hope"]), ("Love", [c for c in IDS if C[c]["group"] == "Love"])]
    colx = [SX + 120, 640, 1060, W - SX - 120]; side = 150
    for gi, (g, ids) in enumerate(groups):
        p = ease((lt - gi * 0.25) / 0.4); x = colx[gi] if gi in (0, 3) else colx[gi]
        cx = [SX + 170, 690, 1190, W - SX - 170][gi]
        txt(img, (cx, 150), LAB[g].upper(), F("anton", 56), GCOL[g], alpha=int(255 * p))
        for j, cid in enumerate(ids):
            n = len(ids); s = side
            if n <= 4: y = 240 + j * (side + 26); xx = cx - s / 2
            else: y = 240 + (j // 2) * (side + 26) + (0 if j % 2 == 0 else 88); xx = cx - s / 2 + (-90 if j % 2 == 0 else 90)
            sticker(img, cid, xx + s / 2, y + s / 2, s, p)
    return img

def s_verse(t):  # 60.52 - 79.85 montage of all 13, 1.487 s each, clip plays from 2.2 s
    seg = (79.85 - 60.52) / 13; i = min(12, int((t - 60.52) / seg)); cid = IDS[i]; lt = t - 60.52 - i * seg
    fr = clip_frame(cid, 1 + (2.0 + lt) * FPS)
    z = 1.04 + 0.04 * lt / seg; w2, h2 = int(W * z), int(H * z)
    im = fr.resize((w2, h2), Image.BILINEAR).crop(((w2 - W) // 2, (h2 - H) // 3, (w2 - W) // 2 + W, (h2 - H) // 3 + H))
    img = ImageEnhance.Color(im).enhance(0.92).convert("RGBA"); img.alpha_composite(_shade())
    # name tag top-left
    c = C[cid]; f = F("semi", 40); tw = f.getlength(c["name"]) + 70; d = ImageDraw.Draw(img)
    d.rounded_rectangle([SX, SY, SX + tw, SY + 70], 35, fill=GCOL[c["group"]] + (235,))
    txt(img, (SX + tw / 2, SY + 36), c["name"], f, INK if c["group"] == "N4" else IVORY)
    a = ease(lt / 0.2) if i else 1
    if a < 1: img.alpha_composite(Image.new("RGBA", (W, H), (8, 4, 6, int(255 * (1 - a)))))
    return img

def s_calendar(t):  # 79.85 - 88.0
    img = night_bg("cream"); lt = t - 79.85
    pass
    by = {}
    for c in cast["celebrants"]:
        m, dd = c["date"].split(); by.setdefault((m, int(dd)), []).append(c)
    order = []
    for mi, (mon, start, ndays) in enumerate([("NOVEMBER", 0, 30), ("DECEMBER", 2, 31)]):
        ox = 110 + mi * 880; oy = 196; cw, ch = 118, 118
        txt(img, (ox + cw * 3.5, oy + 22), mon, F("anton", 54), (196, 30, 58))
        for k, dn in enumerate("SMTWTFS"): txt(img, (ox + cw * k + cw / 2, oy + 82), dn, F("semi", 26), (140, 110, 90))
        for day in range(1, ndays + 1):
            p_ = start + day - 1; r, k = divmod(p_, 7); x, y = ox + cw * k, oy + 110 + ch * r
            people = by.get((mon[:3].title(), day), []); d = ImageDraw.Draw(img)
            d.rounded_rectangle([x + 4, y + 4, x + cw - 4, y + ch - 4], 12, fill=(255, 252, 245))
            txt(img, (x + 18, y + 22), str(day), F("semi", 22), (170, 150, 130))
            if people: order.append((x, y, cw, ch, people))
    for oi, (x, y, cw, ch, people) in enumerate(order):
        p = ease((lt - 0.4 - oi * 0.42) / 0.3)
        if p <= 0: continue
        d = ImageDraw.Draw(img); col = GCOL[people[0]["group"]]
        d.rounded_rectangle([x + 4, y + 4, x + cw - 4, y + ch - 4], 12, fill=col + (int(255 * p),))
        n = len(people); s = 86 if n == 1 else 58
        for j, pc in enumerate(people):
            px = int(x + cw / 2 - s / 2 + (j - (n - 1) / 2) * (s - 18)); py = int(y + 12)
            sticker(img, pc["id"], px + s / 2, py + s * 0.42, s * 0.74, p)
        if n == 1: txt(img, (x + cw / 2, y + ch - 18), people[0]["name"], fit(people[0]["name"], "semi", 19, cw - 10), INK, alpha=int(255 * p))
        else:
            txt(img, (x + cw / 2, y + ch - 36), people[0]["name"] + " &", fit(people[0]["name"] + " &", "semi", 17, cw - 10), INK, alpha=int(255 * p))
            txt(img, (x + cw / 2, y + ch - 16), people[1]["name"], fit(people[1]["name"], "semi", 17, cw - 10), INK, alpha=int(255 * p))
        txt(img, (x + 16, y + 20), str(int(people[0]["date"].split()[1])), F("semi", 20), IVORY, stroke=3, sf=INK, alpha=int(255 * p))
    return img

def s_constellation(t, final=False):
    img = night_bg("navy"); bokeh(img, t, seed=11, n=50); cx, cy = W // 2, 470 if not final else 395
    lt = t - (88.0 if not final else 95.51)
    pass
    side = 132 if not final else 120; pos = []
    rot = 0.12 * (t - 88.0)
    for i, cid in enumerate(IDS):
        a = math.radians(-90 + i * 360 / 13) + rot; pos.append((cid, cx + 700 * math.cos(a), cy + (340 if not final else 285) * math.sin(a)))
    d = ImageDraw.Draw(img)
    for cid, x, y in pos: sticker(img, cid, x, y - 4, side)
    for cid, x, y in pos:
        nm = C[cid]["name"]; f = F("semi", 26); w = f.getlength(nm) + 28
        d.rounded_rectangle([x - w / 2, y + side / 2 + 6, x + w / 2, y + side / 2 + 44], 19, fill=(10, 8, 20, 220))
        txt(img, (x, y + side / 2 + 25), nm, f, IVORY)
    if final:
        p = ease(lt / 0.6)
        txt(img, (cx, cy - 20 + 0), "", F("semi", 10), IVORY)
        lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(lay).rounded_rectangle([cx - 600, 790, cx + 600, 905], 40, fill=(10, 6, 14, int(200 * p))); img.alpha_composite(lay)
        txt(img, (cx, 830), "HAPPY BIRTHDAY, NOVEMBER & DECEMBER CELEBRANTS!", fit("HAPPY BIRTHDAY, NOVEMBER & DECEMBER CELEBRANTS!", "semi", 38, 1060), GOLD, alpha=int(255 * p))
        txt(img, (cx, 878), "W2  •  N4  •  Sunday Hope  •  Sunday Love   ·   Paskong Pinoy Remix 2026", F("semi", 28), IVORY, alpha=int(255 * p))
        if t > DUR - 2.0: img.alpha_composite(Image.new("RGBA", (W, H), (0, 0, 0, int(255 * ease((t - (DUR - 2.0)) / 1.9)))))
    return img


# ------------------------------------------------------------------ kinetic lyric layer
NAMES = [C[c]["name"] for c in IDS]
STYLE_NAMES = ["A", "B", "C"]
def cur_line(t):
    hit = None
    for li, (ws, end) in enumerate(L):
        if ws[0][1] - 0.05 <= t < end + 0.25: hit = (li, ws, end)  # latest-started line wins, so old words never linger over a new face
    return hit
_lay = {}
def lyr_flat(img, t, style, zones, key):
    c = cur_line(t)
    if not c: return
    li, ws, end = c; k = (li, key)
    if k not in _lay: _lay[k] = K.layout(ws, style, li * 7 + 1, zones, names=NAMES)
    if K3D: k3d_record(li, key, ws, end, style, _lay[k]); return
    front = Image.new("RGBA", (W, H)); K.draw(front, front, _lay[k], ws, t, end, style); img.alpha_composite(front)

_mk = {}
def pmask(cid, k):
    k = max(1, min(150, int(k))); key = (cid, k)
    if key not in _mk:
        if len(_mk) > 40: _mk.clear()
        _mk[key] = Image.open(MASKS / cid / f"{k:03d}.png").convert("L").resize((W, H), Image.BILINEAR)
    return _mk[key]
def zoomed(im, z, mode):
    w2, h2 = int(W * z), int(H * z); x0, y0 = (w2 - W) // 2, (h2 - H) // 3
    return im.resize((w2, h2), Image.BILINEAR).crop((x0, y0, x0 + W, y0 + H)), (x0, y0)
START = {"B01": 44, "B12": 31}  # these clips open on the original photo's backdrop; start once the scene has formed
BLINK = {"B01": [(32, 42), (83, 90)], "B04": [(140, 150)], "B09": [(143, 150)], "B11": [(32, 60)], "B12": [(107, 114)]}
def deblink(cid, k):
    """closed-eye frames are replaced by holding the last open frame, then a 4-frame dissolve into the next open one"""
    k = max(1, min(150, int(k)))
    for a, b in BLINK.get(cid, []):
        if a <= k <= b:
            pre, post = max(1, a - 2), min(150, b + 2)
            if post == 150 and b >= 148: return pre, pre, 0.0
            return pre, post, ease((k - (b - 3)) / 4)
    return k, k, 0.0
def person(cid, k, z):
    k1, k2, al = deblink(cid, k); k = k1
    fr0 = clip_frame(cid, k1); m0 = pmask(cid, k1)
    if al > 0: fr0 = Image.blend(fr0, clip_frame(cid, k2), al); m0 = Image.blend(m0, pmask(cid, k2), al)
    fr, (x0, y0) = zoomed(fr0, z, "RGB"); m, _ = zoomed(m0, z, "L")
    fb = FACES[cid][max(0, min(149, int(k) - 1))]; fb = (fb[0] * z - x0, fb[1] * z - y0, fb[2] * z - x0, fb[3] * z - y0)
    return fr, m, fb
def free_zones(fb):
    fx0, fy0, fx1, fy1 = fb; fh = fy1 - fy0; z = []
    if fx0 - 90 > 260: z.append((50, 130, fx0 - 40, H - 60))
    if W - fx1 - 90 > 260: z.append((fx1 + 40, 130, W - 50, H - 60))
    if H - fy1 - fh * 0.2 > 200: z.append((60, fy1 + fh * 0.25, W - 60, H - 50))
    z.sort(key=lambda r: -(r[2] - r[0]) * (r[3] - r[1])); return z or [(60, H - 260, W - 60, H - 40)]
def depth_frame(fr, m, fb, t, style, key, meta=None, grade=1.0):
    img = ImageEnhance.Color(fr).enhance(1.08).convert("RGBA")
    if style == "C": img = ImageEnhance.Brightness(img).enhance(0.62)
    elif style == "A": img = ImageEnhance.Brightness(img).enhance(0.86)
    img.alpha_composite(_shade_soft())
    c = cur_line(t)
    if not c: return img
    li, ws, end = c; k = (li, key)
    if k not in _lay: _lay[k] = K.layout(ws, style, li * 7 + 3, free_zones(fb), face=fb, mask=m, names=NAMES, meta=meta)
    if K3D:
        k3d_record(li, key, ws, end, style, _lay[k])
        pers = ImageEnhance.Color(fr).enhance(1.08).convert("RGBA")
        if style == "C": pers = ImageEnhance.Brightness(pers).enhance(0.8)
        pers.putalpha(m.filter(ImageFilter.GaussianBlur(1.2))); img.alpha_composite(pers); REC["pers"] = pers; return img
    backl = Image.new("RGBA", (W, H)); front = Image.new("RGBA", (W, H))
    K.draw(backl, front, _lay[k], ws, t, end, style)
    img.alpha_composite(backl)
    pers = ImageEnhance.Color(fr).enhance(1.08).convert("RGBA")
    if style == "C": pers = ImageEnhance.Brightness(pers).enhance(0.8)
    pers.putalpha(m.filter(ImageFilter.GaussianBlur(1.2))); img.alpha_composite(pers)
    img.alpha_composite(front); return img
_shs = []
def _shade_soft():
    if not _shs:
        v = Image.new("L", (W, H), 0); ImageDraw.Draw(v).ellipse([-300, -260, W + 300, H + 320], fill=255)
        v = v.filter(ImageFilter.GaussianBlur(170)); lay = Image.new("RGBA", (W, H), (8, 4, 6, 255)); lay.putalpha(v.point(lambda p: int((255 - p) * 0.6))); _shs.append(lay)
    return _shs[0]

def s_names_k(t):
    for i, (cid, ws, en) in enumerate(NAME_LINES):
        st = ws[0][1] if i else 27.46
        if t < en or i == len(NAME_LINES) - 1: break
    lt = t - st; k = START.get(cid, 1) + lt * FPS; z = 1.02 + 0.05 * lt / max(0.1, en - st) + 0.05 * (1 - ease(lt / 0.3))
    fr, m, fb = person(cid, k, z); c = C[cid]
    style = STYLE_NAMES[i % 3]
    img = depth_frame(fr, m, fb, t, style, ("n", cid), meta=f"{c['date'].upper()}  •  {LAB[c['group']].upper()}")
    if lt < 0.18 and i:  # soft 6-frame dissolve from the previous card instead of a hard flash
        pass
    return img

VSEG = (79.85 - 60.52) / 13
def verse_base(t, i):
    cid = IDS[i]; lt = t - 60.52 - i * VSEG; k = max(START.get(cid, 1), 31) + lt * FPS; z = 1.03 + 0.04 * lt / VSEG
    return cid, person(cid, k, z)
def s_verse_k(t):
    i = min(12, int((t - 60.52) / VSEG)); lt = t - 60.52 - i * VSEG
    cid, (fr, m, fb) = verse_base(t, i)
    XF = 0.33
    if i and lt < XF:  # soft cross-dissolve (no dip to black)
        a = ease(lt / XF); _, (fr0, m0, _) = verse_base(t, i - 1)
        fr = Image.blend(fr0, fr, a); m = Image.blend(m0, m, a)
    c = C[cid]
    img = depth_frame(fr, m, fb, t, "A", ("v", cid))
    d = ImageDraw.Draw(img); f = F("semi", 34); tw = f.getlength(c["name"]) + 60
    d.rounded_rectangle([SX - 60, 50, SX - 60 + tw, 108], 29, fill=GCOL[c["group"]] + (225,)); txt(img, (SX - 60 + tw / 2, 80), c["name"], f, INK if c["group"] == "N4" else IVORY)
    return img

def frame_at(t):
    CUR['t'] = t
    if t < 11.64: img = s_opener(t); lyr_flat(img, t, "C", [(150, 835, W - 150, 1070), (680, 20, 1240, 300)], "op")
    elif t < 23.26: img = s_chorus1(t); lyr_flat(img, t, "B", [(20, 30, W - 20, 392), (14, 405, 490, 1070), (1430, 405, W - 14, 1070)], "c1")
    elif t < 27.46: img = s_hb(t)
    elif t < 56.70: img = s_names_k(t)
    elif t < 60.52: img = s_family(t); lyr_flat(img, t, "C", [(120, 880, W - 120, 1070)], "fam")
    elif t < 79.85: img = s_verse_k(t)
    elif t < 88.0: img = s_calendar(t); lyr_flat(img, t, "B", [(40, 900, W - 40, 1078), (30, 6, W - 30, 196)], "cal")
    elif t < 95.51: img = s_constellation(t); lyr_flat(img, t, "C", [(120, 925, W - 120, 1075)], "con")
    else: img = s_constellation(t, final=True); lyr_flat(img, t, "C", [(120, 915, W - 120, 1075)], "fin")
    return img.convert("RGB")

def k3d_chunk(args):
    idx, f0, f1, path = args; d = pathlib.Path(K3D); (d / "base").mkdir(parents=True, exist_ok=True); (d / "pers").mkdir(exist_ok=True); fmap = {}
    for n in range(f0, f1):
        REC.clear(); im = frame_at(n / FPS); im.save(d / "base" / f"{n:04d}.jpg", quality=95)
        if REC.get("key"):
            fmap[n] = REC["key"]
            if "pers" in REC and any(i["layer"] == "back" for i in ITEMS[REC["key"]]): REC["pers"].save(d / "pers" / f"{n:04d}.png", compress_level=1)
    json.dump({"fmap": fmap, "items": ITEMS}, open(d / f"spec_{idx}.json", "w")); return path
def render_chunk(args):
    idx, f0, f1, path = args
    enc = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                            "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", path], stdin=subprocess.PIPE)
    for n in range(f0, f1): enc.stdin.write(frame_at(n / FPS).tobytes())
    enc.stdin.close(); enc.wait(); return path

if __name__ == "__main__":
    if A.stills:
        os.makedirs(A.stills, exist_ok=True)
        for ts in [float(x) for x in A.t0 and [] or []]: pass
        for ts in (STILL_T or [3.0, 7.9, 13.0, 18.6, 28.9, 31.0, 33.0, 35.2, 37.7, 39.9, 41.9, 43.9, 46.0, 48.2, 50.1, 52.2, 55.3, 58.9, 62.0, 64.9, 66.2, 70.2, 74.0, 76.0, 81.5, 85.5, 90.8, 94.5, 98.9]):
            frame_at(ts).save(f"{A.stills}/t{ts:06.2f}.jpg", quality=85)
        sys.exit()
    t1 = A.t1 or DUR; f0, f1 = int(A.t0 * FPS), int(t1 * FPS); n = A.workers
    step = math.ceil((f1 - f0) / n); tmp = pathlib.Path(A.out).with_suffix(".parts"); tmp.mkdir(exist_ok=True)
    jobs = [(i, f0 + i * step, min(f1, f0 + (i + 1) * step), str(tmp / f"p{i}.mp4")) for i in range(n) if f0 + i * step < f1]
    if K3D:
        with Pool(n) as p: p.map(k3d_chunk, jobs)
        print("k3d dump done"); sys.exit()
    with Pool(n) as p: parts = p.map(render_chunk, jobs)
    (tmp / "list.txt").write_text("".join(f"file '{x}'\n" for x in parts))
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(tmp / "list.txt"), "-ss", str(A.t0), "-t", str(t1 - A.t0), "-i", A.audio,
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", "-shortest", "-movflags", "+faststart", A.out], check=True)
    print("done", A.out)
