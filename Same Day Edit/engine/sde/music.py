"""Adaptive music bed from an APPROVED soundtrack. No time-stretching, no new generation.

music.json (private, in the job folder; the director confirms markers by ear):
{"file": "music/approved.wav", "approved": true, "rights_note": "...",
 "bpm": 112, "beat0_s": 0.75, "beats_per_bar": 4, "end_s": 64.6, "natural_ending": false,
 "modules": {"opening": [a, b], "celebration": [a, b], "tribal": [a, b], "fellowship": [a, b], "finale": [a, b]}}
Module bounds are snapped to bars. Each EDL section takes its module, looped by whole bars,
section seams are 0.8 s equal-power crossfades, and the finale is aligned so the music's own
ending lands on the last frame (plus a soft reverb tail when the track has no natural ending).
"""
import json
import subprocess
from pathlib import Path

from .util import FPS, run, log

ROLE = {'S01': 'opening', 'S02': 'celebration', 'S03': 'celebration', 'S04': 'tribal', 'S05': 'fellowship', 'S06': 'finale'}
XF = 0.8


def analyze(path, sr=22050):
    """Propose tempo + first downbeat (director verifies by ear before use)."""
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(path), '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.float32)
    hop, n = 512, 2048
    frames = 1 + (len(x) - n) // hop
    win = np.hanning(n).astype(np.float32)
    spec = np.abs(np.fft.rfft(np.stack([x[i * hop:i * hop + n] * win for i in range(frames)]), axis=1))
    flux = np.maximum(0, np.diff(np.log1p(spec), axis=0)).sum(1)
    flux = (flux - flux.mean()) / (flux.std() + 1e-9)
    fps = sr / hop
    ac = np.correlate(flux, flux, 'full')[len(flux) - 1:]
    lags = np.arange(len(ac))
    bpm_l = 60 * fps / np.maximum(lags, 1)
    mask = (bpm_l >= 70) & (bpm_l <= 170)
    lag = lags[mask][np.argmax(ac[mask])]
    bpm = 60 * fps / lag
    phases = [flux[p::lag].sum() for p in range(int(lag))]
    beat0 = int(np.argmax(phases)) / fps
    bar_energy = [flux[int((beat0 + k * 60 / bpm) * fps)::int(4 * lag)].sum() for k in range(4)]
    beat0 += int(np.argmax(bar_energy)) * 60 / bpm
    dur = len(x) / sr
    tail_rms = float(np.sqrt((x[-sr:] ** 2).mean())) if len(x) > sr else 0
    body_rms = float(np.sqrt((x ** 2).mean()))
    return {'bpm': round(float(bpm), 2), 'beat0_s': round(float(beat0), 3), 'beats_per_bar': 4, 'end_s': round(dur, 3),
            'natural_ending': tail_rms < 0.25 * body_rms, 'note': 'estimate - confirm by ear'}


def propose_modules(meta):
    """Split the track into 5 bar-aligned modules (fallback when the director gives no markers)."""
    bar = 60 / meta['bpm'] * meta['beats_per_bar']
    nb = int((meta['end_s'] - meta['beat0_s']) // bar)
    cuts = [round(meta['beat0_s'] + bar * round(nb * f), 3) for f in (0, .2, .4, .6, .8, 1)]
    names = ['opening', 'celebration', 'tribal', 'fellowship', 'finale']
    return {n: [cuts[i], cuts[i + 1]] for i, n in enumerate(names)}


def _bar(meta):
    return 60 / meta['bpm'] * meta['beats_per_bar']


def piece_plan(meta, role, length, is_last):
    """List of (start, dur) source chunks totalling `length` (+XF), whole bars where possible."""
    a, b = meta['modules'][role]
    bar = _bar(meta)
    need = length + (0 if is_last else XF)
    if is_last:
        end = meta['end_s'] if role == 'finale' else b
        first = (max(a, end - need), min(need, end - a))
        chunks, need = [first], need - first[1]
        while need > 1e-3:  # loop whole module copies BEFORE the ending; joins land on bar lines (b -> a)
            span = min(need, b - a)
            chunks.insert(0, (b - span, span))
            need -= span
        return chunks
    chunks, t = [], a
    while need > 1e-3:
        span = min(need, b - t)
        chunks.append((t, span))
        need -= span
        t = a
    return chunks


def build_bed(meta, edl, music_root, out_wav, tail_s=3.0):
    """Render the music bed for the EDL's actual section lengths."""
    src = Path(music_root) / meta['file']
    secs = [s for s in edl['sections']]
    parts, filt = [], []
    idx = 0
    for k, s in enumerate(secs):
        L = sum(it['frames'] for it in s['items']) / FPS
        role = ROLE.get(s['id'], 'celebration')
        if role not in meta['modules']:
            role = next(iter(meta['modules']))
        chunks = piece_plan(meta, role, L, k == len(secs) - 1)
        labels = []
        for (st, du) in chunks:
            filt.append(f'[0:a]atrim={st:.4f}:{st + du:.4f},asetpts=PTS-STARTPTS,aresample=48000,'
                        f'aformat=channel_layouts=stereo,afade=t=in:d=0.01,afade=t=out:st={max(0, du - 0.01):.4f}:d=0.01[c{idx}]')
            labels.append(f'[c{idx}]')
            idx += 1
        filt.append(''.join(labels) + f'concat=n={len(labels)}:v=0:a=1[p{k}]')
        parts.append(f'p{k}')
    cur = parts[0]
    for k in range(1, len(parts)):
        filt.append(f'[{cur}][{parts[k]}]acrossfade=d={XF}:c1=qsin:c2=qsin[x{k}]')
        cur = f'x{k}'
    total = edl['total_frames'] / FPS
    if not meta.get('natural_ending'):
        # soft reverb-style tail: echo wash + gentle fade inside the last seconds (frontier "soft ending")
        filt.append(f'[{cur}]apad=pad_dur={tail_s},aecho=0.8:0.7:120|240:0.35|0.22,'
                    f'afade=t=out:st={max(0, total - tail_s):.3f}:d={tail_s:.3f},atrim=0:{total:.4f}[bed]')
    else:
        filt.append(f'[{cur}]afade=t=out:st={max(0, total - 1.0):.3f}:d=1.0,atrim=0:{total:.4f}[bed]')
    run(['ffmpeg', '-v', 'error', '-y', '-i', str(src), '-filter_complex', ';'.join(filt), '-map', '[bed]',
         '-c:a', 'pcm_s16le', '-ar', '48000', str(out_wav)], timeout=600)
    got = float(json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json',
                                           str(out_wav)], capture_output=True, text=True).stdout)['format']['duration'])
    if abs(got - total) > 0.05:
        raise RuntimeError(f'music bed {got:.2f}s != video {total:.2f}s')
    log('music bed built', seconds=round(got, 2), sections=len(secs))
    return out_wav
