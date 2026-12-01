"""Animated 'happening' backgrounds for the graphic scenes. Pure Pillow/numpy, CPU. make(kind, t, tone) -> RGBA 1920x1080."""
import math, random, numpy as np
from PIL import Image, ImageDraw, ImageFilter
from design_kit import banderitas, lights, parol, star_pts
W, H = 1920, 1080
TONES = {"wine": ((120, 14, 38), (30, 4, 14)), "navy": ((22, 26, 70), (48, 10, 40)), "cream": ((252, 236, 205), (240, 205, 160))}
def grad(top, bot):
    g = Image.new("RGB", (1, 256))
    for i in range(256): g.putpixel((0, i), tuple(int(top[c] + (bot[c] - top[c]) * i / 255) for c in range(3)))
    return g.resize((W, H), Image.BILINEAR).convert("RGBA")
_cache = {}
def base(tone):
    if tone not in _cache: _cache[tone] = grad(*TONES[tone])
    return _cache[tone].copy()

def sunburst(t, tone):
    w, h = W // 2, H // 2; img = base(tone).resize((w, h)); d = ImageDraw.Draw(img, "RGBA"); cx, cy = w / 2, h * 0.52
    n = 24; rot = t * 0.18; R = 1400
    cols = [(255, 201, 71, 70), (232, 60, 70, 55), (63, 182, 168, 45), (228, 111, 168, 50)] if tone != "cream" else [(232, 60, 70, 40), (255, 201, 71, 60)]
    for i in range(n):
        a0 = rot + 2 * math.pi * i / n; a1 = a0 + math.pi / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=cols[i % len(cols)])
    pulse = 0.5 + 0.5 * math.sin(t * 2.4)
    v = Image.new("L", (w, h), 0); ImageDraw.Draw(v).ellipse([cx - 300, cy - 230, cx + 300, cy + 230], fill=int(150 + 30 * pulse))
    img.alpha_composite(Image.merge("RGBA", [Image.new("L", (w, h), c) for c in TONES[tone][1]] + [v.filter(ImageFilter.GaussianBlur(70))]))
    img = img.filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.BILINEAR)
    _sparkles(img, t, 70, 3)
    return img

def bunting(t, tone):
    img = base(tone); _sparkles(img, t, 50, 5)
    for k, (y, sag, size, sp) in enumerate([(-10, 70, 58, 60), (170, 50, 44, -45), (330, 36, 34, 35)]):
        off = (t * sp) % (size * 1.15 * 5)
        banderitas(img, y, sag=sag, size=size, x0=-200 + off - size * 5, x1=W + 200 + off, phase=t * 1.5 + k)
    lights(img, H - 120, n=30, sag=26, phase=t); lights(img, 470, n=24, sag=18, phase=t + 1)
    return img

def tunnel(t, tone):
    w, h = W // 2, H // 2; img = base(tone).resize((w, h)); lay = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(lay); cx, cy = w / 2, h * 0.48
    cols = [(255, 201, 71), (232, 60, 70), (63, 182, 168), (228, 111, 168), (255, 245, 220)]
    for i in range(14):
        ph = (t * 0.45 + i / 14) % 1.0; r = 12 + (ph ** 2.2) * 900; a = int(255 * min(1, ph * 3) * (1 - ph) * 1.4)
        pts = star_pts(cx, cy, r, r * 0.45, 5, -90 + t * 12 + i * 9)
        d.line(pts + [pts[0]], fill=cols[i % 5] + (max(0, min(255, a)),), width=max(2, int(r / 40)))
    g = lay.filter(ImageFilter.GaussianBlur(6)); img.alpha_composite(g); img.alpha_composite(g); img.alpha_composite(lay)
    img = img.resize((W, H), Image.BILINEAR); _sparkles(img, t, 60, 9); return img

def fireworks(t, tone):
    img = base("navy" if tone != "cream" else "cream"); lay = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(lay)
    cols = [(255, 201, 71), (232, 60, 70), (63, 182, 168), (228, 111, 168), (255, 255, 255), (140, 200, 255)]
    period = 1.6
    for burst in range(int(t / period) - 3, int(t / period) + 1):
        for j in range(3):
            st = burst * period + j * 0.55; dt = t - st
            if dt < 0 or dt > 2.2: continue
            rnd = random.Random(burst * 7 + j); cx, cy = rnd.uniform(200, W - 200), rnd.uniform(120, 520); col = rnd.choice(cols); n = 46
            R = 330 * (1 - math.exp(-dt * 2.6)); fade = max(0, 1 - dt / 2.2)
            for k in range(n):
                a = 2 * math.pi * k / n + rnd.uniform(-0.05, 0.05); x = cx + R * math.cos(a); y = cy + R * math.sin(a) + 60 * dt * dt
                x0 = cx + R * 0.7 * math.cos(a); y0 = cy + R * 0.7 * math.sin(a) + 60 * (dt * 0.85) ** 2
                d.line([x0, y0, x, y], fill=col + (int(220 * fade),), width=4); d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(255, 250, 230, int(255 * fade)))
    g = lay.filter(ImageFilter.GaussianBlur(8)); img.alpha_composite(g); img.alpha_composite(g); img.alpha_composite(lay)
    # generic city skyline with window lights
    sk = Image.new("RGBA", (W, H)); sd = ImageDraw.Draw(sk); rnd = random.Random(4); x = -20
    while x < W:
        bw = rnd.randint(60, 150); bh = rnd.randint(110, 330); sd.rectangle([x, H - bh, x + bw, H], fill=(10, 10, 26, 255))
        for wy in range(H - bh + 14, H - 10, 22):
            for wx in range(x + 10, x + bw - 10, 18):
                if rnd.random() < 0.35: sd.rectangle([wx, wy, wx + 7, wy + 10], fill=(255, 214, 120, 170))
        x += bw + rnd.randint(0, 12)
    img.alpha_composite(sk); return img

def _sparkles(img, t, n, seed):
    rnd = random.Random(seed); lay = Image.new("RGBA", img.size); d = ImageDraw.Draw(lay)
    for i in range(n):
        x0, y0, r = rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(8, 40); sp = rnd.uniform(10, 40); ph = rnd.uniform(0, 6.28)
        x = (x0 + math.sin(t * 0.5 + ph) * 30) % W; y = (y0 - t * sp) % (H + 100) - 50
        a = int(rnd.uniform(40, 120) * (0.6 + 0.4 * math.sin(t * 2 + ph)))
        d.ellipse([x - r, y - r, x + r, y + r], fill=rnd.choice([(255, 210, 120), (255, 150, 120), (255, 240, 200)]) + (a,))
    img.alpha_composite(lay.filter(ImageFilter.GaussianBlur(4)))

KINDS = {"sunburst": sunburst, "bunting": bunting, "tunnel": tunnel, "fireworks": fireworks}
def make(kind, t, tone): return KINDS[kind](t, tone)

# --- Muse AI scene loops (ping-pong looped, darkened, calm centre) ---
import os
MUSE_DIR = os.environ.get("MUSE_BG_DIR", "")
_mn = {}; _vig = {}
def _vignette(centre):
    if centre not in _vig:
        v = Image.new("L", (W // 4, H // 4), 255); d = ImageDraw.Draw(v); cx, cy = W // 8, H // 8
        d.ellipse([cx - 150, cy - 95, cx + 150, cy + 95], fill=int(255 * (1 - centre)))
        _vig[centre] = np.asarray(v.filter(ImageFilter.GaussianBlur(40)).resize((W, H), Image.BILINEAR), np.float32)[..., None] / 255.0
    return _vig[centre]
def muse(name, t, t0, dim=0.62, centre=0.35, sparkle=False):
    d = os.path.join(MUSE_DIR, name)
    if name not in _mn: _mn[name] = len([f for f in os.listdir(d) if f.endswith(".jpg")])
    n = _mn[name]; k = int((t - t0) * 24) % (2 * n - 2); k = k if k < n else 2 * n - 2 - k
    a = np.asarray(Image.open(os.path.join(d, "%03d.jpg" % (k + 1))).convert("RGB"), np.float32)
    a = a * dim * (1 - (1 - _vignette(centre)) * 1.0)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    if sparkle: _sparkles(img, t, 45, 7)
    return img
