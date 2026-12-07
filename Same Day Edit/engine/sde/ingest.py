"""Dual-channel ingest into ONE media manifest.

Channel A: Google Drive (phones upload to PHOTOS/VIDEOS).
  - 'drive_public' : folder shared by link; listed via embeddedfolderview, bytes via drive.usercontent.
  - 'local' pointing at a Google Drive for Desktop / rclone-mounted folder also works.
Channel B: cameras / SD readers / AirDrop / any local folder ('local').

Every file: completed-file detection -> atomic copy (.part -> rename) -> sha256 -> dedup ->
ffprobe + short decode test -> orientation/HDR flags -> role + tags. Originals are never moved,
renamed or deleted at the source.
"""
import csv
import html
import os
import re
import shutil
import threading
import time
import urllib.parse
import urllib.request
from pathlib import Path

from .util import (VIDEO_EXT, PHOTO_EXT, log, ffprobe, sha256, read_json, write_json, run)

ROLE_RE = re.compile(r'(?<![A-Za-z0-9])(V[1-4]|P[1-3])(?![0-9])', re.I)
FLAG_RE = re.compile(r'(?<![A-Za-z])(ESSENTIAL|LAST|KEEP|PRIORITY)(?![A-Za-z])', re.I)
# Preview placeholders / rehearsal media are marked in their names: never authentic event footage, whatever folder
# they end up in (the event job hard-rejects synthetic media).
SYNTH_RE = re.compile(r'PLACEHOLDER|SYNTHETIC', re.I)
SKIP_DIRS = {'SDE_Output', 'SDE_CAMERA_BACKUP', '.sde', 'proxies', '__MACOSX', '.Trashes', '.Spotlight-V100', '.fseventsd'}
HDR_TRC = {'smpte2084', 'arib-std-b67'}
ROLE_KIND = {'V1': 'video', 'V2': 'video', 'V3': 'video', 'V4': 'video', 'P1': 'photo', 'P2': 'photo', 'P3': 'photo'}
# Default editorial home for each role (Claude/director may re-assign per window).
ROLE_SECTIONS = {'V1': ['S01', 'S02', 'S06'], 'V2': ['S03', 'S04', 'S06'], 'V3': ['S02', 'S03', 'S05'],
                 'V4': ['S05', 'S06', 'S02'], 'P1': ['S04'], 'P2': ['S02', 'S03'], 'P3': ['S05', 'S06']}


class Manifest:
    """JSON manifest, atomic writes, keyed by media_id (= first 16 hex of sha256)."""

    def __init__(self, work):
        self.path = Path(work) / 'manifest.json'
        self.data = read_json(self.path, {'media': {}, 'seen_sources': {}})

    def save(self):
        write_json(self.path, self.data)

    @property
    def media(self):
        return self.data['media']


def load_roster(path):
    """Private roster: {"names": {"almond": "V1", ...}}. Never committed (names are private)."""
    if not path or not Path(path).exists():
        return {}
    return {k.lower(): v.upper() for k, v in read_json(path, {}).get('names', {}).items()}


def load_tags(path):
    """Human tags CSV (private): match,role,category,team_id,team_verified,essential,winner_reveal,permission,notes.
    'match' is a filename, a media_id prefix or a Drive file id."""
    if not path or not Path(path).exists():
        return []
    with open(path, newline='') as f:
        return [r for r in csv.DictReader(f) if (r.get('match') or '').strip()]


def _bool(v):
    if v is None or str(v).strip() == '':
        return None
    return str(v).strip().lower() in ('1', 'true', 'yes', 'y')


def detect_role(text, roster):
    m = ROLE_RE.search(text)
    if m:
        return m.group(1).upper()
    low = text.lower()
    for name, role in roster.items():
        if re.search(r'(?<![a-z])' + re.escape(name) + r'(?![a-z])', low):
            return role
    return None


def probe_media(path):
    """Validate + describe one file. Returns dict with status ok|corrupt|unsupported."""
    ext = Path(path).suffix.lower()
    info = {'kind': 'video' if ext in VIDEO_EXT else 'photo' if ext in PHOTO_EXT else 'other'}
    if info['kind'] == 'other':
        return {**info, 'status': 'unsupported'}
    if info['kind'] == 'photo':
        try:
            from PIL import Image, ImageOps
            with Image.open(path) as im:
                im = ImageOps.exif_transpose(im)
                w, h = im.size
                im.load()
            return {**info, 'status': 'ok', 'w': w, 'h': h, 'orientation': 'portrait' if h > w else 'landscape'}
        except Exception as e:  # HEIC without pillow-heif, truncated JPEG, ...
            try:
                p = ffprobe(path)
                v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]
                return {**info, 'status': 'ok', 'w': v['width'], 'h': v['height'],
                        'orientation': 'portrait' if v['height'] > v['width'] else 'landscape', 'note': 'decoded by ffmpeg'}
            except Exception:
                return {**info, 'status': 'corrupt', 'error': str(e)[:200]}
    try:
        p = ffprobe(path)
    except Exception as e:
        return {**info, 'status': 'corrupt', 'error': str(e)[:200]}
    vs = [s for s in p['streams'] if s['codec_type'] == 'video' and s.get('disposition', {}).get('attached_pic') != 1]
    if not vs:
        return {**info, 'status': 'corrupt', 'error': 'no video stream'}
    v = vs[0]
    aus = [s for s in p['streams'] if s['codec_type'] == 'audio']
    rot = 0
    for sd in v.get('side_data_list', []) or []:
        if 'rotation' in sd:
            rot = int(round(float(sd['rotation'])))
    rot = int(v.get('tags', {}).get('rotate', rot)) % 360
    w, h = int(v['width']), int(v['height'])
    dw, dh = (h, w) if rot in (90, 270) else (w, h)
    num, den = (v.get('avg_frame_rate') or '0/1').split('/')
    fps = float(num) / float(den) if float(den) else 0.0
    dur = float(p['format'].get('duration') or v.get('duration') or 0)
    trc = v.get('color_transfer', '')
    out = {**info, 'w': w, 'h': h, 'rotation': rot, 'display_w': dw, 'display_h': dh,
           'orientation': 'portrait' if dh > dw else 'landscape', 'fps': round(fps, 3), 'duration': round(dur, 3),
           'vcodec': v.get('codec_name'), 'pix_fmt': v.get('pix_fmt'), 'color_transfer': trc,
           'hdr': trc in HDR_TRC or (v.get('pix_fmt', '').endswith('10le') and v.get('color_primaries') == 'bt2020'),
           'audio': bool(aus), 'audio_rate': int(aus[0].get('sample_rate', 0)) if aus else 0,
           'creation_time': p['format'].get('tags', {}).get('creation_time')}
    if dur <= 0.3:
        return {**out, 'status': 'corrupt', 'error': 'zero/short duration'}
    # Decode test at start and near the end (catches truncated uploads / dead cards) without a full decode.
    for ss in (0, max(0, dur - 1.5)):
        r = run(['ffmpeg', '-v', 'error', '-xerror', '-ss', f'{ss:.2f}', '-i', path, '-t', '1', '-map', '0:v:0',
                 '-f', 'null', '-'], check=False, timeout=120)
        if r.returncode != 0:
            return {**out, 'status': 'corrupt', 'error': ('decode failed at %.1fs: ' % ss) + r.stderr[-160:]}
    return {**out, 'status': 'ok'}


# ---------------- Channel A: public-link Drive folder ----------------
_ENTRY = re.compile(r'<div class="flip-entry" id="entry-([^"]+)".*?<div class="flip-entry-title">([^<]*)</div>', re.S)
_FOLDER_HINT = re.compile(r'id="entry-([^"]+)"[^>]*>\s*<div class="flip-entry-info">\s*<a href="https://drive\.google\.com/drive/folders/')


def _http(url, timeout=60):
    req = urllib.request.Request(url, headers={'User-Agent': 'sde-ingest/1.0'})
    return urllib.request.urlopen(req, timeout=timeout)


def drive_list_public(folder_id, prefix='', depth=0):
    """Recursive listing of a link-shared folder. Yields (file_id, relative_path). No credentials needed."""
    page = _http(f'https://drive.google.com/embeddedfolderview?id={folder_id}').read().decode('utf-8', 'replace')
    folders = set(_FOLDER_HINT.findall(page))
    for fid, title in _ENTRY.findall(page):
        title = html.unescape(title).strip()
        if fid in folders or ('/folders/' + fid) in page:
            if depth < 6 and title not in SKIP_DIRS:
                yield from drive_list_public(fid, f'{prefix}{title}/', depth + 1)
        else:
            yield fid, prefix + title


def drive_download_public(file_id, dst, timeout=1800):
    dst = Path(dst)
    part = dst.with_name(dst.name + '.part')
    url = f'https://drive.usercontent.google.com/download?id={file_id}&export=download&confirm=t'
    with _http(url, timeout=timeout) as r, open(part, 'wb') as f:
        ctype = r.headers.get('Content-Type', '')
        if 'text/html' in ctype:
            raise IOError('Drive returned an HTML page (not shared by link, or quota/virus-scan page)')
        shutil.copyfileobj(r, f, 8 << 20)
    os.replace(part, dst)


# ---------------- ingest core ----------------
class Ingestor:
    def __init__(self, work, sources, roster_path=None, tags_path=None, settle_s=3.0, backup_dir=None, excluded=None):
        self.work = Path(work)
        self.orig = self.work / 'originals'
        self.orig.mkdir(parents=True, exist_ok=True)
        self.m = Manifest(work)
        self.sources = sources
        self.roster = load_roster(roster_path)
        self.tags = load_tags(tags_path)
        self.settle_s = settle_s
        self.backup_dir = Path(backup_dir) if backup_dir else None
        self._sizes = {}
        # Rehearsal/sample media that must never enter this job (sha256 and source refs from `init --exclude-from`).
        self.excluded = excluded or {'sha256': [], 'refs': []}
        self._ex_sha, self._ex_refs = set(self.excluded.get('sha256', [])), set(self.excluded.get('refs', []))
        self.stats = {'new': 0, 'dup': 0, 'corrupt': 0, 'skipped_incomplete': 0, 'errors': 0, 'offline_sources': 0,
                      'excluded_rehearsal': 0}

    # -- completed-file detection for local folders: size+mtime unchanged across a settle window
    def _stable(self, p):
        st = p.stat()
        key, sig, now = str(p), (st.st_size, st.st_mtime_ns), time.monotonic()
        prev = self._sizes.get(key)
        if prev is None or prev[0] != sig:
            self._sizes[key] = (sig, now)
            return False
        return st.st_size > 0 and now - prev[1] >= self.settle_s

    def scan_local(self, src):
        root = Path(src['path']).expanduser()
        if not root.exists():
            self.stats['offline_sources'] += 1
            log('source offline', source=src.get('name', str(root)))
            return
        for p in sorted(root.rglob('*')):
            if not p.is_file() or p.name.startswith('.') or p.suffix in ('.part', '.tmp', '.crdownload'):
                continue
            if any(part in SKIP_DIRS for part in p.relative_to(root).parts):
                continue
            ext = p.suffix.lower()
            if ext not in VIDEO_EXT and ext not in PHOTO_EXT:
                continue
            ref = f'local:{src.get("name", root.name)}:{p.relative_to(root).as_posix()}'
            st = p.stat()
            seen = self.m.data['seen_sources'].get(ref)
            if seen and seen.get('size') == st.st_size and seen.get('mtime') == int(st.st_mtime):
                continue
            if not self._stable(p):
                self.stats['skipped_incomplete'] += 1
                continue
            self._admit(src, ref, p.name, p.relative_to(root).as_posix(), lambda dst, p=p: shutil.copyfile(p, dst),
                        size=st.st_size, mtime=int(st.st_mtime))

    def scan_drive_public(self, src):
        try:
            entries = list(drive_list_public(src['folder_id']))
        except Exception as e:
            self.stats['offline_sources'] += 1
            log('drive listing failed (offline?)', err=str(e)[:120])
            return
        for fid, rel in entries:
            ext = Path(rel).suffix.lower()
            if ext not in VIDEO_EXT and ext not in PHOTO_EXT:
                continue
            ref = f'drive:{fid}'
            if ref in self.m.data['seen_sources']:
                continue
            self._admit(src, ref, Path(rel).name, rel, lambda dst, fid=fid: drive_download_public(fid, dst), drive_id=fid)

    def _admit(self, src, ref, name, rel, fetch, **meta):
        if ref in self._ex_refs:
            self.m.data['seen_sources'][ref] = {'excluded': True, **{k: v for k, v in meta.items() if k in ('size', 'mtime')}}
            self.stats['excluded_rehearsal'] += 1
            return
        tmp = self.orig / f'.incoming_{abs(hash(ref))}{Path(name).suffix.lower()}'
        try:
            fetch(tmp)
            digest = sha256(tmp)
        except Exception as e:
            tmp.unlink(missing_ok=True)
            self.stats['errors'] += 1
            log('fetch failed', ref=ref[:60], err=str(e)[:160])
            return
        mid = digest[:16]
        if digest in self._ex_sha:
            tmp.unlink(missing_ok=True)
            self.m.data['seen_sources'][ref] = {'excluded': True, **{k: v for k, v in meta.items() if k in ('size', 'mtime')}}
            self.stats['excluded_rehearsal'] += 1
            log('excluded rehearsal/sample media', name=name)
            self.m.save()
            return
        self.m.data['seen_sources'][ref] = {'media_id': mid, **{k: v for k, v in meta.items() if k in ('size', 'mtime')}}
        source_rec = {'ref': ref, 'channel': src.get('channel', 'B' if src['type'] == 'local' else 'A'),
                      'name': name, 'rel': rel, **({'root': str(src['path'])} if src.get('path') else {}),
                      **({'drive_id': meta['drive_id']} if 'drive_id' in meta else {})}
        if mid in self.m.media:
            tmp.unlink(missing_ok=True)
            e = self.m.media[mid]
            if ref not in [s['ref'] for s in e['sources']]:
                e['sources'].append(source_rec)
            self.stats['dup'] += 1
            log('duplicate', media_id=mid, name=name)
            self.m.save()
            return
        final = self.orig / f'{mid}{Path(name).suffix.lower()}'
        os.replace(tmp, final)
        info = probe_media(final)
        role = detect_role(rel, self.roster) or src.get('role')
        entry = {'media_id': mid, 'sha256': digest, 'file': final.relative_to(self.work).as_posix(),
                 'size': final.stat().st_size, 'sources': [source_rec], 'role': role,
                 'added_at': time.strftime('%Y-%m-%dT%H:%M:%S'), **info,
                 'flags': sorted({f.upper() for f in FLAG_RE.findall(rel)}),
                 'synthetic': bool(src.get('synthetic')) or bool(SYNTH_RE.search(rel))}
        if entry['kind'] == 'photo' and role is None and src.get('default_kind') == 'photo':
            entry['role'] = None
        self._apply_tags(entry)
        self.m.media[mid] = entry
        self.stats['corrupt' if entry['status'] == 'corrupt' else 'new'] += 1
        log('ingested', media_id=mid, kind=entry['kind'], status=entry['status'], role=entry['role'],
            orient=entry.get('orientation'), hdr=entry.get('hdr', False))
        self.m.save()
        if self.backup_dir and entry['sources'][0]['channel'] == 'B':
            threading.Thread(target=self._backup, args=(final, name, mid), daemon=True).start()

    def _backup(self, path, name, mid):
        """Asynchronous camera backup into a Drive-synced folder (never on the playback critical path)."""
        try:
            dst = self.backup_dir / f'{mid}_{name}'
            if not dst.exists():
                from .util import atomic_copy
                atomic_copy(path, dst)
            log('backed up', media_id=mid)
        except Exception as e:
            log('backup failed (will retry next run)', media_id=mid, err=str(e)[:100])

    def _apply_tags(self, e):
        names = {s['name'] for s in e['sources']} | {s.get('drive_id', '') for s in e['sources']}
        for t in self.tags:
            m = t['match'].strip()
            if m in names or e['media_id'].startswith(m):
                for k in ('role', 'category', 'team_id', 'notes'):
                    if (t.get(k) or '').strip():
                        e[k] = t[k].strip()
                for k in ('team_verified', 'essential', 'winner_reveal', 'permission', 'private_material',
                          'external_analysis_permission'):
                    b = _bool(t.get(k))
                    if b is not None:
                        e[k] = b
                # Winners: only a human tag with a named verifier counts. File names, Gemini and Claude never set this.
                wv = _bool(t.get('winner_verified'))
                by = (t.get('verified_by') or '').strip()
                if wv is True and by:
                    e['winner_verified'], e['winner_verified_by'] = True, by
                elif wv is not None:
                    e['winner_verified'] = False
                    if wv is True:
                        log('winner_verified ignored: verified_by is empty', media_id=e['media_id'])

    def retag_all(self):
        for e in self.m.media.values():
            self._apply_tags(e)
        self.m.save()

    def scan(self):
        for src in self.sources:
            if src['type'] == 'local':
                self.scan_local(src)
            elif src['type'] == 'drive_public':
                self.scan_drive_public(src)
        self.retag_all()
        return self.stats


def scan_until_settled(ing, max_rounds=3):
    """Local files need two looks to prove they stopped growing; run a couple of rounds."""
    for _ in range(max_rounds):
        ing.scan()
        if not ing.stats['skipped_incomplete']:
            break
        ing.stats['skipped_incomplete'] = 0
        time.sleep(ing.settle_s + 0.2)
    return ing.stats
