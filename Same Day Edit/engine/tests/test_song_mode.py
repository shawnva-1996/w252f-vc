"""Song-led music mode (5 Dec 2026, C2). Synthetic audio only, < 30 s.

  python3 tests/test_song_mode.py

1. The committed C2 map is frame-exact and contiguous in every version.
2. The bed plan: full = one uninterrupted chunk; standard = the map's bar-aligned edit; a shortened section keeps the END
   of its music span (so later sections still land on their cues).
3. `sde music --map`: --approve needs a rights note; the map's timing-reference recording can never be approved;
   an authorised export is aligned automatically (offset found) and a different song is refused.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

ENG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ENG))
from sde.music import load_map, song_plan, onset_env  # noqa: E402

R = {}
MAP = ENG / 'music_maps' / 'c2_iisang_pasko.json'
m = load_map(MAP)

# 1
ok = True
for name, v in m['versions'].items():
    pos = 0
    for s in ('S01', 'S02', 'S03', 'S04', 'S05', 'S06'):
        sec = v['sections'][s]
        ok &= sec['start_frame'] == pos and sec['frames'] > 0
        pos += sec['frames']
    ok &= pos == v['total_frames']
    seg_s = sum(b - a for a, b in v['segments_s'])
    ok &= abs(seg_s * 30 - v['total_frames']) < 1.0
R['map_frame_exact_contiguous'] = bool(ok)


def edl_of(v, shorten=None):
    secs = [{'id': s, 'items': [{'frames': x['frames'] - ((shorten or {}).get(s, 0))}]} for s, x in v['sections'].items()]
    return {'sections': secs, 'total_frames': sum(it['items'][0]['frames'] for it in secs)}


# 2
full = song_plan({'map': m, 'version': 'full'}, edl_of(m['versions']['full']))[0]
R['full_is_one_chunk'] = len(full) == 1 and abs(full[0][1] - 269.4) < 1e-3
std = song_plan({'map': m, 'version': 'standard'}, edl_of(m['versions']['standard']))[0]
R['standard_has_map_edit'] = len(std) == 2 and std[1][2] == 'edit' and abs(std[0][1] - 206.098) < 1e-3
short, notes = song_plan({'map': m, 'version': 'full'}, edl_of(m['versions']['full'], {'S03': 197}))
s03_end = (m['versions']['full']['sections']['S04']['start_frame']) / 30
R['short_section_keeps_end'] = (len(short) == 2 and short[1][2] == 'jump'
                                and abs(short[1][0] - (s03_end - (847 - 197) / 30)) < 1e-3 and bool(notes))

# 3 gates, on synthetic audio with its own tiny map
with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    rng = np.random.default_rng(7)
    sr = 48000
    x = np.zeros(sr * 110, np.float32)
    for t in np.cumsum(rng.uniform(0.2, 0.7, 400)):
        if t < 109:
            i = int(t * sr)
            x[i:i + 2400] += rng.normal(0, 0.3, 2400).astype(np.float32) * np.hanning(2400).astype(np.float32)
    def wav(path, sig):
        raw = path.with_suffix('.f32')
        sig.astype(np.float32).tofile(raw)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', str(raw), str(path)], check=True)
        raw.unlink()
    ref, exp, other = d / 'reference.wav', d / 'export.wav', d / 'other.wav'
    wav(ref, x)
    wav(exp, np.concatenate([np.zeros(int(0.3 * sr), np.float32), x]))
    wav(other, np.roll(x[::-1], 12345))
    import hashlib
    t, flux = onset_env(ref, 40, 60)
    grid = np.arange(40, 100, 0.02)
    env = np.interp(grid, t, flux)
    env = (env - env.mean()) / (env.std() + 1e-9)
    tm = json.loads(MAP.read_text())
    tm['reference']['sha256'] = hashlib.sha256(ref.read_bytes()).hexdigest()
    tm['align'] = {'env_hz': 50, 'from_s': 40.0, 'env': [round(float(v), 3) for v in env]}
    mp = d / 'map.json'
    mp.write_text(json.dumps(tm))
    work = d / 'job'
    subprocess.run([sys.executable, str(ENG / 'sde_run.py'), 'init', '--work', str(work), '--synthetic-ok'],
                   capture_output=True, text=True, check=True)

    def music(*args):
        return subprocess.run([sys.executable, str(ENG / 'sde_run.py'), 'music', '--work', str(work), '--map', str(mp), *args],
                              capture_output=True, text=True)
    r = music('--file', str(exp), '--approve', '--by', 'Director')
    R['approve_needs_rights_note'] = r.returncode != 0 and 'rights-note' in r.stderr
    r = music('--file', str(ref), '--approve', '--by', 'Director', '--rights-note', 'x')
    R['reference_recording_never_approved'] = r.returncode != 0 and 'TIMING REFERENCE' in r.stderr
    r = music('--file', str(other), '--approve', '--by', 'Director', '--rights-note', 'x')
    R['different_song_refused'] = r.returncode != 0 and 'does not match' in r.stderr
    r = music('--file', str(exp), '--approve', '--by', 'Director', '--rights-note', 'licensed export (test)')
    meta = json.loads((work / 'music.json').read_text()) if r.returncode == 0 else {}
    R['export_aligned_and_approved'] = meta.get('approved') is True and abs(meta.get('offset_s', 9) - 0.3) < 0.03

print(json.dumps(R))
ok = all(R.values())
print(json.dumps({'passed': sum(R.values()), 'total': len(R), 'ok': ok}))
sys.exit(0 if ok else 1)
