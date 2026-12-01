import sys,cv2,numpy as np,json
from insightface.app import FaceAnalysis
S=sys.argv[1]
app=FaceAnalysis(name="buffalo_l",root=S+"/models/insightface",providers=["CPUExecutionProvider"],allowed_modules=["detection","landmark_2d_106"])
app.prepare(ctx_id=-1,det_size=(640,640),det_thresh=0.3)
def ear(p,idx): q=p[idx]; return float(np.ptp(q[:,1])/max(np.ptp(q[:,0]),1))
out={}
for c in range(1,14):
    cid=f"B{c:02d}"; r=[]
    for k in range(1,151,2):
        im=cv2.imread(f"{S}/seq2/{cid}/{k:03d}.jpg"); im=cv2.resize(im,(960,540)); fs=app.get(im)
        if not fs: r.append([k,None]); continue
        f=max(fs,key=lambda f:(f.bbox[2]-f.bbox[0])); p=f.landmark_2d_106
        r.append([k,round((ear(p,list(range(33,43)))+ear(p,list(range(87,97))))/2,4)])
    out[cid]=r; print(cid,[x for x in r if x[0] in (19,21)],max(r,key=lambda x:x[1] or 0),flush=True)
json.dump(out,open(S+"/ks/ear3.json","w"))
