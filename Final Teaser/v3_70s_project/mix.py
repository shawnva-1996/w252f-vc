#!/usr/bin/env python3
"""Audio for the 70 s director review (no new score yet: owner will add Suno 1A after the storyline is final).

Input: the approved draft's own audio, split by Demucs (htdemucs, two stems) into vocals.wav + no_vocals.wav.
  python3 -m demucs --two-stems=vocals -n htdemucs -o sep master.wav
  python3 mix.py sep/htdemucs/master/vocals.wav sep/htdemucs/master/no_vocals.wav mix.wav

What it does (all timings = the approved draft's, which the picture keeps):
  * dialogue untouched; draft music ducked ~4.5 dB under every spoken word (envelope from the vocal stem)
  * dance archive 30.9-35.9 s lifted +2 dB
  * the three silent graphic holds (program reveal, rules insert, end card) get an ORIGINAL synthesized
    Christmas chime + warm pad (made here, no third-party audio), end card resolves on a chord with a
    reverb tail that is silent by the last frame
  * loudness -14 LUFS integrated, true peak <= -1.0 dBTP, 48 kHz stereo
"""
import sys, subprocess, numpy as np, wave

SR = 48000
DUR = 70.0
N = int(SR * DUR)

def load(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                         capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).reshape(-1, 2).copy()
    out = np.zeros((N, 2), np.float32); out[: min(N, len(a))] = a[:N]
    return out

voc, mus = load(sys.argv[1]), load(sys.argv[2])
OUT = sys.argv[3]

# ---- speech envelope -> ducking gain
hop = SR // 100
mono = voc.mean(1)
rms = np.sqrt(np.add.reduceat(mono ** 2, np.arange(0, N, hop)) / hop + 1e-12)
db = 20 * np.log10(rms + 1e-9)
speech = (db > -38).astype(np.float32)
# hold 150 ms, attack 60 ms, release 350 ms
g = np.ones_like(speech); duck = 10 ** (-4.5 / 20)
state = 1.0; hold = 0
for i, s in enumerate(speech):
    if s: hold = 15
    target = duck if hold > 0 else 1.0
    hold -= 1
    coef = 1 / 6 if target < state else 1 / 35
    state += (target - state) * coef
    g[i] = state
gain = np.repeat(g, hop)[:N]
if len(gain) < N: gain = np.pad(gain, (0, N - len(gain)), constant_values=1)

def seg(t0, t1, fade=0.25):
    m = np.zeros(N, np.float32); a, b = int(t0 * SR), int(t1 * SR); f = int(fade * SR)
    m[a:b] = 1
    m[a:a + f] *= np.linspace(0, 1, f); m[b - f:b] *= np.linspace(1, 0, f)
    return m

gain *= 1 + (10 ** (2 / 20) - 1) * seg(30.93, 35.93, 0.3)
mix = voc + mus * gain[:, None]

# ---- original chime / pad sound design for the silent graphic holds
t = np.arange(N) / SR
def bell(f0, start, dur=2.6, amp=0.18):
    s = np.zeros(N, np.float32); a = int(start * SR); n = min(int(dur * SR), N - a)
    if n <= 0: return s
    tt = np.arange(n) / SR
    tone = sum(w * np.sin(2 * np.pi * f0 * r * tt) * np.exp(-tt * d) for r, w, d in
               [(1, 1.0, 2.2), (2.0, 0.45, 3.5), (3.01, 0.22, 5.0), (4.17, 0.12, 7.0)])
    att = np.minimum(1, tt / 0.004)
    s[a:a + n] = amp * tone * att
    return s
def pad(freqs, start, end, amp=0.05, fin=0.6, fout=1.2):
    s = np.zeros(N, np.float32); a, b = int(start * SR), int(end * SR); tt = np.arange(b - a) / SR
    v = sum(np.sin(2 * np.pi * f * tt + 0.3 * np.sin(2 * np.pi * 0.2 * tt)) + 0.5 * np.sin(2 * np.pi * f * 1.003 * tt) for f in freqs)
    env = np.minimum(1, tt / fin) * np.minimum(1, (end - start - tt) / fout).clip(0, 1)
    s[a:b] = amp * v * env / len(freqs)
    return s
def whoosh(start, dur=0.55, amp=0.10):
    s = np.zeros(N, np.float32); a = int(start * SR); n = int(dur * SR)
    rng = np.random.default_rng(7); x = rng.normal(0, 1, n)
    k = np.linspace(0.02, 0.35, n)  # rising one-pole low-pass
    y = np.zeros(n); acc = 0
    for i in range(n): acc += k[i] * (x[i] - acc); y[i] = acc
    env = np.sin(np.pi * np.linspace(0, 1, n)) ** 2
    s[a:a + n] = amp * y * env / (np.abs(y).max() + 1e-9)
    return s

C5, E5, G5, A5, C6, D6, E6, G6 = 523.25, 659.26, 783.99, 880.0, 1046.5, 1174.66, 1318.5, 1567.98
sd = np.zeros(N, np.float32)
# program reveal 17.27-20.40
sd += whoosh(16.95)
for i, f in enumerate([C6, E6, G6, C6 * 2]): sd += bell(f, 17.30 + i * 0.16, amp=0.10)
sd += pad([261.63, 329.63, 392.0], 17.3, 20.75, amp=0.10)
# rules insert 47.43-51.73
for i, f in enumerate([G5, C6, E6]): sd += bell(f, 47.50 + i * 0.2, amp=0.08)
sd += pad([220.0, 261.63, 329.63, 392.0], 47.45, 52.05, amp=0.09)
# end card 65.13-70.0: rising arpeggio then a held C-major chord that rings out by ~69.8 s
for i, f in enumerate([C5, E5, G5, C6, E6, G6]): sd += bell(f, 65.15 + i * 0.13, dur=3.2, amp=0.09)
sd += bell(C6, 66.2, dur=3.4, amp=0.07) + bell(E6, 66.2, dur=3.4, amp=0.05)
sd += pad([130.81, 196.0, 261.63, 329.63, 392.0], 65.1, 69.85, amp=0.13, fin=0.4, fout=2.4)
# simple stereo spread + small room reverb
sdl = sd.copy(); sdr = np.roll(sd, int(0.011 * SR))
def verb(x):
    y = x.copy()
    for d, gdb in [(0.087, -9), (0.153, -11), (0.231, -13), (0.379, -16), (0.557, -19), (0.811, -23)]:
        y[int(d * SR):] += x[:-int(d * SR)] * 10 ** (gdb / 20)
    return y
sdl, sdr = verb(sdl), verb(sdr)
mix[:, 0] += sdl; mix[:, 1] += sdr

# ---- the end must be silent on the last frame
fade = seg(0, 69.95, 0.001); tail = int(69.0 * SR)
mix[tail:] *= np.linspace(1, 0, N - tail)[:, None] ** 1.5

tmp = OUT + ".pre.wav"
with wave.open(tmp, "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
# two-pass loudnorm to -14 LUFS / -1 dBTP
import json, re
p1 = subprocess.run(["ffmpeg", "-hide_banner", "-i", tmp, "-af", "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json", "-f", "null", "-"],
                    capture_output=True, text=True).stderr
m = json.loads(p1[p1.rindex("{"):p1.rindex("}") + 1])
af = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
      f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,"
      f"alimiter=limit=0.89:level=false,aresample={SR}")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", af, "-ar", str(SR), OUT], check=True)
print("mix ->", OUT)
