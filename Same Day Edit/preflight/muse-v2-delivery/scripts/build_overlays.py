#!/usr/bin/env python3
# NOTE (staging, 5 Dec 2026): paths below were made portable for the
# public repo — no hardcoded home directory (portable execution contract).
# Media is NOT in the repo: point the SDE_* variables at the local copy of
# the verified assets (Drive folder "W252F SDE 2026-12-06 — Muse Motion
# Assets M01-M06", staged locally) and at the proof working folder.
# Defaults resolve relative to this script's own directory.
"""Generate placeholder overlay PNGs for the W252F SDE segment plates + cinematic proof.
V2 (Master Mission): plates must be CLEAN — no placeholder labels burned in.
Slot/footage/lower-third cards are BLANK gold-bordered frames (no text).
Slot positions are documented in COMPOSITIONS.md, not labelled on screen.
The only texts rendered are the two CONFIRMED texts (S01 event title, S06 final
title) as pre-rendered title treatments, plus the proof's ONE opening title card.
Outputs (all RGBA, 1920x1080 unless noted):
  overlay/card_M05_Sn.png  - blank opaque gold-bordered frame (520x390)
  overlay/card_M06_Sn.png  - blank opaque gold-bordered frame (per-slot size)
  overlay/card_footage_A.png / _B.png - blank opaque gold-bordered frames (640x360)
  overlay/title_S01.png    - scrimmed event title (confirmed event name only)
  overlay/lowerthird_S04.png - blank dark plate with gold border (no text)
  overlay/title_S06_final.png - scrimmed final title (confirmed timeline text)
  overlay/opening_card.png - proof opening title card (opaque, full frame)
"""
import json, os
from PIL import Image, ImageDraw, ImageFont

_HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.environ.get("SDE_OVERLAY", os.path.join(_HERE, "overlay"))
os.makedirs(OUT, exist_ok=True)
ASSETS = os.environ.get("SDE_ASSETS", os.path.join(_HERE, "assets"))

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG  = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

GOLD      = (212, 175, 55, 255)
GOLD_LT   = (232, 201, 106, 255)
CREAM     = (255, 246, 220, 255)
DARK_FILL = (26, 18, 8, 255)      # opaque card fill

def font(path, size):
    return ImageFont.truetype(path, size)

def text_size(draw, s, f):
    b = draw.textbbox((0, 0), s, font=f)
    return b[2] - b[0], b[3] - b[1]

def centred(draw, cx, y, s, f, fill, stroke=0, stroke_fill=(0, 0, 0, 255)):
    w, h = text_size(draw, s, f)
    draw.text((cx - w / 2, y), s, font=f, fill=fill,
              stroke_width=stroke, stroke_fill=stroke_fill)
    return h

# ---------------------------------------------------------------- blank slot cards
with open(f"{ASSETS}/M05_M06_slots.json") as fh:
    slots = json.load(fh)

def make_blank_card(path, w, h):
    """Plain gold-bordered frame, no text. Opaque (covers the translucent slot plates)."""
    img = Image.new("RGBA", (w, h), DARK_FILL)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, w - 1, h - 1], outline=GOLD, width=8)
    d.rectangle([16, 16, w - 17, h - 17], outline=(212, 175, 55, 160), width=2)
    img.save(path)
    print("wrote", os.path.basename(path), f"{w}x{h} (blank)")

for slot in slots["assets"]["M05_gallery_transition.mp4"]["slots"]:
    n = slot["id"].split("-S")[1]
    make_blank_card(f"{OUT}/card_M05_S{n}.png", slot["w"], slot["h"])
for slot in slots["assets"]["M06_photo_wall.mp4"]["slots"]:
    n = slot["id"].split("-S")[1]
    make_blank_card(f"{OUT}/card_M06_S{n}.png", slot["w"], slot["h"])

# blank footage frames for S02 (640x360)
make_blank_card(f"{OUT}/card_footage_A.png", 640, 360)
make_blank_card(f"{OUT}/card_footage_B.png", 640, 360)

# ---------------------------------------------------------------- scrim helper (vertical gradient band)
def scrim_band(y0, y1, peak_alpha=170):
    img = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    mid = (y0 + y1) / 2
    for y in range(y0, y1):
        t = 1 - abs(y - mid) / ((y1 - y0) / 2)   # 0 at edges, 1 at centre
        a = int(peak_alpha * (t ** 1.5))
        d.line([(0, y), (1920, y)], fill=(10, 6, 0, a))
    return img

# ---------------------------------------------------------------- S01 title (confirmed event name only)
img = scrim_band(360, 760, peak_alpha=175)
d = ImageDraw.Draw(img)
f1 = font(BOLD, 150)
centred(d, 960, 400, "PASKONG PINOY", f1, GOLD, stroke=4, stroke_fill=(15, 8, 0, 255))
centred(d, 960, 560, "REMIX", f1, GOLD, stroke=4, stroke_fill=(15, 8, 0, 255))
f2 = font(BOLD, 54)
centred(d, 960, 730, "C H R I S T M A S   P A R T Y   2 0 2 6", f2, CREAM,
        stroke=2, stroke_fill=(15, 8, 0, 255))
img.save(f"{OUT}/title_S01.png")
print("wrote title_S01.png")

# ---------------------------------------------------------------- S04 winner lower-third (BLANK plate, no text)
img = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
d.rectangle([360, 880, 1560, 1000], fill=(10, 6, 0, 205))
d.rectangle([360, 880, 1560, 1000], outline=GOLD, width=3)
img.save(f"{OUT}/lowerthird_S04.png")
print("wrote lowerthird_S04.png (blank plate)")

# ---------------------------------------------------------------- S06 final title (confirmed timeline text)
img = scrim_band(340, 780, peak_alpha=165)
d = ImageDraw.Draw(img)
f1 = font(BOLD, 74)
centred(d, 960, 400, "The best gift of Christmas is", f1, CREAM,
        stroke=3, stroke_fill=(15, 8, 0, 255))
centred(d, 960, 490, "being together.", f1, CREAM,
        stroke=3, stroke_fill=(15, 8, 0, 255))
f2 = font(BOLD, 96)
centred(d, 960, 620, "Merry Christmas 2026!", f2, GOLD,
        stroke=4, stroke_fill=(15, 8, 0, 255))
img.save(f"{OUT}/title_S06_final.png")
print("wrote title_S06_final.png")

# ---------------------------------------------------------------- proof opening title card (opaque, full frame)
img = Image.new("RGBA", (1920, 1080), (20, 14, 4, 255))
d = ImageDraw.Draw(img)
d.rectangle([40, 40, 1880, 1040], outline=GOLD, width=6)
d.rectangle([56, 56, 1864, 1024], outline=(212, 175, 55, 140), width=2)
f1 = font(BOLD, 110)
centred(d, 960, 380, "CINEMATIC PROOF", f1, GOLD)
f2 = font(BOLD, 54)
centred(d, 960, 540, "TEMPORARY PLACEHOLDER MATERIAL", f2, CREAM)
centred(d, 960, 620, "NOT EVENT FOOTAGE", f2, CREAM)
f3 = font(REG, 36)
centred(d, 960, 730, "W252F Paskong Pinoy Remix — Same-Day Edit", f3,
        (200, 190, 160, 255))
img.save(f"{OUT}/opening_card.png")
print("wrote opening_card.png")

print("ALL OVERLAYS DONE (V2 clean)")
