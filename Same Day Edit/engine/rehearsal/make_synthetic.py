"""Clearly-marked SYNTHETIC rehearsal media (no real people). Every frame says SYNTHETIC REHEARSAL.

Covers: mixed cameras/codecs (H.264 1080p30, HEVC 4K, 60 fps, vertical phone with rotation flag,
HDR HLG 10-bit), photos with EXIF rotation, a corrupt upload, a duplicate, wrong/unverified team
tags, photos-only category, missing games category, and a late batch of 10 clips.

  python3 make_synthetic.py <out_dir> [--no-games] [--quick]
Writes <out_dir>/drive_phone/, camera_V1/, camera_V2/, late/, tags.csv, rehearsal_truth.json
"""
import argparse
import json
import random
import shutil
import subprocess
from pathlib import Path

SCENES = {  # category -> (background colour, label)
    'decor_venue': ('0x3a1c08', 'DECOR / VENUE'), 'arrivals_greetings': ('0x1d3a5a', 'ARRIVALS'),
    'games': ('0x22501e', 'GAMES'), 'performance': ('0x4a0f3a', 'PERFORMANCE'),
    'audience_reaction': ('0x50401a', 'AUDIENCE'), 'food_fellowship': ('0x5a2a12', 'FELLOWSHIP'),
    'gifts_birthday': ('0x5a1222', 'GIFTS / BIRTHDAY'), 'group_photo': ('0x123a3a', 'GROUP'),
}


def ff(*args):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *args], check=True)


def _font(px):
    from PIL import ImageFont
    for f in ('/Library/Fonts/Anton-Regular.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf',
              'DejaVuSans-Bold.ttf', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
        try:
            return ImageFont.truetype(f, px)
        except Exception:
            continue
    return ImageFont.load_default()


def label_png(path, w, h, text, sub=''):
    """Text overlay as RGBA PNG (PIL), so no ffmpeg drawtext/libfreetype is needed (Homebrew ffmpeg lacks it)."""
    from PIL import Image, ImageDraw
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for txt, y, px, col in ((text, 0.10, max(28, h // 18), (255, 255, 255, 255)), (sub, 0.80, max(24, h // 22), (255, 220, 60, 255))):
        if not txt:
            continue
        f = _font(px)
        bb = d.textbbox((0, 0), txt, font=f)
        tw, th = bb[2] - bb[0], bb[3] - bb[1]
        x0, y0 = (w - tw) // 2, int(h * y)
        d.rectangle([x0 - px // 3, y0 - px // 4, x0 + tw + px // 3, y0 + th + px // 2], fill=(0, 0, 0, 128))
        d.text((x0, y0), txt, font=f, fill=col)
    im.save(path)
    return path


def hlg_post_vf(work_dir):
    """SDR BT.709 -> HLG BT.2020 10-bit for an iPhone-like HDR fixture, via the engine's own LUT maths (no zscale)."""
    import sys
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from sde.hdrlut import write_cube, sdr_to_hlg
    cube = Path(work_dir) / 'make_hlg.cube'
    if not cube.exists():
        write_cube(cube, sdr_to_hlg)
    return (f',scale=in_color_matrix=bt709:out_range=pc,format=gbrp16le,lut3d=file={cube}:interp=tetrahedral,'
            'scale=out_color_matrix=bt2020:out_range=tv,format=yuv420p10le,'
            'setparams=color_primaries=bt2020:color_trc=arib-std-b67:colorspace=bt2020nc:range=tv')


def clip(path, cat, label, dur=8, size='1920x1080', fps=30, vcodec=None, extra_in=(), extra_out=(), seed=0, audio='tone', post_vf=''):
    col, name = SCENES[cat]
    w, h = map(int, size.split('x'))
    rnd = random.Random(seed)
    lbl = label_png(Path(path).with_suffix('.label.png'), w, h, f'SYNTHETIC REHEARSAL: {name}  {label}', f'{name} / {dur}s')
    # moving "subject" box so the shot has action
    # overlay re-evaluates x per frame (drawbox does not), so the subject really moves and freeze QA stays meaningful
    bs = h // 3
    vf = (f"color=c=white@0.85:s={bs}x{bs}:r={fps}:d={dur},format=rgba[box];"
          f"[0:v][box]overlay=x='(W-{bs})/2+{w // 4}*sin(t*{0.7 + rnd.random():.3f})':y='(H-{bs})/2':shortest=1[b];"
          f"[b][1:v]overlay=0:0:shortest=1{post_vf}[v]")
    a_src = {'tone': f'sine=frequency={220 + 40 * (seed % 7)}:sample_rate=48000',
             'applause': 'anoisesrc=color=pink:amplitude=0.25:sample_rate=48000',
             'silent': None}[audio]
    cmd = ['-f', 'lavfi', '-i', f'color=c={col}:s={size}:r={fps}:d={dur}', '-loop', '1', '-framerate', str(fps), '-i', str(lbl)]
    if a_src:
        cmd += ['-f', 'lavfi', '-i', f'{a_src}:duration={dur}']
    cmd += ['-filter_complex', vf, '-map', '[v]'] + (['-map', '2:a'] if a_src else [])
    cmd += [*(vcodec or ['-c:v', 'libx264', '-preset', 'ultrafast', '-crf', '23', '-pix_fmt', 'yuv420p'])]
    cmd += (['-c:a', 'aac', '-b:a', '128k'] if a_src else ['-an']) + ['-t', str(dur)]
    ff(*extra_in, *cmd, *extra_out, str(path))
    Path(lbl).unlink(missing_ok=True)


def photo(path, cat, label, size=(4000, 3000), exif_rotate=False, seed=0):
    from PIL import Image, ImageDraw, ImageFont
    col = int(SCENES[cat][0], 16)
    rgb = ((col >> 16) & 255, (col >> 8) & 255, col & 255)
    im = Image.new('RGB', size, tuple(min(255, c + 40) for c in rgb))
    d = ImageDraw.Draw(im)
    r = random.Random(seed)
    for _ in range(6):
        x, y = r.randint(0, size[0]), r.randint(0, size[1])
        d.ellipse([x - 300, y - 300, x + 300, y + 300], fill=tuple(r.randint(60, 230) for _ in range(3)))
    try:
        f = ImageFont.truetype('DejaVuSans-Bold.ttf', size[1] // 14)
    except Exception:
        f = ImageFont.load_default()
    d.text((size[0] * 0.06, size[1] * 0.4), f'SYNTHETIC PHOTO\n{SCENES[cat][1]}\n{label}', fill=(255, 255, 255), font=f)
    if exif_rotate:  # stored sideways with Orientation=6, like a phone held upright
        im = im.rotate(90, expand=True)
        ex = im.getexif()
        ex[0x0112] = 6
        im.save(path, quality=88, exif=ex)
    else:
        im.save(path, quality=88)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('out')
    ap.add_argument('--no-games', action='store_true')
    ap.add_argument('--quick', action='store_true')
    a = ap.parse_args()
    o = Path(a.out)
    if o.exists():
        shutil.rmtree(o)
    phone, v1, v2, late = o / 'drive_phone', o / 'camera_V1', o / 'camera_V2', o / 'late'
    for d in (phone, v1, v2, late):
        d.mkdir(parents=True)
    truth, tags = {}, [['match', 'role', 'category', 'team_id', 'team_verified', 'essential', 'winner_reveal', 'permission', 'notes']]
    n = 0

    def add(path, cat, **kw):
        truth[path.name] = {'category': cat, **kw}

    # V1 lead cinematographer (camera, H.264 1080p30 + one 60 fps)
    for i, cat in enumerate(['decor_venue'] * 4 + ['arrivals_greetings'] * 2 + ['group_photo'] * 2):
        p = v1 / f'V1_C{i:04d}.MP4'
        clip(p, cat, f'V1 #{i}', dur=8, fps=60 if i == 1 else 30, seed=n)
        add(p, cat)
        n += 1
    # V2 main event camera: HEVC 4K (stage), teams T1..T3; games unless --no-games
    cats = ['performance'] * 9 + ([] if a.no_games else ['games'] * 6) + ['hosts_announcement'] * 0
    for i, cat in enumerate(cats):
        p = v2 / f'V2_{i:04d}.MOV'
        if i < 2 and not a.quick:
            clip(p, cat, f'V2 #{i} 4K HEVC', dur=10, size='3840x2160', seed=n,
                 vcodec=['-c:v', 'libx265', '-preset', 'ultrafast', '-crf', '28', '-pix_fmt', 'yuv420p', '-tag:v', 'hvc1'], audio='applause')
        else:
            clip(p, cat, f'V2 #{i}', dur=10, seed=n, audio='applause' if cat == 'performance' else 'tone')
        team = None
        if cat == 'performance':
            team = f'T{i % 3 + 1}'
            verified = 'false' if i == 7 else 'true'   # one wrong/unverified team assignment
            tags.append([p.name, 'V2', 'performance', team, verified, '', '', '', 'synthetic'])
        add(p, cat, team=team)
        n += 1
    # V3 / V4 phones -> "Drive" uploads: vertical with rotation flag, HDR HLG, normal
    for i, cat in enumerate(['arrivals_greetings'] * 4 + ['audience_reaction'] * 3 + ['food_fellowship'] * 2):
        p = phone / f'V3_IMG_{i:04d}.MOV'
        if i % 3 == 0:  # recorded sideways: landscape pixels + display rotation 90 => portrait on screen
            clip(p, cat, f'V3 #{i} VERTICAL', dur=7, seed=n, extra_in=['-display_rotation:v:0', '90'])
            tmp = p.with_suffix('.tmp.MOV')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-display_rotation:v:0', '90', '-i', str(p), '-c', 'copy', str(tmp)], check=True)
            tmp.replace(p)
        else:
            clip(p, cat, f'V3 #{i}', dur=7, seed=n)
        add(p, cat)
        n += 1
    for i, cat in enumerate(['gifts_birthday'] * 3 + ['food_fellowship'] * 2):
        p = phone / f'V4_{i:04d}.mp4'
        if i == 0 and not a.quick:  # HDR HLG 10-bit HEVC like an iPhone
            clip(p, cat, f'V4 #{i} HDR HLG', dur=7, seed=n,
                 vcodec=['-c:v', 'libx265', '-preset', 'ultrafast', '-pix_fmt', 'yuv420p10le', '-tag:v', 'hvc1',
                         '-x265-params', 'colorprim=bt2020:transfer=arib-std-b67:colormatrix=bt2020nc'],
                 extra_out=['-color_primaries', 'bt2020', '-color_trc', 'arib-std-b67', '-colorspace', 'bt2020nc'],
                 post_vf=hlg_post_vf(o))
        else:
            clip(p, cat, f'V4 #{i}', dur=7, seed=n)
        add(p, cat)
        n += 1
    # photographers: photos only (incl. EXIF rotated); fellowship has photos but few videos
    for i, cat in enumerate(['performance'] * 3 + ['arrivals_greetings'] * 3 + ['gifts_birthday'] * 4 + ['group_photo'] * 8):
        role = 'P1' if cat == 'performance' else 'P2' if cat == 'arrivals_greetings' else 'P3'
        p = phone / f'{role}_PHOTO_{i:04d}.jpg'
        photo(p, cat, f'{role} #{i}', exif_rotate=(i % 5 == 2), seed=n)
        add(p, cat)
        n += 1
    # corrupt upload (truncated) + duplicate of a camera clip arriving via Drive too
    bad = phone / 'V3_IMG_CORRUPT.MOV'
    src = phone / 'V3_IMG_0001.MOV'
    bad.write_bytes(src.read_bytes()[: src.stat().st_size // 3])
    add(bad, 'arrivals_greetings', corrupt=True)
    shutil.copy(v1 / 'V1_C0004.MP4', phone / 'V1_C0004_copy_via_drive.MP4')
    add(phone / 'V1_C0004_copy_via_drive.MP4', 'arrivals_greetings', duplicate_of='V1_C0004.MP4')
    # late batch: 10 clips after cutoff (finale + bows + one ESSENTIAL group shot)
    for i, cat in enumerate(['group_photo'] * 4 + ['performance'] * 3 + ['audience_reaction'] * 3):
        p = late / (f'V2_LATE_{i:02d}' + ('_ESSENTIAL' if i == 0 else '') + '.mp4')
        clip(p, cat, f'LATE #{i}', dur=6, seed=n, audio='applause')
        if cat == 'performance':
            tags.append([p.name, 'V2', 'performance', f'T{i % 3 + 1}', 'true', '', '', '', 'synthetic late'])
        add(p, cat)
        n += 1
    import csv
    with open(o / 'tags.csv', 'w', newline='') as f:
        csv.writer(f).writerows(tags)
    (o / 'rehearsal_truth.json').write_text(json.dumps(truth, indent=1))
    print(json.dumps({'files': len(truth), 'dir': str(o)}))


if __name__ == '__main__':
    main()
