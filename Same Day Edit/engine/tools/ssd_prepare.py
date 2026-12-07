"""External SSD check + event folder prep (macOS). No deletes, no formatting.

  python3 tools/ssd_prepare.py /Volumes/<SSD> [--gb 4]

1. Filesystem, free space, and whether the volume is writable.
2. Sequential write and read of a test file (F_NOCACHE: bypasses the RAM cache, so the read is the disk, not memory).
   The test file is removed afterwards.
3. Creates <SSD>/SDE/{job,backup,incoming_camera} (event job, master backups, camera cable drops). Existing folders
   are kept as they are.
Writes <SSD>/SDE/ssd_check.json and prints one JSON line. Verdict needs >= 200 MB/s both ways and >= 60 GB free.
"""
import argparse
import fcntl
import json
import os
import plistlib
import subprocess
import time
from pathlib import Path

F_NOCACHE = 48


def bench(path, gb):
    blk = os.urandom(8 << 20)  # incompressible
    n = int(gb * 1024 / 8)
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    fcntl.fcntl(fd, F_NOCACHE, 1)
    t = time.monotonic()
    for _ in range(n):
        os.write(fd, blk)
    os.fsync(fd)
    w = time.monotonic() - t
    os.close(fd)
    fd = os.open(path, os.O_RDONLY)
    fcntl.fcntl(fd, F_NOCACHE, 1)
    t = time.monotonic()
    while os.read(fd, 8 << 20):
        pass
    r = time.monotonic() - t
    os.close(fd)
    mb = n * 8
    return round(mb / w), round(mb / r)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('volume')
    ap.add_argument('--gb', type=float, default=4)
    a = ap.parse_args()
    v = Path(a.volume)
    if not (v.is_dir() and str(v).startswith('/Volumes/') and v.resolve() != Path('/')):
        raise SystemExit(f'{v} is not an external volume under /Volumes')
    info = plistlib.loads(subprocess.run(['diskutil', 'info', '-plist', str(v)], capture_output=True).stdout)
    st = os.statvfs(v)
    free_gb = round(st.f_bavail * st.f_frsize / 1e9, 1)
    res = {'volume': str(v), 'fs': info.get('FilesystemName') or info.get('FilesystemType'), 'protocol': info.get('BusProtocol'),
           'internal': info.get('Internal'), 'writable': info.get('WritableVolume'), 'free_gb': free_gb}
    if not res['writable']:
        raise SystemExit(json.dumps({**res, 'verdict': 'NOT WRITABLE (NTFS? use exFAT/APFS)'}))
    if free_gb < a.gb + 5:
        raise SystemExit(json.dumps({**res, 'verdict': 'not enough free space for the test'}))
    root = v / 'SDE'
    for d in ('job', 'backup', 'incoming_camera'):
        (root / d).mkdir(parents=True, exist_ok=True)
    tmp = root / '.sde_speedtest.bin'
    try:
        res['write_mb_s'], res['read_mb_s'] = bench(tmp, a.gb)
    finally:
        tmp.unlink(missing_ok=True)
    res['test_gb'] = a.gb
    ok = res['write_mb_s'] >= 200 and res['read_mb_s'] >= 200 and free_gb >= 60
    res['verdict'] = 'OK for the event job' if ok else 'USE WITH CARE: below 200 MB/s or < 60 GB free (see runbook)'
    res['folders'] = [str(root / d) for d in ('job', 'backup', 'incoming_camera')]
    res['checked_at'] = time.strftime('%Y-%m-%dT%H:%M:%S')
    (root / 'ssd_check.json').write_text(json.dumps(res, indent=1))
    print(json.dumps(res))


if __name__ == '__main__':
    main()
