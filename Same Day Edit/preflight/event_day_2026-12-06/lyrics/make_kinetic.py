"""Kinetic lyric samples: Scattered Collage, Beat Bounce, Stacked Type Wall. Rap line moves; bridge line stays calm."""
import json, math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_samples as base  # reuse SEGS, word_times, ease, lerp, bg_file, constants

OUT = base.OUT; W, H, FPS = base.W, base.H, base.FPS; GOLD, WHITE = base.GOLD, base.WHITE
MAP = json.load(open(os.path.expanduser('~/Desktop/Tools/w252f-vc/repo/Same Day Edit/engine/music_maps/c2_iisang_pasko.json')))
BEATS = MAP['beats_s']
FONTS = {}


def F(sz):
    sz = int(sz)
    if sz not in FONTS: FONTS[sz] = ImageFont.truetype(base.FONT, sz)
    return FONTS[sz]


def word_img(w, size, col, alpha, angle=0):
    f = F(size); d = ImageDraw.Draw(Image.new('RGBA', (1, 1)))
    bw, bh = int(d.textlength(w, font=f)) + 24, int(size * 1.45)
    im = Image.new('RGBA', (bw, bh), (0, 0, 0, 0)); ImageDraw.Draw(im).text((12, 4), w, font=f, fill=col + (int(255 * alpha),))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(im.split()[3].point(lambda v: int(v * 0.7)).filter(ImageFilter.GaussianBlur(5)))
    out = Image.new('RGBA', im.size, (0, 0, 0, 0)); out.alpha_composite(sh, (0, 3)); out.alpha_composite(im)
    return out.rotate(angle, resample=Image.BICUBIC, expand=True) if angle else out


def paste_c(frame, im, cx, cy):  # keep every word fully inside the frame
    x = min(max(10, int(cx - im.width / 2)), W - im.width - 10); y = min(max(10, int(cy - im.height / 2)), H - im.height - 10)
    frame.alpha_composite(im, (x, y))


def calm(frame, words, times, keys, t):  # bridge: centred line, gentle fade
    a, b = times[0][0], times[-1][1]
    al = base.ease((t - (a - 0.4)) / 0.5) * (1 - base.ease((t - (b + 0.1)) / 0.5))
    if al > 0.01:
        paste_c(frame, word_img(' '.join(words), 44, base.lerp(WHITE, GOLD, base.ease((t - a) / (b - a)) * 0.8), al), W / 2, H * 0.80)


def collage(frame, words, times, t, rng):
    a, b = times[0][0], times[-1][1]
    out_k = base.ease((t - (b + 0.05)) / 0.3)
    slots = [(0.22, 0.16), (0.70, 0.13), (0.15, 0.80), (0.50, 0.88), (0.84, 0.78), (0.82, 0.30), (0.30, 0.30)]
    for i, (w, (wa, wb)) in enumerate(zip(words, times)):
        if t < wa: continue
        k = base.ease((t - wa) / 0.16)
        sx, sy = slots[i % len(slots)]; size = rng[i][0]; ang = rng[i][1]
        col = GOLD if i % 2 else WHITE
        paste_c(frame, word_img(w, size * (1.5 - 0.5 * k), col, k * (1 - out_k), ang), sx * W, sy * H - 40 * out_k)


def bounce(frame, words, times, t):
    a, b = times[0][0], times[-1][1]
    out_k = base.ease((t - (b + 0.05)) / 0.3)
    widths = [ImageDraw.Draw(Image.new('RGBA', (1, 1))).textlength(w, font=F(54)) + 18 for w in words]
    x = (W - sum(widths)) / 2
    last_beat = max([bt for bt in BEATS if bt <= t] or [0])
    hop = math.sin(min(1.0, (t - last_beat) / 0.18) * math.pi) * 14 if t - last_beat < 0.18 else 0
    for i, (w, (wa, wb), ww) in enumerate(zip(words, times, widths)):
        cx = x + ww / 2; x += ww
        if t < wa: continue
        k = min(1.0, (t - wa) / 0.35)
        drop = (1 - k) * -H * 0.5 + (math.sin(k * math.pi * 2.5) * (1 - k) * 30)  # falls in with a bounce
        col = base.lerp(WHITE, GOLD, base.ease((t - wa) / 0.4))
        paste_c(frame, word_img(w, 54, col, 1 - out_k, ((i % 3) - 1) * 4), cx, H * 0.80 + drop - hop * (1 if i % 2 else 0.6) + 60 * out_k)


def stacked(frame, words, times, t):
    a, b = times[0][0], times[-1][1]
    out_k = base.ease((t - (b + 0.05)) / 0.3)
    shown = [i for i, (wa, _) in enumerate(times) if t >= wa]
    y = H * 0.86
    for j, i in enumerate(reversed(shown)):  # newest at bottom, older pushed up
        size = 96 if i % 2 == 0 else 62
        k = base.ease((t - times[i][0]) / 0.2)
        im = word_img(words[i], size, GOLD if i % 2 == 0 else WHITE, k * (1 - out_k) * max(0.25, 1 - j * 0.12))
        frame.alpha_composite(im, (int(W * 0.05 - (1 - k) * 80), int(y - im.height)))
        y -= im.height * 0.78
        if y < 0: break


def render(style):
    parts = []
    for i, (line, a, b, kind, bgp, bgin, keys) in enumerate(base.SEGS):
        words = line.split(); times = base.word_times(words, a, b)
        r = random.Random(7); rng = [(r.choice([58, 70, 84, 96]), r.uniform(-12, 12)) for _ in words]
        dur = (b - a) + 2 * base.PAD; fdir = os.path.join(OUT, f'k_{style}_{i}'); os.makedirs(fdir, exist_ok=True)
        for n in range(int(dur * FPS)):
            t = a - base.PAD + n / FPS; fr = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            if kind == 'bridge': calm(fr, words, times, keys, t)
            elif style == 'collage': collage(fr, words, times, t, rng)
            elif style == 'bounce': bounce(fr, words, times, t)
            else: stacked(fr, words, times, t)
            fr.save(os.path.join(fdir, f'{n:04d}.png'))
        seg = os.path.join(OUT, f'kseg_{style}_{i}.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(bgin), '-t', str(dur), '-i', base.bg_file(bgp),
                        '-framerate', str(FPS), '-i', os.path.join(fdir, '%04d.png'), '-ss', str(a - base.PAD), '-t', str(dur), '-i', base.SONG,
                        '-filter_complex', f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,format=yuv420p[bg];[bg][1:v]overlay=0:0:format=auto,format=yuv420p[v]',
                        '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '22', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k', '-shortest', seg], check=True)
        parts.append(seg)
    lst = os.path.join(OUT, f'klist_{style}.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    final = os.path.join(OUT, f'lyric_kinetic_{style}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', final], check=True)
    print(style, os.path.getsize(final) // 1000, 'KB')


if __name__ == '__main__':
    for s in sys.argv[1:] or ['collage', 'bounce', 'stacked']:
        render(s)
