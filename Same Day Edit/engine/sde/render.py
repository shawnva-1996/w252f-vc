"""Section renderer. Every section is encoded with IDENTICAL parameters (encoder, 1920x1080, 30 fps CFR,
yuv420p, BT.709 tags, GOP 30, no B-frames, same timescale) so sections can be joined by stream copy.

Item types in an EDL section:
  clip    {media_id, src_in, frames, gain}
  photo   {media_id, frames}                      -> framed photo card with slow push-in (no fake video)
  asset   {asset, asset_in, frames, title?}       -> Muse M01/M04 with locally composited title
  gallery {asset: M05|M06, photos:[ids], frames, title?} -> photos tracked into every slot, every frame
Overlays: [{asset: M02|M03a|M03b|M03c|title:<key>, at: frame}] keyed over the section (no time added).
"""
import json
import math
import subprocess
from pathlib import Path

from .util import FPS, W, H, log, run, read_json, ENGINE_DIR

ASSETS = {'M01': 'M01_gold_opening.mp4', 'M02': 'M02_parol_transition.mp4', 'M02b': 'M02b_light_R.mp4', 'M03a': 'M03a_starburst.mp4',
          'M03b': 'M03b_ring_pulse.mp4', 'M03c': 'M03c_confetti.mp4', 'M04': 'M04_spotlight_frame.mp4',
          'M05': 'M05_gallery_transition.mp4', 'M06': 'M06_photo_wall.mp4'}
ASSET_FRAMES = {'M01': 210, 'M02': 24, 'M02b': 24, 'M03a': 45, 'M03b': 45, 'M03c': 45, 'M04': 150, 'M05': 150, 'M06': 270}


def title_timing(tpath):
    """(frame count, first frame of the title's exit burst) for a 3D title clip; cached next to the clip."""
    meta = Path(str(tpath) + '.timing.json')
    st = Path(tpath).stat()
    m = read_json(meta, {})
    if m.get('size') == st.st_size and m.get('mtime') == st.st_mtime:
        return m['frames'], m['exit_frame']
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(tpath), '-vf', 'scale=160:90,format=rgba', '-f', 'rawvideo', '-'],
                         capture_output=True).stdout
    f = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160, 4).astype(np.float32)
    rgb = f[..., :3] * (f[..., 3:] / 255)
    d = np.abs(np.diff(rgb, axis=0)).mean((1, 2, 3))
    n = len(f)
    calm = float(np.median(d[len(d) // 3: 2 * len(d) // 3])) + 1e-3
    exit_f = n
    for k in range(len(d) - 1, len(d) // 2, -1):  # walk back over the final high-motion run
        if d[k] > 4 * calm and d[k] > 1.0:
            exit_f = k
        elif exit_f < n:
            break
    exit_f = min(exit_f, n)
    with open(meta, 'w') as fh:
        json.dump({'frames': n, 'exit_frame': int(exit_f), 'size': st.st_size, 'mtime': st.st_mtime}, fh)
    return n, int(exit_f)


def pingpong_asset(assets_dir, asset, a0):
    out = assets_dir / f'_pingpong_{asset}_{a0}.mp4'
    if not out.exists():
        tmp = out.with_suffix('.tmp.mp4')
        run(['ffmpeg', '-v', 'error', '-y', '-i', str(assets_dir / ASSETS[asset]), '-an', '-vf',
             f'fps={FPS},trim=start_frame={a0},setpts=PTS-STARTPTS,format=yuv420p,split[f][r];[r]reverse[rr];'
             f'[f][rr]concat=n=2:v=1:a=0', '-c:v', 'libx264', '-preset', 'medium', '-crf', '12', '-pix_fmt', 'yuv420p',
             str(tmp)], timeout=900)
        tmp.rename(out)
    return out
_ZSCALE = None
LUT_DIR = ENGINE_DIR / 'cache' / 'luts'  # generated on first use (deterministic), not committed


def _has_zscale():
    global _ZSCALE
    if _ZSCALE is None:
        out = subprocess.run(['ffmpeg', '-hide_banner', '-filters'], capture_output=True, text=True).stdout
        _ZSCALE = ' zscale ' in out
    return _ZSCALE


def video_filter(e, w=W, h=H, fps=FPS, fit='auto'):
    """Normalise any source (rotation is applied by ffmpeg autorotate) to w x h SDR BT.709 CFR.
    Off-aspect sources (vertical phone video) sit on a blurred, darkened fill of themselves."""
    pre = []
    if e.get('hdr'):
        # Same LUT tone map on every machine (zscale is often missing; the old colorspace fallback looked washed out).
        from .hdrlut import hdr_filter
        pre.append(hdr_filter(e.get('color_transfer') or 'arib-std-b67', LUT_DIR, fps=fps, max_side=max(w, h)))
    dw, dh = e.get('display_w') or e.get('w') or w, e.get('display_h') or e.get('h') or h
    aspect_ok = abs((dw / max(1, dh)) - (w / h)) < 0.04
    sc = f':out_color_matrix=bt709:out_range=tv:flags=bicubic'
    tail = f'fps={fps},setsar=1,format=yuv420p'
    p = (','.join(pre) + ',') if pre else ''
    if aspect_ok or fit == 'cover':
        return f'{p}scale={w}:{h}:force_original_aspect_ratio=increase{sc},crop={w}:{h},{tail}'
    return (f'{p}split[a][b];[a]scale={w // 8}:{h // 8}:force_original_aspect_ratio=increase,crop={w // 8}:{h // 8},'
            f'boxblur=8:2,eq=brightness=-0.10:saturation=0.8,scale={w}:{h}[bg];'
            f'[b]scale={w}:{h}:force_original_aspect_ratio=decrease{sc}[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2,{tail}')


# ---------------- photos ----------------
def photo_card(src, dst, seed=0, scale=2):
    """Real photo, white border + soft shadow, slight tilt, on a blurred fill of itself. 2x size for smooth push-in."""
    from PIL import Image, ImageOps, ImageFilter, ImageDraw
    CW, CH = W * scale, H * scale
    with Image.open(src) as im:
        im = ImageOps.exif_transpose(im).convert('RGB')
    bg = ImageOps.fit(im, (CW // 8, CH // 8)).filter(ImageFilter.GaussianBlur(6)).resize((CW, CH))
    bg = Image.blend(bg, Image.new('RGB', (CW, CH), (20, 8, 4)), 0.45)
    fg = im.copy()
    fg.thumbnail((int(CW * 0.80), int(CH * 0.80)), Image.LANCZOS)
    b = 14 * scale
    card = Image.new('RGBA', (fg.width + 2 * b, fg.height + 2 * b), (255, 255, 255, 255))
    card.paste(fg, (b, b))
    ang = ((seed % 7) - 3) * 0.8
    card = card.rotate(ang, resample=Image.BICUBIC, expand=True)
    sh = Image.new('RGBA', card.size, (0, 0, 0, 0))
    sh.putalpha(card.split()[3].point(lambda a: int(a * 0.55)))
    sh = sh.filter(ImageFilter.GaussianBlur(18 * scale // 2))
    x, y = (CW - card.width) // 2, (CH - card.height) // 2
    out = bg.convert('RGBA')
    out.alpha_composite(sh, (x + 10 * scale, y + 16 * scale))
    out.alpha_composite(card, (x, y))
    out.convert('RGB').save(dst, quality=92)
    return dst


def _cover(img, w, h):
    import cv2
    ih, iw = img.shape[:2]
    s = max(w / iw, h / ih)
    r = cv2.resize(img, (max(w, int(round(iw * s))), max(h, int(round(ih * s)))), interpolation=cv2.INTER_AREA)
    y0, x0 = (r.shape[0] - h) // 2, (r.shape[1] - w) // 2
    return r[y0:y0 + h, x0:x0 + w]


def render_gallery(asset_path, asset, photo_paths, out, enc_args, frames=None, tracks=None):
    """Composite real photos into every tracked slot of M05 (3) / M06 (6) for every frame, so the baked
    'PHOTO SLOT n' labels are never visible. Raises if a slot has no photo (never ship a placeholder)."""
    import cv2
    import numpy as np
    from PIL import Image, ImageOps
    tracks = tracks or read_json(ENGINE_DIR / 'assets_meta' / 'slot_tracks.json')[asset]
    slots = tracks['slots']
    if len(photo_paths) < len(slots):
        raise ValueError(f'{asset} needs {len(slots)} photos, got {len(photo_paths)}')
    pics = []
    for pth in photo_paths[:len(slots)]:
        with Image.open(pth) as im:
            im = ImageOps.exif_transpose(im).convert('RGB')
            im.thumbnail((1400, 1400))
            pics.append(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR))
    a0, a1 = tracks['usable']
    n = min(frames or (a1 - a0 + 1), a1 - a0 + 1)
    cap = cv2.VideoCapture(str(asset_path))
    cap.set(cv2.CAP_PROP_POS_FRAMES, a0)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS),
           '-i', '-'] + enc_args + [str(out)]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE, stderr=subprocess.PIPE)
    prepared = {}
    for i in range(a0, a0 + n):
        ok, f = cap.read()
        if not ok:
            break
        for s, tr in enumerate(slots):
            cx, cy, w, h, ang, vis = tr[min(i, len(tr) - 1)][:6]
            if vis <= 0.02:
                continue
            w2, h2 = w + 4, h + 4  # cover the plate edge fully
            key = (s, int(w2), int(h2))
            if key not in prepared:
                prepared[key] = _cover(pics[s], int(w2), int(h2))
            src = prepared[key]
            a = math.radians(ang)
            ux, uy, vx, vy = math.cos(a), math.sin(a), -math.sin(a), math.cos(a)
            dst = np.float32([[cx - ux * w2 / 2 - vx * h2 / 2, cy - uy * w2 / 2 - vy * h2 / 2],
                              [cx + ux * w2 / 2 - vx * h2 / 2, cy + uy * w2 / 2 - vy * h2 / 2],
                              [cx + ux * w2 / 2 + vx * h2 / 2, cy + uy * w2 / 2 + vy * h2 / 2]])
            sp = np.float32([[0, 0], [src.shape[1], 0], [src.shape[1], src.shape[0]]])
            M = cv2.getAffineTransform(sp, dst)
            warped = cv2.warpAffine(src, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
            mask = cv2.warpAffine(np.full(src.shape[:2], 255, np.uint8), M, (W, H), flags=cv2.INTER_LINEAR)
            m1 = (mask.astype(np.float32) / 255.0)[..., None]
            f = (f.astype(np.float32) * (1 - m1) + warped.astype(np.float32) * m1).astype(np.uint8)
        proc.stdin.write(f.tobytes())
    proc.stdin.close()
    err = proc.stderr.read().decode()
    if proc.wait() != 0:
        raise RuntimeError('gallery encode failed: ' + err[-400:])
    return out


# ---------------- sections ----------------
def _key_overlay(idx, frames_len, at, label):
    """Dark-plate Muse effects (M02/M03) become transparent via lumakey, then sit over the base."""
    return (f'[{idx}:v]fps={FPS},format=yuva420p,lumakey=threshold=0.06:tolerance=0.10:softness=0.18,'
            f'trim=end_frame={frames_len},setpts=PTS-STARTPTS+{at}/{FPS}/TB[{label}]')


def build_section_cmd(sec, media, work, assets_dir, titles_dir, enc_args, out_v, out_a):
    inputs, vf, af, vlabels, alabels = [], [], [], [], []
    n_in = 0
    work = Path(work)

    def add_input(args):
        nonlocal n_in
        inputs.extend(args)
        n_in += 1
        return n_in - 1

    for k, it in enumerate(sec['items']):
        fr = int(it['frames'])
        d = fr / FPS
        t = it['type']
        if t == 'clip':
            e = media[it['media_id']]
            i = add_input(['-ss', f'{it["src_in"]:.3f}', '-t', f'{d + 0.5:.3f}', '-i', str(work / e['file'])])
            vf.append(f'[{i}:v]{video_filter(e)},trim=end_frame={fr},setpts=PTS-STARTPTS[v{k}]')
            if e.get('audio'):
                g = float(it.get('gain', 0.35))
                af.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d:.4f},asetpts=PTS-STARTPTS,'
                          f'afade=t=in:d=0.04,afade=t=out:st={max(0, d - 0.06):.4f}:d=0.06,volume={g:.3f},apad,atrim=0:{d:.4f}[a{k}]')
            else:
                af.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{d:.4f}[a{k}]')
        elif t == 'photo':
            e = media[it['media_id']]
            card = work / 'cards' / f'{e["media_id"]}.jpg'
            if not card.exists():
                card.parent.mkdir(parents=True, exist_ok=True)
                photo_card(work / e['file'], card, seed=int(e['media_id'][:6], 16))
            i = add_input(['-loop', '1', '-framerate', str(FPS), '-t', f'{d + 0.2:.3f}', '-i', str(card)])
            vf.append(f'[{i}:v]zoompan=z=\'1+0.05*on/{fr}\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':d=1:s={W}x{H}:fps={FPS},'
                      f'setsar=1,format=yuv420p,trim=end_frame={fr},setpts=PTS-STARTPTS[v{k}]')
            af.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{d:.4f}[a{k}]')
        elif t in ('asset', 'gallery'):
            path = Path(it['prerendered']) if it.get('prerendered') else Path(assets_dir) / ASSETS[it['asset']]
            a0 = int(it.get('asset_in', 0))
            if it.get('pingpong') and not it.get('prerendered'):
                # seamless hold longer than the asset (Muse finding F2: never loop-jump; ping-pong is seamless by
                # construction): forward from a0 to the end, then the same frames reversed. Built once, cached.
                path = pingpong_asset(Path(assets_dir), it['asset'], a0)
                a0 = 0
                if fr > 2 * (ASSET_FRAMES[it['asset']] - int(it.get('asset_in', 0))):
                    raise ValueError(f'{it["asset"]} ping-pong hold of {fr} frames is longer than 2x the asset tail')
            i = add_input(['-i', str(path)])
            loop = ''
            if fr > ASSET_FRAMES.get(it['asset'], 10 ** 6) - a0 and not it.get('prerendered') and not it.get('pingpong'):
                raise ValueError(f'{it["asset"]} asked for {fr} frames from {a0}: longer than the asset (no freeze frames)')
            dim = ',eq=brightness=-0.05:saturation=0.9' if it.get('title') else ''
            vf.append(f'[{i}:v]fps={FPS},setsar=1,format=yuv420p,trim=start_frame={a0}:end_frame={a0 + fr},setpts=PTS-STARTPTS{dim}{loop}[v{k}]')
            af.append(f'anullsrc=r=48000:cl=stereo,atrim=0:{d:.4f}[a{k}]')
        else:
            raise ValueError('unknown item type ' + t)
        vlabels.append(f'[v{k}]')
        alabels.append(f'[a{k}]')
    n = len(sec['items'])
    graph = vf + af + [''.join(vlabels) + f'concat=n={n}:v=1:a=0[base0]', ''.join(alabels) + f'concat=n={n}:v=0:a=1[aout]']
    cur = 'base0'
    for j, ov in enumerate(sec.get('overlays', [])):
        at = int(ov['at'])
        if ov['asset'].startswith('title:'):
            tpath = Path(titles_dir) / (ov['asset'][6:] + '.mov')
            if not tpath.exists():
                tpath = Path(titles_dir) / (ov['asset'][6:] + '.png')
                if not tpath.exists():
                    raise FileNotFoundError(f'title {ov["asset"]} not rendered: run `sde titles` first')
                i = add_input(['-loop', '1', '-framerate', str(FPS), '-t', str(ov.get('frames', 90) / FPS), '-i', str(tpath)])
                fr = int(ov.get('frames', 90))
                graph.append(f'[{i}:v]format=rgba,fade=t=in:d=0.35:alpha=1,fade=t=out:st={max(0, fr / FPS - 0.35):.3f}:d=0.35:alpha=1,'
                             f'setpts=PTS-STARTPTS+{at}/{FPS}/TB[o{j}]')
            else:
                i = add_input(['-i', str(tpath)])
                n, exit_f = title_timing(tpath)
                want = int(ov.get('frames', n))
                if want > n and 0 < exit_f < n:
                    # longer hold than the 3D clip (song-led closing): intro -> settled title held -> its own exit at
                    # the end. Never stops mid-way, never freezes on the exit burst.
                    graph.append(f'[{i}:v]fps={FPS},format=rgba,split[ta{j}][tb{j}];'
                                 f'[ta{j}]trim=end_frame={exit_f},setpts=PTS-STARTPTS,'
                                 f'tpad=stop_mode=clone:stop_duration={(want - n) / FPS:.4f}[tA{j}];'
                                 f'[tb{j}]trim=start_frame={exit_f},setpts=PTS-STARTPTS[tB{j}];'
                                 f'[tA{j}][tB{j}]concat=n=2:v=1:a=0,setpts=PTS-STARTPTS+{at}/{FPS}/TB[o{j}]')
                else:
                    graph.append(f'[{i}:v]fps={FPS},format=rgba,setpts=PTS-STARTPTS+{at}/{FPS}/TB[o{j}]')
            # soft dark halo from the title's own alpha so gold type never melts into gold backgrounds
            graph.append(f'[o{j}]split[o{j}a][o{j}b];[o{j}b]colorchannelmixer=rr=0:gg=0:bb=0:aa=0.7,boxblur=22:2[sh{j}];'
                         f'[{cur}][sh{j}]overlay=eof_action=pass:format=auto[h{j}]')
            cur, src = f'h{j}', f'o{j}a'
        else:
            i = add_input(['-i', str(Path(assets_dir) / ASSETS[ov['asset']])])
            graph.append(_key_overlay(i, ASSET_FRAMES[ov['asset']], at, f'o{j}'))
            src = f'o{j}'
        graph.append(f'[{cur}][{src}]overlay=eof_action=pass:format=auto[b{j}]')
        cur = f'b{j}'
    total = sum(int(it['frames']) for it in sec['items'])
    graph.append(f'[{cur}]format=yuv420p,trim=end_frame={total},setpts=PTS-STARTPTS[vout]')
    cmd = ['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(graph),
                                                      '-map', '[vout]', '-an'] + enc_args + [str(out_v),
                                                      '-map', '[aout]', '-c:a', 'pcm_s16le', '-ar', '48000', str(out_a)]
    return cmd, total


def render_section(sec, media, work, assets_dir, titles_dir, enc_args, version):
    work = Path(work)
    sdir = work / 'sections'
    sdir.mkdir(parents=True, exist_ok=True)
    # pre-render galleries (tracked photo replacement) as their own clips first
    for k, it in enumerate(sec['items']):
        if it['type'] == 'gallery' and not it.get('prerendered'):
            g = sdir / f'{sec["id"]}_v{version}_{it["asset"]}_{k}.mp4'
            render_gallery(Path(assets_dir) / ASSETS[it['asset']], it['asset'],
                           [work / media[m]['file'] for m in it['photos']], g, enc_args, frames=int(it['frames']))
            it['prerendered'] = str(g)
    out_v = sdir / f'{sec["id"]}_v{version}.mp4'
    out_a = sdir / f'{sec["id"]}_v{version}.wav'
    cmd, total = build_section_cmd(sec, media, work, assets_dir, titles_dir, enc_args, out_v, out_a)
    run(cmd, timeout=3600)
    for it in sec['items']:
        it.pop('prerendered', None)
    got = int(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0',
                                         '-show_entries', 'stream=nb_read_packets', '-of', 'json', str(out_v)],
                                        capture_output=True, text=True).stdout)['streams'][0]['nb_read_packets'])
    if got != total:
        raise RuntimeError(f'{sec["id"]}: rendered {got} frames, EDL says {total}')
    log('section rendered', id=sec['id'], frames=total, version=version)
    return out_v, out_a
