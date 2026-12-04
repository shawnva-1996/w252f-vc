#!/usr/bin/env python3
# NOTE (staging, 5 Dec 2026): paths below were made portable for the
# public repo — no hardcoded home directory (portable execution contract).
# Media is NOT in the repo: point the SDE_* variables at the local copy of
# the verified assets (Drive folder "W252F SDE 2026-12-06 — Muse Motion
# Assets M01-M06", staged locally) and at the proof working folder.
# Defaults resolve relative to this script's own directory.
"""Pre-rotate the M06 slot cards to their ledger angles (PIL, deterministic).
Card scaled to 92% of the ledger box, then rotated with expand=True.
Prints the overlay x/y (box centre minus rotated size / 2) for the plate builder.
"""
import json, os
from PIL import Image

_HERE = os.path.dirname(os.path.abspath(__file__))
_OV_DEFAULT = os.path.join(_HERE, "overlay")
_ASSETS_DEFAULT = os.path.join(_HERE, "assets")
OV = os.environ.get("SDE_OVERLAY", _OV_DEFAULT)
slots = json.load(open(os.path.join(
    os.environ.get("SDE_ASSETS", _ASSETS_DEFAULT), "M05_M06_slots.json")))
m06 = slots["assets"]["M06_photo_wall.mp4"]["slots"]

for s in m06:
    n = s["id"].split("-S")[1]
    card = Image.open(f"{OV}/card_M06_S{n}.png")
    sw, sh = int(s["w"] * 0.92), int(s["h"] * 0.92)
    card = card.resize((sw, sh), Image.LANCZOS)
    rot = card.rotate(s["rotation_deg"], expand=True, resample=Image.BICUBIC)
    rot.save(f"{OV}/card_M06_S{n}_rot.png")
    cx, cy = s["x"] + s["w"] / 2, s["y"] + s["h"] / 2
    x, y = int(cx - rot.width / 2), int(cy - rot.height / 2)
    print(f"M06-S{n}: rot {s['rotation_deg']:+.0f}deg size {rot.width}x{rot.height} "
          f"overlay at ({x},{y}) box ({s['x']},{s['y']},{s['w']}x{s['h']})")
print("DONE")
