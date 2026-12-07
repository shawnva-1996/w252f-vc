"""Machine-neutral job state, single-writer lock, checkpoint and cross-computer resume.

Small state (JSON + cached Gemini observations) is zipped into a checkpoint after every milestone.
No credentials, no absolute paths, no media inside it. Media is re-fetched by Drive file id (link-shared
event folder) or from the camera backup folder, and verified by sha256.
"""
import json
import os
import platform
import shutil
import socket
import time
import zipfile
from pathlib import Path

from .util import read_json, write_json, log, sha256

STATE_FILES = ['config.json', 'manifest.json', 'selections.json', 'teams.json', 'titles.json', 'music.json',
               'edl.json', 'locks.json', 'timings.json', 'gemini_state.json', 'approvals.json']
STALE_S = 600


def writer_id():
    return f'{socket.gethostname()}:{os.getpid()}'


def acquire(work, state_dir=None, takeover=False):
    """One authoritative timeline writer. The lock lives next to the shared state when a state dir exists."""
    lock = Path(state_dir or work) / 'writer.json'
    cur = read_json(lock)
    me = {'writer': writer_id(), 'host': socket.gethostname(), 'os': platform.system(), 'heartbeat': time.time()}
    if cur and cur.get('host') != me['host'] and time.time() - cur.get('heartbeat', 0) < STALE_S and not takeover:
        raise SystemExit(f'Another writer is active: {cur["host"]} ({int(time.time() - cur["heartbeat"])} s ago). '
                         f'Use --takeover only after that machine has stopped.')
    if cur and cur.get('host') != me['host']:
        log('taking over writer lock', previous=cur.get('host'))
    write_json(lock, me)
    return lock


def heartbeat(lock):
    d = read_json(lock, {})
    d['heartbeat'] = time.time()
    write_json(lock, d)


def checkpoint(work, state_dir=None, label='auto', with_sections=False):
    work = Path(work)
    ck = work / 'checkpoints'
    ck.mkdir(exist_ok=True)
    name = f'state_{time.strftime("%Y%m%d_%H%M%S")}_{label}.zip'
    path = ck / name
    with zipfile.ZipFile(path, 'w', zipfile.ZIP_DEFLATED) as z:
        for f in STATE_FILES:
            if (work / f).exists():
                z.write(work / f, f)
        for f in sorted((work / 'obs_cache').glob('*.json')):
            z.write(f, 'obs_cache/' + f.name)
        for f in sorted((work / 'qa').glob('*.json')) if (work / 'qa').exists() else []:
            z.write(f, 'qa/' + f.name)
    latest = ck / 'state_latest.zip'
    shutil.copyfile(path, latest)
    out = {'checkpoint': str(path.relative_to(work)), 'bytes': path.stat().st_size}
    if state_dir:
        sd = Path(state_dir)
        sd.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, sd / name)
        shutil.copyfile(path, sd / 'state_latest.zip')
        if with_sections and (work / 'sections').exists():
            dst = sd / 'sections'
            dst.mkdir(exist_ok=True)
            for f in (work / 'sections').glob('S0*_v*.*'):
                if not (dst / f.name).exists() or (dst / f.name).stat().st_size != f.stat().st_size:
                    shutil.copyfile(f, dst / f.name)
        out['exported_to'] = str(sd)
    log('checkpoint', **out)
    return out


def restore(zip_path, work):
    work = Path(work)
    work.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(zip_path) as z:
        for n in z.namelist():
            if '..' in n or n.startswith('/'):
                continue
            z.extract(n, work)
    log('state restored', files=len(list(work.glob('*.json'))))


def refetch_media(work, camera_backup=None, sections_dir=None):
    """Re-download / re-copy missing originals, verify hashes. Returns summary."""
    from .ingest import Manifest, drive_download_public
    work = Path(work)
    m = Manifest(work)
    got, missing, bad = 0, [], []
    for mid, e in m.media.items():
        dst = work / e['file']
        if dst.exists() and sha256(dst) == e['sha256']:
            continue
        dst.parent.mkdir(parents=True, exist_ok=True)
        ok = False
        for s in e['sources']:
            try:
                if s.get('drive_id'):
                    drive_download_public(s['drive_id'], dst)
                elif s.get('ref', '').startswith('local:') and s.get('root') and (Path(s['root']) / s['rel']).exists():
                    shutil.copyfile(Path(s['root']) / s['rel'], dst)  # same Drive-for-Desktop / card path on this machine
                if not (dst.exists() and sha256(dst) == e['sha256']) and camera_backup:
                    cand = Path(camera_backup) / f'{mid}_{s["name"]}'
                    if cand.exists():
                        shutil.copyfile(cand, dst)
                if dst.exists() and sha256(dst) == e['sha256']:
                    ok = True
                    break
            except Exception as ex:
                log('refetch failed', media_id=mid, err=str(ex)[:100])
        if ok:
            got += 1
        elif dst.exists():
            bad.append(mid)
        else:
            missing.append(mid)
    if sections_dir and Path(sections_dir).exists():
        (work / 'sections').mkdir(exist_ok=True)
        for f in Path(sections_dir).glob('S0*_v*.*'):
            if not (work / 'sections' / f.name).exists():
                shutil.copyfile(f, work / 'sections' / f.name)
    res = {'refetched': got, 'missing': missing, 'hash_mismatch': bad}
    log('refetch', refetched=got, missing=len(missing), bad=len(bad))
    return res
