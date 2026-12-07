#!/usr/bin/env python3
"""Crop a head-and-shoulders square from each celebrant's REAL photo (OpenCV Haar, CPU).
  python3 real_faces.py <photos_dir> <out_dir>   -> out_dir/B01.png ... + faces.json (boxes for review)"""
import sys, json, pathlib, cv2
import numpy as np
from PIL import Image, ImageOps
src, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
casc = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
log = {}
# hand-checked boxes (x, y, w, h in original pixels) where Haar misses: tilted selfie, sunglasses, small face
MANUAL = {"B08": (836, 700, 175, 175), "B09": (255, 650, 610, 610), "B13": (850, 660, 460, 460)}
for p in sorted(src.glob("B*.*")):
    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB"); w, h = im.size
    g = cv2.cvtColor(np.array(im), cv2.COLOR_RGB2GRAY)
    fs = casc.detectMultiScale(g, 1.1, 6, minSize=(int(min(w, h) * 0.06),) * 2)
    if p.stem in MANUAL: x, y, fw, fh = MANUAL[p.stem]
    elif len(fs) == 0: log[p.stem] = None; print(p.stem, "NO FACE"); continue
    else: x, y, fw, fh = max(fs, key=lambda f: f[2] * f[3])
    cx, cy, s = x + fw / 2, y + fh * 0.62, fw * 2.6            # face + hair + shoulders
    s = min(s, w, h); x0 = max(0, min(w - s, cx - s / 2)); y0 = max(0, min(h - s, cy - s / 2))
    im.crop((int(x0), int(y0), int(x0 + s), int(y0 + s))).resize((720, 720), Image.LANCZOS).save(out / f"{p.stem}.png")
    log[p.stem] = [int(x), int(y), int(fw), int(fh)]; print(p.stem, log[p.stem], len(fs))
json.dump(log, open(out / "faces.json", "w"), indent=1)
