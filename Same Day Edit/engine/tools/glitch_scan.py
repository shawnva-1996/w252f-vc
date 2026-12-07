"""Find decoded-but-broken frames: a frame that differs strongly from BOTH neighbours while the neighbours match
each other (cuts and fast pans don't trigger this). Prints output times."""
import subprocess, sys, numpy as np
f = sys.argv[1]; W, H = 320, 180
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], capture_output=True).stdout
v = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
d = np.abs(np.diff(v, axis=0)).mean((1, 2))            # d[i] = |f[i+1]-f[i]|
skip = np.abs(v[2:] - v[:-2]).mean((1, 2))            # |f[i+1]-f[i-1]|
hits = []
for i in range(1, len(v) - 1):
    a, b, c = d[i - 1], d[i], skip[i - 1]
    if min(a, b) > 6 and min(a, b) > 2.2 * c:
        hits.append((i, round(min(a, b), 1), round(c, 1)))
for i, m, c in hits:
    print(f'{i / 30:8.2f}s frame {i}  spike {m}  neighbours {c}')
print('frames', len(v), 'suspect', len(hits))
