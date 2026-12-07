"""HDR (HLG / PQ, BT.2020) -> SDR BT.709 tone mapping with ffmpeg's built-in lut3d.

Why: Homebrew ffmpeg on the event Mac has no zscale/libplacebo, and the old fallback (colorspace filter) only
converted the matrix: HLG/PQ phone clips came out flat and washed. A 3D LUT needs nothing extra.

Pipeline: YUV (bt2020nc, limited) -> RGB 16-bit (still HLG/PQ encoded) -> lut3d -> BT.709 gamma RGB -> YUV bt709.
LUT maths (BT.2408 style): decode to display light with 203 cd/m2 as reference white, compress highlights with a
max(RGB) shoulder (hue preserved) towards the source peak, BT.2020 -> BT.709 primaries in linear light,
soft gamut clip, BT.1886 (2.4) encode. Reference white maps to 100 % SDR-ish (0.92), so faces look normal.

`sdr_to_hlg` is the inverse, used only to fabricate HLG TEST clips (rehearsal), never on event footage.
"""
from pathlib import Path

import numpy as np

REF_WHITE = 203.0
M2020_TO_709 = np.array([[1.6605, -0.5876, -0.0728], [-0.1246, 1.1329, -0.0083], [-0.0182, -0.1006, 1.1187]])
M709_TO_2020 = np.linalg.inv(M2020_TO_709)


def hlg_inv_oetf(e):
    a, b, c = 0.17883277, 0.28466892, 0.55991073
    e = np.clip(e, 0, 1)
    return np.where(e <= 0.5, e * e / 3.0, (np.exp((e - c) / a) + b) / 12.0)


def hlg_oetf(l):
    a, b, c = 0.17883277, 0.28466892, 0.55991073
    l = np.clip(l, 0, 1)
    return np.where(l <= 1 / 12, np.sqrt(3 * l), a * np.log(np.maximum(12 * l - b, 1e-12)) + c)


def pq_eotf(e):
    m1, m2, c1, c2, c3 = 0.1593017578125, 78.84375, 0.8359375, 18.8515625, 18.6875
    p = np.power(np.clip(e, 0, 1), 1 / m2)
    return 10000.0 * np.power(np.maximum(p - c1, 0) / (c2 - c3 * p), 1 / m1)


def shoulder(x, peak, knee=0.80):
    """Identity below knee; exponential shoulder that reaches exactly 1.0 at `peak` (relative to ref white).
    Slope is ~1 at the knee (continuous), so mid-tones and faces are untouched."""
    if peak <= 1.0:
        return np.minimum(x, 1.0)
    span, a = 1.0 - knee, 1.0 / (1.0 - knee)
    norm = 1 - np.exp(-a * (peak - knee))
    d = np.clip(x - knee, 0, peak - knee)
    return np.where(x <= knee, x, knee + span * (1 - np.exp(-a * d)) / norm)


def hdr_rgb_to_sdr(rgb, transfer='hlg', peak_nits=1000.0, white=0.92):
    if transfer == 'hlg':
        scene = hlg_inv_oetf(rgb)
        ys = scene @ np.array([0.2627, 0.6780, 0.0593])
        disp = peak_nits * np.power(np.maximum(ys, 1e-9), 0.2)[..., None] * scene  # OOTF, system gamma 1.2
    else:
        disp = pq_eotf(rgb)
        peak_nits = min(peak_nits, 4000.0)
    rel = disp / REF_WHITE
    m = np.max(rel, axis=-1, keepdims=True)
    mapped = shoulder(m, peak_nits / REF_WHITE)
    rel = rel * np.where(m > 1e-9, mapped / np.maximum(m, 1e-9), 1.0)
    lin709 = rel @ M2020_TO_709.T
    # soft gamut clip: pull out-of-gamut colours towards their luma instead of hard-clipping channels
    y = lin709 @ np.array([0.2126, 0.7152, 0.0722])
    lo = np.min(lin709, axis=-1)
    t = np.where(lo < 0, y / np.maximum(y - lo, 1e-9), 1.0)[..., None]
    lin709 = y[..., None] + (lin709 - y[..., None]) * np.clip(t, 0, 1)
    lin709 = np.clip(lin709 * white, 0, 1)
    return np.power(lin709, 1 / 2.4)


def sdr_to_hlg(rgb, white=0.92):
    """Inverse (approx.) for fabricating HLG test clips only."""
    lin = np.power(np.clip(rgb, 0, 1), 2.4) / white
    lin2020 = lin @ M709_TO_2020.T
    disp = np.clip(lin2020, 0, None) * REF_WHITE / 1000.0  # display light relative to 1000 nit peak
    ys = disp @ np.array([0.2627, 0.6780, 0.0593])
    scene = disp / np.power(np.maximum(ys, 1e-9), 0.2 / 1.2)[..., None]
    return hlg_oetf(np.clip(scene, 0, 1))


def write_cube(path, fn, n=33):
    g = np.linspace(0, 1, n)
    b, gg, r = np.meshgrid(g, g, g, indexing='ij')  # .cube: red varies fastest
    rgb = np.stack([r, gg, b], axis=-1).reshape(-1, 3)
    out = fn(rgb)
    with open(path, 'w') as f:
        f.write(f'TITLE "{Path(path).stem}"\nLUT_3D_SIZE {n}\nDOMAIN_MIN 0 0 0\nDOMAIN_MAX 1 1 1\n')
        np.savetxt(f, out, fmt='%.6f')
    return path


def ensure_luts(d):
    d = Path(d)
    d.mkdir(parents=True, exist_ok=True)
    files = {'hlg': d / 'hlg_to_sdr709_v1.cube', 'pq': d / 'pq_to_sdr709_v1.cube'}
    if not files['hlg'].exists():
        write_cube(files['hlg'], lambda x: hdr_rgb_to_sdr(x, 'hlg'))
    if not files['pq'].exists():
        write_cube(files['pq'], lambda x: hdr_rgb_to_sdr(x, 'pq'))
    return files


def hdr_filter(transfer, lut_dir, fps=None, max_side=1920):
    """ffmpeg filter chain: HDR yuv (bt2020) -> SDR yuv420p10le bt709 limited. transfer: 'arib-std-b67' or 'smpte2084'.
    Drops to the output frame rate and downscales (to fit max_side) BEFORE the LUT: 4K60 -> 1080p30 is 8x less work."""
    luts = ensure_luts(lut_dir)
    lut = luts['pq' if transfer == 'smpte2084' else 'hlg']
    p = str(lut).replace('\\', '/').replace(':', '\\:').replace("'", "\\'")
    pre = f'fps={fps},' if fps else ''
    return (f"{pre}scale=w={max_side}:h={max_side}:force_original_aspect_ratio=decrease:flags=bicubic:"
            f"in_color_matrix=bt2020:in_range=auto:out_range=pc,format=gbrp16le,"
            f"lut3d=file='{p}':interp=tetrahedral,"
            f"scale=out_color_matrix=bt709:out_range=tv,format=yuv420p10le,"
            f"setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv")
