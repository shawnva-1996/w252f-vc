import sys, os, numpy as np, cv2
from PIL import Image
from multiprocessing import Pool
K = sys.argv[1]; f0, f1 = int(sys.argv[2]), int(sys.argv[3]); OUT = sys.argv[4]; W, H = 1920, 1080
os.makedirs(OUT, exist_ok=True)
def rgba(p): return np.asarray(Image.open(p).convert("RGBA"), np.float32) / 255
def over(dst, L, shadow=True):
    a = L[..., 3:4]
    if shadow:
        sa = cv2.GaussianBlur(np.roll(np.roll(L[..., 3], 22, 0), 14, 1), (0, 0), 17)[..., None] * 0.5
        dst = dst * (1 - sa)
    return dst * (1 - a) + L[..., :3] * a
def job(n):
    base = np.asarray(Image.open(f"{K}/base/{n:04d}.jpg").convert("RGB"), np.float32) / 255
    b, p, f = f"{K}/txt/back_{n:04d}.png", f"{K}/pers/{n:04d}.png", f"{K}/txt/front_{n:04d}.png"
    out = base
    if os.path.exists(b):
        out = over(out, rgba(b))
        if os.path.exists(p): out = over(out, rgba(p), shadow=False)
    if os.path.exists(f): out = over(out, rgba(f))
    Image.fromarray(np.clip(out * 255 + 0.5, 0, 255).astype(np.uint8)).save(f"{OUT}/{n:04d}.jpg", quality=95)
if __name__ == "__main__":
    with Pool(4) as pl: pl.map(job, range(f0, f1), chunksize=8)
    print("comp done")
