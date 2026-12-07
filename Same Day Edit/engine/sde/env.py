"""Machine preflight ("doctor"): OS, tools, encoders actually tested, disk reserve, keys present.
Never prints key values."""
import os
import platform
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from .util import log, free_gb

# Ordered preference. Each is TESTED with a real 1 s 1080p encode before use.
ENCODERS = [
    ('h264_videotoolbox', ['-c:v', 'h264_videotoolbox', '-b:v', '18M', '-maxrate', '24M', '-profile:v', 'high',
                           '-allow_sw', '0', '-realtime', '0']),
    ('h264_nvenc', ['-c:v', 'h264_nvenc', '-preset', 'p5', '-rc', 'vbr', '-cq', '19', '-b:v', '18M', '-profile:v', 'high']),
    ('h264_qsv', ['-c:v', 'h264_qsv', '-global_quality', '20', '-profile:v', 'high']),
    ('libx264', ['-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-profile:v', 'high',
                 '-x264-params', 'open-gop=0']),
]
COMMON_V = ['-pix_fmt', 'yuv420p', '-r', '30', '-g', '30', '-bf', '0',
            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv',
            '-video_track_timescale', '15360']


def test_encoder(name, args, seconds=2):
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / 't.mp4'
        cmd = ['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', f'testsrc2=s=1920x1080:r=30:d={seconds}'] + args + COMMON_V + [str(out)]
        t = time.monotonic()
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
        el = time.monotonic() - t
        ok = r.returncode == 0 and out.exists() and out.stat().st_size > 1000
        return ok, round(seconds * 30 / el, 1) if ok else 0.0, (r.stderr.strip().splitlines() or [''])[-1][:160]


def pick_encoder(force=None):
    """Return (name, args, fps_measured). Software x264 is the guaranteed fallback."""
    results = {}
    for name, args in ENCODERS:
        if force and name != force:
            continue
        ok, fps, err = test_encoder(name, args)
        results[name] = {'ok': ok, 'encode_fps_1080p': fps, 'err': '' if ok else err}
        if ok:
            return name, args, results
    return None, None, results


def has_filter(name):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-filters'], capture_output=True, text=True)
    return any(line.split()[1:2] == [name] for line in r.stdout.splitlines() if len(line.split()) > 1)


def doctor(work_dir, reserve_gb=10.0, prefer_gb=15.0, force_encoder=None):
    rep = {'os': platform.platform(), 'machine': platform.machine(), 'cpus': os.cpu_count(),
           'python': platform.python_version()}
    for tool in ('ffmpeg', 'ffprobe', 'git', 'node'):
        rep[tool] = bool(shutil.which(tool))
    if rep['ffmpeg']:
        rep['ffmpeg_version'] = subprocess.run(['ffmpeg', '-version'], capture_output=True, text=True).stdout.split('\n')[0][:60]
        rep['zscale'] = has_filter('zscale')
        rep['tonemap'] = has_filter('tonemap')
        name, args, res = pick_encoder(force_encoder)
        rep['encoder'] = name
        rep['encoder_tests'] = res
    rep['free_gb'] = round(free_gb(work_dir), 1)
    rep['disk_ok'] = rep['free_gb'] >= reserve_gb
    rep['disk_preferred'] = rep['free_gb'] >= prefer_gb
    rep['gemini_keys'] = len([k for k in os.environ.get('GEMINI_API_KEYS', os.environ.get('GEMINI_API_KEY', '')).replace(';', ',').split(',') if k.strip()])
    try:
        import numpy  # noqa
        import PIL  # noqa
        rep['numpy_pillow'] = True
    except ImportError:
        rep['numpy_pillow'] = False
    try:
        import cv2  # noqa
        rep['opencv'] = True
    except ImportError:
        rep['opencv'] = False
    blockers = []
    if not rep['ffmpeg'] or not rep['ffprobe']:
        blockers.append('install ffmpeg (mac: brew install ffmpeg; win: winget install ffmpeg; linux: apt install ffmpeg)')
    if rep.get('ffmpeg') and not rep.get('encoder'):
        blockers.append('no working H.264 encoder')
    if not rep['disk_ok']:
        blockers.append(f'free disk {rep["free_gb"]} GB < reserve {reserve_gb} GB')
    if not rep['numpy_pillow']:
        blockers.append('pip install numpy pillow')
    warnings = []
    if not rep['gemini_keys']:
        warnings.append('no GEMINI_API_KEYS: analysis falls back to manual selection')
    if not rep['opencv']:
        warnings.append('no opencv: M05/M06 photo tracks must come from the cached track file (pip install opencv-python-headless)')
    if not rep.get('zscale'):
        warnings.append('ffmpeg lacks zscale: fine, HDR clips use the built-in LUT tone map (sde/hdrlut.py, tools/hdr_selftest.py)')
    rep['blockers'], rep['warnings'] = blockers, warnings
    rep['ready'] = not blockers
    log('doctor', ready=rep['ready'], encoder=rep.get('encoder'), free_gb=rep['free_gb'])
    return rep
