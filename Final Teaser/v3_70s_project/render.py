#!/usr/bin/env python3
"""Paskong Pinoy Remix - Final Teaser V3, 70 s director review renderer.

Editable project: every cut, still, caption, label, dissolve and grade value lives in edl.json.
Media is NOT in git (public repo). Put the Drive sources in $SRC_DIR with the file names in edl.json.

  SRC_DIR=/path/to/sources FONT_DIR=/path/to/fonts python3 render.py edl.json picture.mp4
  python3 mix.py ...            # builds the audio
  ffmpeg -i picture.mp4 -i mix.wav -c:v copy -c:a aac -b:a 256k -ar 48000 -shortest out.mp4

Picture only: 1080x1920, 30 fps, H.264 CRF 17. Sources are 512x908 / 478x850 and are UPSCALED
(Lanczos + light sharpening). That does not create native 1080p detail.
"""
import json, os, subprocess, sys, math
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

EDL = json.load(open(sys.argv[1]))
OUT = sys.argv[2]
SRC = os.environ.get("SRC_DIR", ".")
FONTS = os.environ.get("FONT_DIR", ".")
W, H, FPS = EDL["width"], EDL["height"], EDL["fps"]
NF = int(round(EDL["duration"] * FPS))
G = EDL["grade"]
ONLY = os.environ.get("ONLY_RANGE")  # e.g. "1500,2100" for quick proofs

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

# ---------------------------------------------------------------- sources
def vf_chain(shot):
    f = []
    if shot.get("archive"):
        # the draft burned a low-res label into the top 76 px; crop it away, we redraw it crisp
        f.append("crop=iw:ih-76:0:76")
    z = shot.get("zoom", 1.0)
    f += [f"scale={int(W*z)}:{int(H*z)}:force_original_aspect_ratio=increase:flags=lanczos", f"crop={W}:{H}",
          "unsharp=5:5:0.55:5:5:0.0",
          f"eq=contrast={G['contrast']}:saturation={G['saturation']}",
          f"colorbalance=rs={G['warmth']/2}:bs={-G['warmth']/2}:rm={G['warmth']}:bm={-G['warmth']}:rh={G['warmth']/2}:bh={-G['warmth']/3}"]
    return ",".join(f)

def read_video(shot, t0, nframes):
    """nframes frames at 30 fps starting at source time t0 (clamped; held at the ends)."""
    meta = EDL["sources"][shot["src"]]
    path = os.path.join(SRC, meta["file"])
    start = max(0.0, t0)
    lead = int(round((start - t0) * FPS))
    fpsconv = "fps=30" if shot["src"] == "master" else "framerate=fps=30:interp_start=0:interp_end=255:scene=100"
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{start:.4f}", "-i", path, "-frames:v", str(nframes - lead + 2),
           "-vf", fpsconv + "," + vf_chain(shot), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    frames = [fr[0]] * lead + list(fr[: nframes - lead])
    while len(frames) < nframes:
        frames.append(frames[-1])
    return frames

_still_cache = {}
def still_frame(shot, k, n):
    if shot["src"] not in _still_cache:
        im = Image.open(os.path.join(SRC, EDL["sources"][shot["src"]]["file"])).convert("RGB")
        s = max(W / im.width, H / im.height) * 2  # 2x working size for clean push-ins
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        _still_cache[shot["src"]] = im
    im = _still_cache[shot["src"]]
    z0, z1 = shot.get("push", [1, 1])
    p = k / max(1, n - 1)
    p = p * p * (3 - 2 * p)  # ease
    z = z0 + (z1 - z0) * p
    # im is at least 2W x 2H (cover); crop a 2W/z x 2H/z window from the centre
    cw, ch = min(W * 2 / z, im.width), min(H * 2 / z, im.height)
    x0, y0 = (im.width - cw) / 2, (im.height - ch) / 2
    fr = im.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + cw, y0 + ch))
    return np.asarray(fr)

# ---------------------------------------------------------------- timeline
shots = EDL["shots"]
for i, s in enumerate(shots):
    s["af"] = int(round(s["at"] * FPS))
    end = shots[i + 1]["at"] if i + 1 < len(shots) else EDL["duration"]
    s["bf"] = int(round(end * FPS))
dis = {}
for k, n in EDL.get("dissolve_frames", {}).items():
    a, b = k.split(">")
    dis[b] = n
HANDLE = 8

def shot_frames(i):
    """frames for shot i covering [af - HANDLE, bf + HANDLE)"""
    s = shots[i]
    n = s["bf"] - s["af"] + 2 * HANDLE
    if s.get("still"):
        core = s["bf"] - s["af"]
        return [still_frame(s, min(max(k - HANDLE, 0), core - 1), core) for k in range(n)]
    # handles are HELD first/last frames: reading past in/out would pull the draft's neighbouring shots
    core = read_video(s, s["in"], s["bf"] - s["af"])
    return [core[0]] * HANDLE + core + [core[-1]] * HANDLE

# ---------------------------------------------------------------- overlays
def caption_layers():
    """Pre-render each caption phrase word by word; returns list of dicts with word sprites."""
    out = []
    f_main = font("Poppins-ExtraBold.ttf", 64)
    for c in EDL["captions"]:
        lines = [l.strip() for l in c["text"].split("|")]
        words = []
        for li, line in enumerate(lines):
            for w in line.split():
                gold = w.startswith("*") or w.endswith("*") or any(x in w for x in ("Paskong", "Pinoy", "Remix"))
                words.append((li, w.strip("*"), gold))
        # timing: syllable-weighted spread over the first 75% of the window
        dur = (c["to"] - c["from"]) * 0.78
        wts = [max(1, sum(ch in "aeiouAEIOU" for ch in w)) for _, w, _ in words]
        acc, starts = 0, []
        for wt in wts:
            starts.append(c["from"] + dur * acc / sum(wts)); acc += wt
        # layout
        sprites = []
        line_w = {}
        for li, w, g in words:
            line_w[li] = line_w.get(li, 0) + f_main.getlength(w + " ")
        x_cur = {li: (W - line_w[li] + f_main.getlength(" ")) / 2 for li in line_w}
        nlines = len(lines)
        y_base = 1365 - (nlines - 1) * 46
        for (li, w, g), st in zip(words, starts):
            tw = f_main.getlength(w)
            pad = 30
            img = Image.new("RGBA", (int(tw) + 2 * pad, 120), (0, 0, 0, 0))
            d = ImageDraw.Draw(img)
            fill = (255, 214, 102) if g else (255, 252, 244)
            d.text((pad, 60), w, font=f_main, anchor="lm", fill=fill, stroke_width=7, stroke_fill=(70, 12, 18))
            sh = Image.new("RGBA", img.size, (0, 0, 0, 0))
            ImageDraw.Draw(sh).text((pad + 4, 66), w, font=f_main, anchor="lm", fill=(0, 0, 0, 150), stroke_width=7, stroke_fill=(0, 0, 0, 150))
            sh = sh.filter(ImageFilter.GaussianBlur(6))
            img = Image.alpha_composite(sh, img)
            cx = x_cur[li] + tw / 2
            cy = y_base + li * 92
            sprites.append({"img": img, "cx": cx, "cy": cy, "t": st})
            x_cur[li] += f_main.getlength(w + " ")
        out.append({"from": c["from"], "to": c["to"], "sprites": sprites})
    return out

def label_sprite(text):
    f = font("Poppins-ExtraBold.ttf", 40)
    tw = f.getlength(text)
    img = Image.new("RGBA", (int(tw) + 110, 96), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((8, 10, img.width - 8, 86), radius=38, fill=(120, 14, 24, 215), outline=(255, 214, 102, 255), width=4)
    d.text((img.width / 2, 49), text, font=f, anchor="mm", fill=(255, 236, 180))
    return img

CAPS = caption_layers()
LABELS = [(l, label_sprite(l["text"])) for l in EDL.get("labels", [])]

def pop_scale(dt):
    """0.6 -> 1.12 -> 1 over 0.30 s"""
    if dt <= 0: return None
    if dt >= 0.30: return 1.0
    p = dt / 0.30
    if p < 0.6: return 0.6 + (1.12 - 0.6) * (p / 0.6)
    return 1.12 - 0.12 * ((p - 0.6) / 0.4)

def overlay(frame, t):
    im = Image.fromarray(frame).convert("RGBA")
    for c in CAPS:
        if not (c["from"] - 0.05 <= t <= c["to"] + 0.25):
            continue
        fade_out = 1.0 if t <= c["to"] else max(0.0, 1 - (t - c["to"]) / 0.25)
        for sp in c["sprites"]:
            s = pop_scale(t - sp["t"])
            if s is None: continue
            a = min(1.0, (t - sp["t"]) / 0.12) * fade_out
            spr = sp["img"]
            if abs(s - 1) > 1e-3:
                spr = spr.resize((max(1, int(spr.width * s)), max(1, int(spr.height * s))), Image.BICUBIC)
            if a < 1:
                al = spr.getchannel("A").point(lambda v: int(v * a)); spr = spr.copy(); spr.putalpha(al)
            im.alpha_composite(spr, (int(sp["cx"] - spr.width / 2), int(sp["cy"] - spr.height / 2)))
    for l, spr in LABELS:
        if l["from"] <= t < l["to"]:
            dt = min(t - l["from"], l["to"] - t)
            a = min(1.0, dt / 0.2)
            s = spr
            if a < 1:
                s = spr.copy(); s.putalpha(spr.getchannel("A").point(lambda v: int(v * a)))
            im.alpha_composite(s, (int((W - s.width) / 2), 210))
    return np.asarray(im.convert("RGB"))

def bloom_grain(fr, fi):
    f = fr.astype(np.float32)
    if G.get("bloom"):
        small = Image.fromarray(fr).resize((W // 8, H // 8), Image.BILINEAR)
        hi = np.asarray(small).astype(np.float32)
        hi = np.clip(hi - 170, 0, 255) * 1.6
        bl = Image.fromarray(hi.astype(np.uint8)).filter(ImageFilter.GaussianBlur(6)).resize((W, H), Image.BILINEAR)
        b = np.asarray(bl).astype(np.float32) * np.array([1.0, 0.86, 0.62])
        f = 255 - (255 - f) * (255 - b * G["bloom"] * 2.2) / 255  # screen
    if G.get("grain"):
        rng = np.random.default_rng(fi)
        n = rng.normal(0, G["grain"], (H // 2, W // 2, 1)).astype(np.float32)
        f += np.repeat(np.repeat(n, 2, 0), 2, 1)
    return np.clip(f, 0, 255).astype(np.uint8)

def flash(fr, k, n=10):
    """warm parol light flash on a reveal: peaks at k=0, gone by n frames"""
    if k >= n: return fr
    a = (1 - k / n) ** 2 * 0.85
    yy, xx = np.mgrid[0:H:8, 0:W:8]
    r = np.sqrt(((xx - W * 0.5) / W) ** 2 + ((yy - H * 0.38) / H) ** 2)
    m = np.clip(1.2 - r * 1.6, 0, 1)
    m = np.asarray(Image.fromarray((m * 255).astype(np.uint8)).resize((W, H), Image.BILINEAR)).astype(np.float32)[..., None] / 255
    col = np.array([255, 226, 160], np.float32)
    f = fr.astype(np.float32)
    return np.clip(f + (col - f) * m * a, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- render
def main():
    lo, hi = (0, NF)
    if ONLY:
        lo, hi = map(int, ONLY.split(","))
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                            "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
                            "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    cache = {}
    def get(i):
        if i not in cache:
            for k in list(cache):
                if k < i - 1: del cache[k]
            cache[i] = shot_frames(i)
        return cache[i]
    for fi in range(lo, hi):
        t = fi / FPS
        i = max(j for j, s in enumerate(shots) if s["af"] <= fi)
        s = shots[i]
        fr = get(i)[fi - s["af"] + HANDLE]
        # dissolve into this shot (centred on the cut)
        n = dis.get(s["id"], 0)
        if n and fi - s["af"] < n // 2 and i > 0:
            k = fi - s["af"] + n // 2
            a = (k + 0.5) / n
            prev = get(i - 1)[fi - shots[i - 1]["af"] + HANDLE]
            fr = (prev.astype(np.float32) * (1 - a) + fr.astype(np.float32) * a).astype(np.uint8)
        if i + 1 < len(shots):
            nx = shots[i + 1]; n2 = dis.get(nx["id"], 0)
            if n2 and nx["af"] - fi <= n2 // 2:
                k = n2 // 2 - (nx["af"] - fi)
                a = (k + 0.5) / n2
                nfr = get(i + 1)[fi - nx["af"] + HANDLE]
                fr = (fr.astype(np.float32) * (1 - a) + nfr.astype(np.float32) * a).astype(np.uint8)
        if s.get("flash_in"):
            fr = flash(fr, fi - s["af"])
        fr = bloom_grain(fr, fi)
        fr = overlay(fr, t)
        if s.get("fade_out"):
            rem = (NF - fi) / FPS
            if rem < s["fade_out"]:
                fr = (fr.astype(np.float32) * max(0.0, (rem - 1 / FPS) / s["fade_out"])).astype(np.uint8)
        enc.stdin.write(fr.tobytes())
        if fi % 150 == 0:
            print(f"frame {fi}/{NF}", flush=True)
    enc.stdin.close(); enc.wait()

if __name__ == "__main__":
    main()
