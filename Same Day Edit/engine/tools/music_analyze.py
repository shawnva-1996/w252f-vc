"""Local soundtrack analysis (numpy only, no librosa): tempo map, beat grid, accents, section novelty, energy,
low-end (Budots bass) share and sustained high-pitch candidates.

  python3 tools/music_analyze.py <audio> <out.json>

The output is evidence for a human/Claude cue sheet, not a verdict: tempo octave (70 vs 140) and pitch on a full mix are
ambiguous, so every value carries its strength. Pair it with listening and (optionally) a Gemini structural listen.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

SR, NFFT, HOP = 22050, 2048, 512
FPS = SR / HOP


def load(path):
    with tempfile.TemporaryDirectory() as d:
        raw = Path(d) / 'a.f32'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(path), '-ac', '1', '-ar', str(SR), '-f', 'f32le', str(raw)],
                       check=True)
        return np.fromfile(raw, dtype=np.float32)


def stft_mag(x):
    win = np.hanning(NFFT).astype(np.float32)
    n = 1 + (len(x) - NFFT) // HOP
    idx = np.arange(NFFT)[None, :] + HOP * np.arange(n)[:, None]
    return np.abs(np.fft.rfft(x[idx] * win, axis=1)).astype(np.float32)  # frames x bins


def band_matrix(nb=32, fmin=30, fmax=11000):
    freqs = np.fft.rfftfreq(NFFT, 1 / SR)
    edges = np.geomspace(fmin, fmax, nb + 1)
    M = np.zeros((nb, len(freqs)), np.float32)
    for i in range(nb):
        M[i, (freqs >= edges[i]) & (freqs < edges[i + 1])] = 1
    M /= np.maximum(M.sum(1, keepdims=True), 1)
    return M, edges


def chroma_matrix():
    freqs = np.fft.rfftfreq(NFFT, 1 / SR)
    C = np.zeros((12, len(freqs)), np.float32)
    ok = (freqs > 60) & (freqs < 4000)
    pc = np.round(12 * np.log2(freqs[ok] / 440.0)).astype(int) % 12
    C[pc, np.where(ok)[0]] = 1
    return C


def tempo_acf(env, lo=60, hi=190):
    env = env - env.mean()
    ac = np.correlate(env, env, 'full')[len(env) - 1:]
    ac /= ac[0] + 1e-9
    lags = np.arange(int(FPS * 60 / hi), int(FPS * 60 / lo) + 1)
    best = lags[np.argmax(ac[lags])]
    # parabolic refinement
    a, b, c = ac[best - 1], ac[best], ac[best + 1]
    off = 0.5 * (a - c) / (a - 2 * b + c + 1e-9)
    bpm = 60 * FPS / (best + off)
    cands = sorted(((float(ac[l]), round(60 * FPS / l, 1)) for l in lags), reverse=True)[:3]
    return round(float(bpm), 1), round(float(b), 3), cands


def beat_track(env, bpm, tight=100.0):
    """Ellis 2007 dynamic-programming beat tracker."""
    period = 60 * FPS / bpm
    n = len(env)
    score = env.astype(np.float64).copy()
    back = -np.ones(n, int)
    lo, hi = int(round(period / 2)), int(round(period * 2))
    for t in range(hi, n):
        prev = np.arange(t - hi, t - lo)
        pen = -tight * np.log((t - prev) / period) ** 2
        j = np.argmax(score[prev] + pen)
        score[t] += score[prev][j] + pen[j]
        back[t] = prev[j]
    t = int(np.argmax(score[-int(period * 2):])) + n - int(period * 2)
    beats = []
    while t >= 0:
        beats.append(t)
        t = back[t]
    return np.array(beats[::-1]) / FPS


def novelty(feat, k):
    f = feat / (np.linalg.norm(feat, axis=1, keepdims=True) + 1e-9)
    S = f @ f.T
    g = np.outer(np.hanning(2 * k), np.hanning(2 * k))
    sign = np.ones((2 * k, 2 * k))
    sign[:k, k:] = -1
    sign[k:, :k] = -1
    K = g * sign
    n = len(S)
    nov = np.zeros(n)
    for i in range(k, n - k):
        nov[i] = (S[i - k:i + k, i - k:i + k] * K).sum()
    nov = np.maximum(nov, 0)
    return nov / (nov.max() + 1e-9)


def peaks(x, min_gap, thresh):
    out = []
    for i in np.argsort(-x):
        if x[i] < thresh:
            break
        if all(abs(i - j) >= min_gap for j in out):
            out.append(int(i))
    return sorted(out)


def hps_pitch(mag, freqs, fmin=180, fmax=1400):
    """Harmonic product spectrum dominant pitch per frame (rough on a full mix: candidates only)."""
    m = np.log1p(mag)
    hps = m.copy()
    for h in (2, 3):
        dec = m[:, ::h]
        hps[:, :dec.shape[1]] += dec
    sel = (freqs >= fmin) & (freqs <= fmax)
    idx = np.where(sel)[0]
    best = idx[np.argmax(hps[:, idx], axis=1)]
    conf = hps[np.arange(len(hps)), best] / (hps[:, idx].mean(1) + 1e-9)
    return freqs[best], conf


def note_name(f):
    n = int(round(12 * np.log2(f / 440.0))) + 69
    return ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'][n % 12] + str(n // 12 - 1)


def main():
    src, out = sys.argv[1], sys.argv[2]
    x = load(src)
    dur = len(x) / SR
    mag = stft_mag(x)
    freqs = np.fft.rfftfreq(NFFT, 1 / SR)
    B, edges = band_matrix()
    bands = np.log1p(10 * mag @ B.T)  # frames x 32
    flux = np.maximum(np.diff(bands, axis=0, prepend=bands[:1]), 0).sum(1)
    env = flux - np.convolve(flux, np.ones(int(FPS)) / int(FPS), 'same')
    env = np.maximum(env, 0)
    env /= env.max() + 1e-9
    rms = np.sqrt(np.convolve(x ** 2, np.ones(HOP) / HOP, 'same')[::HOP][:len(env)] + 1e-12)
    db = 20 * np.log10(rms + 1e-9)
    # global tempo + windowed tempo map (8 s windows, 4 s hop)
    g_bpm, g_str, g_cands = tempo_acf(env)
    tmap = []
    w, h = int(8 * FPS), int(4 * FPS)
    for s in range(0, len(env) - w, h):
        bpm, st, c = tempo_acf(env[s:s + w])
        tmap.append({'t': round(s / FPS, 1), 'bpm': bpm, 'strength': st, 'alt': c[1:]})
    beats = beat_track(env, g_bpm)
    # accents: strongest onsets (cinematic hits), with local loudness jump
    acc_idx = peaks(env, int(0.35 * FPS), np.percentile(env, 99.0))
    accents = []
    for i in acc_idx:
        pre = db[max(0, i - int(1.5 * FPS)):max(1, i - 2)].mean()
        post = db[i:i + int(1.5 * FPS)].mean()
        accents.append({'t': round(i / FPS, 2), 'strength': round(float(env[i]), 3), 'loudness_jump_db': round(float(post - pre), 1)})
    # beat-synchronous features for section novelty
    C = chroma_matrix()
    chroma = mag @ C.T
    bi = np.clip((beats * FPS).astype(int), 0, len(bands) - 1)
    feat_b, feat_c = [], []
    for a, b in zip(bi[:-1], bi[1:]):
        feat_b.append(bands[a:max(b, a + 1)].mean(0))
        feat_c.append(chroma[a:max(b, a + 1)].mean(0))
    feat = np.hstack([np.array(feat_b) - np.array(feat_b).mean(0), 0.5 * np.log1p(np.array(feat_c))])
    nov = novelty(feat, 8)
    bnd = [{'t': round(float(beats[i]), 2), 'novelty': round(float(nov[i]), 3)} for i in peaks(nov, 12, 0.25)]
    # per-second energy profile: loudness, sub-bass share (Budots bass), presence (vocal band), brightness
    sub = mag[:, (freqs >= 30) & (freqs < 120)].sum(1)
    voc = mag[:, (freqs >= 300) & (freqs < 3400)].sum(1)
    tot = mag.sum(1) + 1e-9
    cent = (mag * freqs).sum(1) / tot
    per_s = []
    for s in range(int(dur)):
        a, b = int(s * FPS), int((s + 1) * FPS)
        per_s.append({'t': s, 'db': round(float(db[a:b].mean()), 1), 'sub_share': round(float((sub[a:b] / tot[a:b]).mean()), 3),
                      'vocal_share': round(float((voc[a:b] / tot[a:b]).mean()), 3), 'centroid_hz': int(cent[a:b].mean()),
                      'onset_density': round(float((env[a:b] > 0.15).mean()), 2)})
    # sustained high pitch candidates (>= 1.2 s within +/- 60 cents, >= 500 Hz)
    f0, conf = hps_pitch(mag, freqs)
    cents = 1200 * np.log2(f0 / 440.0)
    sus, i = [], 0
    while i < len(f0):
        j = i
        while j + 1 < len(f0) and abs(cents[j + 1] - cents[i]) < 60 and conf[j + 1] > 2.0:
            j += 1
        if (j - i) / FPS >= 1.2 and f0[i] >= 500 and conf[i] > 2.0:
            sus.append({'start': round(i / FPS, 2), 'end': round(j / FPS, 2), 'hz': round(float(np.median(f0[i:j + 1])), 1),
                        'note': note_name(float(np.median(f0[i:j + 1]))), 'confidence': round(float(conf[i:j + 1].mean()), 2),
                        'loudness_db': round(float(db[i:j + 1].mean()), 1)})
        i = j + 1
    res = {'source_duration_s': round(dur, 3), 'global_tempo': {'bpm': g_bpm, 'strength': g_str, 'candidates': g_cands},
           'tempo_map': tmap, 'beats_s': [round(float(b), 3) for b in beats], 'n_beats': len(beats),
           'section_boundaries': bnd, 'accents': accents, 'sustained_high_notes': sus, 'per_second': per_s,
           'method': 'numpy STFT 2048/512 @22.05k; spectral-flux onsets; ACF tempo; Ellis DP beats; '
                     'checkerboard novelty on beat-sync bands+chroma; HPS pitch (candidates only)'}
    Path(out).write_text(json.dumps(res, indent=1))
    print(json.dumps({'dur': res['source_duration_s'], 'bpm': g_bpm, 'cands': g_cands, 'beats': len(beats),
                      'boundaries': [b['t'] for b in bnd], 'accents': len(accents), 'sustained': len(sus)}))


if __name__ == '__main__':
    main()
