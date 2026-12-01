#!/usr/bin/env python3
"""Put each celebrant's REAL face onto their approved Muse clip (consent on record 2026-12-01).
Same route as Bigasan v5 (music-video/v5/swap_v5.py): InsightFace buffalo_l detection +
106-pt landmarks + ArcFace embedding, inswapper_128, pasted through a feathered face-hull
mask so no square edge shows. CPU only. Every clip shows one person, so the largest face
per frame is swapped; frames with no face are left as shot.

Models (both reachable from the Claude cloud sandbox via GitHub releases):
  insightface buffalo_l.zip  https://github.com/deepinsight/insightface/releases/download/v0.7/buffalo_l.zip
  inswapper_128.onnx         https://github.com/facefusion/facefusion-assets/releases/download/models-3.0.0/inswapper_128.onnx
  layout: MODELS/insightface/models/buffalo_l/*.onnx and MODELS/inswapper_128.onnx

  face_swap.py --models DIR --photo real.jpg --src clip.mp4 --out out.mp4 [--start 1 --end 6]
  face_swap.py --models DIR --photo real.jpg --still frame.jpg --out out.jpg
"""
import argparse, json, subprocess, sys
import cv2, numpy as np, insightface
from insightface.app import FaceAnalysis

ap = argparse.ArgumentParser()
ap.add_argument("--models", required=True); ap.add_argument("--photo", required=True, action="append", help="repeat for several photos of the same person; identities are averaged")
ap.add_argument("--restore", type=float, default=0.0, help="0-1 blend of GFPGAN 1.4 face restoration after the swap (models/gfpgan_1.4.onnx)")
ap.add_argument("--src"); ap.add_argument("--still"); ap.add_argument("--out", required=True)
ap.add_argument("--start", type=float, default=0); ap.add_argument("--end", type=float, default=1e9)
ap.add_argument("--feather", type=float, default=0.06)
a = ap.parse_args()

app = FaceAnalysis(name="buffalo_l", root=a.models + "/insightface", providers=["CPUExecutionProvider"],
                   allowed_modules=["detection", "landmark_2d_106", "recognition"])
app.prepare(ctx_id=-1, det_size=(640, 640), det_thresh=0.3)
swapper = insightface.model_zoo.get_model(a.models + "/inswapper_128.onnx", providers=["CPUExecutionProvider"])

def biggest(fs): return max(fs, key=lambda f: (f.bbox[2] - f.bbox[0]) * (f.bbox[3] - f.bbox[1])) if fs else None
srcs = [biggest(app.get(cv2.imread(p))) for p in a.photo]
if any(x is None for x in srcs): sys.exit("no face found in one of the real photos")
src = srcs[0]
if len(srcs) > 1:
    e = np.mean([x.normed_embedding for x in srcs], axis=0); n = np.linalg.norm(e)
    src.embedding = e / n * np.linalg.norm(srcs[0].embedding)  # inswapper reads .normed_embedding = embedding/|embedding|
import onnxruntime as ort
gfp = ort.InferenceSession(a.models + "/gfpgan_1.4.onnx", providers=["CPUExecutionProvider"]) if a.restore > 0 else None
FFHQ = np.array([[0.37691676, 0.46864664], [0.62285697, 0.46912813], [0.50123859, 0.61331904],
                 [0.39308822, 0.72541100], [0.61150205, 0.72490465]], np.float32) * 512

def restore(img, kps):
    M = cv2.estimateAffinePartial2D(kps.astype(np.float32), FFHQ, method=cv2.LMEDS)[0]
    crop = cv2.warpAffine(img, M, (512, 512), borderMode=cv2.BORDER_REPLICATE)
    x = (crop[:, :, ::-1].astype(np.float32) / 255 - 0.5) / 0.5
    y = gfp.run(None, {"input": x.transpose(2, 0, 1)[None]})[0][0].transpose(1, 2, 0)
    y = ((np.clip(y, -1, 1) + 1) / 2 * 255)[:, :, ::-1].astype(np.uint8)
    y = cv2.addWeighted(y, a.restore, crop, 1 - a.restore, 0)
    return cv2.warpAffine(y, cv2.invertAffineTransform(M), (img.shape[1], img.shape[0]), borderMode=cv2.BORDER_REPLICATE)

def swap(frame):
    tgt = biggest(app.get(frame))
    if tgt is None: return frame, False
    sw = swapper.get(frame.copy(), tgt, src, paste_back=True)
    if gfp is not None: sw = restore(sw, tgt.kps)
    lm = tgt.landmark_2d_106.astype(np.float32)
    hull = cv2.convexHull(lm)
    top = lm[:, 1].min(); h = lm[:, 1].max() - top
    hull = np.concatenate([hull.reshape(-1, 2), (hull.reshape(-1, 2) - [0, h * 0.18])]).astype(np.float32)  # lift to cover forehead
    m = np.zeros(frame.shape[:2], np.float32); cv2.fillConvexPoly(m, cv2.convexHull(hull).astype(np.int32), 1.0)
    w = tgt.bbox[2] - tgt.bbox[0]; k = max(3, int(w * a.feather) | 1)
    m = cv2.GaussianBlur(cv2.erode(m, np.ones((k, k), np.uint8)), (0, 0), k / 2)[..., None]
    return (sw * m + frame * (1 - m)).astype(np.uint8), True

if a.still:
    out, ok = swap(cv2.imread(a.still)); cv2.imwrite(a.out, out); print("swapped" if ok else "no face"); sys.exit()

cap = cv2.VideoCapture(a.src); fps = cap.get(cv2.CAP_PROP_FPS); W = int(cap.get(3)); H = int(cap.get(4))
cap.set(cv2.CAP_PROP_POS_MSEC, a.start * 1000)
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                        "-r", str(fps), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "medium",
                        "-pix_fmt", "yuv420p", a.out], stdin=subprocess.PIPE)
n = hit = 0
while True:
    ok, f = cap.read()
    if not ok or n / fps >= a.end - a.start: break
    f, s = swap(f); hit += s; n += 1; enc.stdin.write(f.tobytes())
enc.stdin.close(); enc.wait()
print(json.dumps({"out": a.out, "frames": n, "swapped": hit, "fps": fps}))
