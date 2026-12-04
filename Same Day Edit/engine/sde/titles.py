"""Titles. PRE-RENDER before Sunday; on the day only confirmed team cards may need rendering.

3D (frontier standard): extruded, bevelled Three.js type (video-standard/pipeline/full.html, reused unchanged)
rendered headless with subframe motion blur -> RGBA PNG frames -> one .mov (PNG codec, alpha) per title.
2D fallback (always available, ~1 s): gold gradient face with stacked extrusion + soft shadow -> RGBA PNG.

titles.json (job folder; team names are private and never committed):
{"opening": [["PASKONG", "gold", "anton"], ["PINOY", "gold", "anton"], ["REMIX", "red", "pop"], ["W252F  6 DECEMBER 2026", "ivory", "pop"]],
 "closing": [["The best gift of Christmas", "ivory", "pop"], ["is being together.", "ivory", "pop"], ["MERRY CHRISTMAS 2026!", "gold", "anton"]],
 "team_T1": [["<team name>", "gold", "anton"]]}
"""
import json
import os
import shutil
import subprocess
from pathlib import Path

from .util import FPS, W, H, ENGINE_DIR, log, run

PIPE = ENGINE_DIR.parent.parent / 'video-standard' / 'pipeline'
DEFAULT_TITLES = {
    'opening': [['PASKONG', 'gold', 'anton'], ['PINOY', 'gold', 'anton'], ['REMIX', 'red', 'pop'],
                ['W252F  ·  6 DECEMBER 2026', 'ivory', 'pop']],
    'closing': [['The best gift of Christmas', 'ivory', 'pop'], ['is being together.', 'ivory', 'pop'],
                ['MERRY CHRISTMAS 2026!', 'gold', 'anton']],
}
FONT_URLS = {'Anton-Regular.ttf': 'anton/Anton-Regular.ttf', 'Poppins-ExtraBold.ttf': 'poppins/Poppins-ExtraBold.ttf'}


def ensure_fonts(font_dir):
    font_dir = Path(font_dir)
    font_dir.mkdir(parents=True, exist_ok=True)
    import urllib.request
    for name, rel in FONT_URLS.items():
        p = font_dir / name
        if not p.exists():
            urllib.request.urlretrieve('https://raw.githubusercontent.com/google/fonts/main/ofl/' + rel, p)
    return font_dir


def layout(lines, frames):
    """Centre-stacked lines; hero (anton/gold) lines big. Words land one after another, exit together."""
    sizes = [1.0 if f == 'anton' else 0.6 if len(t) < 12 else 0.42 for t, _, f in lines]
    if any(len(t) > 18 for t, _, f in lines if f == 'anton'):
        sizes = [min(s, 0.62) for s in sizes]
    unit = 230 if len(lines) <= 4 else 180
    hs = [s * unit for s in sizes]
    gap = 26
    total = sum(hs) + gap * (len(lines) - 1)
    y = H / 2 - total / 2
    items, end = [], (frames - 10) / FPS
    for i, ((txt, mat, font), h) in enumerate(zip(lines, hs)):
        yc = y + h / 2
        y += h + gap
        tw = min(1500, h * len(txt) * (0.58 if font == 'anton' else 0.62))
        items.append({'id': f'{txt}{i}', 'txt': txt, 'font': font, 'mat': mat, 'x': W / 2, 'y': yc, 'tw': tw,
                      'dir': [(-1) ** i, 0], 'rot': 0, 'role': 'hero' if font == 'anton' else 'support',
                      'layer': 'front', 't': 0.15 + 0.32 * i, 'end': end})
    return items


def render_3d(key, lines, frames, out_dir, node_dir, chrome=None, N=8):
    """Returns path to <key>.mov (alpha). Requires node + three + opentype.js + playwright(-core) in node_dir."""
    out_dir = Path(out_dir)
    web = out_dir / '_web'
    web.mkdir(parents=True, exist_ok=True)
    shutil.copy(PIPE / 'full.html', web / 'full.html')
    for link, target in (('node_modules', Path(node_dir) / 'node_modules'), ('fonts', Path(node_dir) / 'fonts')):
        if not (web / link).exists():
            os.symlink(target, web / link)
    spec = {'items': {key: layout(lines, frames)}, 'fmap': {str(n): key for n in range(frames)}}
    fdir = out_dir / f'_frames_{key}'
    fdir.mkdir(parents=True, exist_ok=True)
    (fdir / 'spec.json').write_text(json.dumps(spec))
    env = dict(os.environ)
    if chrome:
        env['CHROME_PATH'] = chrome
    env['NODE_PATH'] = str(Path(node_dir) / 'node_modules')
    r = subprocess.run(['node', str(ENGINE_DIR / 'titles3d' / 'render_titles.cjs'), str(web), str(fdir), str(frames), str(N)],
                       capture_output=True, text=True, env=env, cwd=str(node_dir), timeout=3600)
    if r.returncode != 0 or 'FINISHED' not in r.stdout:
        raise RuntimeError('3D title render failed: ' + (r.stderr or r.stdout)[-600:])
    # blank frames -> transparent PNG so the sequence is continuous
    from PIL import Image
    blank = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    for n in range(frames):
        p = fdir / f'f_{n:04d}.png'
        if not p.exists():
            blank.save(p)
    out = out_dir / f'{key}.mov'
    run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', str(fdir / 'f_%04d.png'), '-c:v', 'png',
         '-pix_fmt', 'rgba', str(out)], timeout=900)
    shutil.rmtree(fdir, ignore_errors=True)
    log('3D title rendered', key=key, frames=frames)
    return out


def render_2d(key, lines, out_dir, font_dir):
    """Fallback: still RGBA PNG (the section renderer fades it in/out)."""
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import numpy as np
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    items = layout(lines, 90)
    for it in items:
        size = int(it['tw'] / max(1, len(it['txt'])) * (1.6 if it['font'] == 'anton' else 1.45))
        size = max(36, min(size, 200))
        font = ImageFont.truetype(str(Path(font_dir) / ('Anton-Regular.ttf' if it['font'] == 'anton' else 'Poppins-ExtraBold.ttf')), size)
        bbox = font.getbbox(it['txt'])
        tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
        x, y = int(it['x'] - tw / 2 - bbox[0]), int(it['y'] - th / 2 - bbox[1])
        mask = Image.new('L', (W, H), 0)
        ImageDraw.Draw(mask).text((x, y), it['txt'], font=font, fill=255)
        face = {'gold': ((255, 226, 120), (196, 134, 20)), 'red': ((255, 110, 110), (180, 20, 30)),
                'ivory': ((255, 250, 236), (220, 205, 180))}.get(it['mat'], ((255, 255, 255), (200, 200, 200)))
        grad = np.zeros((H, W, 3), np.float32)
        t = np.clip((np.arange(H)[:, None] - (y)) / max(1, th * 1.3), 0, 1)
        for c in range(3):
            grad[..., c] = face[0][c] * (1 - t) + face[1][c] * t
        shadow = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        shadow.putalpha(mask.filter(ImageFilter.GaussianBlur(14)).point(lambda a: int(a * 0.7)))
        img.alpha_composite(shadow, (8, 14))
        depth = max(4, size // 18)
        for d in range(depth, 0, -1):  # stacked extrusion
            ext = Image.new('RGBA', (W, H), tuple(int(v * 0.45) for v in face[1]) + (0,))
            ext.putalpha(mask)
            img.alpha_composite(ext, (d, d))
        top = Image.fromarray(grad.astype(np.uint8)).convert('RGBA')
        top.putalpha(mask)
        img.alpha_composite(top)
    out = out_dir / f'{key}.png'
    img.save(out)
    return out


def render_all(titles, out_dir, frames_for, node_dir=None, font_dir=None, want_3d=True, chrome=None):
    """frames_for: {key: frames}. Tries 3D, falls back to 2D per title. Returns {key: path}."""
    done = {}
    font_dir = ensure_fonts(font_dir or (Path(out_dir) / 'fonts'))
    for key, lines in titles.items():
        if want_3d and node_dir:
            try:
                done[key] = str(render_3d(key, lines, frames_for.get(key, 150), out_dir, node_dir, chrome))
                continue
            except Exception as e:
                log('3D title failed, using 2D fallback', key=key, err=str(e)[:200])
        done[key] = str(render_2d(key, lines, out_dir, font_dir))
    return done
