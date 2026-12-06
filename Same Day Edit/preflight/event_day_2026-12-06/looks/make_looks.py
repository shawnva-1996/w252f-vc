"""Grade comparison: 3 real frames x (ungraded, Warm Pasko Gold, Clean Natural, Film Nostalgia)."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.expanduser('~/Desktop/Tools/w252f-vc/repo/Same Day Edit/engine'))
from sde.hdrlut import hdr_filter

OUT = os.path.dirname(os.path.abspath(__file__)); J = os.path.expanduser('~/SDE/job/originals')
FONT = os.path.expanduser('~/Desktop/Tools/w252f-vc/_prelude_local/k3d/fonts/Poppins-ExtraBold.ttf')
LUTS = os.path.expanduser('~/SDE/luts')
FRAMES = [('iPhone HDR · Kuratsa Pantomina', '2293701f', 60.0, True),
          ('Sony ZV-E10 · Dayang Dayang', '90d05404', 60.0, False),
          ('Sony ZV-E10 · Candlelight', 'de0f39bb', 20.0, False)]
# per-camera normalisation (shot-match step), then the creative look
NORM = {True: 'eq=saturation=0.92:contrast=0.98,colorbalance=rm=0.015:bm=-0.01',
        False: 'hqdn3d=1.5:1.5:3:3,colorbalance=rs=-0.02:rm=-0.025:bm=0.015:bh=0.02'}
LOOKS = [('Ungraded (as screened)', None),
         ('Warm Pasko Gold', "colorbalance=rs=0.02:bs=-0.04:rm=0.035:gm=0.01:bm=-0.035:rh=0.05:gh=0.025:bh=-0.05,"
                             "curves=all='0/0 0.25/0.22 0.5/0.52 0.75/0.79 1/0.98',eq=saturation=1.08,vignette=PI/5"),
         ('Clean Natural', "eq=contrast=1.03:saturation=1.0,curves=all='0/0 0.5/0.51 1/1'"),
         ('Film Nostalgia', "curves=all='0/0.06 0.3/0.3 0.7/0.72 1/0.94',eq=saturation=0.82,"
                            "colorbalance=rs=0.03:bs=0.02:rh=0.03:bh=-0.03,vignette=PI/4.5")]
CW, CH = 420, 236


def src(prefix):
    return os.path.join(J, next(f for f in os.listdir(J) if f.startswith(prefix)))


def frame(prefix, t, hdr, look):
    vf = []
    if hdr:
        vf.append(hdr_filter('arib-std-b67', LUTS, fps=30, max_side=1920))
    vf.append(f'scale={CW*2}:{CH*2}:force_original_aspect_ratio=increase,crop={CW*2}:{CH*2},format=yuv420p')
    if look:
        vf += [NORM[hdr], look]
        if 'Gold' in look or 'curves=all=\'0/0.06' in look:
            pass
    out = os.path.join(OUT, 'tmp.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', src(prefix), '-frames:v', '1', '-vf', ','.join(vf), out], check=True)
    return Image.open(out).convert('RGB').resize((CW, CH), Image.LANCZOS)


f_lab = ImageFont.truetype(FONT, 15); f_head = ImageFont.truetype(FONT, 17)
LW, TOP, GAP = 190, 40, 6
grid = Image.new('RGB', (LW + len(LOOKS) * (CW + GAP), TOP + len(FRAMES) * (CH + GAP)), (18, 20, 42))
d = ImageDraw.Draw(grid)
for j, (name, _) in enumerate(LOOKS):
    d.text((LW + j * (CW + GAP) + 8, 10), name, font=f_head, fill=(231, 183, 90) if 'Gold' in name else (236, 234, 245))
for i, (label, prefix, t, hdr) in enumerate(FRAMES):
    y = TOP + i * (CH + GAP)
    for k, line in enumerate(label.split(' · ')):
        d.text((10, y + CH // 2 - 18 + k * 22), line, font=f_lab, fill=(236, 234, 245))
    for j, (_, look) in enumerate(LOOKS):
        grid.paste(frame(prefix, t, hdr, look), (LW + j * (CW + GAP), y))
grid.save(os.path.join(OUT, 'looks_grid.jpg'), quality=90)
print('ok', grid.size)
