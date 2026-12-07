#!/usr/bin/env python3
"""W252F SDE 2026-12-06 — procedural templates M05 + M06.

Deterministic, $0: Python/PIL draws placeholder photo-frame layers,
frames are rendered per-frame in PIL over the delivered bokeh_base.mp4
frames and piped as rawvideo to ffmpeg (libx264, CRF 18).
NO AI video generation, NO text except functional slot labels
("PHOTO SLOT N"), NO people/faces, NO real photos.

Outputs (1920x1080, 30 fps CFR, yuv420p, video-only):
  assets/M05_gallery_transition.mp4   5.0 s — 3 frames drift in, settle ~3.5 s
  assets/M06_photo_wall.mp4          9.0 s — 6 slots, staggered depths,
                                     settle ~4 s, fade out 7->8 s, clean
                                     bokeh end-card plate for the last ~1 s
Plus one representative 1920x1080 PNG fallback per asset in assets/,
and assets/M05_M06_slots.json (slot ledger, measured at hold moment).

Layers (static PNGs) are saved under scripts/layers/ for re-use/re-render.
Base frames are extracted once to /tmp/w252f_base_frames/ (re-extracted
automatically if missing).
"""
import json
import math
import os
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
FPS = 30
CX, CY = W // 2, H // 2
BASE = os.path.dirname(os.path.abspath(__file__))
LAYERS = os.path.join(BASE, "layers")
ASSETS = os.path.join(BASE, "..", "assets")
BOKEH = os.path.join(ASSETS, "bokeh_base.mp4")
TMP_FRAMES = "/tmp/w252f_base_frames"
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

GOLD = (212, 175, 55)
GOLD_BRIGHT = (255, 215, 0)
CREAM = (255, 246, 224)

os.makedirs(LAYERS, exist_ok=True)
os.makedirs(ASSETS, exist_ok=True)


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def smoothstep(a, b, x):
    t = clamp((x - a) / (b - a)) if b > a else 0.0
    return t * t * (3 - 2 * t)


def ease_out_cubic(x):
    x = clamp(x)
    return 1 - (1 - x) ** 3


def fade_sprite(sprite, factor):
    """Return a copy of an RGBA sprite with alpha scaled by factor (0..1)."""
    if sprite is None or factor <= 0.0:
        return None
    if factor >= 1.0:
        return sprite
    sp = sprite.copy()
    alpha = sp.split()[3].point(lambda a: int(a * factor))
    sp.putalpha(alpha)
    return sp


def paste_center(frame, sprite, x, y):
    """Paste RGBA sprite centred at (x, y) onto RGBA frame."""
    if sprite is None:
        return
    w, h = sprite.size
    frame.paste(sprite, (int(x - w / 2), int(y - h / 2)), sprite)


def paste_rotated(frame, sprite, x, y, angle, alpha=1.0):
    if sprite is None:
        return
    sp = sprite.rotate(angle, resample=Image.BICUBIC, expand=True)
    sp = fade_sprite(sp, alpha)
    paste_center(frame, sp, x, y)


def extract_base_frames():
    """Decode bokeh_base.mp4 to one PNG per frame (270 frames, 30 fps)."""
    if os.path.isdir(TMP_FRAMES) and len(os.listdir(TMP_FRAMES)) >= 270:
        return
    os.makedirs(TMP_FRAMES, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", BOKEH,
           "-vf", "fps=30", os.path.join(TMP_FRAMES, "base_%04d.png")]
    subprocess.run(cmd, check=True)
    print(f"extracted base frames to {TMP_FRAMES}")


def base_frame(i):
    """Load base frame i (1-based) as RGBA."""
    return Image.open(os.path.join(TMP_FRAMES, f"base_{i:04d}.png")).convert("RGBA")


def push_base(i, scale):
    """Base frame i with a slow push: scale about centre, crop to 1920x1080."""
    fr = base_frame(i)
    if scale <= 1.0:
        return fr
    nw, nh = int(W * scale), int(H * scale)
    fr = fr.resize((nw, nh), Image.BICUBIC)
    return fr.crop(((nw - W) // 2, (nh - H) // 2,
                    (nw - W) // 2 + W, (nh - H) // 2 + H))


def make_photo_frame(w, h, label, font_size, name):
    """RGBA placeholder photo frame layer (with drop-shadow padding).

    Layout: gold outer border (10 px) -> warm cream mat (16 px) ->
    dark translucent inner plate with the slot label in Noto Sans Bold gold.
    Returns the layer; the frame itself occupies the central w x h area,
    with PAD px of shadow padding around it.
    """
    PAD = 28
    lw, lh = w + 2 * PAD, h + 2 * PAD
    layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    # drop shadow: offset black rounded rect, blurred
    sh = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ds.rounded_rectangle([PAD + 10, PAD + 14, PAD + w + 10, PAD + h + 14],
                         radius=10, fill=(0, 0, 0, 150))
    sh = sh.filter(ImageFilter.GaussianBlur(14))
    layer = Image.alpha_composite(layer, sh)
    d = ImageDraw.Draw(layer)
    # gold outer border
    d.rounded_rectangle([PAD, PAD, PAD + w, PAD + h], radius=8,
                        fill=GOLD + (255,))
    # warm cream mat
    d.rounded_rectangle([PAD + 10, PAD + 10, PAD + w - 10, PAD + h - 10],
                        radius=6, fill=CREAM + (255,))
    # dark translucent inner plate
    d.rounded_rectangle([PAD + 26, PAD + 26, PAD + w - 26, PAD + h - 26],
                        radius=4, fill=(28, 14, 10, 215))
    d.rounded_rectangle([PAD + 26, PAD + 26, PAD + w - 26, PAD + h - 26],
                        radius=4, outline=GOLD + (200,), width=2)
    # slot label, centred, Noto Sans Bold gold
    font = ImageFont.truetype(FONT_BOLD, font_size)
    bbox = d.textbbox((0, 0), label, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    d.text((PAD + w / 2 - tw / 2 - bbox[0], PAD + h / 2 - th / 2 - bbox[1]),
           label, font=font, fill=GOLD_BRIGHT + (255,))
    layer.save(os.path.join(LAYERS, name))
    return layer


def encode(frames_iter, n_frames, out_path):
    """Pipe RGB frames to ffmpeg -> libx264 CRF 18, yuv420p, faststart, no audio."""
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
        "-r", str(FPS), "-i", "-",
        "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
        "-crf", "18", "-r", str(FPS), "-vsync", "cfr",
        "-movflags", "+faststart", out_path,
    ]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                         stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    for fr in frames_iter:
        try:
            p.stdin.write(fr.convert("RGB").tobytes())
        except BrokenPipeError:
            break
    p.stdin.close()
    err = p.stderr.read()
    p.wait()
    if p.returncode != 0:
        sys.stderr.write(err.decode(errors="replace"))
        raise RuntimeError(f"ffmpeg failed for {out_path}")
    print(f"wrote {out_path} ({n_frames} frames)")


def rotated_bbox(cx, cy, w, h, angle_deg):
    """Axis-aligned bbox (x, y, w, h ints) of a w x h frame rotated by
    angle_deg about its centre (cx, cy)."""
    a = math.radians(angle_deg)
    ca, sa = abs(math.cos(a)), abs(math.sin(a))
    bw = w * ca + h * sa
    bh = w * sa + h * ca
    return (int(round(cx - bw / 2)), int(round(cy - bh / 2)),
            int(round(bw)), int(round(bh)))


# ---------------------------------------------------------------- M05
# Three 520x390 (4:3) mats in a loose row, y-centred at 540.
M05_SLOTS = [
    {"id": "M05-S1", "label": "PHOTO SLOT 1", "w": 520, "h": 390,
     "cx": 400, "cy": 540, "rot": 0.0,
     "enter": (-1150, 0), "delay": 0.15, "phase": 0.0},
    {"id": "M05-S2", "label": "PHOTO SLOT 2", "w": 520, "h": 390,
     "cx": 960, "cy": 540, "rot": 0.0,
     "enter": (0, 850), "delay": 0.45, "phase": 2.1},
    {"id": "M05-S3", "label": "PHOTO SLOT 3", "w": 520, "h": 390,
     "cx": 1520, "cy": 540, "rot": 0.0,
     "enter": (1150, 0), "delay": 0.75, "phase": 4.2},
]
M05_SETTLE_T = 3.5          # all settled by this time
M05_HOLD_FRAME = 135        # t = 4.5 s, representative / ledger moment
M05_STABLE = (105, 149)     # frames 3.50 s .. 4.97 s


def m05_center(slot, t):
    """Settled centre + entry offset + gentle post-settle drift."""
    p = ease_out_cubic((t - slot["delay"]) / (M05_SETTLE_T - slot["delay"]))
    cx = slot["cx"] + (1 - p) * slot["enter"][0]
    cy = slot["cy"] + (1 - p) * slot["enter"][1]
    if t > M05_SETTLE_T:
        dt = t - M05_SETTLE_T
        cx += 3.0 * math.sin(2 * math.pi * dt / 6.0 + slot["phase"])
        cy += 2.0 * math.cos(2 * math.pi * dt / 7.0 + slot["phase"])
    return cx, cy


def m05_alpha(slot, t):
    return smoothstep(slot["delay"], slot["delay"] + 0.6, t)


def render_m05():
    n = int(5.0 * FPS)  # 150 frames
    layers = {}
    for s in M05_SLOTS:
        layers[s["id"]] = make_photo_frame(
            s["w"], s["h"], s["label"], 46, f"frame_{s['id'].lower()}.png")
    rep = None

    def frames():
        nonlocal rep
        for i in range(n):
            t = i / FPS
            # bokeh base, gentle slow push 1.00 -> 1.06 over the clip
            fr = push_base(i + 1, 1.0 + 0.06 * (t / 5.0))
            for s in M05_SLOTS:
                cx, cy = m05_center(s, t)
                paste_rotated(fr, layers[s["id"]], cx, cy, s["rot"],
                              alpha=m05_alpha(s, t))
            if i == M05_HOLD_FRAME:
                rep = fr.copy()
            yield fr

    encode(frames(), n, os.path.join(ASSETS, "M05_gallery_transition.mp4"))
    rep.convert("RGB").save(os.path.join(ASSETS, "M05_gallery_transition.png"))


# ---------------------------------------------------------------- M06
# Six slots, staggered depths: larger = nearer, rotations +/-3 deg.
# drift amplitude scales with depth (near moves more than far).
M06_SLOTS = [
    {"id": "M06-S1", "label": "PHOTO SLOT 1", "w": 380, "h": 285,
     "cx": 310, "cy": 262, "rot": -3.0, "depth": "far",
     "drift": 2.5, "delay": 0.0, "phase": 0.0, "font": 36},
    {"id": "M06-S2", "label": "PHOTO SLOT 2", "w": 560, "h": 420,
     "cx": 840, "cy": 300, "rot": 2.0, "depth": "near",
     "drift": 6.0, "delay": 0.3, "phase": 1.3, "font": 48},
    {"id": "M06-S3", "label": "PHOTO SLOT 3", "w": 460, "h": 345,
     "cx": 1470, "cy": 282, "rot": -2.0, "depth": "mid",
     "drift": 4.0, "delay": 0.6, "phase": 2.6, "font": 42},
    {"id": "M06-S4", "label": "PHOTO SLOT 4", "w": 460, "h": 345,
     "cx": 410, "cy": 792, "rot": 3.0, "depth": "mid",
     "drift": 4.0, "delay": 0.9, "phase": 3.9, "font": 42},
    {"id": "M06-S5", "label": "PHOTO SLOT 5", "w": 380, "h": 285,
     "cx": 950, "cy": 802, "rot": -2.0, "depth": "far",
     "drift": 2.5, "delay": 1.2, "phase": 5.2, "font": 36},
    {"id": "M06-S6", "label": "PHOTO SLOT 6", "w": 560, "h": 420,
     "cx": 1560, "cy": 810, "rot": 2.0, "depth": "near",
     "drift": 6.0, "delay": 1.5, "phase": 0.7, "font": 48},
]
M06_SETTLE_T = 4.0          # wall stable by this time
M06_FADE_T0, M06_FADE_T1 = 7.0, 8.0   # frames fade/scale away 7 -> 8 s
M06_HOLD_FRAME = 165        # t = 5.5 s, representative / ledger moment
M06_STABLE = (120, 209)     # frames 4.00 s .. 6.97 s


def m06_center_scale(slot, t):
    """(cx, cy, scale) — wall assembles from centre-out, then parallax drift."""
    p = ease_out_cubic((t - slot["delay"]) / (M06_SETTLE_T - slot["delay"]))
    # assemble: start 0.72x, pushed outward from frame centre, ease to settled
    scale = 0.72 + 0.28 * p
    cx = CX + (slot["cx"] - CX) * (1 + 0.38 * (1 - p))
    cy = CY + (slot["cy"] - CY) * (1 + 0.38 * (1 - p))
    if t > M06_SETTLE_T:
        dt = t - M06_SETTLE_T
        cx += slot["drift"] * math.sin(2 * math.pi * dt / 7.0 + slot["phase"])
        cy += slot["drift"] * 0.6 * math.cos(2 * math.pi * dt / 8.5 + slot["phase"])
    if t > M06_FADE_T0:
        # fade-out: gentle shrink toward the slot centre
        q = smoothstep(M06_FADE_T0, M06_FADE_T1, t)
        scale *= (1 - 0.08 * q)
    return cx, cy, scale


def m06_alpha(slot, t):
    a = smoothstep(slot["delay"], slot["delay"] + 0.6, t)
    if t > M06_FADE_T0:
        a *= 1.0 - smoothstep(M06_FADE_T0, M06_FADE_T1, t)
    return a


def render_m06():
    n = int(9.0 * FPS)  # 270 frames
    layers = {}
    for s in M06_SLOTS:
        layers[s["id"]] = make_photo_frame(
            s["w"], s["h"], s["label"], s["font"], f"frame_{s['id'].lower()}.png")
    rep = None

    def frames():
        nonlocal rep
        for i in range(n):
            t = i / FPS
            # bokeh base, very subtle push 1.00 -> 1.03 over the clip
            fr = push_base(i + 1, 1.0 + 0.03 * (t / 9.0))
            for s in M06_SLOTS:
                cx, cy, scale = m06_center_scale(s, t)
                a = m06_alpha(s, t)
                if a <= 0.0:
                    continue
                layer = layers[s["id"]]
                if scale != 1.0:
                    layer = layer.resize(
                        (int(layer.width * scale), int(layer.height * scale)),
                        Image.LANCZOS)
                paste_rotated(fr, layer, cx, cy, s["rot"], alpha=a)
            if i == M06_HOLD_FRAME:
                rep = fr.copy()
            yield fr

    encode(frames(), n, os.path.join(ASSETS, "M06_photo_wall.mp4"))
    rep.convert("RGB").save(os.path.join(ASSETS, "M06_photo_wall.png"))


# ---------------------------------------------------------------- slot ledger
def build_ledger():
    """Slot boxes measured at the hold moment, from the same functions
    that place the frames during rendering (so the JSON matches the pixels).
    x/y/w/h are the axis-aligned bbox of the rotated frame's gold border."""
    ledger = {"fps": FPS, "frame_size": [W, H],
              "note": "Boxes are the axis-aligned bounding box of the "
                      "rotated frame's outer gold border at the hold "
                      "moment. Stable ranges are the frames where the "
                      "slot is fully settled (entry complete, fade-out "
                      "not started); small parallax drift (<=6 px) "
                      "applies inside the stable range.",
              "assets": {}}
    # M05 at hold frame 135 (t = 4.5 s)
    t = M05_HOLD_FRAME / FPS
    slots = []
    for s in M05_SLOTS:
        cx, cy = m05_center(s, t)
        x, y, w, h = rotated_bbox(cx, cy, s["w"], s["h"], s["rot"])
        slots.append({
            "id": s["id"], "label": s["label"], "x": x, "y": y, "w": w, "h": h,
            "rotation_deg": s["rot"],
            "stable_frames": [M05_STABLE[0], M05_STABLE[1]],
            "stable_seconds": [round(M05_STABLE[0] / FPS, 2),
                               round((M05_STABLE[1] + 1) / FPS, 2)],
        })
    ledger["assets"]["M05_gallery_transition.mp4"] = {
        "duration_s": 5.0, "hold_frame": M05_HOLD_FRAME,
        "hold_time_s": round(t, 2), "slots": slots}
    # M06 at hold frame 165 (t = 5.5 s)
    t = M06_HOLD_FRAME / FPS
    slots = []
    for s in M06_SLOTS:
        cx, cy, scale = m06_center_scale(s, t)
        # bbox of the rotated frame (scale is 1.0 at hold: entry done,
        # fade-out not started)
        x, y, w, h = rotated_bbox(cx, cy, s["w"] * scale, s["h"] * scale,
                                  s["rot"])
        slots.append({
            "id": s["id"], "label": s["label"], "x": x, "y": y, "w": w, "h": h,
            "rotation_deg": s["rot"], "depth": s["depth"],
            "stable_frames": [M06_STABLE[0], M06_STABLE[1]],
            "stable_seconds": [round(M06_STABLE[0] / FPS, 2),
                               round((M06_STABLE[1] + 1) / FPS, 2)],
        })
    ledger["assets"]["M06_photo_wall.mp4"] = {
        "duration_s": 9.0, "hold_frame": M06_HOLD_FRAME,
        "hold_time_s": round(t, 2), "slots": slots}
    path = os.path.join(ASSETS, "M05_M06_slots.json")
    with open(path, "w") as f:
        json.dump(ledger, f, indent=2)
    print(f"wrote {path}")
    return ledger


if __name__ == "__main__":
    which = sys.argv[1:] or ["m05", "m06", "ledger"]
    extract_base_frames()
    if "m05" in which:
        render_m05()
    if "m06" in which:
        render_m06()
    if "ledger" in which:
        build_ledger()
    print("done")
