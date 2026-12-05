"""Graphics-first SDE preview: the whole film built tonight, with NEUTRAL, CLEARLY LABELLED placeholders where event
footage will go. Everything else is real: Muse M01-M06, 3D titles, team cards, galleries/photo wall, transitions,
pacing, music bed (stand-in until a soundtrack is approved), mix, QA.

  python3 preview/build_preview.py --work ~/SDE/preview --assets-from <dir with M01..M06> \
      --private ~/SDE/private [--titles-from <dir with 3D *.mov>] [--music <stand-in.wav>] [--mode post_awards_recap]

Placeholders follow the 6 Dec programme order (opening -> arrivals/lunch -> raffle fun -> talent show T01-T05 ->
birthday / gift / candlelight -> group photo + photo wall -> closing). They show only slot information: no people,
no invented events, no results. Every file name contains PLACEHOLDER, so ingest marks it synthetic and an event job
hard-rejects it. The preview job is separate from the event job (its own --work dir; never point the event job here).
"""
import argparse
import csv
import json
import random
import shutil
import subprocess
import sys
import time
from pathlib import Path

ENG = Path(__file__).resolve().parent.parent
PY = sys.executable
sys.path.insert(0, str(ENG))
from sde.gemini import PROMPT_VERSION  # noqa: E402

# (section_override, category, role, team, label, n, dur)
PLAN = [
    (None, 'decor_venue', 'V1', None, 'Venue & decor detail', 3, 9),
    (None, 'decor_venue', 'V1', None, 'Hall / stage wide reveal', 2, 9),
    (None, 'arrivals_greetings', 'V3', None, 'Guests arriving & greetings', 5, 8),
    (None, 'food_fellowship', 'V4', None, 'Lunch fellowship', 3, 8),
    ('S03', 'audience_reaction', 'V3', None, 'Raffle draw reactions', 10, 8),
    ('S03', 'hosts_announcement', 'V2', None, 'Hosts / raffle draw', 4, 8),
    ('S05', 'worship_candlelight', 'V1', None, 'Praise & worship (dignified, wide)', 2, 8),
    ('S04', 'hosts_announcement', 'V2', None, 'Talent show introduction', 1, 7),
    (None, 'performance', 'V2', 'T01', 'Entry 1 performance - stage wide', 2, 10),
    (None, 'performance', 'V2', 'T02', 'Entry 2 performance - stage wide', 2, 10),
    (None, 'performance', 'V2', 'T03', 'Entry 3 performance - stage wide', 2, 10),
    (None, 'performance', 'V2', 'T04', 'Entry 4 performance - stage wide (name pending)', 2, 10),
    (None, 'performance', 'V2', 'T05', 'Entry 5 performance - stage wide', 2, 10),
    (None, 'audience_reaction', 'V3', None, 'Audience & judges', 2, 8),
    ('S04', 'hosts_announcement', 'V2', None, 'Awarding (results only after human verification)', 1, 8),
    (None, 'gifts_birthday', 'V4', None, 'Birthday celebration', 4, 8),
    (None, 'gifts_birthday', 'V4', None, 'Gift presentation (judges + special guest)', 3, 8),
    ('S05', 'worship_candlelight', 'V1', None, 'Candlelight (dignified)', 2, 8),
    ('S06', 'group_photo', 'V1', None, 'Group photo taking', 6, 9),
    ('S06', 'audience_reaction', 'V3', None, 'Finale dancing & celebration', 4, 9),
]
PHOTOS = [('group_photo', 'P1', 'Group photo', 8), ('arrivals_greetings', 'P2', 'Fellowship moment', 6),
          ('gifts_birthday', 'P3', 'Birthday / gift moment', 3), ('performance', 'P1', 'Stage moment', 3)]
SEC_NAME = {'S01': 'OPENING', 'S02': 'ARRIVALS & FELLOWSHIP', 'S03': 'RAFFLE FUN', 'S04': 'TALENT SHOW',
            'S05': 'WORSHIP, CANDLELIGHT, BIRTHDAY & GIFTS', 'S06': 'FINALE'}
GUESS_SEC = {'decor_venue': 'S01', 'arrivals_greetings': 'S02', 'food_fellowship': 'S02', 'performance': 'S04',
             'audience_reaction': 'S04', 'hosts_announcement': 'S04', 'gifts_birthday': 'S05', 'group_photo': 'S06'}


def font(px):
    from PIL import ImageFont
    for f in ('/Library/Fonts/Anton-Regular.ttf', '/System/Library/Fonts/Supplemental/Arial Bold.ttf',
              '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'):
        try:
            return ImageFont.truetype(f, px)
        except Exception:
            continue
    return ImageFont.load_default()


def slate(path, lines, w=1920, h=1080, photo=False):
    """Neutral charcoal slate, thin diagonal hatching, centred slot text. No people, no event imagery."""
    from PIL import Image, ImageDraw
    im = Image.new('RGB', (w, h), (46, 46, 50))
    d = ImageDraw.Draw(im)
    for x in range(-h, w, 48):
        d.line([(x, h), (x + h, 0)], fill=(54, 54, 58), width=10)
    d.rectangle([40, 40, w - 41, h - 41], outline=(120, 120, 126), width=4)
    sizes = [int(h * 0.085), int(h * 0.050), int(h * 0.040), int(h * 0.032)]
    cols = [(235, 235, 235), (200, 200, 205), (170, 170, 176), (140, 140, 146)]
    y = h * 0.24
    for i, t in enumerate(lines):
        f = font(sizes[min(i, 3)])
        bb = d.textbbox((0, 0), t, font=f)
        d.text(((w - (bb[2] - bb[0])) / 2, y), t, font=f, fill=cols[min(i, 3)])
        y += (bb[3] - bb[1]) + h * 0.045
    im.save(path, quality=92)
    return path


def make_media(src):
    src.mkdir(parents=True, exist_ok=True)
    truth, tags = {}, [['match', 'role', 'category', 'team_id', 'team_verified', 'essential', 'notes']]
    k = 0
    for sec, cat, role, team, label, n, dur in PLAN:
        for i in range(n):
            k += 1
            s = sec or GUESS_SEC.get(cat, 'S02')
            name = f'{role}_PLACEHOLDER_{k:03d}.mp4'
            png = src / f'.{name}.png'
            slate(png, ['PLACEHOLDER', f'{s} {SEC_NAME[s]}', f'{label}  #{i + 1}', 'replaced by event footage on 6 Dec'])
            # slow push-in + a moving bar so freeze QA sees motion (a placeholder never looks like a frozen frame)
            fc = (f"[0:v]scale=2112:1188,zoompan=z='1+0.0006*on':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={dur * 30}:s=1920x1080:fps=30[z];"
                  f"color=c=0xb0b0b0:s=160x10:r=30:d={dur}[bar];[z][bar]overlay=x='mod(n*12\\,1920)':y=1040:shortest=1,format=yuv420p[v]")
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(png), '-f', 'lavfi', '-i',
                            f'anoisesrc=color=pink:amplitude=0.02:sample_rate=48000:duration={dur}', '-filter_complex', fc,
                            '-map', '[v]', '-map', '1:a', '-t', str(dur), '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                            '-c:a', 'aac', '-b:a', '96k', str(src / name)], check=True)
            png.unlink()
            truth[name] = {'category': cat, 'section': sec}
            if team:
                tags.append([name, role, cat, team, 'yes', '', 'PREVIEW placeholder for programme entry'])
            elif label.startswith('Awarding'):
                tags.append([name, role, cat, '', '', 'yes', 'PREVIEW: awarding slot is essential in the post-awards recap'])
    for cat, role, label, n in PHOTOS:
        for i in range(n):
            k += 1
            name = f'{role}_PLACEHOLDER_PHOTO_{k:03d}.jpg'
            slate(src / name, ['PHOTO PLACEHOLDER', f'{label}  #{i + 1}', 'replaced by event photo'], 2400, 1600, photo=True)
            truth[name] = {'category': cat, 'section': None}
    (src / 'preview_truth.json').write_text(json.dumps(truth, indent=1))
    with open(src / 'tags.csv', 'w', newline='') as f:
        csv.writer(f).writerows(tags)
    return truth


def sde(*args, ok=(0,)):
    t = time.monotonic()
    r = subprocess.run([PY, str(ENG / 'sde_run.py'), *map(str, args)], capture_output=True, text=True)
    el = round(time.monotonic() - t, 2)
    line = (r.stdout.strip().splitlines() or ['{}'])[-1]
    try:
        js = json.loads(line)
    except Exception:
        js = {'raw': line[-300:], 'stderr': r.stderr[-800:]}
    if r.returncode not in ok:
        print('FAILED', args[0], r.returncode, r.stderr[-1200:], file=sys.stderr)
    print(f'{args[0]:<13} {el:>7.2f}s  {json.dumps(js)[:400]}', flush=True)
    return js, el, r.returncode


def observations(work, truth):
    """PREVIEW ONLY: placeholder 'observations' (model 'preview-placeholder'); never Gemini, never event media."""
    m = json.loads((work / 'manifest.json').read_text())['media']
    sel = json.loads((work / 'selections.json').read_text())
    for mid, e in m.items():
        t = truth.get(e['sources'][0]['name'])
        if not t or e['status'] != 'ok':
            continue
        cat = t['category']
        if e['kind'] == 'photo':
            wins = [{'in_s': 0, 'out_s': 0}]
        else:
            d, a, wins = e['duration'], 0.5, []
            while a + 3.0 < d - 0.3 and len(wins) < 2:
                b = min(d - 0.3, a + 4.0)
                wins.append({'in_s': round(a, 2), 'out_s': round(b, 2), 'peak_s': round((a + b) / 2, 2)})
                a = b + 0.3
        for w in wins:
            w.update({'category': cat,
                      'framing': {'decor_venue': 'detail', 'performance': 'wide', 'group_photo': 'wide'}.get(cat, 'medium'),
                      'focus': 'sharp', 'exposure': 'good', 'stability': 'smooth', 'obstruction': 'none',
                      'expression': 'joyful', 'audio': 'applause_cheering' if cat in ('performance', 'audience_reaction') else 'ambient',
                      'action': 'placeholder slate', 'people_visible': 0, 'faces_clear': True, 'defects': []})
            w.setdefault('peak_s', None)
        cache = work / 'obs_cache' / f'{e["sha256"][:24]}_preview-placeholder_{PROMPT_VERSION}.json'
        cache.parent.mkdir(exist_ok=True)
        cache.write_text(json.dumps({'windows': wins, 'file_notes': ['PREVIEW PLACEHOLDER - not an observation'],
                                     'model': 'preview-placeholder', 'prompt_version': PROMPT_VERSION, 'sha256': e['sha256']}))
        if t.get('section'):
            sel['media'].setdefault(mid, {})['section'] = t['section']
    (work / 'selections.json').write_text(json.dumps(sel, indent=1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--work', required=True)
    ap.add_argument('--assets-from', required=True)
    ap.add_argument('--private', required=True, help='dir with teams.json and titles.json (private)')
    ap.add_argument('--titles-from', help='dir with pre-rendered 3D title .mov files to reuse')
    ap.add_argument('--music', help='REHEARSAL/PREVIEW stand-in bed until the soundtrack is approved')
    ap.add_argument('--music-map', help='song map (engine/music_maps/*.json): picture follows the song')
    ap.add_argument('--music-version', default=None, help='song map version: full / standard')
    ap.add_argument('--music-file', help='AUTHORISED export of the mapped song (needs --approved-by and --rights-note)')
    ap.add_argument('--approved-by')
    ap.add_argument('--rights-note')
    ap.add_argument('--mode', default='post_awards_recap', choices=['post_awards_recap', 'pre_awards'])
    ap.add_argument('--reuse-media', action='store_true')
    a = ap.parse_args()
    work = Path(a.work).expanduser()
    src = work.parent / (work.name + '_src')
    rep = {'started': time.strftime('%Y-%m-%dT%H:%M:%S'), 'steps': {}}
    S = rep['steps']
    t = time.monotonic()
    if not (a.reuse_media and (src / 'preview_truth.json').exists()):
        shutil.rmtree(src, ignore_errors=True)
        make_media(src)
    truth = json.loads((src / 'preview_truth.json').read_text())
    S['placeholders_s'] = round(time.monotonic() - t, 1)
    if work.exists():
        shutil.rmtree(work)
    S['init'] = sde('init', '--work', work, '--camera', src, '--tags', src / 'tags.csv', '--job-id', 'graphics-first-preview',
                    '--mode', a.mode, '--synthetic-ok', '--local-edit-authorized-by', 'PREVIEW: placeholder slates only',
                    '--external-analysis-authorized-by', 'PREVIEW: placeholder slates only')[:2]
    S['stage_assets'] = sde('stage-assets', '--work', work, '--from-dir', Path(a.assets_from).expanduser())[:2]
    priv = Path(a.private).expanduser()
    shutil.copy(priv / 'teams.json', work / 'teams.json')
    shutil.copy(priv / 'titles.json', work / 'titles.json')
    (work / 'titles').mkdir(exist_ok=True)
    reused = []
    if a.titles_from:
        for f in Path(a.titles_from).expanduser().glob('*.mov'):
            shutil.copy(f, work / 'titles' / f.name)
            reused.append(f.stem)
    missing = [k for k in json.loads((work / 'titles.json').read_text()) if k not in reused]
    if missing:
        S['titles_2d_fallback'] = sde('titles', '--work', work, '--only', ','.join(missing), '--no-3d')[:2]
    S['titles_reused_3d'] = reused
    if a.music_map:
        args = ['music', '--work', work, '--map', Path(a.music_map).expanduser()]
        if a.music_version:
            args += ['--version', a.music_version]
        if a.music_file:
            args += ['--file', Path(a.music_file).expanduser(), '--approve', '--by', a.approved_by or '',
                     '--rights-note', a.rights_note or '']
        S['music_song_map'] = sde(*args)[:2]
    elif a.music:
        (work / 'music').mkdir(exist_ok=True)
        shutil.copy(a.music, work / 'music' / 'preview_standin.wav')
        from sde.music import analyze, propose_modules
        m = analyze(work / 'music' / 'preview_standin.wav')
        m.update({'file': 'preview_standin.wav', 'approved': False, 'rights_note': 'PREVIEW ONLY stand-in, not the approved soundtrack'})
        m['modules'] = propose_modules(m)
        (work / 'music.json').write_text(json.dumps(m))
    S['ingest'] = sde('ingest', '--work', work, '--settle', '0.5')[:2]
    observations(work, truth)
    S['approve_all_placeholders'] = [sde('approve', '--work', work, '--bulk-section', sec, '--min-score', '0',
                                         '--by', 'preview-builder')[0] for sec in ('S01', 'S02', 'S03', 'S04', 'S05', 'S06')]
    S['compile'] = sde('compile', '--work', work, ok=(0, 4))[:2]
    S['render'] = sde('render', '--work', work)[:2]
    S['assemble'] = sde('assemble', '--work', work, *([] if a.music_map else ['--rehearsal-music']), ok=(0, 5))[:2]
    rep['note'] = ('PREVIEW: placeholders are neutral slates; picture is timed to the song map; audio is the approved '
                   'export only (none -> silent/natural)' if a.music_map else
                   'PREVIEW: placeholders are neutral slates; music is a stand-in until the soundtrack is approved.')
    (work / 'preview_report.json').write_text(json.dumps(rep, indent=1, default=str))


if __name__ == '__main__':
    main()
