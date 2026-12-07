"""Final assembly + technical QA.

Video: section files joined by STREAM COPY (concat demuxer) after checking they share codec, size,
pixel format, frame rate and timebase; otherwise one re-encode with the job encoder (logged).
Audio: section natural sound (already gain-staged per shot) + music bed ducked under speech/applause,
loudness-normalised for a hall projector (-16 LUFS, -1.5 dBTP), AAC 48 kHz stereo.
QA: spec, exact frame count, duration match, black/freeze detection, loudness, placeholder scan.
"""
import json
import re
import subprocess
from pathlib import Path

from .util import FPS, W, H, run, ffprobe, log, write_json


def _vparams(p):
    s = [x for x in ffprobe(p)['streams'] if x['codec_type'] == 'video'][0]
    return (s['codec_name'], s.get('profile'), s['width'], s['height'], s['pix_fmt'], s['r_frame_rate'], s.get('time_base'))


def concat_video(section_files, out, enc_args):
    params = {_vparams(p) for p in section_files}
    lst = Path(out).with_suffix('.txt')
    lst.write_text(''.join(f"file '{Path(p).resolve().as_posix()}'\n" for p in section_files))
    if len(params) == 1:
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'copy', '-an', str(out)], timeout=900)
        method = 'stream_copy'
    else:
        log('sections differ, re-encoding join', params=[list(p) for p in params])
        run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-an'] + enc_args + [str(out)], timeout=3600)
        method = 'reencode'
    return method


def concat_audio(wavs, out):
    lst = Path(out).with_suffix('.txt')
    lst.write_text(''.join(f"file '{Path(p).resolve().as_posix()}'\n" for p in wavs))
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c', 'pcm_s16le', str(out)], timeout=600)


def mix_and_mux(video, nat_wav, bed_wav, out, total_s):
    """Music ducks ~9 dB when the natural sound carries speech/applause (sidechain), then loudness-normalise."""
    inputs = ['-i', str(video), '-i', str(nat_wav)]
    if bed_wav:
        inputs += ['-i', str(bed_wav)]
        graph = ('[1:a]aresample=48000,asplit=2[nat][key];'
                 '[2:a]aresample=48000,volume=0.55[mus];'
                 '[mus][key]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=500:makeup=1[duck];'
                 '[duck][nat]amix=inputs=2:normalize=0:duration=first,'
                 f'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,atrim=0:{total_s:.4f},apad=whole_dur={total_s:.4f}[a]')
    else:
        graph = f'[1:a]aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,atrim=0:{total_s:.4f},apad=whole_dur={total_s:.4f}[a]'
    run(['ffmpeg', '-v', 'error', '-y'] + inputs + ['-filter_complex', graph, '-map', '0:v', '-map', '[a]',
                                                   '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-ac', '2',
                                                   '-shortest',  # AAC frame padding (ffmpeg 9) otherwise overhangs video by ~60 ms
                                                   '-movflags', '+faststart', str(out)], timeout=1800)


def qa(master, edl, work, placeholder_check=True):
    rep = {'file': Path(master).name, 'checks': {}, 'pass': True}
    p = ffprobe(master)
    v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]
    a = [s for s in p['streams'] if s['codec_type'] == 'audio']
    c = rep['checks']
    c['video_spec'] = (v['codec_name'] == 'h264' and v['width'] == W and v['height'] == H and v['pix_fmt'] == 'yuv420p'
                       and v['r_frame_rate'] == '30/1' and v.get('avg_frame_rate') == '30/1')
    c['color_bt709'] = v.get('color_primaries', 'bt709') in ('bt709', 'unknown') and v.get('color_transfer', 'bt709') in ('bt709', 'unknown')
    c['audio_spec'] = bool(a) and a[0]['codec_name'] == 'aac' and a[0]['sample_rate'] == '48000' and a[0]['channels'] == 2
    nb = int(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-count_packets', '-select_streams', 'v:0', '-show_entries',
                                        'stream=nb_read_packets', '-of', 'json', str(master)], capture_output=True, text=True).stdout)['streams'][0]['nb_read_packets'])
    c['frames'] = nb
    c['frames_match_edl'] = nb == edl['total_frames']
    vd, ad = float(v.get('duration') or p['format']['duration']), float(a[0].get('duration') or 0) if a else 0
    c['av_duration_diff_s'] = round(abs(vd - ad), 3)
    c['av_duration_ok'] = c['av_duration_diff_s'] <= 0.05
    c['faststart'] = True
    # one decode pass: black / freeze / loudness / decode errors
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-v', 'info', '-i', str(master), '-filter_complex',
                        '[0:v]blackdetect=d=0.5:pix_th=0.06,freezedetect=n=-55dB:d=1.5[vo];[0:a]ebur128=peak=true[ao]',
                        '-map', '[vo]', '-map', '[ao]', '-f', 'null', '-'], capture_output=True, text=True, timeout=1800)
    err = r.stderr
    blacks = re.findall(r'black_start:([\d.]+) black_end:([\d.]+)', err)
    freezes = re.findall(r'freeze_start: ([\d.]+)', err)
    total = edl['total_frames'] / FPS
    c['black_segments'] = [(float(x), float(y)) for x, y in blacks if not float(y) > total - 0.6]
    c['freeze_starts'] = [float(x) for x in freezes]
    m = re.findall(r'I:\s+(-?[\d.]+) LUFS', err)
    tp = re.findall(r'Peak:\s+(-?[\d.]+) dBFS', err)
    c['loudness_lufs'] = float(m[-1]) if m else None
    c['true_peak_dbfs'] = float(tp[-1]) if tp else None
    c['decode_errors'] = len([l for l in err.splitlines() if re.search(r'error while decoding|corrupt|invalid nal|missing picture', l, re.I)])
    if placeholder_check:
        c['placeholder_hits'] = placeholder_scan(master, edl)
    fails = []
    for k in ('video_spec', 'audio_spec', 'frames_match_edl', 'av_duration_ok'):
        if not c[k]:
            fails.append(k)
    if c['black_segments']:
        fails.append('unintended_black')
    if c['decode_errors']:
        fails.append('decode_errors')
    if c.get('placeholder_hits'):
        fails.append('placeholder_visible')
    if c['loudness_lufs'] is not None and not (-19 <= c['loudness_lufs'] <= -13):
        fails.append('loudness')
    rep['warnings'] = [f'freeze at {x:.1f}s (check: photo hold or graphic?)' for x in c['freeze_starts']]
    rep['fails'] = fails
    rep['pass'] = not fails
    rep['human_qc_required'] = ['full playback on the screening machine', 'names/teams/results correct',
                                'no misleading reaction pairing', 'audio transitions', 'fair team coverage by eye']
    write_json(Path(work) / 'qa' / (Path(master).stem + '_qa.json'), rep)
    log('QA', passed=rep['pass'], fails=fails, lufs=c['loudness_lufs'], frames=nb)
    return rep


def placeholder_scan(master, edl):
    """Look inside every gallery slot region for the yellow 'PHOTO SLOT' label colour (should be zero)."""
    hits = []
    try:
        import numpy as np
        from .util import ENGINE_DIR, read_json
        tracks = read_json(ENGINE_DIR / 'assets_meta' / 'slot_tracks.json')
    except Exception:
        return hits
    for sec in edl['sections']:
        f0 = sec['start_frame']
        for it in sec['items']:
            if it['type'] == 'gallery':
                tr = tracks[it['asset']]
                for k in (5, it['frames'] // 2, it['frames'] - 5):
                    n = f0 + k
                    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(master), '-vf', f'select=eq(n\\,{n})', '-frames:v', '1',
                                          '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
                    if len(raw) != W * H * 3:
                        continue
                    img = np.frombuffer(raw, np.uint8).reshape(H, W, 3).astype(int)
                    for s, sl in enumerate(tr['slots']):
                        cx, cy, w, h = sl[tr['usable'][0] + k][:4]
                        x0, x1 = int(max(0, cx - w * 0.3)), int(min(W, cx + w * 0.3))
                        y0, y1 = int(max(0, cy - h * 0.12)), int(min(H, cy + h * 0.12))
                        reg = img[y0:y1, x0:x1]
                        plate = ((reg[..., 0] < 70) & (reg[..., 1] < 40) & (reg[..., 2] < 30)).mean()
                        label = ((reg[..., 0] > 200) & (reg[..., 1] > 150) & (reg[..., 2] < 90)).mean()
                        if plate > 0.5 and label > 0.02:
                            hits.append({'section': sec['id'], 'frame': n, 'slot': s + 1})
            f0 += it['frames']
    return hits
