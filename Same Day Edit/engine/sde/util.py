"""Shared helpers: subprocess, ffprobe, hashing, atomic JSON, logging.
Standard library only (plus ffmpeg/ffprobe on PATH)."""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
from pathlib import Path

FPS = 30
W, H = 1920, 1080
ENGINE_DIR = Path(__file__).resolve().parent.parent
PREFLIGHT_DIR = ENGINE_DIR.parent / 'preflight'

VIDEO_EXT = {'.mp4', '.mov', '.m4v', '.mts', '.m2ts', '.mkv', '.avi', '.3gp', '.mxf'}
PHOTO_EXT = {'.jpg', '.jpeg', '.png', '.heic', '.heif', '.webp', '.tif', '.tiff'}
_LOG = None


def log(msg, **kv):
    """One concise line to stderr and the job log (keeps Claude context small)."""
    line = time.strftime('%H:%M:%S ') + msg + (' ' + json.dumps(kv, default=str) if kv else '')
    print(line, file=sys.stderr, flush=True)
    if _LOG:
        with open(_LOG, 'a') as f:
            f.write(line + '\n')


def set_log(path):
    global _LOG
    _LOG = Path(path)
    _LOG.parent.mkdir(parents=True, exist_ok=True)


def run(cmd, timeout=None, check=True, capture=False):
    r = subprocess.run([str(c) for c in cmd], stdout=subprocess.PIPE if capture else subprocess.DEVNULL,
                       stderr=subprocess.PIPE, timeout=timeout, text=True)
    if check and r.returncode != 0:
        raise RuntimeError(f'{cmd[0]} failed ({r.returncode}): {r.stderr[-1500:]}')
    return r


def ffprobe(path, count_frames=False, timeout=120):
    cmd = ['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json']
    if count_frames:
        cmd[3:3] = ['-count_frames']
    r = subprocess.run(cmd + [str(path)], capture_output=True, text=True, timeout=timeout)
    if r.returncode != 0:
        raise RuntimeError(r.stderr.strip()[-500:] or 'ffprobe failed')
    return json.loads(r.stdout)


def sha256(path, bufsize=8 << 20):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(bufsize), b''):
            h.update(b)
    return h.hexdigest()


def read_json(path, default=None):
    p = Path(path)
    if not p.exists():
        return default
    return json.loads(p.read_text())


def write_json(path, obj):
    """Atomic write: temp file + fsync + rename (safe if the machine dies mid-write)."""
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_name(p.name + '.tmp')
    with open(tmp, 'w') as f:
        json.dump(obj, f, indent=1, sort_keys=False, default=str)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp, p)


def atomic_copy(src, dst, expect_sha=None):
    """Copy to .part, verify hash, then rename. Returns sha256 of the copy."""
    dst = Path(dst)
    dst.parent.mkdir(parents=True, exist_ok=True)
    part = dst.with_name(dst.name + '.part')
    shutil.copyfile(src, part)
    digest = sha256(part)
    if expect_sha and digest != expect_sha:
        part.unlink(missing_ok=True)
        raise IOError(f'hash mismatch copying {src}')
    os.replace(part, dst)
    return digest


def free_gb(path):
    p = Path(path)
    while not p.exists():
        p = p.parent
    return shutil.disk_usage(p).free / 1e9


def frames(seconds):
    return int(round(seconds * FPS))


class Timer:
    """Records named durations into a dict (for the measured-timings report)."""

    def __init__(self, store):
        self.store = store

    def __call__(self, name):
        timer = self

        class _T:
            def __enter__(self):
                self.t = time.monotonic()

            def __exit__(self, *a):
                timer.store.setdefault(name, []).append(round(time.monotonic() - self.t, 3))
        return _T()
