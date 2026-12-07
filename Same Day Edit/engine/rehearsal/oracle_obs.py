"""REHEARSAL ONLY: write observation-cache entries from rehearsal_truth.json, so the editing pipeline can be
timed end to end without spending Gemini quota on test patterns. Model name 'rehearsal-oracle' marks them.
Real Gemini latency/quota behaviour is measured separately on a few clips.

  python3 oracle_obs.py <work_dir> <rehearsal_truth.json> [--skip N]   (skip = leave N clips unanalysed)
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from sde.gemini import PROMPT_VERSION  # noqa: E402
from sde.util import read_json, write_json  # noqa: E402


def main():
    work, truth_p = Path(sys.argv[1]), Path(sys.argv[2])
    skip = int(sys.argv[sys.argv.index('--skip') + 1]) if '--skip' in sys.argv else 0
    truth = json.loads(truth_p.read_text())
    m = read_json(work / 'manifest.json')['media']
    n = w = 0
    for mid, e in m.items():
        if e['status'] != 'ok':
            continue
        name = e['sources'][0]['name']
        t = truth.get(name)
        if not t:
            continue
        cache = work / 'obs_cache' / f'{e["sha256"][:24]}_rehearsal-oracle_{PROMPT_VERSION}.json'
        if cache.exists():
            continue
        if skip > 0 and e['kind'] == 'video':
            skip -= 1
            continue
        r = random.Random(mid)
        cat = t['category']
        wins = []
        if e['kind'] == 'photo':
            wins.append({'in_s': 0, 'out_s': 0, 'category': cat, 'framing': 'medium', 'focus': 'sharp', 'exposure': 'good',
                         'stability': 'locked', 'obstruction': 'none', 'expression': 'joyful', 'audio': 'silent',
                         'action': 'synthetic photo', 'peak_s': None, 'people_visible': 0, 'faces_clear': True, 'defects': []})
        else:
            d = e['duration']
            a = 0.4
            while a + 2.5 < d - 0.2 and len(wins) < 3:
                b = min(d - 0.2, a + r.choice([3.0, 4.0, 5.0]))
                q = r.random()
                wins.append({'in_s': round(a, 2), 'out_s': round(b, 2), 'category': cat,
                             'framing': {'decor_venue': 'detail', 'performance': 'wide', 'group_photo': 'wide'}.get(cat, 'medium'),
                             'focus': 'sharp' if q > 0.15 else 'soft', 'exposure': 'good' if q > 0.1 else 'dark',
                             'stability': 'smooth' if q > 0.2 else 'shaky', 'obstruction': 'none', 'expression': 'joyful',
                             'audio': 'applause_cheering' if cat in ('performance', 'audience_reaction') else 'ambient',
                             'action': 'synthetic moving square', 'peak_s': round((a + b) / 2, 2), 'people_visible': 0,
                             'faces_clear': True, 'defects': [] if q > 0.2 else ['motion_blur']})
                a = b + 0.3
        write_json(cache, {'windows': wins, 'file_notes': ['REHEARSAL ORACLE - not a Gemini observation'],
                           'model': 'rehearsal-oracle', 'prompt_version': PROMPT_VERSION, 'sha256': e['sha256']})
        n += 1
        w += len(wins)
    print(json.dumps({'oracle_observations': n, 'windows': w}))


if __name__ == '__main__':
    main()
