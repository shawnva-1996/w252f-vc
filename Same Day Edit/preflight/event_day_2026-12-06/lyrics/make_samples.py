"""Render 3 lyric-style samples (rap line over a performance, bridge line over candlelight) with the C2 song."""
import os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = os.path.dirname(os.path.abspath(__file__))
J = os.path.expanduser('~/SDE/job/originals')
SONG = os.path.expanduser('~/SDE/private/C2_vizaudio_recording.m4a')
FONT = os.path.expanduser('~/Desktop/Tools/w252f-vc/_prelude_local/k3d/fonts/Poppins-ExtraBold.ttf')
W, H, FPS, SIZE = 1280, 720, 30, 46
GOLD, WHITE = (240, 190, 90), (255, 255, 255)
font = ImageFont.truetype(FONT, SIZE)

SEGS = [  # (line, start, end, kind, bg media prefix, bg in-point, key words)
    ("Ha-ha-iba-ibang kuwento, iisang samahan.", 96.9, 100.1, 'rap', '5ffdccd1', 20.0, {'iisang', 'samahan.'}),
    ("Sa bawat kandila, may liwanag na dala,", 121.5, 126.0, 'bridge', 'de0f39bb', 8.0, {'kandila,', 'liwanag'}),
]
PAD = 0.4


def syl(w):
    return max(1, len(re.findall(r'[aeiouAEIOU]+', w)))


def word_times(words, a, b):
    tot = sum(syl(w) for w in words); t = a; out = []
    for w in words:
        d = (b - a) * syl(w) / tot; out.append((t, t + d)); t += d
    return out


def ease(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


def lerp(c1, c2, k):
    return tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3))


def draw_frame(style, words, times, kind, keys, t):
    """t: seconds relative to the song; returns RGBA frame."""
    txt = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(txt)
    space = d.textlength(' ', font=font)
    widths = [d.textlength(w, font=font) for w in words]
    total = sum(widths) + space * (len(words) - 1)
    x0, y = (W - total) / 2, int(H * 0.80) - SIZE
    a, b = times[0][0], times[-1][1]
    line_alpha = ease((t - (a - 0.35)) / 0.35) * (1 - ease((t - (b + 0.15)) / 0.35))
    x = x0
    for w, wd, (wa, wb) in zip(words, widths, times):
        col, alpha, scale = WHITE, line_alpha, 1.0
        if style == 'karaoke':
            if kind == 'bridge':  # soft fade, whole line warms to gold, no wipe
                col = lerp(WHITE, GOLD, ease((t - a) / (b - a)) * 0.85)
            else:
                k = (t - wa) / max(0.01, wb - wa)
                if k >= 1: col = GOLD
                elif k > 0:  # partial wipe: draw white then gold clipped
                    d.text((x, y), w, font=font, fill=WHITE + (int(255 * alpha),))
                    clip = Image.new('RGBA', (W, H), (0, 0, 0, 0)); cd = ImageDraw.Draw(clip)
                    cd.text((x, y), w, font=font, fill=GOLD + (int(255 * alpha),))
                    mask = Image.new('L', (W, H), 0); ImageDraw.Draw(mask).rectangle([x, 0, x + wd * k, H], fill=255)
                    txt.paste(clip, (0, 0), Image.composite(clip, Image.new('RGBA', (W, H)), mask).split()[3])
                    x += wd + space; continue
        elif style == 'calm':
            col = GOLD if w in keys else WHITE
        elif style == 'pop':
            k = (t - wa) / 0.18
            if t < wa: alpha = 0
            elif kind == 'bridge':
                alpha = line_alpha * ease((t - wa) / 0.45); col = lerp(WHITE, GOLD, ease((t - wa) / 0.9))
            else:
                alpha = line_alpha; scale = 1.0 + 0.28 * (1 - ease(k)); col = lerp(WHITE, GOLD, ease((t - wa) / 0.35))
        if alpha <= 0.01:
            x += wd + space; continue
        if scale != 1.0:
            f2 = ImageFont.truetype(FONT, int(SIZE * scale)); w2 = d.textlength(w, font=f2)
            d.text((x + (wd - w2) / 2, y - (SIZE * scale - SIZE) / 2), w, font=f2, fill=col + (int(255 * alpha),))
        else:
            d.text((x, y), w, font=font, fill=col + (int(255 * alpha),))
        x += wd + space
    shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    shadow.putalpha(txt.split()[3].point(lambda v: int(v * 0.75)).filter(ImageFilter.GaussianBlur(6)))
    out = Image.new('RGBA', (W, H), (0, 0, 0, 0)); out.alpha_composite(shadow, (0, 3)); out.alpha_composite(txt)
    return out


def bg_file(prefix):
    return os.path.join(J, next(f for f in os.listdir(J) if f.startswith(prefix)))


def render(style):
    parts = []
    for i, (line, a, b, kind, bgp, bgin, keys) in enumerate(SEGS):
        words = line.split(); times = word_times(words, a, b)
        dur = (b - a) + 2 * PAD; fdir = os.path.join(OUT, f'f_{style}_{i}'); os.makedirs(fdir, exist_ok=True)
        for n in range(int(dur * FPS)):
            draw_frame(style, words, times, kind, keys, a - PAD + n / FPS).save(os.path.join(fdir, f'{n:04d}.png'))
        seg = os.path.join(OUT, f'seg_{style}_{i}.mp4')
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(bgin), '-t', str(dur), '-i', bg_file(bgp),
                        '-framerate', str(FPS), '-i', os.path.join(fdir, '%04d.png'),
                        '-ss', str(a - PAD), '-t', str(dur), '-i', SONG,
                        '-filter_complex', f'[0:v]scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS},setsar=1,format=yuv420p[bg];[bg][1:v]overlay=0:0:format=auto,format=yuv420p[v]',
                        '-map', '[v]', '-map', '2:a', '-c:v', 'libx264', '-crf', '22', '-preset', 'veryfast', '-c:a', 'aac', '-b:a', '160k',
                        '-shortest', seg], check=True)
        parts.append(seg)
    lst = os.path.join(OUT, f'list_{style}.txt'); open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    final = os.path.join(OUT, f'lyric_sample_{style}.mp4')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', '-movflags', '+faststart', final], check=True)
    print(style, os.path.getsize(final) // 1000, 'KB')


if __name__ == '__main__':
    for s in sys.argv[1:] or ['karaoke', 'calm', 'pop']:
        render(s)
