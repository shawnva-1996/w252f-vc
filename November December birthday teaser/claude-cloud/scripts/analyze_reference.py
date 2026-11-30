import librosa, numpy as np, json, sys
p=sys.argv[1]
y,sr=librosa.load(p,sr=22050,mono=True)
dur=len(y)/sr
tempo,beats=librosa.beat.beat_track(y=y,sr=sr)
bt=librosa.frames_to_time(beats,sr=sr)
ibi=np.diff(bt)
chroma=librosa.feature.chroma_cqt(y=y,sr=sr).mean(axis=1)
maj=np.array([6.35,2.23,3.48,2.33,4.38,4.09,2.52,5.19,2.39,3.66,2.29,2.88]);mn=np.array([6.33,2.68,3.52,5.38,2.60,3.53,2.54,4.75,3.98,2.69,3.34,3.17])
names=['C','C#','D','D#','E','F','F#','G','G#','A','A#','B']
sc=[(np.corrcoef(np.roll(maj,i),chroma)[0,1],names[i]+' major') for i in range(12)]+[(np.corrcoef(np.roll(mn,i),chroma)[0,1],names[i]+' minor') for i in range(12)]
sc.sort(reverse=True)
rms=librosa.feature.rms(y=y)[0]; t=librosa.times_like(rms,sr=sr)
# segment boundaries
mfcc=librosa.feature.mfcc(y=y,sr=sr,n_mfcc=13)
bounds=librosa.segment.agglomerative(np.vstack([mfcc,librosa.feature.chroma_cqt(y=y,sr=sr)]),10)
bt2=librosa.frames_to_time(bounds,sr=sr)
cent=librosa.feature.spectral_centroid(y=y,sr=sr).mean()
out=dict(file=p,duration_s=round(dur,2),tempo_bpm=float(np.atleast_1d(tempo)[0]),median_ibi_s=float(np.median(ibi)),beat_count=len(bt),
 key_candidates=[(k,round(float(s),3)) for s,k in sc[:3]],segment_boundaries_s=[round(float(x),2) for x in bt2],
 rms_by_10s=[round(float(rms[(t>=a)&(t<a+10)].mean()),4) for a in range(0,int(dur),10)],spectral_centroid_hz=round(float(cent)))
print(json.dumps(out,indent=1))
