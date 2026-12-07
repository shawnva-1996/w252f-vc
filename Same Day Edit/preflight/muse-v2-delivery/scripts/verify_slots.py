#!/usr/bin/env python3
# NOTE (staging, 5 Dec 2026): paths below were made portable for the
# public repo — no hardcoded home directory (portable execution contract).
# Media is NOT in the repo: point the SDE_* variables at the local copy of
# the verified assets (Drive folder "W252F SDE 2026-12-06 — Muse Motion
# Assets M01-M06", staged locally) and at the proof working folder.
# Defaults resolve relative to this script's own directory.
"""Verify w252f-sde/assets/M05_M06_slots.json (local workspace) against the actual
rendered videos: draw each ledger box (red outline + id) onto the hold
frame extracted from the MP4, and numerically check that the gold border
and the dark inner plate are where the ledger says they are.

Outputs: qc/M05_slots_check.png, qc/M06_slots_check.png (hold frame +
red ledger boxes). Prints a per-slot numeric verdict.
"""
import json
import os

from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "..", "assets")
QC = os.path.join(BASE, "..", "qc")
FONT = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

GOLD = (212, 175, 55)


def is_goldish(px):
    r, g, b = px[:3]
    return r > 150 and 110 < g < 210 and b < 130 and r > g > b


def check_slot(img, slot):
    """Numeric check on the extracted hold frame:
    - sample the border ring (just inside the box edge): expect >=25% goldish
    - sample the inner plate (centre 40% of the box): expect dark
    Returns (border_gold_frac, inner_mean_brightness, ok)."""
    x, y, w, h = slot["x"], slot["y"], slot["w"], slot["h"]
    px = img.load()
    gold, total = 0, 0
    # ring: 4 strips just inside the box edge (6..16 px in)
    for d in range(6, 17, 2):
        for xx in range(x + d, x + w - d, 4):
            for yy in (y + d, y + h - 1 - d):
                total += 1
                if is_goldish(px[xx, yy]):
                    gold += 1
        for yy in range(y + d, y + h - d, 4):
            for xx in (x + d, x + w - 1 - d):
                total += 1
                if is_goldish(px[xx, yy]):
                    gold += 1
    frac = gold / max(total, 1)
    # inner plate brightness
    ix0, iy0 = x + w // 4, y + h // 4
    ix1, iy1 = x + 3 * w // 4, y + 3 * h // 4
    s, n = 0, 0
    for xx in range(ix0, ix1, 6):
        for yy in range(iy0, iy1, 6):
            p = px[xx, yy]
            s += (p[0] + p[1] + p[2]) / 3
            n += 1
    inner = s / max(n, 1)
    ok = frac >= 0.25 and inner < 110
    return frac, inner, ok


def main():
    with open(os.path.join(ASSETS, "M05_M06_slots.json")) as f:
        ledger = json.load(f)
    all_ok = True
    for fname, hold_png, hold_t in [
            ("M05_gallery_transition.mp4", "M05_hold.png", 4.0),
            ("M06_photo_wall.mp4", "M06_hold.png", 4.5)]:
        entry = ledger["assets"][fname]
        img = Image.open(os.path.join(QC, hold_png)).convert("RGB")
        d = ImageDraw.Draw(img)
        font = ImageFont.truetype(FONT, 34)
        print(f"== {fname} (hold frame {hold_png}, t={hold_t}s) ==")
        for slot in entry["slots"]:
            x, y, w, h = slot["x"], slot["y"], slot["w"], slot["h"]
            d.rectangle([x, y, x + w, y + h], outline=(255, 0, 0), width=5)
            d.text((x + 8, y - 40), slot["id"], font=font, fill=(255, 0, 0))
            frac, inner, ok = check_slot(img, slot)
            all_ok &= ok
            print(f"  {slot['id']}: box=({x},{y},{w}x{h}) rot={slot['rotation_deg']} "
                  f"border_gold={frac:.2f} inner_bright={inner:.0f} -> "
                  f"{'OK' if ok else 'MISMATCH'}")
        out = os.path.join(QC, fname.replace(".mp4", "_slots_check.png")
                           .replace("M05_gallery_transition", "M05")
                           .replace("M06_photo_wall", "M06"))
        img.save(out)
        print(f"  overlay saved: {out}")
    print("ALL SLOTS VERIFIED" if all_ok else "MISMATCH FOUND — see above")


if __name__ == "__main__":
    main()
