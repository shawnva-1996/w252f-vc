"""Full timed rehearsal on synthetic media. Writes rehearsal_report.json in the work root.

  python3 run_rehearsal.py --root /tmp/sde_reh [--music <wav>] [--titles <dir with opening.mov/closing.mov>]

Steps: build synthetic media -> init (cable folders + Drive-sync folder + real link-shared Drive folder +
a dead Drive folder to simulate network loss) -> stage Muse assets from Drive -> Gemini unavailable
(manual-review fallback) -> 'Gemini restored' oracle observations -> compile -> render -> lock S01-S03 ->
restart (no re-render) -> checkpoint -> resume on a fresh work dir ('second computer') -> 10 late clips
arrive by cable at T=0 -> fast lane (ingest, analyse, compile, render changed, assemble, QA) timed.
"""
import argparse
import json
import shutil
import subprocess
import sys
import time
from pathlib import Path

ENG = Path(__file__).resolve().parent.parent
PY = sys.executable


def sde(*args, ok=(0,)):
    t = time.monotonic()
    r = subprocess.run([PY, str(ENG / 'sde_run.py'), *map(str, args)], capture_output=True, text=True)
    el = round(time.monotonic() - t, 2)
    line = (r.stdout.strip().splitlines() or ['{}'])[-1]
    try:
        js = json.loads(line)
    except Exception:
        js = {'raw': line[-300:], 'stderr': r.stderr[-600:]}
    if r.returncode not in ok:
        print('FAILED', args[0], r.returncode, r.stderr[-800:], file=sys.stderr)
    print(f'{args[0]:<13} {el:>7.2f}s  {json.dumps(js)[:220]}', flush=True)
    return js, el, r.returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--root', required=True)
    ap.add_argument('--music')
    ap.add_argument('--titles')
    ap.add_argument('--reuse-media', action='store_true')
    a = ap.parse_args()
    root = Path(a.root)
    src = root / 'src'
    W1, W2 = root / 'machine1', root / 'machine2'
    state, backup = root / 'drive_state', root / 'drive_camera_backup'
    for p in (W1, W2, state, backup):
        shutil.rmtree(p, ignore_errors=True)
        p.mkdir(parents=True)
    rep = {'started': time.strftime('%Y-%m-%dT%H:%M:%S'), 'steps': {}}
    S = rep['steps']
    t = time.monotonic()
    if not (a.reuse_media and src.exists()):
        subprocess.run([PY, str(ENG / 'rehearsal' / 'make_synthetic.py'), str(src)], check=True, capture_output=True)
    S['make_synthetic_s'] = round(time.monotonic() - t, 1)
    cam2 = root / 'cable_V2'
    shutil.rmtree(cam2, ignore_errors=True)
    shutil.copytree(src / 'camera_V2', cam2)
    S['init'] = sde('init', '--work', W1, '--camera', src / 'camera_V1', '--camera', cam2, '--drive-sync', src / 'drive_phone',
                    '--tags', src / 'tags.csv', '--state-dir', state,
                    '--camera-backup', backup, '--job-id', 'rehearsal', '--synthetic-ok',
                    '--local-edit-authorized-by', 'REHEARSAL: synthetic media only',
                    '--external-analysis-authorized-by', 'REHEARSAL: synthetic media only')[:2]
    cfg = json.loads((W1 / 'config.json').read_text())
    cfg['sources'].append({'type': 'drive_public', 'folder_id': 'DEAD-FOLDER-network-failure-sim', 'channel': 'A', 'name': 'dead'})
    (W1 / 'config.json').write_text(json.dumps(cfg))
    S['stage_assets'] = sde('stage-assets', '--work', W1)[:2]
    (W1 / 'titles').mkdir(exist_ok=True)
    if a.titles:
        for f in Path(a.titles).glob('*.mov'):
            shutil.copy(f, W1 / 'titles' / f.name)
    titles = {'opening': [['PASKONG', 'gold', 'anton'], ['PINOY', 'gold', 'anton'], ['REMIX', 'red', 'pop'], ['W252F  ·  6 DECEMBER 2026', 'ivory', 'pop']],
              'closing': [['The best gift of Christmas', 'ivory', 'pop'], ['is being together.', 'ivory', 'pop'], ['MERRY CHRISTMAS 2026!', 'gold', 'anton']]}
    for i in (1, 2, 3):
        titles[f'team_T{i}'] = [[f'TEAM {i} (SYNTHETIC)', 'gold', 'anton']]
    (W1 / 'titles.json').write_text(json.dumps(titles))
    (W1 / 'teams.json').write_text(json.dumps({'teams': [{'id': f'T{i}', 'title_key': f'team_T{i}'} for i in (1, 2, 3)]}))
    S['titles_2d_team_cards'] = sde('titles', '--work', W1, '--only', 'team_T1,team_T2,team_T3', '--no-3d')[:2]
    if not a.titles:
        S['titles_2d_all'] = sde('titles', '--work', W1, '--only', 'opening,closing', '--no-3d')[:2]
    if a.music:
        (W1 / 'music').mkdir(exist_ok=True)
        shutil.copy(a.music, W1 / 'music' / 'rehearsal_standin.wav')
        sys.path.insert(0, str(ENG))
        from sde.music import analyze, propose_modules
        m = analyze(W1 / 'music' / 'rehearsal_standin.wav')
        m.update({'file': 'rehearsal_standin.wav', 'approved': False, 'rights_note': 'REHEARSAL ONLY stand-in'})
        m['modules'] = propose_modules(m)
        (W1 / 'music.json').write_text(json.dumps(m))
    # ---- during the event: phones + cables, Gemini down (quota exhausted), Drive folder dead
    S['ingest_round1'] = sde('ingest', '--work', W1, '--settle', '1')[:2]
    S['analyze_gemini_down'] = sde('analyze', '--work', W1, '--offline')[:2]
    S['compile_gemini_down'] = sde('compile', '--work', W1, ok=(0, 4))[:2]
    S['select_manual_sheet'] = sde('select', '--work', W1, '--contact')[:2]
    t = time.monotonic()
    subprocess.run([PY, str(ENG / 'rehearsal' / 'oracle_obs.py'), str(W1), str(src / 'rehearsal_truth.json')], check=True, capture_output=True)
    S['observations_restored_s'] = round(time.monotonic() - t, 2)
    S['compile_1'] = sde('compile', '--work', W1)[:2]
    S['render_all_1'] = sde('render', '--work', W1)[:2]
    S['lock_S01_S03'] = sde('lock', 'S01,S02,S03', '--work', W1)[:2]
    S['restart_render_noop'] = sde('render', '--work', W1)[:2]
    S['checkpoint'] = sde('checkpoint', '--work', W1, '--state-dir', state, '--label', 'pre-cutoff', '--with-sections')[:2]
    # ---- machine 1 dies; machine 2 resumes from Drive state + camera backup only
    time.sleep(3)  # async camera backup threads finish
    S['resume_machine2'] = sde('resume', '--work', W2, '--state', state / 'state_latest.zip', '--state-dir', state,
                               '--camera-backup', backup, '--sections-dir', state / 'sections', '--camera', cam2,
                               '--camera', src / 'camera_V1', '--assets-from', W1 / 'assets', '--takeover')[:2]
    for d in ('titles', 'music'):
        if (W1 / d).exists():
            shutil.copytree(W1 / d, W2 / d, dirs_exist_ok=True)
    rendered = json.loads((W1 / 'rendered.json').read_text())
    (W2 / 'rendered.json').write_text(json.dumps(rendered))  # pointers to the section files restored from Drive state
    S['compile_machine2'] = sde('compile', '--work', W2)[:2]
    S['render_machine2_noop'] = sde('render', '--work', W2)[:2]
    # ---- T = 0: last essential footage captured; 10 late clips arrive by cable
    T0 = time.monotonic()
    for f in sorted((src / 'late').glob('*')):
        shutil.copy(f, cam2 / f.name)
    S['T_ingest_late'] = sde('ingest', '--work', W2, '--settle', '1')[:2]
    t = time.monotonic()
    subprocess.run([PY, str(ENG / 'rehearsal' / 'oracle_obs.py'), str(W2), str(src / 'rehearsal_truth.json')], check=True, capture_output=True)
    S['T_observe_late_s'] = round(time.monotonic() - t, 2)
    S['T_compile'] = sde('compile', '--work', W2)[:2]
    S['T_render_changed'] = sde('render', '--work', W2)[:2]
    S['T_assemble_qa'] = sde('assemble', '--work', W2, '--rehearsal-music', '--backup-dir', backup, ok=(0, 5))[:2]
    S['T_total_to_checked_master_s'] = round(time.monotonic() - T0, 1)
    S['checkpoint_final'] = sde('checkpoint', '--work', W2, '--state-dir', state, '--label', 'final')[:2]
    import platform
    rep['host'] = {'platform': platform.platform(), 'machine': platform.machine(),
                   'encoder': json.loads((W2 / 'config.json').read_text()).get('encoder')}
    rep['note'] = ('Synthetic media; observations from rehearsal oracle except where stated. '
                   'Excludes human review/approval and full playback (T+10-17 budget).')
    (root / 'rehearsal_report.json').write_text(json.dumps(rep, indent=1, default=str))
    print(json.dumps({'T_total_to_checked_master_s': S['T_total_to_checked_master_s']}))


if __name__ == '__main__':
    main()
