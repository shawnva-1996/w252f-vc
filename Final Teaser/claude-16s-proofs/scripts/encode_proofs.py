import subprocess, os, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
os.makedirs('out',exist_ok=True); os.makedirs('fr/lab',exist_ok=True)
FONT=ImageFont.truetype('k3d/fonts/Poppins-ExtraBold.ttf',40); SM=ImageFont.truetype('k3d/fonts/Poppins-ExtraBold.ttf',26)
def label(text,sub,col):
    im=Image.new('RGBA',(1080,1920),(0,0,0,0)); d=ImageDraw.Draw(im)
    w=max(d.textlength(text,font=FONT),d.textlength(sub,font=SM))+56
    d.rounded_rectangle((28,40,28+w,150),26,fill=(0,0,0,175),outline=col,width=4)
    d.text((56,50),text,font=FONT,fill=col); d.text((56,104),sub,font=SM,fill=(235,235,235,255))
    return im
def run(c): subprocess.run(c,check=True)
X264=['-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-r','30']
AAC=['-c:a','aac','-b:a','256k','-ar','48000','-ac','2','-movflags','+faststart']
def seq(pattern,start,n,audio,a0,dur,out,fade=0.12,lab=None):
    vf='format=yuv420p'
    inp=['-framerate','30','-start_number',str(start),'-i',pattern]
    fc=f"[0:v]trim=end_frame={n},setpts=PTS-STARTPTS[v0];"
    if lab:
        lab.save('fr/lab/l.png'); inp+=['-i','fr/lab/l.png']; fc+="[v0][1:v]overlay=0:0[v];"; ai=2
    else: fc+="[v0]null[v];"; ai=1
    inp+=['-ss',f'{a0:.4f}','-t',f'{dur:.4f}','-i',audio]
    fc+=f"[{ai}:a]aresample=48000,apad,atrim=0:{dur:.4f},afade=t=in:d=0.01,afade=t=out:st={dur-fade:.4f}:d={fade}[a]"
    run(['ffmpeg','-v','error','-y',*inp,'-filter_complex',fc,'-map','[v]','-map','[a]',*X264,*AAC,'-t',f'{dur:.4f}',out])
GOLD=(255,214,90,255); CY=(120,230,255,255)
MIX='audio/proposed_16s_mix.wav'; ORIG='src/src.wav'
# PROOF 1 reveal
seq('fr/src/%04d.jpg',0,246,ORIG,0,246/30,'out/_p1A.mp4',lab=label('A · CURRENT','teaser 0.00-8.20 s, untouched',CY))
seq('fr/B/%04d.png',0,188,MIX,0,188/30,'out/_p1B.mp4',lab=label('B · PROPOSED','same lines, 1.97 s sooner',GOLD))
seq('fr/B/%04d.png',0,188,MIX,0,188/30,'out/PROOF1_reveal_B_clean.mp4')
# PROOF 2 end card
seq('fr/src/%04d.jpg',352,144,ORIG,352/30,144/30,'out/_p2A.mp4',fade=0.05,lab=label('A · CURRENT','teaser 11.73-16.53 s, untouched',CY))
seq('fr/B/%04d.png',293,203,MIX,293/30,203/30,'out/_p2B.mp4',fade=0.05,lab=label('B · PROPOSED','16.53 s cut, poster readable 4.9 s',GOLD))
seq('fr/B/%04d.png',293,203,MIX,293/30,203/30,'out/PROOF2_endcard_B_clean.mp4',fade=0.05)
for p in ('1_reveal','2_endcard'):
    k=p[0]
    run(['ffmpeg','-v','error','-y','-i',f'out/_p{k}A.mp4','-i',f'out/_p{k}B.mp4','-filter_complex','[0:v][0:a][1:v][1:a]concat=n=2:v=1:a=1[v][a]','-map','[v]','-map','[a]',*X264,*AAC,f'out/PROOF{p}_AB.mp4'])
print('ok')
