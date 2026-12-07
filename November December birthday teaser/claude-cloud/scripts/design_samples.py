#!/usr/bin/env python3
"""Render design-direction stills (A Parol Night, B Fiesta Banderitas, C Noche Buena Card).
  python3 design_samples.py <frames_dir> <out_dir>
frames_dir holds B01.jpg..B13.jpg (one still per approved Muse clip).
Optional 4th arg: dir of REAL photo crops from real_faces.py. When given, every celebrant
shot gets the real photo as a polaroid and the finale collage uses the real faces."""
import sys, json, pathlib
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from design_kit import *

FR, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
cast = json.load(open(ROOT / "cast.json")); C = {c["id"]: c for c in cast["celebrants"]}
LAB = cast["group_labels"]; GCOL = {k: tuple(int(v[i:i+2], 16) for i in (1, 3, 5)) for k, v in cast["groups"].items()}
FACE_X = {"B01": 0.49, "B04": 0.55, "B05": 0.47, "B08": 0.44, "B12": 0.55, "B13": 0.45, "B10": 0.5}

REAL = pathlib.Path(sys.argv[4]) if len(sys.argv) > 4 else None
def real(cid): return Image.open(REAL / f"{cid}.png").convert("RGB")
def pol(img, cid, cx, cy, side=300, angle=-5): polaroid(img, real(cid), cx, cy, side, angle, "the real " + C[cid]["name"], font("script", 30)) if REAL else None
def frame(cid): return Image.open(FR / f"{cid}.jpg").convert("RGB")
def full(cid): return frame(cid).resize((W, H), Image.LANCZOS).convert("RGBA")
def face(cid, side):
    im = frame(cid); w, h = im.size; s = int(h * 0.80); cx = FACE_X.get(cid, 0.5) * w
    x0 = int(max(0, min(w - s, cx - s / 2))); return im.crop((x0, 0, x0 + s, s)).resize((side, side), Image.LANCZOS)

def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, *im.size], r, fill=255); return m

def name_block(img, c, x, y, align="lm", name_size=128, maxw=900):
    text(img, (x, y - 105), "Maligayang Kaarawan!", font("script", 58), GOLD, anchor=align, shadow=4)
    text(img, (x, y), c["name"], fit(c["name"], "display", name_size, maxw), WHITE, anchor=align, stroke=3, stroke_fill=DEEP_RED)
    sub = f"{c['date'].upper()}  •  {LAB[c['group']]}"
    text(img, (x, y + 95), sub, font("semi", 54), GOLD, anchor=align, shadow=4)

def sample_words(c): return f"{c['name']}, happy birthday!".split()

# ---------------- A: Parol Night (clip full-bleed, lower-third) ----------------
def A(cid):
    c = C[cid]; img = full(cid)
    img.alpha_composite(gradient((W, 560), (8, 40, 28), (4, 26, 18), 0, 235), (0, H - 560))
    parol(img, SAFE_X + 75, H - 360, 70, body=RED, trim=GOLD)
    name_block(img, c, SAFE_X + 185, H - 330)
    pol(img, cid, W - SAFE_X - 190, 300, 300, 5)
    karaoke(img, sample_words(c), 2.5, H - SAFE_Y - 40, font("display", 60), band=(0, 0, 0, 0))
    return img

# ---------------- B: Fiesta Banderitas (framed clip on banig) ----------------
def B(cid):
    c = C[cid]; bg = ImageEnhance.Brightness(banig((W, H))).enhance(0.55).convert("RGBA")
    fw, fh = 1344, 756; fx, fy = (W - fw) // 2, 125
    clip = frame(cid).resize((fw, fh), Image.LANCZOS)
    d = ImageDraw.Draw(bg); d.rounded_rectangle([fx - 16, fy - 16, fx + fw + 16, fy + fh + 16], 34, fill=CREAM)
    bg.paste(clip, (fx, fy), rounded(clip, 22))
    banderitas(bg, -6, sag=55, size=58)
    # ribbon name tag
    rx, ry = fx - 60, fy + fh - 150
    rib = [(rx, ry), (rx + 760, ry), (rx + 720, ry + 75), (rx + 760, ry + 150), (rx, ry + 150)]
    d.polygon(rib, fill=RED); d.line(rib + [rib[0]], fill=GOLD, width=5)
    text(bg, (rx + 40, ry + 75), c["name"], fit(c["name"], "display", 92, 560), WHITE, anchor="lm", shadow=3)
    pill = f"{c['date'].upper()} • {LAB[c['group']]}"; pf = font("semi", 40); pw = pf.getlength(pill) + 60
    d.rounded_rectangle([fx + fw - pw + 30, fy + fh - 40, fx + fw + 50, fy + fh + 40], 40, fill=GOLD)
    d.text((fx + fw + 40 - pw / 2 + 0, fy + fh), pill, font=pf, fill=DEEP_RED, anchor="mm")
    parol(bg, fx + fw - 40, fy + 70, 62, body=GREEN, trim=GOLD) if not REAL else pol(bg, cid, fx + fw - 120, fy + 250, 260, 6)
    karaoke(bg, sample_words(c), 2.5, H - 70, font("display", 58), band=(0, 0, 0, 170))
    return bg

# ---------------- C: Noche Buena Card (split panel) ----------------
def C_(cid):
    c = C[cid]; img = capiz((W, H)).convert("RGBA")
    pw = 800
    clip = frame(cid); s = clip.size[1]; cx = FACE_X.get(cid, 0.5) * clip.size[0]
    cw = int(s * (W - pw) / H); x0 = int(max(0, min(clip.size[0] - cw, cx - cw / 2)))
    img.paste(clip.crop((x0, 0, x0 + cw, s)).resize((W - pw, H), Image.LANCZOS), (pw, 0))
    d = ImageDraw.Draw(img); d.line([(pw, 0), (pw, H)], fill=GOLD, width=10)
    d.rectangle([40, 40, pw - 40, H - 40], outline=GOLD, width=4)
    for x in (pw * 0.28, pw * 0.72):
        d.line([(x, 0), (x, 130)], fill=GOLD, width=3); parol(img, x, 200, 66 if x < pw / 2 else 52, body=RED, trim=GOLD)
    cx = pw / 2
    text(img, (cx, 430), "Maligayang Kaarawan!", fit("Maligayang Kaarawan!", "script", 60, pw - 160), GOLD, shadow=4)
    text(img, (cx, 560), c["name"], fit(c["name"], "display", 130, pw - 140), CREAM, stroke=3, stroke_fill=DEEP_RED)
    text(img, (cx, 690), c["date"].upper(), font("display", 92), GOLD)
    lab = LAB[c["group"]]; pf = font("semi", 44); w_ = pf.getlength(lab) + 70
    d.rounded_rectangle([cx - w_ / 2, 770, cx + w_ / 2, 850], 40, fill=RED, outline=GOLD, width=3)
    d.text((cx, 810), lab, font=pf, fill=WHITE, anchor="mm")
    pol(img, cid, W - SAFE_X - 150, 270, 250, 5)
    karaoke(img, sample_words(c), 2.5, H - SAFE_Y - 30, font("display", 58), band=(0, 0, 0, 175))
    return img

# ---------------- Finale collage (13 equal portraits) ----------------
def finale(style):
    ids = [f"B{i:02d}" for i in range(1, 14)]
    if style == "A":
        img = gradient((W, H), (10, 46, 32), (4, 22, 16)).convert("RGBA"); lights(img, 18)
    elif style == "B":
        img = ImageEnhance.Brightness(banig((W, H))).enhance(0.45).convert("RGBA"); banderitas(img, -6, sag=50, size=54)
    else:
        img = capiz((W, H)).convert("RGBA")
    text(img, (W / 2, 150), "GOD IS BLESSING YOU NOW!", fit("GOD IS BLESSING YOU NOW!", "display", 96, W - 2 * SAFE_X - 220), GOLD, stroke=3, stroke_fill=DEEP_RED)
    parol(img, SAFE_X + 40, 150, 52); parol(img, W - SAFE_X - 40, 150, 52, body=GREEN)
    side = 205; gap = 22; rows = [ids[:5], ids[5:9], ids[9:]]
    y = 232; d = ImageDraw.Draw(img)
    for r in rows:
        tw = len(r) * side + (len(r) - 1) * gap; x = (W - tw) / 2
        for cid in r:
            col = GCOL[C[cid]["group"]]
            d.rounded_rectangle([x - 7, y - 7, x + side + 7, y + side + 7], 30, fill=col)
            f = real(cid).resize((side, side), Image.LANCZOS) if REAL else face(cid, side); img.paste(f, (int(x), int(y)), rounded(f, 24))
            text(img, (x + side / 2, y + side - 22), C[cid]["name"], fit(C[cid]["name"], "display", 32, side - 16), WHITE, shadow=3, stroke=2, stroke_fill=(0, 0, 0))
            x += side + gap
        y += side + gap
    karaoke(img, "God is blessing you now".split(), 3.4, H - 62, font("display", 54), band=(0, 0, 0, 160))
    return img

if __name__ == "__main__":
    cid = sys.argv[3] if len(sys.argv) > 3 else "B05"
    tag = "_real" if REAL else ""
    for k, fn in (("A_parol_night", A), ("B_fiesta_banderitas", B), ("C_noche_buena_card", C_)):
        fn(cid).convert("RGB").save(OUT / f"{k}_{cid}{tag}.jpg", quality=90)
        finale(k[0]).convert("RGB").save(OUT / f"{k}_finale{tag}.jpg", quality=90)
    print("done")
