import sys, numpy as np, cv2
from PIL import Image, ImageFilter
from rembg import remove, new_session
from insightface.app import FaceAnalysis
S = sys.argv[1]; ses = new_session("u2net_human_seg"); ses2 = new_session("isnet-general-use"); USE2 = {"B10", "B12"}
app = FaceAnalysis(name="buffalo_l", root=S + "/models/insightface", providers=["CPUExecutionProvider"], allowed_modules=["detection"]); app.prepare(ctx_id=-1, det_size=(640, 640))
OUT = 512; tiles = []
for c in range(1, 14):
    cid = f"B{c:02d}"; im = Image.open(f"{S}/v3/{cid}_real.jpg").convert("RGB")
    if cid == "B12": 
        from PIL import ImageEnhance; im = ImageEnhance.Brightness(im).enhance(1.22)
    fs = app.get(cv2.cvtColor(np.array(im), cv2.COLOR_RGB2BGR)); f = max(fs, key=lambda f: f.bbox[2] - f.bbox[0]).bbox
    cx, cy = (f[0] + f[2]) / 2, (f[1] + f[3]) / 2; s = (f[2] - f[0]) * 2.5
    box = (int(cx - s / 2), int(cy - s * 0.40), int(cx + s / 2), int(cy + s * 0.60))
    cr = im.crop(box).resize((OUT - 48, OUT - 48), Image.LANCZOS)
    a = np.asarray(remove(cr, session=ses2 if cid in USE2 else ses, only_mask=True))
    if cid == "B09":
        e = np.zeros_like(a); cv2.ellipse(e, (int((cx - box[0]) / (box[2] - box[0]) * (OUT - 48) + OUT * 0.07), int(OUT * 0.60)), (int(OUT * 0.26), int(OUT * 0.60)), 0, 0, 360, 255, -1); a = np.minimum(a, cv2.GaussianBlur(e, (0, 0), 6))
    m = (a > 128).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    # keep the component under the face centre
    fx, fy = int((cx - box[0]) / (box[2] - box[0]) * (OUT - 48)), int((cy - box[1]) / (box[3] - box[1]) * (OUT - 48))
    k = lab[min(fy, OUT - 49), min(fx, OUT - 49)] or (1 + np.argmax(st[1:, 4]))
    m = (lab == k).astype(np.uint8) * 255
    m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
    # flat bottom: cut at the crop bottom so shoulders end cleanly
    mi = Image.fromarray(m).filter(ImageFilter.GaussianBlur(1.2))
    pad = Image.new("RGBA", (OUT, OUT)); body = cr.convert("RGBA"); body.putalpha(mi)
    border = Image.new("L", (OUT, OUT)); border.paste(mi, (24, 24)); border = border.filter(ImageFilter.MaxFilter(21)).filter(ImageFilter.GaussianBlur(1.5))
    sh = Image.new("RGBA", (OUT, OUT)); sh.putalpha(border.point(lambda v: int(v * 0.45))); sh = sh.transform((OUT, OUT), Image.AFFINE, (1, 0, -6, 0, 1, -9)).filter(ImageFilter.GaussianBlur(7))
    pad.alpha_composite(sh); white = Image.new("RGBA", (OUT, OUT), (255, 255, 255, 255)); white.putalpha(border); pad.alpha_composite(white)
    pad.alpha_composite(body, (24, 24))
    pad.save(f"{cid}.png"); tiles.append(pad)
sheet = Image.new("RGBA", (OUT * 7, OUT * 2), (40, 20, 40, 255))
for i, t in enumerate(tiles): sheet.alpha_composite(t, ((i % 7) * OUT, (i // 7) * OUT))
sheet.convert("RGB").resize((OUT * 7 // 2, OUT)).save("sheet.jpg", quality=88)
