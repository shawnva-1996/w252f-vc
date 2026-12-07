"""Safety gates added 5 Dec 2026 (Mac preflight). No media rendering, < 5 s.

  python3 tests/test_safety.py

1. Local-edit permission never defaults to True: unknown -> REVIEW unless an organiser authorisation is recorded.
2. External (Gemini) analysis needs a recorded organiser scope or a per-file tag; unknown -> nothing uploaded.
3. winner_verified only counts with a named human verifier; filename flags can never set it.
4. Rehearsal/sample media excluded from the event job by sha256 and by source ref.
5. Mutating commands on one job are serialised (job write lock).
6. A rehearsal job (--synthetic-ok) refuses a live Drive folder unless explicitly allowed.
"""
import csv
import json
import subprocess
import sys
import tempfile
import threading
import time
from pathlib import Path

ENG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ENG))
from sde.compiler import local_permission, external_permission, candidates  # noqa: E402
from sde.ingest import Ingestor  # noqa: E402
from sde.cli import job_write_lock  # noqa: E402

results = {}


def check(name, cond):
    results[name] = bool(cond)


# 1 + 2: permission helpers
e = {'media_id': 'x'}
check('local_unknown_is_review', local_permission(e) is None)
check('local_org_scope_true', local_permission(e, {'local_edit': 'Organiser A'}) is True)
check('local_tag_false_wins', local_permission({'permission': False}, {'local_edit': 'Organiser A'}) is False)
check('external_unknown_no_upload', external_permission(e) is False)
check('external_scope_yes', external_permission(e, {'external_analysis': 'Organiser A'}) is True)
check('external_tag_no_beats_scope', external_permission({'external_analysis_permission': False}, {'external_analysis': 'A'}) is False)
check('external_never_if_no_local', external_permission({'permission': False, 'external_analysis_permission': True}) is False)
check('external_never_private', external_permission({'private_material': True}, {'external_analysis': 'A'}) is False)

# candidates: unknown permission -> never auto-shortlisted; explicit no -> hard reject
man = {'m1': {'media_id': 'm1', 'status': 'ok', 'kind': 'photo', 'sha256': 'a' * 64, 'role': 'P1', 'flags': [],
              'orientation': 'landscape', 'added_at': 't'},
       'm2': {'media_id': 'm2', 'status': 'ok', 'kind': 'photo', 'sha256': 'b' * 64, 'role': 'P1', 'flags': [],
              'orientation': 'landscape', 'added_at': 't', 'permission': False}}
obs = {mid: {'windows': [{'in_s': 0, 'out_s': 0, 'category': 'group_photo', 'framing': 'wide', 'focus': 'sharp',
                          'exposure': 'good', 'stability': 'locked', 'obstruction': 'none', 'expression': 'joyful',
                          'audio': 'silent', 'peak_s': None, 'faces_clear': True, 'defects': []}]} for mid in man}
c_unknown = candidates(man, obs, {}, consent=None)
check('unknown_permission_not_shortlisted', all(c['status'] != 'shortlist' for c in c_unknown if c['media_id'] == 'm1'))
check('explicit_no_permission_rejected', all(c['status'] == 'reject' for c in c_unknown if c['media_id'] == 'm2'))
approve = {'windows': {c['id']: {'decision': 'approve'} for c in c_unknown}}
check('director_cannot_approve_no_permission',
      all(c['status'] == 'reject' for c in candidates(man, obs, approve) if c['media_id'] == 'm2'))
c_org = candidates(man, obs, {}, consent={'local_edit': 'Organiser A'})
check('org_scope_allows_shortlist', any(c['status'] == 'shortlist' for c in c_org if c['media_id'] == 'm1'))

with tempfile.TemporaryDirectory() as d:
    d = Path(d)
    # 3: winner tags
    tags = d / 'tags.csv'
    with open(tags, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['match', 'winner_reveal', 'winner_verified', 'verified_by'])
        w.writerow(['WINNER_LAST_a.jpg', 'yes', 'yes', ''])          # no verifier -> not verified
        w.writerow(['b.jpg', 'yes', 'yes', 'Director'])            # verified
    from PIL import Image
    cam = d / 'cam'
    cam.mkdir()
    for n, col in (('WINNER_LAST_a.jpg', (200, 10, 10)), ('b.jpg', (10, 200, 10)), ('c.jpg', (10, 10, 200))):
        Image.new('RGB', (640, 480), col).save(cam / n)
    work = d / 'job'
    ing = Ingestor(work, [{'type': 'local', 'path': str(cam), 'channel': 'B', 'name': 'cam'}], tags_path=tags, settle_s=0.05)
    for _ in range(3):
        ing.scan()
        time.sleep(0.1)
    by_name = {e['sources'][0]['name']: e for e in ing.m.media.values()}
    check('winner_without_verifier_not_verified', by_name['WINNER_LAST_a.jpg'].get('winner_verified') is False)
    check('winner_filename_flag_not_verification', 'winner_verified' not in by_name['c.jpg'])
    check('winner_with_verifier_verified', by_name['b.jpg'].get('winner_verified') is True
          and by_name['b.jpg'].get('winner_verified_by') == 'Director')
    # 4: exclusion by sha and ref
    work2 = d / 'job2'
    ex = {'sha256': [by_name['b.jpg']['sha256']], 'refs': ['local:cam:c.jpg']}
    ing2 = Ingestor(work2, [{'type': 'local', 'path': str(cam), 'channel': 'B', 'name': 'cam'}], settle_s=0.05, excluded=ex)
    for _ in range(3):
        ing2.scan()
        time.sleep(0.1)
    names2 = {e['sources'][0]['name'] for e in ing2.m.media.values()}
    check('excluded_by_sha', 'b.jpg' not in names2)
    check('excluded_by_ref', 'c.jpg' not in names2)
    check('non_excluded_kept', 'WINNER_LAST_a.jpg' in names2)
    # 5: write lock serialises two writers
    order = []

    def writer(tag, hold):
        with job_write_lock(work, tag):
            order.append(tag + '+')
            time.sleep(hold)
            order.append(tag + '-')
    t1 = threading.Thread(target=writer, args=('A', 0.6))
    t1.start()
    time.sleep(0.1)
    job_write_lock._held = False  # simulate a second process (class flag is per-process in real use)
    p = subprocess.run([sys.executable, '-c', f'''
import sys; sys.path.insert(0, {str(ENG)!r})
from sde.cli import job_write_lock
import time
t=time.monotonic()
with job_write_lock({str(work)!r}, "B"):
    print(round(time.monotonic()-t, 2))
'''], capture_output=True, text=True)
    t1.join()
    waited = float((p.stdout.strip() or '0').splitlines()[-1])
    check('second_writer_waits_for_first', waited >= 0.3)
    # 6: rehearsal + live drive refused
    r = subprocess.run([sys.executable, str(ENG / 'sde_run.py'), 'init', '--work', str(d / 'reh'), '--synthetic-ok',
                        '--drive-folder', 'SOME_LIVE_FOLDER'], capture_output=True, text=True)
    check('rehearsal_refuses_live_drive', r.returncode != 0 and 'must not read a live Drive folder' in r.stderr)

print(json.dumps(results))
ok = all(results.values())
print(json.dumps({'passed': sum(results.values()), 'total': len(results), 'ok': ok}))
sys.exit(0 if ok else 1)
