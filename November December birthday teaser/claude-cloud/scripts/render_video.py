#!/usr/bin/env python3
"""Render the 16:9 birthday music video (1920x1080, 30 fps, H.264 yuv420p + AAC 48 kHz).

Audio is the authority: every section, name slot and karaoke word comes from the
timeline JSON (audio_lock.json once approved; draft_timeline.json for layout tests).

  python3 scripts/render_video.py --timeline audio/audio_lock.json --audio master.wav \
      --photos /path/to/photos --out birthday_1080p.mp4 [--clips /path/to/clips] [--workers 4]

Photos:  <photos>/B01.jpg (any of jpg/jpeg/png/webp). Missing photo -> initials placeholder.
Clips:   optional <clips>/B01.mp4 (16:9 approved Muse clip) replaces the photo panel.
Fonts:   render/fonts/Poppins-*.ttf (fetch with scripts/fetch_fonts.sh; OFL licence).
"""
import argparse, json, math, os, pathlib, random, subprocess, sys, tempfile
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps

W, H, FPS = 1920, 1080, 30
SAFE_X, SAFE_Y = 144, 81            # 7.5% projector-safe margins
ROOT = pathlib.Path(__file__).resolve().parent.parent
GOLD, CREAM, WHITE = (255, 205, 90), (255, 244, 220), (255, 255, 255)
FONT_DIR = ROOT / "render" / "fonts"

def font(size, bold=True):
    f = FONT_DIR / ("Poppins-ExtraBold.ttf" if bold else "Poppins-SemiBold.ttf")
    if not f.exists():
        f = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    return ImageFont.truetype(str(f), size)

def hexrgb(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))
def ease(x): x = max(0.0, min(1.0, x)); return x*x*(3-2*x)

# ---------------------------------------------------------------- assets
class Assets:
    def __init__(self, a):
        self.cast = json.load(open(ROOT / "cast.json"))
        self.tl = json.load(open(a.timeline))
        self.by_id = {c["id"]: c for c in self.cast["celebrants"]}
        self.photos, self.clips = a.photos, a.clips
        self.bg = self._background()
        self._cache = {}
        self.F = {k: font(s, b) for k, (s, b) in {
            "title": (150, True), "sub": (64, False), "name": (128, True), "date": (72, True),
            "pill": (46, False), "kara": (64, True), "small": (34, False), "grid": (30, True)}.items()}

    def _background(self):
        rnd = random.Random(7)
        bw, bh = W + 400, H + 200
        y = np.linspace(0, 1, bh)[:, None]
        top, bot = np.array([90, 12, 24]), np.array([28, 6, 30])
        base = (top*(1-y) + bot*y)[:, None, :].repeat(bw, 1).astype(np.float32)
        img = Image.fromarray(base[:, :, 0].astype(np.uint8))  # placeholder for size
        img = Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))
        glow = Image.new("RGB", (bw, bh)); d = ImageDraw.Draw(glow)
        for _ in range(70):
            r = rnd.randint(18, 90); x = rnd.randint(0, bw); yy = rnd.randint(0, bh)
            c = rnd.choice([(255, 196, 80), (255, 150, 60), (255, 230, 160), (230, 90, 90)])
            k = rnd.uniform(0.25, 0.7); d.ellipse([x-r, yy-r, x+r, yy+r], fill=tuple(int(v*k) for v in c))
        glow = glow.filter(ImageFilter.GaussianBlur(14))
        return Image.fromarray(np.clip(np.asarray(img, np.int16) + np.asarray(glow, np.int16), 0, 255).astype(np.uint8))

    def photo(self, cid, size):
        key = (cid, size)
        if key in self._cache: return self._cache[key]
        im = None
        if self.photos:
            for ext in ("jpg", "jpeg", "png", "webp", "JPG", "JPEG", "PNG"):
                p = pathlib.Path(self.photos) / f"{cid}.{ext}"
                if p.exists():
                    im = ImageOps.exif_transpose(Image.open(p)).convert("RGB"); break
        if im is None:
            im = self._placeholder(cid)
        crop = self.by_id[cid].get("crop")       # optional [cx, cy, side] fractions
        w, h = im.size
        side = min(w, h) if not crop else int(crop[2] * min(w, h))
        cx = w/2 if not crop else crop[0]*w
        cy = (min(h*0.40, h - side/2) if h > w else h/2) if not crop else crop[1]*h
        x0 = int(max(0, min(w-side, cx - side/2))); y0 = int(max(0, min(h-side, cy - side/2)))
        im = im.crop((x0, y0, x0+side, y0+side)).resize((size, size), Image.LANCZOS)
        self._cache[key] = im
        return im

    def _placeholder(self, cid):
        c = self.by_id[cid]; col = hexrgb(self.cast["groups"][c["group"]])
        im = Image.new("RGB", (800, 800), tuple(int(v*0.55) for v in col)); d = ImageDraw.Draw(im)
        d.ellipse([250, 140, 550, 440], fill=tuple(int(v*0.85) for v in col))
        d.rounded_rectangle([160, 470, 640, 900], 200, fill=tuple(int(v*0.85) for v in col))
        ini = "".join(p[0] for p in c["name"].split())[:2]
        d.text((400, 290), ini, font=font(140), fill=WHITE, anchor="mm")
        d.text((400, 760), "PHOTO PENDING", font=font(40, False), fill=WHITE, anchor="mm")
        return im

# ---------------------------------------------------------------- drawing helpers
def rounded_paste(frame, im, xy, radius=36, border=None, bw=8):
    mask = Image.new("L", im.size, 0); ImageDraw.Draw(mask).rounded_rectangle([0, 0, *im.size], radius, fill=255)
    if border:
        b = Image.new("RGB", (im.size[0]+2*bw, im.size[1]+2*bw), border)
        bm = Image.new("L", b.size, 0); ImageDraw.Draw(bm).rounded_rectangle([0, 0, *b.size], radius+bw, fill=255)
        frame.paste(b, (xy[0]-bw, xy[1]-bw), bm)
    frame.paste(im, xy, mask)

def shadow_text(d, xy, text, f, fill, anchor="mm", sw=4):
    d.text((xy[0]+sw, xy[1]+sw), text, font=f, fill=(0, 0, 0), anchor=anchor)
    d.text(xy, text, font=f, fill=fill, anchor=anchor, stroke_width=2, stroke_fill=(40, 10, 10))

def fit_font(text, base, maxw, bold=True):
    s = base
    while s > 30 and font(s, bold).getlength(text) > maxw: s -= 4
    return font(s, bold)

def karaoke(frame, A, t, lines):
    cur = [l for l in lines if l["start"] - 0.25 <= t < l["end"] + 0.15]
    if not cur: return
    l = cur[-1]; d = ImageDraw.Draw(frame, "RGBA")
    band_y = H - SAFE_Y - 120
    d.rounded_rectangle([SAFE_X, band_y, W-SAFE_X, band_y+110], 30, fill=(0, 0, 0, 150))
    f = fit_font(l["text"], 64, W - 2*SAFE_X - 80)
    words = l["words"]; space = f.getlength(" ")
    total = sum(f.getlength(w["w"]) for w in words) + space*(len(words)-1)
    x = W/2 - total/2; y = band_y + 55
    for w in words:
        ww = f.getlength(w["w"])
        sung = t >= w["start"]
        col = GOLD if sung else CREAM
        d.text((x+3, y+3), w["w"], font=f, fill=(0, 0, 0), anchor="lm")
        d.text((x, y), w["w"], font=f, fill=col, anchor="lm")
        if w["start"] <= t < w["end"]:   # progress underline on the word being sung
            p = (t - w["start"]) / max(0.01, w["end"] - w["start"])
            d.rounded_rectangle([x, y+38, x + ww*p, y+46], 4, fill=GOLD)
        x += ww + space

def grid(frame, A, ids, top, bottom, cols, label=None, t_in=1.0):
    rows = math.ceil(len(ids)/cols)
    avail_h = bottom - top; avail_w = W - 2*SAFE_X
    cell = int(min(avail_w/cols, avail_h/rows) * 0.9)
    d = ImageDraw.Draw(frame)
    for i, cid in enumerate(ids):
        r, c = divmod(i, cols)
        n_in_row = min(cols, len(ids) - r*cols)
        x0 = W/2 - n_in_row*cell/0.9/2 + c*cell/0.9 + cell*0.05
        y0 = top + (avail_h - rows*cell/0.9)/2 + r*cell/0.9 + cell*0.05
        k = ease(t_in*1.0 - i*0.04)
        if k <= 0: continue
        sz = max(8, int(cell*(0.85 + 0.15*k)))
        ph = A.photo(cid, sz)
        col = hexrgb(A.cast["groups"][A.by_id[cid]["group"]])
        off = (cell - sz)//2
        rounded_paste(frame, ph, (int(x0+off), int(y0+off)), radius=int(sz*0.12), border=col, bw=5)
        if label:
            nm = A.by_id[cid]["name"]
            ft = fit_font(nm, int(cell*0.13), cell*0.95)
            shadow_text(d, (x0 + cell/2, y0 + cell - cell*0.09), nm, ft, WHITE, sw=2)

# ---------------------------------------------------------------- frame composition
def section_at(A, t):
    for c in A.tl["celebrants"]:
        if c["start"] <= t < c["end"]: return "celebrant", c
    for s in A.tl["sections"]:
        if s["start"] <= t < s["end"]: return s["id"], s
    return "endcard", next(s for s in A.tl["sections"] if s["id"] == "endcard")

def render_frame(A, t):
    pan = (t*14) % 400
    frame = A.bg.crop((int(pan), int(100 + 60*math.sin(t*0.2)), int(pan)+W, int(100 + 60*math.sin(t*0.2))+H)).copy()
    kind, s = section_at(A, t)
    d = ImageDraw.Draw(frame)
    lt = t - s["start"]; dur = s["end"] - s["start"]
    ids = [c["id"] for c in A.cast["celebrants"]]
    if kind == "intro":
        k = ease(lt/0.8)
        shadow_text(d, (W/2, 330), "HAPPY BIRTHDAY!", font(int(150*(0.7+0.3*k))), GOLD, sw=6)
        shadow_text(d, (W/2, 480), "November & December Celebrants", A.F["sub"], CREAM)
        shadow_text(d, (W/2, 570), "W2  •  N4  •  Sunday Groups", A.F["sub"], WHITE)
    elif kind == "chorus":
        shadow_text(d, (W/2, SAFE_Y + 70), "HAPPY BIRTHDAY, DEAR FRIENDS!", fit_font("HAPPY BIRTHDAY, DEAR FRIENDS!", 100, W-2*SAFE_X), GOLD, sw=5)
        grid(frame, A, ids, SAFE_Y + 150, H - SAFE_Y - 140, 7, label=True, t_in=lt*1.5)
    elif kind == "celebrant":
        c = A.by_id[s["id"]]; col = hexrgb(A.cast["groups"][c["group"]])
        k = ease(lt/0.6)
        size = 700; zoom = 1.0 + 0.06*(lt/dur)
        ph = A.photo(c["id"], int(size*zoom))
        o = (ph.size[0]-size)//2; ph = ph.crop((o, o, o+size, o+size))
        px = SAFE_X + 20 - int((1-k)*120)
        rounded_paste(frame, ph, (px, SAFE_Y + 20), radius=48, border=col, bw=10)
        tx = SAFE_X + size + 120; cx = (tx + W - SAFE_X)/2
        d2 = ImageDraw.Draw(frame, "RGBA")
        fn = fit_font(c["name"], 140, W - SAFE_X - tx)
        a = int(255*k)
        d2.text((cx+5, 260+5), c["name"], font=fn, fill=(0, 0, 0, a), anchor="mm")
        d2.text((cx, 260), c["name"], font=fn, fill=(*WHITE, a), anchor="mm", stroke_width=2, stroke_fill=(40, 10, 10, a))
        d2.text((cx, 410), c["date"].upper(), font=A.F["date"], fill=(*GOLD, a), anchor="mm")
        lab = A.cast["group_labels"][c["group"]]; pw = A.F["pill"].getlength(lab) + 80
        d2.rounded_rectangle([cx - pw/2, 490, cx + pw/2, 570], 40, fill=(*col, a))
        d2.text((cx, 530), lab, font=A.F["pill"], fill=(20, 10, 10, a), anchor="mm")
        d2.text((cx, 650), "HAPPY BIRTHDAY!", font=A.F["sub"], fill=(*CREAM, a), anchor="mm")
    elif kind == "bridge":
        shadow_text(d, (W/2, SAFE_Y + 60), "ISANG PAMILYA, SAMA-SAMA!", fit_font("ISANG PAMILYA, SAMA-SAMA!", 96, W-2*SAFE_X), GOLD, sw=5)
        groups = ["N4", "W2", "Hope", "Love"]
        colw = (W - 2*SAFE_X) / 4
        for gi, g in enumerate(groups):
            gids = [c["id"] for c in A.cast["celebrants"] if c["group"] == g]
            x0 = SAFE_X + gi*colw; col = hexrgb(A.cast["groups"][g])
            d.rounded_rectangle([x0+12, SAFE_Y+130, x0+colw-12, SAFE_Y+200], 30, fill=col)
            d.text((x0+colw/2, SAFE_Y+165), A.cast["group_labels"][g], font=A.F["pill"], fill=(20, 10, 10), anchor="mm")
            cols = 2 if len(gids) > 2 else 1
            rows = math.ceil(len(gids)/cols)
            cell = int(min((colw-40)/cols, (H - SAFE_Y - 140 - (SAFE_Y+220))/rows) * 0.92)
            for i, cid in enumerate(gids):
                r, cc = divmod(i, cols)
                n_in_row = min(cols, len(gids) - r*cols)
                xx = x0 + colw/2 - n_in_row*cell/2 + cc*cell + 4
                yy = SAFE_Y + 225 + r*cell
                rounded_paste(frame, A.photo(cid, cell-8), (int(xx), int(yy)), radius=20, border=col, bw=4)
                shadow_text(d, (xx + (cell-8)/2, yy + cell - 30), A.by_id[cid]["name"], fit_font(A.by_id[cid]["name"], 30, cell-16), WHITE, sw=2)
    elif kind == "finale":
        shadow_text(d, (W/2, SAFE_Y + 60), "GOD IS BLESSING YOU NOW!", fit_font("GOD IS BLESSING YOU NOW!", 96, W-2*SAFE_X), GOLD, sw=5)
        grid(frame, A, ids, SAFE_Y + 130, H - SAFE_Y - 140, 7, label=True, t_in=2.0)
    else:  # endcard
        grid(frame, A, ids, SAFE_Y + 250, H - SAFE_Y - 20, 7, label=True, t_in=2.0)
        shadow_text(d, (W/2, SAFE_Y + 70), "HAPPY BIRTHDAY!", font(130), GOLD, sw=6)
        shadow_text(d, (W/2, SAFE_Y + 175), "November & December  •  W2 • N4 • Sunday Groups", fit_font("November & December  •  W2 • N4 • Sunday Groups", 50, W-2*SAFE_X, False), CREAM)
    karaoke(frame, A, t, s.get("lines", []))
    # fade in from / out to black
    total = A.tl["audio"]["duration"]
    fade = min(1.0, t/0.5, max(0.0, (total - t)/0.8))
    if fade < 1.0:
        frame = Image.blend(Image.new("RGB", (W, H)), frame, fade)
    return frame

# ---------------------------------------------------------------- encoding
ARGS = None
def render_chunk(job):
    idx, f0, f1, tmp = job
    A = Assets(ARGS)
    out = os.path.join(tmp, f"part{idx:02d}.mp4")
    p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
                          "-crf", "17", "-pix_fmt", "yuv420p", "-g", "60", out], stdin=subprocess.PIPE)
    for fi in range(f0, f1):
        p.stdin.write(render_frame(A, fi / FPS).tobytes())
    p.stdin.close(); p.wait()
    return out

def main():
    global ARGS
    ap = argparse.ArgumentParser()
    ap.add_argument("--timeline", required=True); ap.add_argument("--audio", required=True)
    ap.add_argument("--photos"); ap.add_argument("--clips"); ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=os.cpu_count() or 2)
    ap.add_argument("--still", type=float, nargs="*", help="only write PNG stills at these seconds")
    ARGS = a = ap.parse_args()
    tl = json.load(open(a.timeline))
    if tl.get("status") != "AUDIO_LOCKED":
        print(f"WARNING: timeline status is {tl.get('status')} - not a final master", file=sys.stderr)
    if a.still:
        A = Assets(a)
        for s in a.still:
            render_frame(A, s).save(f"{a.out}_{s:06.2f}.png"); print("still", s)
        return
    nframes = int(round(tl["audio"]["duration"] * FPS))
    with tempfile.TemporaryDirectory() as tmp:
        n = a.workers; step = math.ceil(nframes / n)
        jobs = [(i, i*step, min(nframes, (i+1)*step), tmp) for i in range(n) if i*step < nframes]
        with Pool(n) as pool:
            parts = pool.map(render_chunk, jobs)
        lst = os.path.join(tmp, "list.txt")
        open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
        subprocess.check_call(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst,
                               "-i", a.audio, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                               "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2",
                               "-t", str(tl["audio"]["duration"]), "-movflags", "+faststart", a.out])
    print("wrote", a.out)

if __name__ == "__main__":
    main()
