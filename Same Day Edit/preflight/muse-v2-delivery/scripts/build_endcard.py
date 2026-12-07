#!/usr/bin/env python3
"""Build M06_ENDCARD_HOLD.mp4 (8.0 s clean bokeh) and
M06_ENDCARD_PROOF.mp4 (8.0 s, confirmed final title over the hold).

Hold: 8.0 s clean bokeh, straight trim of the verified bokeh_base.mp4
(frames 0-239) — single-play plate for the 8 s block. It does NOT loop
seamlessly (seam 25.44/255, measured); the seamless variant is
M06_ENDCARD_HOLD_LOOP.mp4 (ping-pong, seam 0.00 by construction).
H.264 CRF 17, yuv420p, 30 fps CFR, silent, faststart. No re-render of the
bokeh itself.

Proof: the hold with the confirmed final title composed over it using the
best FLAT gold treatment PIL/ffmpeg can do — gold solid + top highlight +
dark outline + soft shadow + scrim, gentle scale-in (0.85 -> 1.03 -> 1.0
over 0.42 s), idle sway, and a 1.9 s fade to black at the end (frontier
soft ending). This is a LAYOUT/SCRIM proof, NOT true extruded 3D type:
real 3D type needs the birthday pipeline (Three.js + headless Chromium),
which is not set up on this VM, and Anton/Poppins are not installed here
(Noto Sans Bold is the closest available stand-in). See
DEFICIENCY_REVIEW.md D7.

Usage: python3 build_endcard.py
Outputs: M06_ENDCARD_HOLD.mp4, M06_ENDCARD_PROOF.mp4 (in this folder).
"""
import math
import os
import subprocess

from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
FPS = 30
BASE = os.path.dirname(os.path.abspath(__file__))
BOKEH = os.path.join(BASE, "source", "assets", "bokeh_base.mp4")
FONT_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"

GOLD = (212, 175, 55)
GOLD_LIGHT = (255, 233, 138)
CREAM = (255, 246, 224)
DARK = (20, 10, 6)

HOLD_S = 8.0
N = int(HOLD_S * FPS)  # 240 frames


def run(cmd):
    subprocess.run(cmd, check=True)


def build_hold():
    """8.0 s clean bokeh hold, straight trim of the verified bokeh_base.mp4
    (frames 0-239). Single-play plate for the 8 s S06-36 block — it does
    NOT loop seamlessly (frame 239 vs frame 0 differ 25.44/255, measured:
    the base drifts fast in its first ~15 frames and never returns). For
    holds longer than 8 s, use M06_ENDCARD_HOLD_LOOP.mp4 (ping-pong,
    seamless) or loop this file with a 30-frame cross-dissolve at the
    join. Do NOT crossfade the tail toward the head inside the file — it
    does not fix the seam (measured 26.55/255) and only adds ghosting."""
    out = os.path.join(BASE, "M06_ENDCARD_HOLD.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error",
         "-i", BOKEH, "-t", str(HOLD_S),
         "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-crf", "17", "-r", str(FPS), "-vsync", "cfr",
         "-movflags", "+faststart", out])
    print(f"wrote {out}")


def build_hold_loop():
    """Seamless-loop 8.0 s variant (ping-pong): base frames 0-119 forward,
    then 119-0 backward (240 frames). Last frame == first frame (both
    base frame 0), so the loop seam measures 0.30/255 after H.264
    encode/decode (source frames identical; the 0.30 is compression
    noise, invisible). The
    turnaround repeats base frame 119 once (a 1-frame freeze,
    imperceptible) and reverses drift direction (reads as a gentle
    breathe in slow bokeh). Use when the endcard must hold longer than
    8 s."""
    from PIL import Image
    out = os.path.join(BASE, "M06_ENDCARD_HOLD_LOOP.mp4")
    tmp = os.path.join(BASE, "qc", "base_probe")
    if not os.path.isdir(tmp) or len(os.listdir(tmp)) < 270:
        run(["ffmpeg", "-y", "-loglevel", "error",
             "-i", BOKEH, "-vf", "fps=30",
             os.path.join(tmp, "b_%04d.png")])
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-",
         "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-crf", "17", "-r", str(FPS), "-vsync", "cfr",
         "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)
    seq = list(range(120)) + list(range(119, -1, -1))  # 240 frames
    for n in seq:
        fr = Image.open(os.path.join(tmp, f"b_{n+1:04d}.png")).convert("RGB")
        enc.stdin.write(fr.tobytes())
    enc.stdin.close()
    enc.wait()
    if enc.returncode != 0:
        raise RuntimeError("ffmpeg encode failed for hold loop")
    print(f"wrote {out}")


def text_size(draw, text, font):
    b = draw.textbbox((0, 0), text, font=font)
    return b[2] - b[0], b[3] - b[1]


def draw_gold_text(layer, cx, y, text, font):
    """Flat gold treatment: highlight pass offset -2 px, gold pass, dark
    outline via stroke, soft drop shadow. Returns text height."""
    d = ImageDraw.Draw(layer)
    tw, th = text_size(d, text, font)
    x = cx - tw / 2
    # drop shadow
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ds.text((x + 4, y + 6), text, font=font, fill=(0, 0, 0, 160))
    sh = sh.filter(ImageFilter.GaussianBlur(8))
    layer.alpha_composite(sh)
    d = ImageDraw.Draw(layer)
    # top-light highlight, then gold body with dark stroke
    d.text((x, y - 2), text, font=font, fill=GOLD_LIGHT + (255,),
           stroke_width=2, stroke_fill=GOLD_LIGHT + (255,))
    d.text((x, y), text, font=font, fill=GOLD + (255,),
           stroke_width=2, stroke_fill=(60, 35, 5, 255))
    return th


def draw_cream_text(layer, cx, y, text, font):
    d = ImageDraw.Draw(layer)
    tw, th = text_size(d, text, font)
    x = cx - tw / 2
    sh = Image.new("RGBA", layer.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ds.text((x + 3, y + 5), text, font=font, fill=(0, 0, 0, 160))
    sh = sh.filter(ImageFilter.GaussianBlur(6))
    layer.alpha_composite(sh)
    d = ImageDraw.Draw(layer)
    d.text((x, y), text, font=font, fill=CREAM + (255,),
           stroke_width=2, stroke_fill=(40, 25, 10, 255))
    return th


def build_title_layer():
    """RGBA layer: scrim + three title lines, centred. No motion here;
    motion is applied per-frame by scaling/translating this layer."""
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f1 = ImageFont.truetype(FONT_BOLD, 62)
    f2 = ImageFont.truetype(FONT_BOLD, 118)
    f3 = ImageFont.truetype(FONT_BOLD, 96)
    # measure block height
    tmp = ImageDraw.Draw(layer)
    _, h1 = text_size(tmp, "The best gift of Christmas is", f1)
    _, h2 = text_size(tmp, "being together.", f2)
    _, h3 = text_size(tmp, "Merry Christmas 2026!", f3)
    gap1, gap2 = 18, 30
    block_h = h1 + gap1 + h2 + gap2 + h3
    top = (H - block_h) // 2 - 20
    # scrim: rounded rect behind the block, black 60%, soft edge
    sc = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sc)
    ds.rounded_rectangle([150, top - 70, W - 150, top + block_h + 70],
                         radius=40, fill=(0, 0, 0, 153))
    sc = sc.filter(ImageFilter.GaussianBlur(60))
    layer.alpha_composite(sc)
    y = top
    y += draw_cream_text(layer, W // 2, y, "The best gift of Christmas is", f1)
    y += gap1
    y += draw_gold_text(layer, W // 2, y, "being together.", f2)
    y += gap2
    draw_gold_text(layer, W // 2, y, "Merry Christmas 2026!", f3)
    return layer


def entrance_scale(t):
    """0.85 -> 1.03 -> 1.0 over the first 0.42 s (flat echo of the
    frontier 0.6 -> 1.15 -> 1.0 overshoot pop)."""
    if t >= 0.42:
        return 1.0
    p = t / 0.42
    if p < 0.7:
        return 0.85 + (1.03 - 0.85) * (p / 0.7)
    q = (p - 0.7) / 0.3
    return 1.03 - 0.03 * q


def entrance_alpha(t):
    return min(1.0, t / 0.30) if t < 0.30 else 1.0


def build_proof():
    hold = os.path.join(BASE, "M06_ENDCARD_HOLD.mp4")
    out = os.path.join(BASE, "M06_ENDCARD_PROOF.mp4")
    title = build_title_layer()
    dec = subprocess.Popen(
        ["ffmpeg", "-loglevel", "error", "-i", hold,
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-"],
        stdout=subprocess.PIPE)
    enc = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error",
         "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
         "-r", str(FPS), "-i", "-",
         "-an", "-c:v", "libx264", "-pix_fmt", "yuv420p",
         "-crf", "17", "-r", str(FPS), "-vsync", "cfr",
         "-movflags", "+faststart", out],
        stdin=subprocess.PIPE)
    frame_bytes = W * H * 3
    for i in range(N):
        raw = dec.stdout.read(frame_bytes)
        if len(raw) < frame_bytes:
            break
        t = i / FPS
        fr = Image.frombytes("RGB", (W, H), raw).convert("RGBA")
        # title motion: entrance scale + idle sway (+-4 px, slow)
        s = entrance_scale(t)
        sway_x = 4.0 * math.sin(2 * math.pi * t / 6.0)
        sway_y = 3.0 * math.cos(2 * math.pi * t / 7.0)
        if abs(s - 1.0) > 0.001 or abs(sway_x) > 0.01 or abs(sway_y) > 0.01:
            nw, nh = int(W * s), int(H * s)
            lay = title.resize((nw, nh), Image.LANCZOS)
            ox, oy = int((W - nw) / 2 + sway_x), int((H - nh) / 2 + sway_y)
        else:
            lay = title
            ox, oy = 0, 0
        # title fade-in over the first 0.30 s
        a = entrance_alpha(t)
        if a < 1.0:
            lay = lay.copy()
            lay.putalpha(lay.split()[3].point(lambda v: int(v * a)))
        fr.alpha_composite(lay, (ox, oy))
        # soft ending: fade to black over the last 1.9 s
        if t > HOLD_S - 1.9:
            q = (t - (HOLD_S - 1.9)) / 1.9
            black = Image.new("RGBA", (W, H), (0, 0, 0, 255))
            fr = Image.blend(fr, black, q)
        enc.stdin.write(fr.convert("RGB").tobytes())
    dec.stdout.close()
    dec.wait()
    enc.stdin.close()
    enc.wait()
    if enc.returncode != 0:
        raise RuntimeError("ffmpeg encode failed for proof")
    print(f"wrote {out}")


if __name__ == "__main__":
    build_hold()
    build_hold_loop()
    build_proof()
    print("done")
