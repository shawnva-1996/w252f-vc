"""Blocky-frame scan of a master, mapped to EDL shots. Blockiness = gradient energy on a 16/32 px grid (at 640x360)
relative to the mean. Broken hardware-encoded frames score 1.4-2.0; clean footage ~1.0-1.2. Graphics items skipped."""
import json, subprocess, sys, numpy as np
f, edl_p = sys.argv[1], sys.argv[2]; W, H = 640, 360; thr = float(sys.argv[3]) if len(sys.argv) > 3 else 1.32
edl = json.load(open(edl_p))
items = [it for s in edl['segments'] for it in s['items']]
def item_at(n):
    for it in items:
        if it['f0'] <= n < it['f0'] + it['frames']:
            return it
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', f, '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo', '-'], stdout=subprocess.PIPE)
n, hits = 0, []
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    x = np.frombuffer(b, np.uint8).astype(np.float32).reshape(H, W)
    gx = np.abs(np.diff(x, axis=1)); gy = np.abs(np.diff(x, axis=0)); m = gx.mean() + gy.mean() + 1e-3
    s = max((gx[:, 15::16].mean() + gy[15::16, :].mean()) / m, (gx[:, 31::32].mean() + gy[31::32, :].mean()) / m)
    it = item_at(n)
    if s > thr and it and it['type'] in ('clip', 'split', 'strip5', 'photo'):
        hits.append((n, round(float(s), 2), it))
    n += 1
groups = []
for h in hits:
    if groups and h[0] - groups[-1][-1][0] <= 3: groups[-1].append(h)
    else: groups.append([h])
for g in groups:
    it = g[0][2]; n0 = g[0][0]
    src = it.get('media') or it.get('a') or it.get('clips')
    si = it.get('src_in')
    at = f' src {si + (n0 - it["f0"]) / 30:.2f}s' if si is not None else ''
    print(f'{n0 / 30:7.2f}s  {len(g)} frame(s)  peak {max(h[1] for h in g)}  {it["type"]} {src}{at}')
print('frames', n, 'groups', len(groups))
