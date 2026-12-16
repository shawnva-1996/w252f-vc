"""Festive Filipino Christmas design kit: parol, banderitas, capiz lattice, banig weave, text helpers.
Pure Pillow so it renders on CPU in the cloud. Used by design_samples.py and the final renderer."""
import math, pathlib, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = pathlib.Path(__file__).resolve().parent.parent
FD = ROOT / "render" / "fonts"
W, H = 1920, 1080
SAFE_X, SAFE_Y = 144, 81

RED = (196, 30, 58); DEEP_RED = (120, 12, 30); GREEN = (16, 92, 60); DEEP_GREEN = (8, 52, 36)
GOLD = (255, 201, 71); CREAM = (255, 246, 228); WHITE = (255, 255, 255); BLUE = (32, 72, 168); YELLOW = (252, 209, 22)

def font(name, size):
    files = {"display": "Poppins-ExtraBold.ttf", "semi": "Poppins-SemiBold.ttf", "script": "Pacifico-Regular.ttf", "round": "Fredoka.ttf"}
    f = ImageFont.truetype(str(FD / files[name]), size)
    if name == "round":
        try: f.set_variation_by_axes([100, 700])
        except Exception: pass
    return f

def fit(text, name, size, maxw):
    while size > 20 and font(name, size).getlength(text) > maxw: size -= 3
    return font(name, size)

def star_pts(cx, cy, r_out, r_in, n=5, rot=-90):
    pts = []
    for i in range(2 * n):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 180 / n)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts

def parol(img, cx, cy, r, body=RED, trim=GOLD, glow=True, tails=True):
    """Classic 5-point Filipino parol: star in a ring, inner star, two tassel tails."""
    if glow:
        g = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
        gd.ellipse([cx - r * 1.6, cy - r * 1.6, cx + r * 1.6, cy + r * 1.6], fill=(255, 190, 80, 90))
        img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 0.5)))
    d = ImageDraw.Draw(img)
    if tails:
        for dx in (-0.28, 0.28):
            x0 = cx + dx * r; y0 = cy + r * 0.75
            for k in range(3):
                d.line([(x0 + k * 4 - 4, y0), (x0 + k * 4 - 4 + dx * r * 0.3, y0 + r * 1.5)], fill=trim, width=max(2, int(r * 0.05)))
            d.ellipse([x0 + dx * r * 0.3 - r * 0.09, y0 + r * 1.45, x0 + dx * r * 0.3 + r * 0.09, y0 + r * 1.63], fill=body)
    w = max(2, int(r * 0.06))
    d.ellipse([cx - r * 0.98, cy - r * 0.98, cx + r * 0.98, cy + r * 0.98], outline=trim, width=w)
    d.polygon(star_pts(cx, cy, r, r * 0.42), fill=body, outline=trim)
    d.line(star_pts(cx, cy, r, r * 0.42) + [star_pts(cx, cy, r, r * 0.42)[0]], fill=trim, width=w)
    d.polygon(star_pts(cx, cy, r * 0.45, r * 0.2), fill=trim)
    d.ellipse([cx - r * 0.09, cy - r * 0.09, cx + r * 0.09, cy + r * 0.09], fill=WHITE)

def banderitas(img, y, sag=40, size=52, colors=(RED, YELLOW, BLUE, WHITE, GREEN), x0=-20, x1=W + 20, phase=0.0):
    d = ImageDraw.Draw(img)
    n = int((x1 - x0) / (size * 1.15))
    pts = [(x0 + (x1 - x0) * t / 200, y + sag * math.sin(math.pi * t / 200)) for t in range(201)]
    d.line(pts, fill=(250, 240, 220), width=3)
    for i in range(n):
        t = (i + 0.5) / n; x = x0 + (x1 - x0) * t; yy = y + sag * math.sin(math.pi * t)
        sway = 4 * math.sin(phase * 2 + i)
        d.polygon([(x - size / 2, yy), (x + size / 2, yy), (x + sway, yy + size * 1.05)], fill=colors[i % len(colors)])

def capiz(size, cell=90, base=DEEP_GREEN, line=GOLD, shell=(255, 236, 200, 26)):
    im = Image.new("RGBA", size, base + (255,)); ov = Image.new("RGBA", size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x in range(0, size[0] + cell, cell):
        for y in range(0, size[1] + cell, cell):
            d.ellipse([x + 10, y + 10, x + cell - 10, y + cell - 10], fill=shell)
            d.rectangle([x, y, x + cell, y + cell], outline=line + (50,), width=2)
    im.alpha_composite(ov)
    return im

def banig(size, cell=36, a=(170, 24, 48), b=(18, 96, 64), c=(240, 196, 80)):
    im = Image.new("RGB", size, a); d = ImageDraw.Draw(im)
    for i in range(-size[1] // cell - 2, size[0] // cell + 2):
        for j in range(0, size[1] // cell + 2):
            x = i * cell + j * cell; y = j * cell
            col = b if (i + j) % 3 == 0 else (c if (i + 2 * j) % 5 == 0 else a)
            d.polygon([(x, y), (x + cell, y), (x + cell * 1.5, y + cell), (x + cell * 0.5, y + cell)], fill=col)
    return im.filter(ImageFilter.GaussianBlur(0.6))

def lights(img, y, n=28, sag=24, phase=0.0):
    d = ImageDraw.Draw(img); cols = [(255, 80, 80), (255, 215, 90), (90, 220, 120), (110, 170, 255)]
    pts = [(W * t / 100, y + sag * math.sin(math.pi * t / 25)) for t in range(101)]
    d.line(pts, fill=(40, 60, 30), width=3)
    g = Image.new("RGBA", img.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for i in range(n):
        x = W * (i + 0.5) / n; yy = y + sag * math.sin(math.pi * 4 * (i + 0.5) / n) + 14
        on = 0.6 + 0.4 * math.sin(phase * 3 + i * 1.7)
        col = cols[i % 4]
        gd.ellipse([x - 22, yy - 22, x + 22, yy + 22], fill=col + (int(110 * on),))
        d.ellipse([x - 8, yy - 12, x + 8, yy + 12], fill=col)
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(10)))

def text(img, xy, s, f, fill=WHITE, anchor="mm", stroke=0, stroke_fill=(0, 0, 0), shadow=6):
    d = ImageDraw.Draw(img)
    if shadow:
        sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + shadow, xy[1] + shadow), s, font=f, fill=(0, 0, 0, 170), anchor=anchor, stroke_width=stroke, stroke_fill=(0, 0, 0, 170))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(shadow / 2)))
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill)

def gradient(size, top, bottom, alpha_top=255, alpha_bottom=255):
    im = Image.new("RGBA", size); px = []
    for y in range(size[1]):
        t = y / max(1, size[1] - 1)
        px.append(tuple(int(top[i] * (1 - t) + bottom[i] * t) for i in range(3)) + (int(alpha_top * (1 - t) + alpha_bottom * t),))
    for y, c in enumerate(px): ImageDraw.Draw(im).line([(0, y), (size[0], y)], fill=c)
    return im

def karaoke(img, words, upto, y, f, sung=GOLD, unsung=CREAM, band=(0, 0, 0, 150), radius=34, pad=60):
    """words: list[str]; upto: float index (words < upto are sung; fractional = partial underline)."""
    space = f.getlength(" "); total = sum(f.getlength(w) for w in words) + space * (len(words) - 1)
    d = ImageDraw.Draw(img)
    if band:
        ov = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).rounded_rectangle([W / 2 - total / 2 - pad, y - 62, W / 2 + total / 2 + pad, y + 62], radius, fill=band)
        img.alpha_composite(ov)
    x = W / 2 - total / 2
    for i, w in enumerate(words):
        ww = f.getlength(w)
        col = sung if i < int(upto) else unsung
        d.text((x + 3, y + 3), w, font=f, fill=(0, 0, 0), anchor="lm")
        d.text((x, y), w, font=f, fill=col, anchor="lm")
        if i == int(upto):
            p = upto - int(upto)
            d.rounded_rectangle([x, y + 40, x + ww * p, y + 48], 4, fill=sung)
        x += ww + space

def polaroid(img, photo, cx, cy, side=300, angle=-5, caption=None, f=None):
    """Real photo as a tilted instant print with a gold pin, pasted centred at (cx, cy)."""
    pad, bot = int(side * 0.06), int(side * 0.22)
    card = Image.new("RGBA", (side + 2 * pad, side + pad + bot), CREAM + (255,))
    card.paste(photo.resize((side, side), Image.LANCZOS), (pad, pad))
    if caption:
        ImageDraw.Draw(card).text((card.width / 2, side + pad + bot / 2), caption, font=f, fill=DEEP_RED, anchor="mm")
    card = card.rotate(angle, resample=Image.BICUBIC, expand=True)
    sh = Image.new("RGBA", img.size, (0, 0, 0, 0)); a = card.split()[3]
    blk = Image.new("RGBA", card.size, (0, 0, 0, 150)); blk.putalpha(a.point(lambda v: v * 150 // 255))
    sh.paste(blk, (int(cx - card.width / 2 + 10), int(cy - card.height / 2 + 14)))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)))
    img.alpha_composite(card, (int(cx - card.width / 2), int(cy - card.height / 2)))
    d = ImageDraw.Draw(img); py = cy - card.height / 2 + 8
    d.ellipse([cx - 14, py - 14, cx + 14, py + 14], fill=GOLD, outline=DEEP_RED, width=3)
