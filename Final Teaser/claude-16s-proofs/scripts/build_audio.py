"""Proposed 16.0 s audio for the Paskong Pinoy teaser (proof timeline).
Dialogue = owner's unedited original (clean, no music) aligned +4.0412 s to the teaser.
Music/SFX = current teaser mix (envelope part) + MDX-separated music stem (duo part) + current end SFX.
Out timeline: duo section shifted earlier by 59 frames (1.9667 s)."""
import numpy as np, soundfile as sf, subprocess
SR=44100; T=496/30; N=int(T*SR); SHIFT=59/30; RAWOFF=4.0412
mix,_=sf.read('src/src.wav'); mus,_=sf.read('audio/music.wav'); raw,_=sf.read('src/raw.wav')
def seg(x,a,b): return x[int(a*SR):int(b*SR)]
def place(dst,src,at,fade_in=0.0,fade_out=0.0,gain=1.0):
    s=src.copy()*gain; n=len(s)
    if fade_in: k=int(fade_in*SR); s[:k]*=np.linspace(0,1,k)[:,None]
    if fade_out: k=int(fade_out*SR); s[-k:]*=np.linspace(1,0,k)[:,None]
    i=int(at*SR); m=min(n,len(dst)-i); dst[i:i+m]+=s[:m]
bed=np.zeros((N,2)); dia=np.zeros((N,2))
# envelope: teaser 0-1.0, then 2.05-3.08 (skip the slow smoke middle), burst 3.08-3.40
place(bed,seg(mix,0,1.03),0,fade_out=0.03)
place(bed,seg(mix,2.02,3.10),1.0,fade_in=0.03,fade_out=0.03)          # burst at teaser 3.07 -> out ~2.03
place(bed,seg(mix,3.08,3.45),2.06,fade_in=0.02,fade_out=0.15)
# duo music bed (separated), teaser 4.10-13.30 -> out 2.13-11.33
place(bed,seg(mus,4.10,13.30),4.10-SHIFT,fade_in=0.12,fade_out=0.05)
# music ring-out: last 1.2 s of bed through a long echo, from out 11.2
tail=seg(mus,12.10,13.30)*np.hanning(int(1.2*SR)*2)[int(1.2*SR):,None]**0.3
# synthetic stereo hall IR (RT60 ~3.6 s), deterministic seed
from scipy.signal import fftconvolve, butter, sosfilt
rng=np.random.default_rng(252); L=int(8.0*SR); t=np.arange(L)/SR
ir=rng.standard_normal((L,2))*np.exp(-6.91*t/20.0)[:,None]; ir[:int(0.02*SR)]=0
ir=sosfilt(butter(2,4000,'low',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(tail[:,c],ir[:,c]) for c in range(2)],1)
ref=np.sqrt((tail[:int(0.8*SR)]**2).mean()); post=np.sqrt((wet[int(1.2*SR):int(2.2*SR)]**2).mean())
wet*=2.2*ref/(post+1e-12)            # ring-out sits ~5 dB under the bed it continues
k=np.arange(len(wet))/SR; db=np.where(k<3.0,0,-32*np.clip((k-3.0)/3.4,0,1)**1.6); wet*=(10**(db/20))[:,None]
place(bed,wet,12.10-SHIFT,fade_in=0.3)
# current end SFX (poster sparkle), teaser 13.45-16.46 -> out 11.48
place(bed,seg(mix,13.40,16.46),13.40-SHIFT-0.18,fade_in=0.02,fade_out=0.8)
# dialogue: raw 0-9.43 (teaser 4.04-13.47)
place(dia,seg(raw,0.0,9.35),RAWOFF-SHIFT,fade_in=0.01,fade_out=0.08)
sf.write('audio/_bed.wav',bed,SR,subtype='FLOAT'); sf.write('audio/_dia.wav',dia,SR,subtype='FLOAT')
fc=('[1:a]highpass=f=85,afftdn=nr=8:nf=-40,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1.0:g=3,'
    'acompressor=threshold=-22dB:ratio=3:attack=8:release=120:makeup=2,volume=3dB,asplit=2[d][key];'
    '[0:a]equalizer=f=1800:t=q:w=1.5:g=-3,volume=-4dB[b];'
    '[b][key]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=300:makeup=1[bd];'
    '[bd][d]amix=inputs=2:normalize=0,alimiter=limit=0.89:attack=3:release=60[out]')
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/_bed.wav','-i','audio/_dia.wav','-filter_complex',fc,'-map','[out]','-ar','48000','-c:a','pcm_f32le','audio/_premaster.wav'],check=True)
# final 0.35 s fade so the last frame is silent
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/_premaster.wav','-af',f'afade=t=out:st={T-0.35:.4f}:d=0.35','-c:a','pcm_f32le','audio/_pm2.wav'],check=True); import os; os.replace('audio/_pm2.wav','audio/_premaster.wav')
# two-pass loudnorm to -14 LUFS / -1.5 dBTP
import json,re
o=subprocess.run(['ffmpeg','-hide_banner','-i','audio/_premaster.wav','-af','loudnorm=I=-14:TP=-1.5:LRA=9:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(o[o.rindex('{'):o.rindex('}')+1])
af=(f"loudnorm=I=-14:TP=-1.5:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
    f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
subprocess.run(['ffmpeg','-v','error','-y','-i','audio/_premaster.wav','-af',af,'-ar','48000','-c:a','pcm_s24le','audio/proposed_16s_mix.wav'],check=True)
print('premaster',j['input_i'],j['input_tp'])
