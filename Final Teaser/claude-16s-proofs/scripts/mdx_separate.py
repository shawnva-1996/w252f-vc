"""MDX-Net (UVR Kim_Vocal_2) vocal separation, numpy + onnxruntime, CPU.
usage: python3 mdx_separate.py model.onnx in.wav out_vocals.wav out_music.wav"""
import sys, numpy as np, soundfile as sf, onnxruntime as ort
model, inp, ov, om = sys.argv[1:5]
N_FFT, HOP, DIM_F, DIM_T = 7680, 1024, 3072, 256
CHUNK = HOP * (DIM_T - 1); TRIM = N_FFT // 2; GEN = CHUNK - 2 * TRIM
win = np.hanning(N_FFT + 1)[:-1].astype(np.float32)
NB = N_FFT // 2 + 1
def stft(x):  # x [C, CHUNK] center=True reflect
    xp = np.pad(x, ((0, 0), (N_FFT // 2, N_FFT // 2)), mode="reflect")
    idx = np.arange(DIM_T)[:, None] * HOP + np.arange(N_FFT)[None]
    fr = xp[:, idx] * win  # C,T,N
    return np.fft.rfft(fr, axis=-1).transpose(0, 2, 1)  # C,F,T
def istft(S):  # C,F,T
    fr = np.fft.irfft(S.transpose(0, 2, 1), n=N_FFT, axis=-1) * win
    L = N_FFT + HOP * (DIM_T - 1); y = np.zeros((S.shape[0], L)); w = np.zeros(L)
    for t in range(DIM_T):
        y[:, t * HOP:t * HOP + N_FFT] += fr[:, t]; w[t * HOP:t * HOP + N_FFT] += win ** 2
    y /= np.maximum(w, 1e-8)
    return y[:, N_FFT // 2:N_FFT // 2 + CHUNK]
x, sr = sf.read(inp, dtype="float32"); assert sr == 44100
x = x.T if x.ndim == 2 else np.stack([x, x]); n = x.shape[1]
pad = GEN - n % GEN
xp = np.concatenate([np.zeros((2, TRIM)), x, np.zeros((2, pad + TRIM))], 1).astype(np.float32)
sess = ort.InferenceSession(model, providers=["CPUExecutionProvider"])
out = []
for i in range(0, xp.shape[1] - 2 * TRIM, GEN):
    seg = xp[:, i:i + CHUNK]
    S = stft(seg)[:, :DIM_F]  # 2,F,T complex
    inp4 = np.stack([S[0].real, S[0].imag, S[1].real, S[1].imag])[None].astype(np.float32)
    o = sess.run(None, {"input": inp4})[0][0]
    So = np.zeros((2, NB, DIM_T), np.complex64)
    So[0, :DIM_F] = o[0] + 1j * o[1]; So[1, :DIM_F] = o[2] + 1j * o[3]
    out.append(istft(So)[:, TRIM:-TRIM])
voc = np.concatenate(out, 1)[:, :n]
sf.write(ov, voc.T, sr, subtype="FLOAT"); sf.write(om, (x - voc).T, sr, subtype="FLOAT")
print("done", voc.shape)
