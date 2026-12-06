"""sde - Paskong Pinoy same-day edit engine. Runs WITHOUT Claude: python3 sde_run.py <command> --work <dir>.
Every command prints one short JSON summary (cheap to read for a human or for Claude)."""
import argparse
import csv
import json
import shutil
import sys
import time
from pathlib import Path

from .util import FPS, log, set_log, read_json, write_json, Timer, PREFLIGHT_DIR, ENGINE_DIR, free_gb
from . import env as envmod

ASSET_FOLDER = '1hwKQwmzaZ4IVbB8vRX8sp0na8AMXyz2A'  # Muse M01-M06 (link-shared, no attendee media)
ASSET_SHA = {  # verified 4-5 Dec 2026 (frames match SDE_ASSET_MANIFEST.md)
    'M01_gold_opening.mp4': 'e9a12b125575', 'M02_parol_transition.mp4': '68b5e7e0f7b3', 'M03a_starburst.mp4': '2fd5d927b089',
    'M03b_ring_pulse.mp4': 'aaa3e2285dcc', 'M03c_confetti.mp4': '05bbf10e4340', 'M04_spotlight_frame.mp4': '680982fe4593',
    'M05_gallery_transition.mp4': '55de03a2d522', 'M06_photo_wall.mp4': 'a023d45e5d6a'}


def out(d):
    print(json.dumps(d, default=str))


def cfg(work):
    c = read_json(Path(work) / 'config.json')
    if not c:
        sys.exit('no config.json - run: sde.py init --work <dir> ...')
    return c


def enc_args(c):
    name = c['encoder']
    return dict(envmod.ENCODERS)[name] + envmod.COMMON_V


def timings(work):
    return read_json(Path(work) / 'timings.json', {})


def save_timings(work, t):
    write_json(Path(work) / 'timings.json', t)


# ---------------- commands ----------------
def cmd_doctor(a):
    rep = envmod.doctor(a.work or '.', force_encoder=a.encoder)
    out(rep)
    return 0 if rep['ready'] else 2


def cmd_init(a):
    work = Path(a.work)
    work.mkdir(parents=True, exist_ok=True)
    if (work / 'config.json').exists() and not a.force:
        sys.exit('config.json exists (use --force to overwrite)')
    rep = envmod.doctor(work, force_encoder=a.encoder)
    if not rep['ready']:
        out({'ready': False, 'blockers': rep['blockers']})
        return 2
    if a.synthetic_ok and a.drive_folder and not a.allow_drive_in_rehearsal:
        sys.exit('rehearsal jobs (--synthetic-ok) must not read a live Drive folder; '
                 'pass --allow-drive-in-rehearsal only for a separate sample-ingest test job')
    sources = []
    if a.drive_folder:
        sources.append({'type': 'drive_public', 'folder_id': a.drive_folder, 'channel': 'A', 'name': 'drive'})
    for p in a.camera or []:
        sources.append({'type': 'local', 'path': str(Path(p).expanduser()), 'channel': 'B', 'name': Path(p).name})
    for p in a.drive_sync or []:
        sources.append({'type': 'local', 'path': str(Path(p).expanduser()), 'channel': 'A', 'name': 'sync-' + Path(p).name})
    import subprocess
    commit = subprocess.run(['git', '-C', str(ENGINE_DIR), 'rev-parse', '--short', 'HEAD'], capture_output=True, text=True).stdout.strip()
    c = {'job_id': a.job_id or time.strftime('sde-%Y%m%d'), 'mode': a.mode, 'sources': sources, 'encoder': rep['encoder'],
         'encoder_tests': rep['encoder_tests'], 'repo_commit': commit, 'created': time.strftime('%Y-%m-%dT%H:%M:%S'),
         'host_os': rep['os'], 'assets_dir': 'assets', 'titles_dir': 'titles', 'music_dir': 'music',
         'state_dir': a.state_dir, 'camera_backup': a.camera_backup, 'roster': a.roster, 'tags': a.tags,
         'synthetic_ok': a.synthetic_ok,
         'consent': {'local_edit': a.local_edit_authorized_by or None,
                     'external_analysis': a.external_analysis_authorized_by or None}}
    write_json(work / 'config.json', c)
    if a.exclude_from:
        ex = {'sha256': [], 'refs': []}
        for jd in a.exclude_from:
            mm = read_json(Path(jd).expanduser() / 'manifest.json', {'media': {}, 'seen_sources': {}})
            ex['sha256'] += [e['sha256'] for e in mm['media'].values()]
            ex['refs'] += list(mm['seen_sources'])
        write_json(work / 'excluded.json', ex)
    for f, d in (('selections.json', {'windows': {}, 'media': {}}), ('locks.json', {}), ('teams.json', {'teams': []})):
        if not (work / f).exists():
            write_json(work / f, d)
    out({'init': str(work), 'encoder': c['encoder'], 'sources': len(sources), 'free_gb': rep['free_gb'], 'warnings': rep['warnings']})


def cmd_stage_assets(a):
    from .ingest import drive_list_public, drive_download_public
    from .util import sha256, ffprobe
    work = Path(a.work)
    d = work / cfg(work)['assets_dir']
    d.mkdir(parents=True, exist_ok=True)
    t0 = time.monotonic()
    res = {}
    src = Path(a.from_dir) if a.from_dir else None
    listing = {} if src else {name: fid for fid, name in drive_list_public(ASSET_FOLDER)}
    for name, short in ASSET_SHA.items():
        p = d / name
        if not (p.exists() and sha256(p).startswith(short)):
            if src:
                shutil.copyfile(src / name, p)
            else:
                drive_download_public(listing[name], p)
        ok = sha256(p).startswith(short)
        res[name] = 'ok' if ok else 'HASH MISMATCH'
    t = timings(work)
    t['stage_assets_s'] = round(time.monotonic() - t0, 2)
    save_timings(work, t)
    out({'assets': res, 'seconds': t['stage_assets_s']})
    return 0 if all(v == 'ok' for v in res.values()) else 3


def cmd_titles(a):
    from .titles import render_all, DEFAULT_TITLES
    work = Path(a.work)
    c = cfg(work)
    titles = read_json(work / 'titles.json') or DEFAULT_TITLES
    if not (work / 'titles.json').exists():
        write_json(work / 'titles.json', titles)
    frames = {'opening': 180, 'closing': 120}
    frames.update({k: 63 for k in titles if k.startswith('team_')})
    keys = a.only.split(',') if a.only else list(titles)
    t0 = time.monotonic()
    done = render_all({k: titles[k] for k in keys}, work / c['titles_dir'], frames, node_dir=a.node_dir,
                      font_dir=a.font_dir, want_3d=not a.no_3d, chrome=a.chrome)
    out({'titles': {k: Path(v).name for k, v in done.items()}, 'seconds': round(time.monotonic() - t0, 1)})


def cmd_ingest(a):
    from .ingest import Ingestor, scan_until_settled
    work = Path(a.work)
    c = cfg(work)
    set_log(work / 'log.txt')
    t0 = time.monotonic()
    ing = Ingestor(work, c['sources'], c.get('roster'), c.get('tags'), settle_s=a.settle, backup_dir=c.get('camera_backup'),
                   excluded=read_json(work / 'excluded.json', None))
    st = scan_until_settled(ing)
    t = timings(work)
    t.setdefault('ingest_runs_s', []).append(round(time.monotonic() - t0, 2))
    save_timings(work, t)
    m = ing.m.media
    out({'ingest': st, 'media_total': len(m), 'ok': sum(e['status'] == 'ok' for e in m.values()),
         'videos': sum(e['kind'] == 'video' for e in m.values()), 'photos': sum(e['kind'] == 'photo' for e in m.values()),
         'seconds': round(time.monotonic() - t0, 2)})


def cmd_analyze(a):
    from .gemini import GeminiPool, make_proxy, photo_bytes
    from .ingest import Manifest
    work = Path(a.work)
    set_log(work / 'log.txt')
    m = Manifest(work)
    pool = GeminiPool(work, fast=a.fast, offline=a.offline)
    t0 = time.monotonic()
    done = cached = failed = 0
    deadline = t0 + a.budget_s if a.budget_s else None
    from .compiler import external_permission
    consent = cfg(work).get('consent') or {}
    ok_media = [e for e in m.media.values() if e['status'] == 'ok']
    todo = [e for e in ok_media if external_permission(e, consent)]
    no_perm = len(ok_media) - len(todo)
    if no_perm:
        log('not sent to Gemini (no external-analysis permission): manual review', n=no_perm)
    todo.sort(key=lambda e: (0 if set(e.get('flags', [])) & {'ESSENTIAL', 'LAST', 'PRIORITY'} else 1, e['added_at']))
    import threading
    from concurrent.futures import ThreadPoolExecutor
    lock = threading.Lock()
    counts = {'done': 0, 'cached': 0, 'failed': 0}

    def one(e):
        if pool.cached(e['sha256']):
            return 'cached'
        if not pool.available or (deadline and time.monotonic() > deadline):
            return 'failed'
        try:
            if e['kind'] == 'video':
                px = work / 'proxies' / f'{e["media_id"]}.mp4'
                px.parent.mkdir(exist_ok=True)
                if not px.exists():
                    make_proxy(work / e['file'], px, e)
                data, mime = px.read_bytes(), 'video/mp4'
                if len(data) > 18e6:
                    log('proxy too big for inline request; manual review', media_id=e['media_id'])
                    return 'failed'
            else:
                data, mime = photo_bytes(work / e['file']), 'image/jpeg'
            left = (deadline - time.monotonic()) if deadline else 150
            obs = pool.observe(e['sha256'], data, mime, e.get('duration', 0) if e['kind'] == 'video' else 0,
                               deadline_s=max(15, min(150, left)))  # post-event: normal deadline (owner 17:15)
            return 'done' if obs else 'failed'
        except Exception as ex:
            log('analyze error', media_id=e['media_id'], err=str(ex)[:150])
            return 'failed'
    if pool.available:
        pool.discover()
    with ThreadPoolExecutor(max_workers=max(1, a.workers)) as ex:
        for r in ex.map(one, todo):
            counts[r] += 1
    done, cached, failed = counts['done'], counts['cached'], counts['failed']
    t = timings(work)
    t.setdefault('analyze_runs_s', []).append(round(time.monotonic() - t0, 2))
    save_timings(work, t)
    out({'analyzed': done, 'cached': cached, 'not_analyzed_manual_review': failed + no_perm,
         'no_external_permission': no_perm, 'gemini_calls': pool.calls,
         'gemini_available': pool.available, 'seconds': round(time.monotonic() - t0, 1)})


def _load_obs(work, manifest):
    from .gemini import GeminiPool
    pool = GeminiPool(work, offline=True)
    return {mid: pool.cached(e['sha256']) for mid, e in manifest.items() if pool.cached(e['sha256'])}


_EXIF_CACHE = {}


def _add_exif_times(work, media):
    """Photos have no creation_time: read EXIF DateTimeOriginal (local) so photos and videos sort on one clock.
    In-memory only; never written to the manifest (single writer)."""
    try:
        from PIL import Image
    except ImportError:
        return
    for mid, e in media.items():
        if e.get('kind') != 'photo' or e.get('creation_time') or not e.get('file'):
            continue
        if mid not in _EXIF_CACHE:
            t = None
            try:
                ex = Image.open(Path(work) / e['file']).getexif()
                raw = ex.get_ifd(0x8769).get(36867) or ex.get(306)
                if raw:
                    t = str(raw).strip()[:19].replace(':', '-', 2).replace(' ', 'T')
            except Exception:
                t = None
            _EXIF_CACHE[mid] = t
        if _EXIF_CACHE[mid]:
            e['exif_time'] = _EXIF_CACHE[mid]


def _cands(work):
    from .compiler import candidates
    from .ingest import Manifest
    c = cfg(work)
    m = Manifest(work).media
    _add_exif_times(work, m)
    for mid in read_json(Path(work) / 'solemn.json', {}).get('media', []):  # director: pastor/prayer shots
        for k in m:
            if k.startswith(mid):
                m[k]['solemn'] = True
    obs = _load_obs(work, m)
    sel = read_json(Path(work) / 'selections.json', {'windows': {}, 'media': {}})
    return m, candidates(m, obs, sel, c['mode'], c.get('synthetic_ok', False), c.get('consent'))


def cmd_select(a):
    """Concise per-section summary + review sheet (CSV + contact sheet) for the director/Claude."""
    work = Path(a.work)
    m, cands = _cands(work)
    summ = {}
    for cd in cands:
        s = summ.setdefault(cd['section'], {'shortlist': 0, 'approved': 0, 'review': 0, 'reject': 0, 'usable_s': 0.0})
        s[cd['status']] += 1
        if cd['status'] in ('shortlist', 'approved'):
            s['usable_s'] = round(s['usable_s'] + min(5, cd['out_s'] - cd['in_s']), 1)
    rows = sorted([cd for cd in cands if cd['status'] == 'review' or (a.all and cd['status'] != 'reject')],
                  key=lambda x: (x['section'], -(x['score'] or 0)))
    sheet = work / 'review' / 'review_sheet.csv'
    sheet.parent.mkdir(exist_ok=True)
    with open(sheet, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['n', 'window_id', 'section', 'status', 'score', 'kind', 'role', 'team_id', 'reason', 'decision(approve/reject)', 'section_override', 'score_override'])
        for i, r in enumerate(rows):
            w.writerow([i, r['id'], r['section'], r['status'], r['score'], r['kind'], r['role'], r['team_id'], r['reason'], '', '', ''])
    if a.contact and rows:
        contact_sheet(work, m, rows[:60], work / 'review' / 'contact_sheet.jpg')
    out({'sections': summ, 'review_rows': len(rows), 'sheet': str(sheet.relative_to(work))})


def contact_sheet(work, m, rows, path):
    import subprocess
    from PIL import Image, ImageDraw
    tiles = []
    for i, r in enumerate(rows):
        e = m[r['media_id']]
        t = (r['in_s'] + r['out_s']) / 2
        if e['kind'] == 'photo':
            im = Image.open(work / e['file']).convert('RGB')
        else:
            raw = subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{t:.2f}', '-i', str(work / e['file']), '-frames:v', '1',
                                  '-vf', 'scale=320:180:force_original_aspect_ratio=decrease,pad=320:180:(ow-iw)/2:(oh-ih)/2',
                                  '-f', 'image2pipe', '-vcodec', 'png', '-'], capture_output=True).stdout
            import io
            im = Image.open(io.BytesIO(raw)).convert('RGB') if raw else Image.new('RGB', (320, 180))
        im.thumbnail((320, 180))
        tile = Image.new('RGB', (320, 205), (20, 20, 20))
        tile.paste(im, (0, 0))
        ImageDraw.Draw(tile).text((4, 184), f'#{i} {r["section"]} {r["score"]} {r["id"][:22]}', fill=(255, 255, 255))
        tiles.append(tile)
    cols = 6
    sheet = Image.new('RGB', (cols * 320, ((len(tiles) + cols - 1) // cols) * 205))
    for i, t in enumerate(tiles):
        sheet.paste(t, ((i % cols) * 320, (i // cols) * 205))
    sheet.save(path, quality=85)


def cmd_approve(a):
    work = Path(a.work)
    sel = read_json(work / 'selections.json', {'windows': {}, 'media': {}})
    n = 0
    if a.csv:
        with open(a.csv) as f:
            for r in csv.DictReader(f):
                d = (r.get('decision(approve/reject)') or r.get('decision') or '').strip().lower()
                if d in ('approve', 'reject') or r.get('section_override') or r.get('score_override'):
                    rec = sel['windows'].setdefault(r['window_id'], {})
                    if d:
                        rec['decision'] = d
                    if r.get('section_override'):
                        rec['section'] = r['section_override'].strip()
                    if r.get('score_override'):
                        rec['score'] = float(r['score_override'])
                    rec['by'] = a.by
                    n += 1
    for wid_ in a.window or []:
        sel['windows'].setdefault(wid_, {}).update({'decision': a.decision, 'by': a.by, **({'section': a.section} if a.section else {})})
        n += 1
    for mid in a.media or []:
        sel['media'].setdefault(mid, {}).update({'decision': a.decision, 'by': a.by, **({'section': a.section} if a.section else {})})
        n += 1
    if a.bulk_section:
        _, cands = _cands(work)
        for cd in cands:
            if cd['section'] == a.bulk_section and cd['status'] == 'review' and (cd['score'] or 0) >= a.min_score:
                sel['windows'].setdefault(cd['id'], {}).update({'decision': 'approve', 'by': a.by, 'bulk': True})
                n += 1
    write_json(work / 'selections.json', sel)
    out({'updated': n})


def _compile(work, c):
    from .compiler import compile_edl, validate_edl, load_policy
    from .ingest import Manifest
    m, cands = _cands(work)
    locks = read_json(work / 'locks.json', {})
    locked = {s: v['section'] for s, v in locks.items()}
    teams = read_json(work / 'teams.json', {}).get('teams', [])
    tdir = work / c['titles_dir']
    title_keys = {p.stem for p in tdir.glob('*.mov')} | {p.stem for p in tdir.glob('*.png')} if tdir.exists() else set()
    assets_ok = all((work / c['assets_dir'] / n).exists() for n in ASSET_SHA)
    music = read_json(work / 'music.json', {})
    edl = compile_edl(m, cands, load_policy(), c['mode'], teams, locked, assets_ok, title_keys,
                      music=music if music.get('mode') == 'song' else None)
    val = validate_edl(edl, m, {s: v['section'] for s, v in locks.items()}, teams, title_keys)
    edl['validation'] = val
    return edl, val


def cmd_compile(a):
    work = Path(a.work)
    c = cfg(work)
    t0 = time.monotonic()
    edl, val = _compile(work, c)
    write_json(work / 'edl.json', edl)
    out({'total_s': edl['total_s'], 'status': edl['status'], 'valid': val['valid'], 'errors': val['errors'][:6],
         'sections': {s['id']: s['actual_s'] for s in edl['sections']}, 'alerts': edl['alerts'], 'log': edl['log'][-6:],
         'seconds': round(time.monotonic() - t0, 2)})
    return 0 if val['valid'] else 4


def cmd_render(a):
    from .render import render_section
    from .ingest import Manifest
    from .compiler import section_hash
    work = Path(a.work)
    c = cfg(work)
    set_log(work / 'log.txt')
    edl = read_json(work / 'edl.json')
    if not edl or not edl['validation']['valid']:
        sys.exit('EDL missing or invalid: run compile and fix errors first')
    m = Manifest(work).media
    rendered = read_json(work / 'rendered.json', {})
    want = set(a.sections.split(',')) if a.sections else None
    t = timings(work)
    did = {}
    for sec in edl['sections']:
        if want and sec['id'] not in want:
            continue
        h = section_hash(sec)
        r = rendered.get(sec['id'])
        if r and r['hash'] == h and (work / r['video']).exists() and not a.force:
            continue
        ver = (r['version'] + 1) if r else 1
        t0 = time.monotonic()
        v, au = render_section(json.loads(json.dumps(sec)), m, work, work / c['assets_dir'], work / c['titles_dir'], enc_args(c), ver)
        el = round(time.monotonic() - t0, 2)
        rendered[sec['id']] = {'hash': h, 'version': ver, 'video': str(v.relative_to(work)), 'audio': str(au.relative_to(work)),
                               'frames': sum(i['frames'] for i in sec['items']), 'seconds': el}
        write_json(work / 'rendered.json', rendered)
        t.setdefault('section_render_s', {})[f'{sec["id"]}_v{ver}'] = el
        did[sec['id']] = el
    save_timings(work, t)
    total = edl['total_frames']
    done_frames = sum(v['frames'] for k, v in rendered.items() if any(s['id'] == k and section_hash(s) == v['hash'] for s in edl['sections']))
    out({'rendered_now': did, 'rendered_pct': round(100 * done_frames / max(1, total), 1)})


def cmd_lock(a):
    from .compiler import section_hash
    work = Path(a.work)
    edl = read_json(work / 'edl.json')
    rendered = read_json(work / 'rendered.json', {})
    locks = read_json(work / 'locks.json', {})
    for sid in a.sections.split(','):
        if a.unlock:
            locks.pop(sid, None)
            continue
        sec = next(s for s in edl['sections'] if s['id'] == sid)
        r = rendered.get(sid)
        if not r or r['hash'] != section_hash(sec):
            sys.exit(f'{sid}: render and review it before locking')
        locks[sid] = {'section': sec, 'hash': section_hash(sec), 'video': r['video'], 'by': a.by, 'at': time.strftime('%H:%M:%S')}
    write_json(work / 'locks.json', locks)
    out({'locked': sorted(locks)})


def cmd_assemble(a):
    from .assemble import concat_video, concat_audio, mix_and_mux, qa
    from .music import build_bed
    from .compiler import section_hash
    work = Path(a.work)
    c = cfg(work)
    set_log(work / 'log.txt')
    edl = read_json(work / 'edl.json')
    rendered = read_json(work / 'rendered.json', {})
    vids, wavs = [], []
    for sec in edl['sections']:
        r = rendered.get(sec['id'])
        if not r or r['hash'] != section_hash(sec):
            sys.exit(f'{sec["id"]} not rendered for the current EDL: run render')
        vids.append(work / r['video'])
        wavs.append(work / r['audio'])
    od = work / 'out'
    od.mkdir(exist_ok=True)
    t0 = time.monotonic()
    method = concat_video(vids, od / 'video_only.mp4', enc_args(c))
    concat_audio(wavs, od / 'nat.wav')
    bed = None
    meta = read_json(work / 'music.json')
    if meta and meta.get('mode') == 'song' and not meta.get('file'):
        log('song map registered without an audio file: picture is music-timed, master uses natural sound only')
    elif meta and (meta.get('approved') or a.rehearsal_music):
        bed = build_bed(meta, edl, work / c['music_dir'], od / 'bed.wav')
    elif meta:
        log('music.json present but not approved: master uses natural sound only')
    stamp = time.strftime('%H%M%S')
    master = od / f'{c["job_id"]}_{edl["mode"]}_{stamp}.mp4'
    mix_and_mux(od / 'video_only.mp4', od / 'nat.wav', bed, master, edl['total_frames'] / FPS)
    t_asm = round(time.monotonic() - t0, 2)
    t1 = time.monotonic()
    rep = qa(master, edl, work)
    t_qa = round(time.monotonic() - t1, 2)
    t = timings(work)
    t.setdefault('assemble_s', []).append(t_asm)
    t.setdefault('auto_qa_s', []).append(t_qa)
    save_timings(work, t)
    if a.backup_dir:
        try:
            shutil.copyfile(master, Path(a.backup_dir) / master.name)
        except Exception as ex:
            log('local backup copy failed', err=str(ex)[:100])
    out({'master': str(master.relative_to(work)), 'join': method, 'music': bool(bed), 'qa_pass': rep['pass'],
         'fails': rep['fails'], 'lufs': rep['checks']['loudness_lufs'], 'assemble_s': t_asm, 'qa_s': t_qa,
         'next': 'HUMAN: watch the full master on the screening machine, then director approves'})
    return 0 if rep['pass'] else 5


def cmd_music(a):
    """Register the soundtrack. Loop mode (short instrumental): analyse tempo/bars, write music.json.
    SONG mode (--map, full vocal song): the picture follows the song map; the file (if given) is aligned to the map and
    hash-checked. Only --approve (with a named approver and a rights note) lets music into a master."""
    import hashlib
    import shutil as _sh
    from .music import analyze, propose_modules, load_map, align_offset
    work = Path(a.work)
    c = read_json(work / 'config.json')
    md = work / c.get('music_dir', 'music')
    md.mkdir(exist_ok=True)
    if a.approve and not (a.rights_note or '').strip():
        raise SystemExit('--approve needs --rights-note: who exported the file, under which licence, and the screening '
                         'permission (creative approval is not rights clearance)')
    src = Path(a.file).expanduser() if a.file else None
    if src and src.resolve() != (md / src.name).resolve():
        _sh.copyfile(src, md / src.name)
    if a.map:
        smap = load_map(Path(a.map).expanduser())
        ver = a.version or smap.get('default_version', 'full')
        if ver not in smap['versions']:
            raise SystemExit(f'unknown version {ver}; map has {list(smap["versions"])}')
        m = {'mode': 'song', 'map': smap, 'version': ver, 'file': src.name if src else None, 'offset_s': 0.0,
             'approved': False, 'approved_by': None, 'rights_note': a.rights_note or ''}
        if src:
            sha = hashlib.sha256((md / src.name).read_bytes()).hexdigest()
            m['sha256'] = sha
            off, corr = align_offset(smap, md / src.name)
            m.update({'offset_s': off, 'align_corr': corr})
            if corr < 0.6:
                raise SystemExit(f'{src.name} does not match the map (onset correlation {corr} < 0.6): wrong take?')
            if a.approve and sha == smap.get('reference', {}).get('sha256') and not getattr(a, 'owner_approves_reference', False):
                raise SystemExit('this is the map\'s TIMING REFERENCE recording, not an authorised export: '
                                 'it can never be approved for screening')
        elif a.approve:
            raise SystemExit('--approve needs --file (the authorised export)')
        m.update({'approved': bool(a.approve), 'approved_by': a.by if a.approve else None})
        write_json(work / 'music.json', m)
        v = smap['versions'][ver]
        out({'music': m['file'], 'mode': 'song', 'version': ver, 'version_s': round(v['total_frames'] / FPS, 2),
             'offset_s': m['offset_s'], 'align_corr': m.get('align_corr'), 'approved': m['approved']})
        return
    if not src:
        raise SystemExit('--file is required without --map')
    m = analyze(md / src.name)
    m.update({'file': src.name, 'approved': bool(a.approve), 'approved_by': a.by if a.approve else None,
              'rights_note': a.rights_note or ''})
    m['modules'] = propose_modules(m)
    write_json(work / 'music.json', m)
    out({'music': src.name, 'bpm': round(m.get('bpm', 0), 2), 'duration_s': m.get('end_s'),
         'modules': len(m['modules']), 'approved': m['approved']})


def cmd_checkpoint(a):
    from .state import checkpoint
    work = Path(a.work)
    c = cfg(work)
    out(checkpoint(work, a.state_dir or c.get('state_dir'), a.label, a.with_sections))


def cmd_resume(a):
    from .state import restore, refetch_media, acquire
    work = Path(a.work)
    restore(a.state, work)
    c = cfg(work)
    acquire(work, a.state_dir or c.get('state_dir'), a.takeover)
    rep = envmod.doctor(work)
    c['encoder_previous'] = c.get('encoder')
    if c.get('encoder') != rep['encoder']:
        log('different encoder on this machine: sections from the old machine are re-rendered for a clean stream-copy join',
            old=c.get('encoder'), new=rep['encoder'])
        write_json(work / 'rendered.json', {})
    c['encoder'] = rep['encoder']
    c['resumed_on'] = rep['os']
    if a.camera:
        c['sources'] = [s for s in c['sources'] if s['type'] != 'local'] + [
            {'type': 'local', 'path': str(Path(p).expanduser()), 'channel': 'B', 'name': Path(p).name} for p in a.camera]
    write_json(work / 'config.json', c)
    t0 = time.monotonic()
    res = refetch_media(work, a.camera_backup or c.get('camera_backup'), a.sections_dir)
    if a.assets_from:
        a2 = argparse.Namespace(work=str(work), from_dir=a.assets_from)
        cmd_stage_assets(a2)
    res['seconds'] = round(time.monotonic() - t0, 1)
    out({'resumed': True, **res, 'encoder': c['encoder']})


def cmd_consent(a):
    """Record (or clear with "") who authorised local editing / external analysis. Nothing is inferred."""
    work = Path(a.work)
    c = cfg(work)
    cs = c.setdefault('consent', {'local_edit': None, 'external_analysis': None})
    if a.local_edit is not None:
        cs['local_edit'] = a.local_edit or None
    if a.external_analysis is not None:
        cs['external_analysis'] = a.external_analysis or None
    write_json(work / 'config.json', c)
    out({'consent': cs})


def cmd_status(a):
    work = Path(a.work)
    c = cfg(work)
    edl = read_json(work / 'edl.json', {})
    rendered = read_json(work / 'rendered.json', {})
    locks = read_json(work / 'locks.json', {})
    m = read_json(work / 'manifest.json', {'media': {}})['media']
    out({'job': c['job_id'], 'mode': c['mode'], 'media': len(m), 'edl_s': edl.get('total_s'),
         'valid': edl.get('validation', {}).get('valid'), 'rendered': sorted(rendered), 'locked': sorted(locks),
         'alerts': edl.get('alerts', [])[:4], 'free_gb': round(free_gb(work), 1), 'timings': timings(work)})


def cmd_cycle(a):
    """One continuous-editing cycle: ingest -> analyze -> compile -> render changed sections -> checkpoint.
    Run in a loop by `watch`. Never assembles or approves by itself."""
    ns = argparse.Namespace(**vars(a))
    cmd_ingest(ns)
    cmd_analyze(ns)
    rc = cmd_compile(ns)
    if rc == 0 and not a.no_render:
        cmd_render(argparse.Namespace(work=a.work, sections=None, force=False))
    cmd_checkpoint(argparse.Namespace(work=a.work, state_dir=None, label='cycle', with_sections=False))


def cmd_watch(a):
    from .state import acquire, heartbeat
    lock = acquire(a.work, cfg(a.work).get('state_dir'), a.takeover)
    while True:
        try:
            with job_write_lock(a.work, 'watch-cycle'):
                cmd_cycle(a)
        except SystemExit as e:
            log('cycle stopped', msg=str(e)[:200])
        except Exception as e:
            log('cycle error (continuing)', err=str(e)[:200])
        heartbeat(lock)
        if a.once:
            break
        time.sleep(a.interval)


def main(argv=None):
    p = argparse.ArgumentParser(prog='sde.py', description=__doc__)
    sp = p.add_subparsers(dest='cmd', required=True)

    def sub(name, fn, **kw):
        s = sp.add_parser(name, **kw)
        s.add_argument('--work', required=name != 'doctor', default=None)
        s.set_defaults(fn=fn)
        return s
    s = sub('music', cmd_music, help='register soundtrack (analyse once); --approve to use it in masters')
    s.add_argument('--file', help='audio file (an AUTHORISED export for --approve)')
    s.add_argument('--map', help='song map JSON (engine/music_maps/...): the picture follows the full song')
    s.add_argument('--version', help='song map version (e.g. full / standard)')
    s.add_argument('--approve', action='store_true')
    s.add_argument('--by', default='director')
    s.add_argument('--rights-note')
    s.add_argument('--owner-approves-reference', action='store_true',
                   help='owner/director explicitly approves screening the timing-reference recording (recorded in music.json)')
    s = sub('consent', cmd_consent, help='record who authorised local editing / external (Gemini) analysis; "" clears')
    s.add_argument('--local-edit', help='organiser who authorised editing the event footage')
    s.add_argument('--external-analysis', help='organiser who authorised sending footage to Gemini')
    s = sub('doctor', cmd_doctor)
    s.add_argument('--encoder')
    s = sub('init', cmd_init)
    s.add_argument('--mode', choices=['post_awards_recap', 'pre_awards'], default='post_awards_recap')
    s.add_argument('--drive-folder', help='link-shared event folder id (PHOTOS/VIDEOS inside)')
    s.add_argument('--camera', action='append', help='local camera/SD/incoming folder (repeatable)')
    s.add_argument('--drive-sync', action='append', help='Google Drive for Desktop / rclone mount of the event folder')
    s.add_argument('--state-dir', help='Drive-synced private folder for checkpoints')
    s.add_argument('--camera-backup', help='Drive-synced folder for async camera backup')
    s.add_argument('--roster', help='private roster.json (names -> V1..P3)')
    s.add_argument('--tags', help='private tags.csv (team ids, essential, winner flags)')
    s.add_argument('--job-id')
    s.add_argument('--encoder')
    s.add_argument('--synthetic-ok', action='store_true', help='rehearsal only: accept synthetic media')
    s.add_argument('--allow-drive-in-rehearsal', action='store_true', help='separate sample-ingest test job only')
    s.add_argument('--local-edit-authorized-by', help='organiser who authorised editing event footage (recorded)')
    s.add_argument('--external-analysis-authorized-by', help='organiser who authorised Gemini analysis (recorded); '
                   'without it or a per-file external_analysis_permission tag nothing is uploaded')
    s.add_argument('--exclude-from', action='append', help='rehearsal/sample job dir whose media must never enter this job')
    s.add_argument('--force', action='store_true')
    s = sub('stage-assets', cmd_stage_assets)
    s.add_argument('--from-dir', help='copy from a local folder instead of Drive')
    s = sub('titles', cmd_titles)
    s.add_argument('--node-dir', help='folder with node_modules (three, opentype.js, playwright) and fonts/')
    s.add_argument('--font-dir')
    s.add_argument('--chrome', help='Chrome/Chromium executable for 3D titles')
    s.add_argument('--no-3d', action='store_true')
    s.add_argument('--only')
    s = sub('ingest', cmd_ingest)
    s.add_argument('--settle', type=float, default=3.0)
    s = sub('analyze', cmd_analyze)
    s.add_argument('--fast', action='store_true', help='fastest models first (post-cutoff)')
    s.add_argument('--offline', action='store_true', help='no Gemini: everything goes to manual review')
    s.add_argument('--budget-s', type=float, default=0, help='stop asking Gemini after N seconds')
    s.add_argument('--workers', type=int, default=4, help='parallel Gemini requests (keys rotate)')
    s = sub('select', cmd_select)
    s.add_argument('--contact', action='store_true')
    s.add_argument('--all', action='store_true')
    s = sub('approve', cmd_approve)
    s.add_argument('--csv')
    s.add_argument('--window', action='append')
    s.add_argument('--media', action='append')
    s.add_argument('--decision', choices=['approve', 'reject'], default='approve')
    s.add_argument('--section')
    s.add_argument('--bulk-section')
    s.add_argument('--min-score', type=float, default=75)
    s.add_argument('--by', default='director')
    sub('compile', cmd_compile)
    s = sub('render', cmd_render)
    s.add_argument('--sections')
    s.add_argument('--force', action='store_true')
    s = sub('lock', cmd_lock)
    s.add_argument('sections')
    s.add_argument('--unlock', action='store_true')
    s.add_argument('--by', default='director')
    s = sub('assemble', cmd_assemble)
    s.add_argument('--backup-dir', help='second local disk/USB for the playback backup')
    s.add_argument('--rehearsal-music', action='store_true', help='allow an unapproved bed (rehearsal only)')
    s = sub('checkpoint', cmd_checkpoint)
    s.add_argument('--state-dir')
    s.add_argument('--label', default='manual')
    s.add_argument('--with-sections', action='store_true')
    s = sub('resume', cmd_resume)
    s.add_argument('--state', required=True, help='state_*.zip checkpoint')
    s.add_argument('--state-dir')
    s.add_argument('--camera', action='append')
    s.add_argument('--camera-backup')
    s.add_argument('--sections-dir')
    s.add_argument('--assets-from')
    s.add_argument('--takeover', action='store_true')
    sub('status', cmd_status)
    for name, fn in (('cycle', cmd_cycle), ('watch', cmd_watch)):
        s = sub(name, fn)
        s.add_argument('--settle', type=float, default=3.0)
        s.add_argument('--fast', action='store_true')
        s.add_argument('--offline', action='store_true')
        s.add_argument('--budget-s', type=float, default=120)
        s.add_argument('--workers', type=int, default=4)
        s.add_argument('--no-render', action='store_true')
        s.add_argument('--interval', type=float, default=60)
        s.add_argument('--once', action='store_true')
        s.add_argument('--takeover', action='store_true')
    a = p.parse_args(argv)
    if getattr(a, 'work', None):
        set_log(Path(a.work) / 'log.txt')
    if a.cmd in NO_OUTER_LOCK or not getattr(a, 'work', None):
        return a.fn(a) or 0
    with job_write_lock(a.work, a.cmd):
        return a.fn(a) or 0


NO_OUTER_LOCK = {'doctor', 'status', 'select', 'watch'}  # read-only, or locks per cycle


class job_write_lock:
    """Serialise every mutating command on one job (same machine): `watch` takes the lock per cycle, so a manual
    approve/lock/assemble waits for the running cycle instead of racing it. Released automatically on exit/crash."""
    _held = False

    def __init__(self, work, cmd, wait_s=900):
        self.path, self.cmd, self.wait_s, self.f = Path(work) / '.write.lock', cmd, wait_s, None

    def __enter__(self):
        import fcntl
        if job_write_lock._held:
            return self
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.f = open(self.path, 'a+')
        t0, said = time.monotonic(), False
        while True:
            try:
                fcntl.flock(self.f, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() - t0 > self.wait_s:
                    sys.exit(f'{self.cmd}: another command still holds the job write lock after {self.wait_s} s')
                if not said:
                    print(json.dumps({'waiting_for_write_lock': self.cmd}), file=sys.stderr)
                    said = True
                time.sleep(0.5)
        job_write_lock._held = True
        return self

    def __exit__(self, *exc):
        if self.f:
            import fcntl
            fcntl.flock(self.f, fcntl.LOCK_UN)
            self.f.close()
            job_write_lock._held = False
        return False
