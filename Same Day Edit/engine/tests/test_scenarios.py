"""Adaptive-compiler scenario tests (no rendering, < 5 s).

  python3 tests/test_scenarios.py <work dir of a finished rehearsal, e.g. /tmp/sde_reh/machine1>

Each scenario removes material from the rehearsal's real candidate list, compiles, validates,
and checks the policy: no padding, no invented teams, fairness, pre-awards has no winners.
Prints one JSON line per scenario and exits 1 if any check fails.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sde import cli  # noqa: E402
from sde.compiler import compile_edl, validate_edl, load_policy  # noqa: E402
from sde.util import read_json  # noqa: E402

work = Path(sys.argv[1])
c = read_json(work / 'config.json')
m, base = cli._cands(work)
teams = read_json(work / 'teams.json', {}).get('teams', [])
tdir = work / c['titles_dir']
title_keys = {p.stem for p in tdir.glob('*.mov')} | {p.stem for p in tdir.glob('*.png')}
pol = load_policy()


def per_section(cands, keep):
    out, n = [], {}
    for x in cands:
        n[x['section']] = n.get(x['section'], 0) + 1
        if n[x['section']] <= keep:
            out.append(x)
    return out


SCEN = {
    'baseline': (lambda cs: cs, 'post_awards_recap'),
    'games_sparse': (lambda cs: [x for x in cs if x['section'] != 'S03'] + [x for x in cs if x['section'] == 'S03'][:2], 'post_awards_recap'),
    'gifts_absent': (lambda cs: [x for x in cs if x['category'] != 'gifts_birthday'], 'post_awards_recap'),
    'photos_only': (lambda cs: [x for x in cs if x['kind'] == 'photo'], 'post_awards_recap'),
    'missing_team_T2': (lambda cs: [x for x in cs if x['team_id'] != 'T2'], 'post_awards_recap'),
    'all_sparse_under_3m30': (lambda cs: per_section(cs, 3), 'post_awards_recap'),
    'pre_awards_no_winners': (lambda cs: cs, 'pre_awards'),
}

fails = 0
for name, (f, mode) in SCEN.items():
    cands = f([dict(x) for x in base])
    try:
        edl = compile_edl(m, cands, pol, mode, teams, {}, True, title_keys)
        val = validate_edl(edl, m, {}, teams, title_keys)
    except Exception as e:  # a crash is always a failure
        print(json.dumps({'scenario': name, 'PASS': False, 'crash': repr(e)[:200]}))
        fails += 1
        continue
    ids = [it.get('media_id') for s in edl['sections'] for it in s['items'] if it.get('media_id')]
    checks = {'valid': val['valid'] or edl['status'] != 'ok'}
    if name == 'missing_team_T2':
        checks['alert_T2'] = any('T2' in a for a in edl['alerts'])
        checks['no_T2_shots'] = not any(it.get('team_id') == 'T2' for s in edl['sections'] for it in s['items'])
    if name == 'all_sparse_under_3m30':
        checks['alert_or_short'] = edl['total_s'] >= 210 or bool(edl['alerts'])
    if name == 'pre_awards_no_winners':
        checks['75_90s'] = 75 <= edl['total_s'] <= 90
        checks['no_winner'] = not any((m.get(i) or {}).get('winner_reveal') for i in ids)
    if name == 'photos_only':
        checks['no_video'] = not any(it['type'] == 'clip' for s in edl['sections'] for it in s['items'])
    ok = all(checks.values())
    fails += not ok
    print(json.dumps({'scenario': name, 'PASS': ok, 'total_s': edl['total_s'], 'status': edl['status'],
                      'sections': {s['id']: s['actual_s'] for s in edl['sections']}, 'checks': checks,
                      'alerts': [a[:90] for a in edl['alerts']][:3], 'errors': val['errors'][:3]}))
sys.exit(1 if fails else 0)
