#!/usr/bin/env python3
"""W252F SDE 2026-12-06 — procedural motion assets M02, M03 (x3), M04.

Deterministic, $0: Python/PIL draws static layers, frames are rendered
per-frame in PIL and piped as rawvideo to ffmpeg (libx264, CRF 18).
NO AI video generation, NO text, NO people/faces anywhere.

Outputs (1920x1080, 30 fps CFR, yuv420p, video-only):
  assets/M02_parol_transition.mp4   0.8 s
  assets/M03a_starburst.mp4         1.5 s
  assets/M03b_ring_pulse.mp4        1.5 s
  assets/M03c_confetti.mp4          1.5 s
  assets/M04_spotlight_frame.mp4    5.0 s
Plus one representative 1920x1080 PNG fallback per asset in assets/.

Layers (static PNGs) are saved under scripts/layers/ for re-use/re-render.
"""
import math, os, random, subprocess, sys

from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
FPS = 30
CX, CY = W // 2, H // 2
BASE = os.path.dirname(os.path.abspath(__file__))
LAYERS = os.path.join(BASE, "layers")
ASSETS = os.path.join(BASE, "..", "assets")
os.makedirs(LAYERS, exist_ok=True)
os.makedirs(ASSETS, exist_ok=True)

GOLD = (212, 175, 55)
GOLD_BRIGHT = (255, 215, 0)
CREAM = (255, 246, 224)
RED = (122, 31, 31)
RED_BRIGHT = (178, 52, 40)
GREEN = (11, 61, 46)
GREEN_BRIGHT = (46, 139, 87)

random.seed(42)


# ---------------------------------------------------------------- helpers
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def smoothstep(a, b, x):
    t = clamp((x - a) / (b - a)) if b > a else 0.0
    return t * t * (3 - 2 * t)


def ease_out(x):
    x = clamp(x)
    return 1 - (1 - x) * (1 - x)


def star_points(cx, cy, r_out, r_in, points=8, rot=-math.pi / 2):
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = rot + i * math.pi / points
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def vertical_gradient(top, bottom):
    """1920x1080 RGB vertical gradient."""
    img = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        c = tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    return img


def radial_glow(diameter, color, max_alpha=255):
    """Soft radial glow sprite, RGBA, brightest at centre."""
    s = Image.new("RGBA", (diameter, diameter), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    c = diameter / 2
    steps = 48
    for i in range(steps, 0, -1):
        t = i / steps
        a = int(max_alpha * (1 - t) ** 2)
        r = c * t
        d.ellipse([c - r, c - r, c + r, c + r], fill=color + (a,))
    return s


def make_star_sprite(size, color, points=8, glow=True):
    """RGBA star sprite (with soft glow halo) centred in a size x size canvas."""
    s = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    c = size / 2
    if glow:
        halo = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        dh = ImageDraw.Draw(halo)
        dh.polygon(star_points(c, c, size * 0.48, size * 0.20, points),
                   fill=color + (110,))
        halo = halo.filter(ImageFilter.GaussianBlur(size * 0.06))
        s = Image.alpha_composite(s, halo)
        d = ImageDraw.Draw(s)
    d.polygon(star_points(c, c, size * 0.42, size * 0.17, points),
              fill=color + (255,))
    d.polygon(star_points(c, c, size * 0.30, size * 0.12, points),
              fill=(255, 244, 200, 255))
    return s


def make_sparkle_sprite(size, color):
    """Small 4-point glint star, RGBA."""
    s = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(s)
    c = size / 2
    d.polygon(star_points(c, c, size * 0.48, size * 0.06, points=4),
              fill=color + (255,))
    return s


def fade_sprite(sprite, factor):
    """Return a copy of an RGBA sprite with alpha scaled by factor (0..1)."""
    if factor >= 1.0:
        return sprite
    if factor <= 0.0:
        return None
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


def warm_dark_bg():
    """Warm dark background: deep maroon-brown gradient + darkened corners."""
    img = vertical_gradient((38, 18, 14), (16, 9, 6)).convert("RGBA")
    # subtle warm centre lift
    glow = radial_glow(1400, (90, 40, 20), max_alpha=70)
    paste_center(img, glow, CX, CY)
    # dark vignette corners
    vig = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dv = ImageDraw.Draw(vig)
    dv.rectangle([0, 0, W, H], fill=(0, 0, 0, 0))
    for (x, y) in [(0, 0), (W, 0), (0, H), (W, H)]:
        dv.ellipse([x - 700, y - 420, x + 700, y + 420], fill=(0, 0, 0, 110))
    vig = vig.filter(ImageFilter.GaussianBlur(180))
    img = Image.alpha_composite(img, vig)
    # dither: +/-3 noise breaks 8-bit gradient banding in the dark areas
    import numpy as np
    rng = np.random.default_rng(42)
    arr = np.asarray(img).astype(np.int16)
    noise = rng.integers(-3, 4, size=arr.shape[:2], dtype=np.int16)
    arr[..., :3] = np.clip(arr[..., :3] + noise[..., None], 0, 255)
    return Image.fromarray(arr.astype(np.uint8), "RGBA")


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


# ---------------------------------------------------------------- layers
BG = warm_dark_bg()
BG.save(os.path.join(LAYERS, "bg_warm_dark.png"))
STAR_BIG = make_star_sprite(700, GOLD_BRIGHT, points=8)
STAR_BIG.save(os.path.join(LAYERS, "star_parol_8pt.png"))
GLOW_GOLD = radial_glow(1200, (255, 200, 60), max_alpha=220)
GLOW_GOLD.save(os.path.join(LAYERS, "glow_gold.png"))
SPARKLE = make_sparkle_sprite(64, GOLD_BRIGHT)
SPARKLE.save(os.path.join(LAYERS, "sparkle_4pt.png"))

# ---------------------------------------------------------------- M02
def render_m02():
    n = int(0.8 * FPS)  # 24 frames
    rep = None

    def env(t):
        # 0 until 0.12s, ignite -> 1 by 0.25s, hold, fade 0.55->0.72s, 0 after
        if t < 0.12 or t > 0.72:
            return 0.0
        up = smoothstep(0.12, 0.25, t)
        down = 1.0 - smoothstep(0.55, 0.72, t)
        return min(up, down)

    def frames():
        nonlocal rep
        for i in range(n):
            t = i / FPS
            e = env(t)
            fr = BG.copy()
            if e > 0:
                # gold glow, brightest at peak
                paste_center(fr, fade_sprite(GLOW_GOLD, e * 0.9),
                             CX, CY)
                # expanding ring: starts ~0.15s, radius 60 -> 950
                # NOTE: draw lines/rings on a transparent overlay and
                # alpha_composite it: ImageDraw on RGBA *replaces* pixels,
                # so a low-alpha fill would still show at full RGB strength
                # after the RGBA->RGB conversion for encoding.
                ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
                d = ImageDraw.Draw(ov)
                p = clamp((t - 0.15) / 0.55)
                r = 60 + 880 * ease_out(p)
                a = int(235 * e * (1 - p * 0.75))
                d.ellipse([CX - r, CY - r, CX + r, CY + r],
                          outline=GOLD_BRIGHT + (a,), width=7)
                d.ellipse([CX - r * 0.82, CY - r * 0.82,
                           CX + r * 0.82, CY + r * 0.82],
                          outline=GOLD + (int(a * 0.55),), width=3)
                # radiating rays, 16 spokes
                ray_len = 100 + 800 * ease_out(p)
                for k in range(16):
                    ang = k * math.pi / 8
                    x1 = CX + 90 * math.cos(ang)
                    y1 = CY + 90 * math.sin(ang)
                    x2 = CX + ray_len * math.cos(ang)
                    y2 = CY + ray_len * math.sin(ang)
                    d.line([(x1, y1), (x2, y2)],
                           fill=GOLD_BRIGHT + (int(200 * e * (1 - p * 0.5)),),
                           width=4)
                fr = Image.alpha_composite(fr, ov)
                # parol star: ignites small, grows to peak, shrinks/fades out
                scale = 0.35 + 0.75 * smoothstep(0.12, 0.45, t)
                star = STAR_BIG.resize(
                    (int(700 * scale), int(700 * scale)),
                    Image.LANCZOS)
                paste_center(fr, fade_sprite(star, e), CX, CY)
                # sparkles around the star at peak
                for k in range(10):
                    ang = k * math.pi / 5 + 0.3
                    rr = 300 * scale
                    sx = CX + rr * math.cos(ang)
                    sy = CY + rr * math.sin(ang)
                    tw = 0.5 + 0.5 * math.sin(2 * math.pi * (t * 6 + k * 0.37))
                    paste_center(fr, fade_sprite(SPARKLE, e * tw), sx, sy)
            if i == 13:  # ~0.43s, near peak
                rep = fr.copy()
            yield fr

    encode(frames(), n, os.path.join(ASSETS, "M02_parol_transition.mp4"))
    rep.convert("RGB").save(os.path.join(ASSETS, "M02_parol_transition.png"))


# ---------------------------------------------------------------- M03a
def render_m03a():
    n = int(1.5 * FPS)  # 45 frames
    rep = None
    stars = []
    for k in range(14):
        ang = (k / 14) * 2 * math.pi + random.uniform(-0.15, 0.15)
        stars.append({
            "ang": ang,
            "speed": random.uniform(480, 1050),
            "size": random.randint(46, 150),
            "delay": random.uniform(0.0, 0.12),
            "rot": random.uniform(0, 360),
            "rot_spd": random.uniform(-160, 160),
            "pts": 8 if k % 3 else 4,
            "color": GOLD_BRIGHT if k % 3 else GOLD,
            "sprite": None,
        })
    for s in stars:
        s["sprite"] = make_star_sprite(max(64, s["size"] * 2), s["color"],
                                       points=s["pts"])

    def frames():
        nonlocal rep
        for i in range(n):
            t = i / FPS
            fr = BG.copy()
            # central flash, strong at start, gone by ~0.8s
            flash = 1.0 - smoothstep(0.05, 0.8, t)
            if flash > 0:
                paste_center(fr, fade_sprite(GLOW_GOLD, flash * 0.95), CX, CY)
            # radiating lines grow outward (overlay: see M02 note on
            # ImageDraw + RGBA replace vs alpha_composite)
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            p = ease_out(clamp(t / 1.0))
            line_a = int(210 * (1.0 - smoothstep(0.9, 1.5, t)))
            for k in range(20):
                ang = k * math.pi / 10
                x1 = CX + 60 * math.cos(ang)
                y1 = CY + 60 * math.sin(ang)
                x2 = CX + (120 + 1050 * p) * math.cos(ang)
                y2 = CY + (120 + 1050 * p) * math.sin(ang)
                d.line([(x1, y1), (x2, y2)],
                       fill=GOLD_BRIGHT + (line_a,), width=3)
            fr = Image.alpha_composite(fr, ov)
            # exploding stars
            fade_out = 1.0 - smoothstep(1.05, 1.5, t)
            for s in stars:
                te = max(0.0, t - s["delay"])
                dist = s["speed"] * te * (1 - 0.25 * ease_out(clamp(te / 1.5)))
                x = CX + dist * math.cos(s["ang"])
                y = CY + dist * math.sin(s["ang"])
                a = clamp(te / 0.1) * fade_out
                paste_rotated(fr, s["sprite"], x, y,
                              s["rot"] + s["rot_spd"] * te, alpha=a)
            if i == 22:
                rep = fr.copy()
            yield fr

    encode(frames(), n, os.path.join(ASSETS, "M03a_starburst.mp4"))
    rep.convert("RGB").save(os.path.join(ASSETS, "M03a_starburst.png"))


# ---------------------------------------------------------------- M03b
def render_m03b():
    n = int(1.5 * FPS)
    rep = None
    sparkles = []
    for _ in range(24):
        sparkles.append({
            "x": random.uniform(120, W - 120),
            "y": random.uniform(120, H - 120),
            "size": random.randint(18, 46),
            "freq": random.uniform(1.5, 4.0),
            "phase": random.uniform(0, 2 * math.pi),
        })

    def frames():
        nonlocal rep
        for i in range(n):
            t = i / FPS
            fr = BG.copy()
            # centre glow breathing with the pulses
            pulse = 0.45 + 0.35 * math.sin(2 * math.pi * t / 1.5)
            paste_center(fr, fade_sprite(GLOW_GOLD, max(0.0, pulse) * 0.55),
                         CX, CY)
            # three concentric rings, staggered starts, expanding + fading
            # (overlay: see M02 note on ImageDraw + RGBA replace)
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            for j, start in enumerate((0.0, 0.45, 0.9)):
                p = clamp((t - start) / 1.1)
                if p <= 0:
                    continue
                r = 50 + 980 * ease_out(p)
                a = int(235 * (1 - p))
                wdt = max(2, int(9 - 6 * p))
                d.ellipse([CX - r, CY - r, CX + r, CY + r],
                          outline=GOLD_BRIGHT + (a,), width=wdt)
                d.ellipse([CX - r * 0.94, CY - r * 0.94,
                           CX + r * 0.94, CY + r * 0.94],
                          outline=GOLD + (int(a * 0.5),), width=2)
            fr = Image.alpha_composite(fr, ov)
            # small sparkles twinkling
            for s in sparkles:
                tw = 0.5 + 0.5 * math.sin(2 * math.pi * s["freq"] * t + s["phase"])
                if tw < 0.15:
                    continue
                sp = SPARKLE.resize((s["size"], s["size"]), Image.LANCZOS)
                paste_center(fr, fade_sprite(sp, tw * 0.9), s["x"], s["y"])
            if i == 22:
                rep = fr.copy()
            yield fr

    encode(frames(), n, os.path.join(ASSETS, "M03b_ring_pulse.mp4"))
    rep.convert("RGB").save(os.path.join(ASSETS, "M03b_ring_pulse.png"))


# ---------------------------------------------------------------- M03c
def render_m03c():
    n = int(1.5 * FPS)
    rep = None
    colors = [GOLD_BRIGHT, GOLD, RED_BRIGHT, GREEN_BRIGHT, CREAM]
    pieces = []
    for k in range(120):
        shape = ["rect", "circle", "tri", "diamond"][k % 4]
        size = random.randint(14, 34)
        color = colors[k % len(colors)]
        spr = Image.new("RGBA", (size * 2, size * 2), (0, 0, 0, 0))
        dd = ImageDraw.Draw(spr)
        c = size
        if shape == "rect":
            dd.rectangle([c - size // 2, c - size // 4,
                          c + size // 2, c + size // 4], fill=color + (255,))
        elif shape == "circle":
            dd.ellipse([c - size // 2, c - size // 2,
                        c + size // 2, c + size // 2], fill=color + (255,))
        elif shape == "tri":
            dd.polygon([(c, c - size // 2), (c + size // 2, c + size // 2),
                        (c - size // 2, c + size // 2)], fill=color + (255,))
        else:
            dd.polygon([(c, c - size // 2), (c + size // 2, c),
                        (c, c + size // 2), (c - size // 2, c)],
                       fill=color + (255,))
        pieces.append({
            "sprite": spr,
            "x0": random.uniform(40, W - 40),
            "y0": random.uniform(-1000, 250),
            "vy": random.uniform(450, 950),
            "sway": random.uniform(15, 55),
            "sway_f": random.uniform(0.6, 1.6),
            "phase": random.uniform(0, 2 * math.pi),
            "rot0": random.uniform(0, 360),
            "rot_spd": random.uniform(-200, 200),
        })

    def frames():
        nonlocal rep
        for i in range(n):
            t = i / FPS
            fr = BG.copy()
            for pc in pieces:
                x = pc["x0"] + pc["sway"] * math.sin(2 * math.pi * pc["sway_f"] * t + pc["phase"])
                y = pc["y0"] + pc["vy"] * t
                if y < -60 or y > H + 60:
                    continue
                paste_rotated(fr, pc["sprite"], x, y,
                              pc["rot0"] + pc["rot_spd"] * t, alpha=1.0)
            if i == 22:
                rep = fr.copy()
            yield fr

    encode(frames(), n, os.path.join(ASSETS, "M03c_confetti.mp4"))
    rep.convert("RGB").save(os.path.join(ASSETS, "M03c_confetti.png"))


# ---------------------------------------------------------------- M04
def render_m04():
    n = int(5.0 * FPS)  # 150 frames
    rep = None
    # Pre-render spotlight cone layer (soft-edged trapezoid from top centre)
    cone = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dc = ImageDraw.Draw(cone)
    dc.polygon([(CX - 130, 0), (CX + 130, 0),
                (CX + 560, H), (CX - 560, H)],
               fill=(255, 226, 150, 110))
    dc.ellipse([CX - 420, H - 260, CX + 420, H + 120],
               fill=(255, 220, 130, 70))
    cone = cone.filter(ImageFilter.GaussianBlur(60))
    cone.save(os.path.join(LAYERS, "spotlight_cone.png"))
    # Sparkles: twinkle periods divide 5s exactly -> first == last frame
    sparkles = []
    for _ in range(28):
        sparkles.append({
            "x": random.uniform(90, W - 90),
            "y": random.uniform(90, H - 90),
            "size": random.randint(16, 44),
            "cycles": random.choice([1, 2, 3, 4, 5]),  # full cycles over 5s
            "phase": random.uniform(0, 2 * math.pi),
        })

    def frames():
        nonlocal rep
        for i in range(n):
            t = i / FPS
            # gentle breathing of the cone: exactly 1 cycle over 5s
            breathe = 0.85 + 0.15 * math.sin(2 * math.pi * t / 5.0)
            fr = BG.copy()
            fr = Image.alpha_composite(fr, fade_sprite(cone, breathe))
            # gold frame border (overlay: see M02 note on ImageDraw + RGBA)
            ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            d = ImageDraw.Draw(ov)
            d.rectangle([26, 26, W - 26, H - 26], outline=GOLD + (235,), width=6)
            d.rectangle([40, 40, W - 40, H - 40], outline=GOLD + (120,), width=2)
            fr = Image.alpha_composite(fr, ov)
            for s in sparkles:
                tw = 0.5 + 0.5 * math.sin(2 * math.pi * s["cycles"] * t / 5.0 + s["phase"])
                if tw < 0.2:
                    continue
                sp = SPARKLE.resize((s["size"], s["size"]), Image.LANCZOS)
                paste_center(fr, fade_sprite(sp, tw * 0.85), s["x"], s["y"])
            if i == 75:
                rep = fr.copy()
            yield fr

    encode(frames(), n, os.path.join(ASSETS, "M04_spotlight_frame.mp4"))
    rep.convert("RGB").save(os.path.join(ASSETS, "M04_spotlight_frame.png"))


if __name__ == "__main__":
    which = sys.argv[1:] or ["m02", "m03a", "m03b", "m03c", "m04"]
    if "m02" in which:
        render_m02()
    if "m03a" in which:
        render_m03a()
    if "m03b" in which:
        render_m03b()
    if "m03c" in which:
        render_m03c()
    if "m04" in which:
        render_m04()
    print("done")
