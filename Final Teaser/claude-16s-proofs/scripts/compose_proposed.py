"""Compose the PROPOSED 15.0 s timeline (proof frames only) at 1080x1920/30.
Every layer is separate and re-orderable; Adrian can rebuild it in an NLE from PROPOSED_EDL.csv.
usage: compose_proposed.py out_dir first_frame last_frame"""
import sys, os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFilter
W,H=1080,1920; FR='fr'
OUT,F0,F1=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); os.makedirs(OUT,exist_ok=True)
SHIFT=59
cache={}
def img(path):
    if path not in cache:
        cache[path]=cv2.imread(path).astype(np.float32)/255. if os.path.exists(path) else None
    return cache[path]
def src(n): return img(f'{FR}/src/{min(max(n,0),495):04d}.jpg')
def asset(name,k): return img(f'{FR}/{name}/{k:04d}.jpg') if k>=0 else None
def screen(a,b,g=1.0): return 1-(1-a)*(1-np.clip(b*g,0,1))
def zoom(im,s,cx=W/2,cy=H/2):
    if abs(s-1)<1e-4: return im
    M=np.float32([[s,0,cx-s*cx],[0,s,cy-s*cy]])
    r=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REFLECT)
    return r[...,None] if im.ndim==3 and r.ndim==2 else r
def ease(u): u=min(max(u,0),1); return 1-(1-u)**3
def smooth(u): u=min(max(u,0),1); return u*u*(3-2*u)
# poster: original program JPEG (941x1671) -> 1080x1918, centred on 1920
P=cv2.imread('assets/poster_program.jpeg'); P=cv2.resize(P,(1080,1918),interpolation=cv2.INTER_LANCZOS4)
POSTER=np.zeros((H,W,3),np.float32); POSTER[1:1919]=P.astype(np.float32)/255.; POSTER[0]=POSTER[1]; POSTER[1919]=POSTER[1918]
# info plate (dark red glass, gold rule) behind the 3D date/venue text
def plate():
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    sh=Image.new('RGBA',(W,H),(0,0,0,0)); ds=ImageDraw.Draw(sh); ds.rounded_rectangle((44,838,1036,1118),40,fill=(0,0,0,170))
    sh=sh.filter(ImageFilter.GaussianBlur(22)); im=Image.alpha_composite(im,sh); d=ImageDraw.Draw(im)
    d.rounded_rectangle((40,826,1040,1106),38,fill=(70,8,16,226),outline=(240,196,90,255),width=6)
    d.rounded_rectangle((54,840,1026,1092),30,outline=(255,226,140,110),width=2)
    a=np.asarray(im).astype(np.float32)/255.; return a[...,[2,1,0]],a[...,3:4]
PL_RGB,PL_A=plate()
def over(base,rgb,a): return base*(1-a)+rgb*a
def txt(dirn,n):
    p=f'{FR}/{dirn}/{n:04d}.png'
    if not os.path.exists(p): return None
    t=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255.; return t[...,:3],t[...,3:4]
def shadow(a,dx=10,dy=16,blur=17,op=0.55):
    s=cv2.GaussianBlur(a[...,0],(0,0),blur); s=np.roll(np.roll(s,dy,0),dx,1); return (s*op)[...,None]

def frame(o):
    # ---- picture track V1 ----
    if o<=29: f=src(o)                                   # E1 seal, 1x
    elif o<=60: f=src(30+2*(o-30))                       # E2 smoke opening, 2x
    elif o<66: f=src(o+32)                               # E3 burst, 1x
    elif o<=345:
        duo=src(o+SHIFT)
        land=1.07-0.07*ease((o-66)/22)                  # "landing" push 7%->0 over 0.73 s
        duo=zoom(duo,land,540,900)
        if o<77: f=src(o+32)*(1-smooth((o-66)/11))+duo*smooth((o-66)/11)
        else: f=duo
        if 330<=o<=345: f=zoom(f,1+0.05*smooth((o-330)/15),540,900)   # accelerate into the cut
    else: f=None
    if o>=341:   # poster with slow 4% push
        po=zoom(POSTER,1+0.045*smooth((o-341)/154),540,965)
        if o<=349 and f is not None: f=f*(1-smooth((o-341)/8))+po*smooth((o-341)/8)
        else: f=po
    # ---- light & particle track V2 (screen blends, existing V5/V6 Muse library) ----
    k=o-63
    if 0<=k<13: f=screen(f,asset('V5_light_hit_t2',k),0.5)          # reveal hit
    k=o-73
    if 0<=k<18: f=screen(f,asset('A3_light_leak',k),0.35)            # warm leak after reveal
    k=o-140
    if 0<=k<78: f=screen(f,asset('M6_confetti',k),0.42)              # confetti on CHRISTMAS PARTY NA!
    k=o-339
    if 0<=k<13: f=screen(f,asset('V5_light_hit_t2',k),0.85)          # poster hit
    k=o-352
    if 0<=k<45: f=screen(f,asset('A2_shine',k),0.75)                 # gold shine across poster
    k=o-400
    if 0<=k<78: f=screen(f,asset('M6_confetti',k),0.5)               # confetti on the date pop
    # ---- graphics track V3: info plate + 3D words ----
    if o>=401:
        u=ease((o-401)/9); s=0.86+0.14*u
        a=np.clip(zoom(PL_A,s,540,966),0,1)*u; rgb=zoom(PL_RGB,s,540,966)
        f=over(f,rgb,a)
    for d in ('txt_hero','txt_end'):
        t=txt(d,o)
        if t: rgb,a=t; f=f*(1-shadow(a)); f=over(f,rgb,a)
    return np.clip(f,0,1)

for o in range(F0,F1+1):
    cv2.imwrite(f'{OUT}/{o:04d}.png',(frame(o)*255+0.5).astype(np.uint8))
print('frames',F0,F1)
