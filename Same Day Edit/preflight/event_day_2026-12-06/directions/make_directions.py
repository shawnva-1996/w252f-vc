"""Three visual direction boards for SDE v2, built from real event frames (no rendering of the edit itself)."""
import json, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
sys.path.insert(0, os.path.expanduser('~/Desktop/Tools/w252f-vc/repo/Same Day Edit/engine'))
from sde.hdrlut import hdr_filter

OUT = os.path.dirname(os.path.abspath(__file__)); J = os.path.expanduser('~/SDE/job')
K3D = os.path.expanduser('~/Desktop/Tools/w252f-vc/_prelude_local/k3d/fonts')
SUP = '/System/Library/Fonts/Supplemental'
ANTON, POP, GEO_I = f'{K3D}/Anton-Regular.ttf', f'{K3D}/Poppins-ExtraBold.ttf', f'{SUP}/Georgia Italic.ttf'
MAN = json.load(open(f'{J}/manifest.json'))['media']
GOLD, WHITE, INK = (240, 190, 90), (255, 255, 255), (18, 20, 42)
FW, FH = 640, 360
WARM = ("colorbalance=rs=0.02:bs=-0.04:rm=0.035:gm=0.01:bm=-0.035:rh=0.05:gh=0.025:bh=-0.05,"
        "curves=all='0/0 0.25/0.22 0.5/0.52 0.75/0.79 1/0.98',eq=saturation=1.08,vignette=PI/5")
POPG = WARM.replace('saturation=1.08', 'saturation=1.25:contrast=1.06')
FILM = ("curves=all='0/0.06 0.3/0.3 0.7/0.72 1/0.94',eq=saturation=0.82,colorbalance=rs=0.03:bs=0.02:rh=0.03:bh=-0.03,"
        "vignette=PI/4.5,noise=alls=7:allf=t")
SHOTS = {'open': ('9b6793fe', 0), 'perf': ('90d05404', 60), 'perf2': ('c5df169c', 4), 'bridge': ('de0f39bb', 20), 'final': ('872b34cf', 10)}


def f(path, size): return ImageFont.truetype(path, size)


def grab(key, grade, w=FW, h=FH):
    pre, t = SHOTS[key]; mid = next(k for k in MAN if k.startswith(pre)); e = MAN[mid]
    vf = [hdr_filter(e.get('color_transfer') or 'arib-std-b67', f'{os.path.expanduser("~/SDE/luts")}', fps=30, max_side=1920)] if e.get('hdr') else []
    vf += [f'scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},format=yuv420p', grade]
    out = f'{OUT}/g_{key}_{abs(hash(grade)) % 9999}_{w}.png'
    args = ['ffmpeg', '-v', 'error', '-y'] + (['-ss', str(t)] if e['kind'] == 'video' else []) + ['-i', f"{J}/{e['file']}", '-frames:v', '1', '-vf', ','.join(vf), out]
    subprocess.run(args, check=True)
    return Image.open(out).convert('RGB')


def shadow_text(im, xy, text, font, fill, anchor='la', blur=5, spacing=0):
    lay = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    d.text(xy, text, font=font, fill=fill + (255,), anchor=anchor)
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0)); sh.putalpha(lay.split()[3].point(lambda v: int(v * .75)).filter(ImageFilter.GaussianBlur(blur)))
    base = im.convert('RGBA'); base.alpha_composite(sh, (0, 2)); base.alpha_composite(lay); return base.convert('RGB')


def spaced(s, n=2): return (' ' * (n - 1)).join(s) if n > 1 else s


# ---------- A: Parol Cinema ----------
def cinema(key):
    im = grab(key, WARM); d = ImageDraw.Draw(im); bar = 46
    d.rectangle([0, 0, FW, bar], fill=(0, 0, 0)); d.rectangle([0, FH - bar, FW, FH], fill=(0, 0, 0))
    if key == 'open':
        im = shadow_text(im, (FW / 2, 150), 'PASKONG PINOY', f(ANTON, 54), GOLD, 'mm')
        im = shadow_text(im, (FW / 2, 205), spaced('REMIX', 2), f(ANTON, 26), WHITE, 'mm')
        d = ImageDraw.Draw(im); d.line([FW / 2 - 90, 232, FW / 2 + 90, 232], fill=GOLD, width=2)
        d.text((FW / 2, FH - bar / 2), '6 DECEMBER 2026', font=f(POP, 13), fill=(220, 215, 200), anchor='mm')
    elif key == 'perf':
        im = shadow_text(im, (40, 120), 'GROUP LOVE', f(ANTON, 50), GOLD)
        im = shadow_text(im, (42, 182), 'Dayang Dayang', f(GEO_I, 22), WHITE)
        d = ImageDraw.Draw(im); d.line([42, 178, 200, 178], fill=GOLD, width=2)
        d.text((FW / 2, FH - bar / 2), 'Ha-ha-iba-ibang kuwento, iisang samahan.', font=f(POP, 14), fill=GOLD, anchor='mm')
    elif key == 'bridge':
        d.text((FW / 2, FH - bar / 2), 'Sa bawat kandila, may liwanag na dala,', font=f(GEO_I, 16), fill=(235, 225, 200), anchor='mm')
    else:
        im = shadow_text(im, (FW / 2, FH / 2), 'IISANG PASKO, IISANG PAMILYA', f(ANTON, 34), GOLD, 'mm')
    return im


# ---------- B: Fiesta Pop ----------
def fiesta(key):
    if key == 'perf':  # split screen, two angles
        a, b = grab('perf', POPG, FW // 2, FH), grab('perf2', POPG, FW // 2, FH)
        im = Image.new('RGB', (FW, FH)); im.paste(a, (0, 0)); im.paste(b, (FW // 2, 0))
        d = ImageDraw.Draw(im); d.rectangle([FW // 2 - 3, 0, FW // 2 + 3, FH], fill=GOLD)
        tag = Image.new('RGBA', (300, 70), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
        td.rounded_rectangle([0, 0, 299, 69], 14, fill=(178, 52, 40, 235)); td.text((150, 22), 'GROUP LOVE', font=f(POP, 24), fill=WHITE + (255,), anchor='mm')
        td.text((150, 50), 'Dayang Dayang', font=f(POP, 15), fill=GOLD + (255,), anchor='mm')
        tag = tag.rotate(6, expand=True, resample=Image.BICUBIC); im = im.convert('RGBA'); im.alpha_composite(tag, (22, 24)); im = im.convert('RGB')
        for w, xy, s, c, ang in (('iisang', (360, 205), 44, GOLD, -8), ('samahan!', (400, 262), 34, WHITE, 5), ('kuwento,', (70, 285), 34, WHITE, 4)):
            lay = Image.new('RGBA', (400, 90), (0, 0, 0, 0)); ImageDraw.Draw(lay).text((10, 10), w, font=f(POP, s), fill=c + (255,))
            lay = lay.rotate(ang, expand=True, resample=Image.BICUBIC); sh = Image.new('RGBA', lay.size, (0, 0, 0, 0)); sh.putalpha(lay.split()[3].filter(ImageFilter.GaussianBlur(4)))
            im = im.convert('RGBA'); im.alpha_composite(sh, (xy[0] - 10, xy[1] - 6)); im.alpha_composite(lay, (xy[0] - 12, xy[1] - 10)); im = im.convert('RGB')
        return im
    im = grab(key, POPG); d = ImageDraw.Draw(im)
    if key == 'open':
        for i, c in enumerate([(178, 52, 40), GOLD, (40, 120, 140), GOLD, (178, 52, 40)]):
            d.rectangle([i * FW // 5, FH - 16, (i + 1) * FW // 5, FH], fill=c)
        im = shadow_text(im, (FW / 2, 140), 'PASKONG', f(POP, 58), WHITE, 'mm'); im = shadow_text(im, (FW / 2, 200), 'PINOY REMIX!', f(POP, 46), GOLD, 'mm')
    elif key == 'bridge':
        im = shadow_text(im, (FW / 2, FH - 50), 'Sa bawat kandila, may liwanag na dala,', f(POP, 20), (250, 240, 215), 'mm')
    else:
        im = shadow_text(im, (FW / 2, 70), 'SAMA-SAMA!', f(POP, 54), GOLD, 'mm')
    return im


# ---------- C: Memory Reel ----------
def memory(key):
    bg = Image.new('RGB', (FW, FH), (36, 30, 28)); d = ImageDraw.Draw(bg)
    random.seed(key); ang = random.uniform(-3.5, 3.5)
    ph = grab(key, FILM, 470, 264); ph = ImageOps.expand(ph, border=14, fill=(245, 240, 230))
    ph = ImageOps.expand(ph, border=(0, 0, 0, 34), fill=(245, 240, 230))
    cap = {'open': 'Suntec City · 11:28 AM', 'perf': 'Group Love, Dayang Dayang · 3:58 PM', 'bridge': 'Candlelight · 2:55 PM', 'final': 'Iisang pamilya · 4:27 PM'}[key]
    ImageDraw.Draw(ph).text((22, ph.height - 28), cap, font=f(GEO_I, 17), fill=(70, 60, 55))
    ph = ph.convert('RGBA').rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', ph.size, (0, 0, 0, 0)); sh.putalpha(ph.split()[3].point(lambda v: int(v * .55)).filter(ImageFilter.GaussianBlur(9)))
    out = bg.convert('RGBA'); x, y = (FW - ph.width) // 2, (FH - ph.height) // 2 - 6
    out.alpha_composite(sh, (x + 6, y + 8)); out.alpha_composite(ph, (x, y)); out = out.convert('RGB')
    if key == 'perf':
        out = shadow_text(out, (FW / 2, 14), 'Ha-ha-iba-ibang kuwento, iisang samahan.', f(GEO_I, 15), (240, 225, 190), 'mt')
    return out


DIRS = [('A', 'Parol Cinema', cinema, 'Cinematic and reverent',
         ['2.39:1 letterbox; lyrics sit in the bottom bar', 'Warm Pasko Gold grade; slow light-wash dissolves', 'Anton titles with a gold rule; beat cuts only on the Budots']),
        ('B', 'Fiesta Pop', fiesta, 'Energetic and colourful',
         ['Full frame, punchier gold grade', 'Split screens of two camera angles; sticker-style team cards', 'Kinetic lyrics on the Budots and rap; the bridge stays calm']),
        ('C', 'Memory Reel', memory, 'Nostalgic and documentary',
         ['Shots framed as tilted photo prints on a warm dark ground', 'Film Nostalgia grade with grain; gentle crossfades', 'Handwritten-feel captions with time stamps; calm lyrics'])]

for code, name, fn, mood, notes in DIRS:
    board = Image.new('RGB', (1300, 130 + 2 * FH + 20), INK); d = ImageDraw.Draw(board)
    d.text((20, 16), f'{code}. {name.upper()}', font=f(ANTON, 44), fill=GOLD)
    d.text((22, 74), mood, font=f(GEO_I, 20), fill=(236, 234, 245))
    d.text((470, 26), '\n'.join('· ' + n for n in notes), font=f(POP, 15), fill=(200, 198, 220), spacing=7)
    for i, key in enumerate(['open', 'perf', 'bridge', 'final']):
        board.paste(fn(key), (10 + (i % 2) * (FW + 10), 120 + (i // 2) * (FH + 10)))
    board.save(f'{OUT}/direction_{code}.jpg', quality=88); print('board', code)
