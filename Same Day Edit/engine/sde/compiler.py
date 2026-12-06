"""Claude's editorial rules, codified so they run without a live Claude session.

1. candidates(): Gemini observation windows (or manual windows) -> rubric ratings -> hard gates
   via preflight/sde_core.score (unchanged, 22 tests) -> shortlist / review / reject.
2. compile_edl(): adaptive section budgets (soft bounds, fallback order, redistribution,
   shorten-not-pad), fair team coverage, galleries, titles, transitions.
3. validate_edl(): dynamic release validator (frames, bounds, gaps, overlaps, duplicates,
   placeholders, winners, fairness, locked sections).

Director/Claude overrides live in selections.json (approve/reject/re-score windows) - the
manual fallback when Gemini or Claude is unavailable.
"""
import hashlib
import json
import sys
from pathlib import Path

from .util import FPS, PREFLIGHT_DIR, read_json, log, frames as to_frames

sys.path.insert(0, str(PREFLIGHT_DIR))
from sde_core import score as core_score, WEIGHTS  # noqa: E402  (reuse the tested gate logic)

SECTIONS = ['S01', 'S02', 'S03', 'S04', 'S05', 'S06']
NAMES = {'S01': 'Magical opening', 'S02': 'Arrivals', 'S03': 'Games', 'S04': 'Performances',
         'S05': 'Heartwarming moments', 'S06': 'Grand finale'}
CAT_SECTION = {'decor_venue': {'S01': 5, 'S06': 2.5}, 'arrivals_greetings': {'S02': 5, 'S05': 3.5, 'S06': 3},
               'games': {'S03': 5, 'S06': 3.2}, 'performance': {'S04': 5}, 'audience_reaction': {'S03': 4.2, 'S04': 4.2, 'S02': 3.5, 'S06': 3.4},
               'food_fellowship': {'S05': 5, 'S02': 3.5}, 'gifts_birthday': {'S05': 5},
               'group_photo': {'S06': 5, 'S05': 3.5}, 'hosts_announcement': {'S04': 3.5, 'S03': 3.5, 'S06': 2.6},
               'worship_candlelight': {'S05': 5}, 'other': {}}
SECTION_FRAMING = {'S01': {'detail', 'wide'}, 'S02': {'wide', 'medium', 'close'}, 'S03': {'wide', 'medium', 'close'},
                   'S04': {'wide', 'medium'}, 'S05': {'medium', 'close', 'detail', 'wide'}, 'S06': {'wide', 'medium'}}
SHOT_S = {'S01': 3.5, 'S02': 3.0, 'S03': 3.0, 'S04': 4.0, 'S05': 3.5, 'S06': 3.5}
OPTIONAL = {'S02', 'S03', 'S05'}
REDISTRIBUTE = ['S04', 'S06', 'S05', 'S03', 'S02', 'S01']
PRE_AWARDS = {'S01': (8, 12), 'S02': (12, 15), 'S03': (15, 18), 'S04': (20, 25), 'S05': (8, 10), 'S06': (8, 10)}
TITLE_FRAMES, CLOSING_FRAMES, CARD_FRAMES = 210, 150, 75
# M03 confetti/starburst only on festive moments (games, raffle reactions, hosts). Worship, Word, candlelight and
# anything uncategorised never get a burst (6 Dec programme: P&W and candlelight precede the talent show).
BURST_OK = {'games', 'audience_reaction', 'hosts_announcement'}


def load_policy():
    return read_json(PREFLIGHT_DIR / 'adaptive_policy.json')


# ---------------- rubric (Claude's ratings, deterministic) ----------------
def rate(w, section, e):
    unk = sum(w.get(k) is None for k in ('focus', 'exposure', 'stability', 'framing'))
    tech = 5.0 - {'soft': 1.5, 'blurred': 3.5}.get(w.get('focus'), 0) - {'dark': 1.5, 'bright': 1.5, 'mixed': .5}.get(w.get('exposure'), 0)
    tech -= {'shaky': 2.0, 'handheld': 0.4}.get(w.get('stability'), 0) + min(2.0, 0.7 * len(w.get('defects') or [])) + 0.5 * unk
    comp = 5.0 if w.get('framing') in SECTION_FRAMING[section] else 4.0 if w.get('framing') == 'mixed' else 3.3
    comp -= {'minor': 1.0, 'major': 3.0}.get(w.get('obstruction'), 0) + (1.0 if w.get('faces_clear') is False else 0)
    comp -= 0.6 if e.get('orientation') == 'portrait' else 0
    nar = CAT_SECTION.get(w.get('category') or 'other', {}).get(section, 1.0)
    nar = min(5.0, nar + (0.5 if 'ESSENTIAL' in e.get('flags', []) or e.get('essential') else 0))
    emo = {'joyful': 5, 'emotional': 5, 'focused': 3.8, 'neutral': 2.8, 'none_visible': 2.2}.get(w.get('expression'), 2.5)
    emo = min(5.0, emo + (0.4 if w.get('peak_s') is not None else 0) + (0.4 if w.get('audio') in ('applause_cheering', 'laughter', 'singing') else 0))
    ln = w['out_s'] - w['in_s']
    edit = 5.0 if ln >= SHOT_S[section] else 4.0 if ln >= 2.5 else 2.5
    edit -= 1.0 if w.get('audio') in ('muffled', 'wind_noise') else 0
    r = {'technical': tech, 'composition': comp, 'narrative': nar, 'emotion': emo, 'editability': edit}
    return {k: round(max(0.0, min(5.0, v)), 2) for k, v in r.items()}


def wid(mid, a, b):
    return f'{mid}@{a:.2f}-{b:.2f}'


def manual_windows(e):
    """No observation available: propose plain 4 s windows; all are REVIEW (never auto-selected)."""
    if e['kind'] == 'photo':
        return [{'in_s': 0.0, 'out_s': 0.0, 'manual': True}]
    out, t, d = [], 0.5, e.get('duration', 0)
    while t + 2.5 <= d - 0.3 and len(out) < 12:
        out.append({'in_s': round(t, 2), 'out_s': round(min(t + 4.0, d - 0.3), 2), 'manual': True})
        t += 4.5
    return out


def local_permission(e, consent=None):
    """True/False from the file's human tag; else True only when an organiser authorisation is recorded in the job
    config; else None (unknown -> REVIEW, never auto-selected). Never defaults to True."""
    if e.get('permission') is not None:
        return bool(e['permission'])
    return True if (consent or {}).get('local_edit') else None


def external_permission(e, consent=None):
    """May this file's bytes be sent to Gemini? Needs an explicit per-file tag or a recorded organiser scope.
    A file the editor may not use locally (or private material) is never sent out. Unknown -> no upload."""
    if e.get('permission') is False or e.get('private_material'):
        return False
    if e.get('external_analysis_permission') is not None:
        return bool(e['external_analysis_permission'])
    return bool((consent or {}).get('external_analysis'))


def candidates(manifest, observations, selections, mode='post_awards_recap', synthetic_ok=False, consent=None):
    """Return list of candidate windows with section, ratings, status, score, reason."""
    sel = selections.get('windows', {}) if selections else {}
    media_over = selections.get('media', {}) if selections else {}
    out = []
    for mid, e in manifest.items():
        if e.get('status') != 'ok':
            continue
        mo = media_over.get(mid, {})
        if mo.get('decision') == 'reject':
            continue
        obs = observations.get(mid)
        wins = obs['windows'] if obs else manual_windows(e)
        for w in wins:
            if e['kind'] == 'photo':
                w = {**w, 'in_s': 0.0, 'out_s': 3.0}
            key = wid(mid, w['in_s'], w['out_s'])
            o = {**mo, **sel.get(key, {})}
            secs = [o['section']] if o.get('section') else (
                [s for s, _ in sorted(CAT_SECTION.get(w.get('category') or e.get('category') or 'other', {}).items(),
                                      key=lambda kv: -kv[1])][:2] or [])
            if not secs and w.get('manual'):
                from .ingest import ROLE_SECTIONS
                secs = ROLE_SECTIONS.get(e.get('role') or '', [])[:1]
            for sec in secs:
                cand = {'media_id': mid, 'segment': sec, 'permission': local_permission(e, consent),
                        'decode_ok': True, 'authentic': (not e.get('synthetic')) or synthetic_ok,
                        'private_material': e.get('private_material', False),
                        'winner_reveal': bool(e.get('winner_reveal', False)),
                        'winner_verified': e.get('winner_verified') is True,
                        'source_duration': e.get('duration', 3.0) if e['kind'] == 'video' else 3.0,
                        'in_s': w['in_s'], 'out_s': w['out_s'], 'severe_defect': bool(o.get('severe_defect', False)),
                        'framing': w.get('framing'), 'team_id': e.get('team_id'),
                        'team_verified': bool(e.get('team_verified', False)),
                        'ratings': None if w.get('manual') else rate(w, sec, e)}
                slot = {'segment': sec, 'min_source_s': 2}
                if sec == 'S04' and e['kind'] == 'video' and w.get('category') == 'performance':
                    slot['team_id'] = e.get('team_id') or 'UNTAGGED_TEAM'
                res = core_score(cand, slot, mode)
                status, sc = res['status'], res['score']
                if o.get('score') is not None:
                    sc, status = float(o['score']), 'shortlist' if float(o['score']) >= 85 else 'review' if float(o['score']) >= 70 else 'reject'
                if o.get('decision') == 'approve' and status != 'reject':
                    status = 'approved'
                if o.get('decision') == 'approve' and status == 'reject' and o.get('director_exception'):
                    status = 'approved'  # director exception for technical quality only; hard gates re-checked below
                if o.get('decision') == 'reject':
                    status = 'reject'
                hard = res['status'] == 'reject' and res['score'] is None
                if hard:
                    status = 'reject'  # consent/fact/team/winner gates can never be overridden
                out.append({'id': key, 'media_id': mid, 'kind': e['kind'], 'section': sec, 'in_s': w['in_s'],
                            'out_s': (min(w['out_s'], float(e['duration']) - 0.1) if e['kind'] == 'video' and e.get('duration')
                                      else w['out_s']), 'peak_s': w.get('peak_s'), 'score': sc, 'status': status,  # out_s clamped: never end on the last frame
                            'reason': res['reason'], 'role': e.get('role'), 'team_id': e.get('team_id'),
                            'audio': w.get('audio'), 'category': w.get('category') or e.get('category'),
                            'order': _order_key(e), 'manual': bool(w.get('manual')),
                            'essential': 'ESSENTIAL' in e.get('flags', []) or bool(e.get('essential')),
                            'solemn': bool(e.get('solemn'))})
    return out


def _order_key(e):
    """Chronological key on ONE clock (local time). Video creation_time is UTC ('...Z'); photos carry their EXIF
    capture time as 'exif_time' (local, added in cli._cands). Fallback: ingest time."""
    from datetime import datetime
    t = e.get('creation_time')
    if t:
        try:
            return datetime.fromisoformat(t.replace('Z', '+00:00')).astimezone().strftime('%Y-%m-%dT%H:%M:%S')
        except ValueError:
            pass
    return e.get('exif_time') or e.get('added_at') or ''


def _declump(items):
    """Owner 16:10: adjacent shots must not look alike. Same clip, or same category shot <60 s apart, are pulled apart
    by moving the later one past the next dissimilar shot (keeps rough chronology)."""
    from datetime import datetime
    def t(it):
        try:
            return datetime.fromisoformat(it.get('order') or '').timestamp()
        except ValueError:
            return None
    def alike(a, b):
        if a['type'] != 'clip' or b['type'] != 'clip' or a.get('solemn') or b.get('solemn'):
            return False
        if a.get('media_id') == b.get('media_id'):
            return True
        ta, tb = t(a), t(b)
        return a.get('category') == b.get('category') and ta is not None and tb is not None and abs(ta - tb) < 60
    out = list(items)
    for _ in range(len(out)):
        moved = False
        for i in range(len(out) - 1):
            if alike(out[i], out[i + 1]):
                for j in range(i + 2, len(out)):
                    if not alike(out[i], out[j]) and (j + 1 >= len(out) or not alike(out[j], out[i + 1])):
                        out.insert(i + 1, out.pop(j)); moved = True; break
            if moved:
                break
        if not moved:
            break
    return out


NEUTRAL_PERF_FROM = '2026-12-06T15:10'  # talent show started after the worship block (band footage is NOT a performance)


def _neutral_perf_pool(cands):
    """Owner 16:55: no team names available -> neutral performance montage. Real performance VIDEO after the worship
    block only; performances = capture-time clusters (gap > 4 min); round-robin one shot per performance so every
    performance gets the same screen time."""
    from datetime import datetime
    v = [c for c in cands if (c.get('category') == 'performance' or c.get('status') == 'approved') and c['kind'] == 'video' and usable(c)
         and (c.get('order') or '') >= NEUTRAL_PERF_FROM]
    v.sort(key=lambda c: (c.get('order') or '', c['in_s']))
    clusters, last = [], None
    for c in v:
        try:
            t = datetime.fromisoformat(c['order']).timestamp()
        except ValueError:
            t = None
        if not clusters or last is None or t is None or t - last > 240:
            clusters.append([])
        clusters[-1].append(c)
        last = t
    for cl in clusters:
        cl.sort(key=lambda c: -(c['score'] or 0))
    out = []
    for k in range(max([len(cl) for cl in clusters] or [0])):
        out += [cl[k] for cl in clusters if k < len(cl)]
    # owner 17:00: reach the full song; Budots/rap = highest energy -> festive post-worship footage, never worship/solemn
    fest = [c for c in cands if c['kind'] == 'video' and usable(c) and not c.get('solemn') and c not in out
            and c.get('category') in ('audience_reaction', 'games', 'hosts_announcement')
            and (c.get('order') or '') >= NEUTRAL_PERF_FROM]
    fest.sort(key=lambda c: -(c['score'] or 0))
    return out + fest


def usable(c):
    return c['status'] in ('shortlist', 'approved')


# ---------------- compiler ----------------
def _shot(c, sec, max_s):
    ln = c['out_s'] - c['in_s']
    want = min(ln, max_s)
    if c['peak_s'] is not None:
        a = min(max(c['in_s'], c['peak_s'] - want * 0.45), c['out_s'] - want)
    else:
        a = c['in_s'] + (ln - want) / 2
    return round(a, 3), want


def _fill_exact(items, budget, sec, log_lines):
    """Song mode: a section must be frame-exact to its music span. Lengthen existing shots (never assets/titles,
    never past the source, at most +1.5 s each; non-team shots first so S04 team blocks stay equal)."""
    deficit = budget - sum(it['frames'] for it in items)
    if deficit <= 0:
        return
    def room(it):
        if it['type'] == 'photo' and not it.get('hero'):
            return 45
        if it['type'] == 'clip' and it.get('src_duration'):
            return max(0, min(45, int((it['src_duration'] - it['src_in']) * FPS) - it['frames'] - 3))
        return 0
    for group in ([it for it in items if not it.get('team_id')], [it for it in items if it.get('team_id')]):
        while deficit > 0:
            grow = [it for it in group if room(it) > 0]
            if not grow:
                break
            for it in grow:
                if deficit <= 0:
                    break
                it['frames'] += 1
                deficit -= 1
    if deficit > 0:
        log_lines.append(f'{sec}: {deficit} frame(s) short of its music span (no more source); music keeps the end')


def song_version(music):
    """The active song-map version when music.json is in SONG mode (picture follows the music), else None."""
    if music and music.get('mode') == 'song' and music.get('map'):
        return music['map']['versions'][music['version']]
    return None


def _bar_s(music, t_end):
    """Local bar length (4 beats) near t_end from the map's measured beat list."""
    import numpy as np
    b = np.array(music['map'].get('beats_s') or [])
    near = b[(b > t_end - 12) & (b < t_end + 1)]
    return float(np.median(np.diff(near)) * 4) if len(near) > 4 else 4 * 60 / 146.0


def compile_edl(manifest, cands, policy, mode='post_awards_recap', teams=None, locked=None, assets_ok=True,
                title_keys=None, music=None):
    """teams: [{"id": "T1", "title_key": "team_T1"}] confirmed by the director (names stay private).
    locked: {section_id: section_dict} already approved; kept frame-identical."""
    locked = locked or {}
    _GLOBAL_PICKS.clear()
    for sec in locked.values():
        for it in sec['items']:
            if it['type'] == 'clip':
                _GLOBAL_PICKS.append(({'media_id': it['media_id']}, it['src_in'], it['frames']))
    title_keys = set(title_keys or [])
    log_lines, alerts = [], []
    pol = {s['id']: s for s in policy['sections']}
    pref = {s: pol[s]['preferred_s'] for s in SECTIONS}
    lo = {s: pol[s]['soft_min_s'] for s in SECTIONS}
    hi = {s: pol[s]['soft_max_s'] for s in SECTIONS}
    if mode == 'pre_awards':
        pref = {s: PRE_AWARDS[s][1] for s in SECTIONS}
        lo = {s: PRE_AWARDS[s][0] for s in SECTIONS}
        hi = dict(pref)
    total_pref = sum(pref.values()) if mode != 'pre_awards' else 90
    song = song_version(music) if mode != 'pre_awards' else None
    lay = (music or {}).get('map', {}).get('layout', {}) if song else {}
    if song:  # the music decides each section's length; footage can only shorten it (by whole bars, keeping the end)
        pref = {s: song['sections'][s]['frames'] / FPS for s in SECTIONS}
        hi = dict(pref)
        total_pref = sum(pref.values())
    # Solemn media (pastor praying, job/solemn.json) may only appear in S05, never in fun/celebration sections.
    pool = {s: sorted([c for c in cands if c['section'] == s and usable(c) and (not c.get('solemn') or s == 'S05')
                       and (s != 'S06' or c.get('category') == 'group_photo' or c.get('status') == 'approved'
                            or (c.get('order') or '') >= NEUTRAL_PERF_FROM)],
                      key=lambda c: (-(c['score'] or 0), c['id']))
            for s in SECTIONS}
    photos = {s: [c for c in pool[s] if c['kind'] == 'photo'] for s in SECTIONS}
    vids = {s: [c for c in pool[s] if c['kind'] == 'video'] for s in SECTIONS}
    used_media = {}
    for sec in locked.values():
        for it in sec['items']:
            for m in [it.get('media_id')] + list(it.get('photos', [])):
                if m:
                    used_media[m] = used_media.get(m, 0) + 1

    # graphics budgets
    gfx = {s: 0.0 for s in SECTIONS}
    gfx['S01'] = TITLE_FRAMES / FPS
    def uniq(lst):
        seen, out = set(), []
        for c in lst:
            if c['media_id'] not in seen and c['media_id'] not in used_media:
                seen.add(c['media_id'])
                out.append(c['media_id'])
        return out
    ph5 = uniq(photos['S05'] + photos['S06'])[:3] if mode != 'pre_awards' else []
    gal5 = assets_ok and len(ph5) == 3 and 'S05' not in locked
    ph6 = [m for m in uniq(photos['S06'] + photos['S05']) if not (gal5 and m in ph5)][:6] if mode != 'pre_awards' else []
    gal6 = assets_ok and len(ph6) == 6 and 'S06' not in locked
    from .render import ASSET_FRAMES  # noqa
    tracks = read_json(Path(__file__).resolve().parent.parent / 'assets_meta' / 'slot_tracks.json')
    g5f = tracks['M05']['usable'][1] - tracks['M05']['usable'][0] + 1
    g6f = tracks['M06']['usable'][1] - tracks['M06']['usable'][0] + 1
    if gal5 and mode != 'pre_awards':
        gfx['S05'] += g5f / FPS
    if gal6 and mode != 'pre_awards':
        gfx['S06'] += g6f / FPS
    closing_frames = CLOSING_FRAMES
    hero = None
    if song:
        L6, s6 = lay.get('S06', {}), song['sections']['S06']
        # layout times are FULL-version reference times; the S06 tail is end-anchored, so use distances from the end
        full6 = music['map']['versions']['full']['sections']['S06']
        fend = (full6['start_frame'] + full6['frames']) / FPS
        closing_frames = to_frames(fend - L6.get('closing_title_from_s', fend - CLOSING_FRAMES / FPS))
        hero_frames = to_frames(L6.get('closing_title_from_s', fend) - L6.get('hero_group_photo_from_s', fend)) \
            if L6.get('hero_group_photo_from_s') else 0
        if hero_frames:
            gp = [c for c in photos['S06'] if c.get('category') == 'group_photo' and c['media_id'] not in ph6[:6]] or \
                 [c for c in photos['S06'] if c['media_id'] not in ph6[:6]]
            if gp:
                hero = {'type': 'photo', 'media_id': gp[0]['media_id'], 'frames': hero_frames, 'score': gp[0]['score'],
                        'window': gp[0]['id'], 'order': gp[0]['order'], 'hero': True}
                gfx['S06'] += hero_frames / FPS
    gfx['S06'] += closing_frames / FPS if 'closing' in title_keys or mode != 'pre_awards' else 0
    teams = teams or []
    team_cards = [t for t in teams if t.get('title_key') in title_keys]
    if assets_ok:
        gfx['S04'] += len(team_cards) * CARD_FRAMES / FPS

    # available footage time per section (distinct windows, <=2 shots per media per section)
    def avail(s):
        tot, per = 0.0, {}
        for c in vids[s]:
            if per.get(c['media_id'], 0) >= (6 if c.get('status') == 'approved' else 2):  # same cap as _ok_to_use
                continue
            per[c['media_id']] = per.get(c['media_id'], 0) + 1
            tot += min(c['out_s'] - c['in_s'], SHOT_S[s] + 1.0)
        loose_photos = max(0, len(photos[s]) - (3 if s == 'S05' and gal5 else 6 if s == 'S06' and gal6 else 0))
        return tot + min(4, loose_photos) * 3.0
    av = {s: avail(s) + gfx[s] for s in SECTIONS}

    # S04 fairness: equal time per confirmed team
    team_time = {}
    if teams:
        for t in teams:
            tv = [c for c in vids['S04'] if c['team_id'] == t['id']]
            team_time[t['id']] = sum(min(c['out_s'] - c['in_s'], SHOT_S['S04'] + 1) for c in tv)
        missing = [t for t, v in team_time.items() if v < 4]
        for t in missing:
            alerts.append(f'DIRECTOR: confirmed team {t} has no usable verified performance footage; decide: delay, '
                          f'shorten S04, or approve a truthful photo of {t} (never substitute another team).')
        present = [v for t, v in team_time.items() if v >= 4]
        if not present:
            av['S04'] = sum(min(c['out_s'] - c['in_s'], SHOT_S['S04'] + 1) for c in _neutral_perf_pool(vids['S04']))
        if present:
            fair = min(present)
            capped = fair * len(present) + gfx['S04'] + sum(min(c['out_s'] - c['in_s'], SHOT_S['S04'] + 1)
                                                            for c in vids['S04'] if not c['team_id'])
            av['S04'] = min(av['S04'], capped)
            log_lines.append(f'S04 fairness: {len(present)} teams x {fair:.1f}s each')

    # budgets: preferred -> capped by availability -> redistribute unlocked -> shorten
    target = {}
    for s in SECTIONS:
        if s in locked:
            target[s] = sum(int(it['frames']) for it in locked[s]['items']) / FPS
        else:
            target[s] = min(pref[s], av[s], hi[s] if mode == 'pre_awards' else max(hi[s], pref[s]))
    deficit = total_pref - sum(target.values())
    for s in REDISTRIBUTE:
        if deficit <= 0.5 or s in locked or mode == 'pre_awards':
            continue
        room = min(hi[s], av[s]) - target[s]
        if room > 0:
            add = min(room, deficit)
            target[s] += add
            deficit -= add
            log_lines.append(f'redistribute +{add:.1f}s to {s}')
    if song:
        import numpy as np
        for s in SECTIONS:
            if s in locked or target[s] <= 0 or target[s] >= pref[s] - 0.5 / FPS:
                continue
            sec = song['sections'][s]
            bar = _bar_s(music, (sec['start_frame'] + sec['frames']) / FPS)
            n = int(np.ceil((pref[s] - target[s]) / bar - 1e-6))
            log_lines.append(f'{s}: music-led {pref[s]:.1f}s, footage for {target[s]:.1f}s -> shortened by {n} bar(s), '
                             f'section keeps the END of its music span')
            target[s] = max(0.0, pref[s] - n * bar)
    for s in SECTIONS:
        if s in locked:
            continue
        if target[s] < lo[s]:
            if s in OPTIONAL and target[s] - gfx[s] < 6:
                log_lines.append(f'{s} {NAMES[s]}: only {target[s]:.1f}s of usable material -> merged/omitted (no padding)')
                target[s] = 0.0
            else:
                log_lines.append(f'{s} below soft minimum ({target[s]:.1f}s < {lo[s]}s): kept short, not padded')
                if s == 'S04':
                    alerts.append('DIRECTOR: performance coverage is below its soft minimum.')

    # build sections
    sections, cursor = [], 0
    for s in SECTIONS:
        if s in locked:
            sec = json.loads(json.dumps(locked[s]))
            sec['start_frame'] = cursor
            cursor += sum(int(it['frames']) for it in sec['items'])
            sections.append(sec)
            continue
        if target[s] <= 0:
            continue
        items, overlays = [], []
        budget = to_frames(target[s])
        # graphics first (frames reserved)
        if s == 'S01':
            items_tail = [{'type': 'asset', 'asset': 'M01', 'asset_in': 0, 'frames': TITLE_FRAMES, 'title': 'opening'}]
        elif s == 'S06':
            items_tail = []
            if gal6:
                items_tail.append({'type': 'gallery', 'asset': 'M06', 'asset_in': 0, 'frames': g6f, 'photos': ph6})
            if hero:
                items_tail.append(hero)
            items_tail.append({'type': 'asset', 'asset': 'M01', 'asset_in': 30, 'frames': closing_frames, 'title': 'closing',
                               **({'pingpong': True} if closing_frames > 210 - 30 else {})})
        elif s == 'S05' and gal5:
            items_tail = [{'type': 'gallery', 'asset': 'M05', 'asset_in': 0, 'frames': g5f, 'photos': ph5}]
        else:
            items_tail = []
        gal_media = {m for it in items_tail for m in it.get('photos', []) + ([it['media_id']] if it.get('hero') else [])}
        for m in gal_media:
            used_media[m] = used_media.get(m, 0) + 1
        remaining = budget - sum(it['frames'] for it in items_tail)
        picks = []
        # S04: team blocks with equal time; each block opens with the team card when its title exists
        s04_key = []
        if s == 'S04' and teams:
            # Post-awards recap: the human-flagged essential / verified-winner moments (awarding, results) must not be
            # squeezed out by the equal team blocks. Reserve up to 12 s for them, taken equally from every team.
            s04_key = [c for c in vids['S04'] + photos['S04'] if not c['team_id'] and c.get('essential')]
            reserve = min(to_frames(12), sum(to_frames(SHOT_S[s]) for c in s04_key)) if s04_key else 0
            present = [t for t in teams if team_time.get(t['id'], 0) >= 4]
            per_team = int(max(0, remaining - reserve - len([t for t in present if t in team_cards]) * CARD_FRAMES) / max(1, len(present)))
            if song and lay.get('S04', {}).get('team_block_frames'):
                # music-led: every team block (card + footage) is the same musical length, so the cards land on the
                # mapped accents (team 2 on the main Budots drop); whatever is left is the awarding/results tail
                per_team = min(per_team if not s04_key else 10 ** 6,
                               lay['S04']['team_block_frames'] - (CARD_FRAMES if team_cards else 0),
                               int(max(0, remaining - len([t for t in present if t in team_cards]) * CARD_FRAMES) / max(1, len(present))))
            per_team = min(per_team, to_frames(min([team_time[t['id']] for t in present] or [0])))  # equal share
            for t in present:
                block = []
                if t in team_cards:
                    block.append({'type': 'asset', 'asset': 'M04', 'asset_in': 0, 'frames': CARD_FRAMES,
                                  'title': t['title_key'], 'team_id': t['id']})
                left = per_team
                for c in [c for c in vids['S04'] if c['team_id'] == t['id']]:
                    if left < to_frames(1.5):
                        break
                    if not _ok_to_use(c, picks, used_media):
                        continue
                    a, ln = _shot(c, s, min(SHOT_S[s], left / FPS))
                    f = min(to_frames(ln), left)
                    block.append(_clip(c, a, f, manifest))
                    picks.append((c, a, f))
                    left -= f
                items.extend(block)
            remaining = budget - sum(it['frames'] for it in items_tail) - sum(it['frames'] for it in items)
        pool_s = vids[s] + photos[s]
        if s == 'S04' and teams and not any(v >= 4 for v in team_time.values()):
            pool_s = _neutral_perf_pool(vids['S04'])  # owner 16:55: neutral montage, equal per performance, no cards/names
        if s04_key:
            pool_s = s04_key + [c for c in pool_s if c not in s04_key]  # essentials first
        for c in pool_s:
            if remaining < to_frames(1.5):
                break
            if c['kind'] == 'photo' and c['media_id'] in gal_media:
                continue
            if s == 'S04' and teams and c['team_id']:
                continue  # team footage only inside its own fair block
            if not _ok_to_use(c, picks, used_media):
                continue
            if c['kind'] == 'photo':
                f = min(to_frames(3.0), remaining)
                items.append({'type': 'photo', 'media_id': c['media_id'], 'frames': f, 'score': c['score'], 'window': c['id'],
                              'order': c['order']})
                picks.append((c, 0, f))
            else:
                a, ln = _shot(c, s, min(SHOT_S[s], remaining / FPS))
                f = min(to_frames(ln), remaining)
                items.append(_clip(c, a, f, manifest))
                picks.append((c, a, f))
            remaining -= items[-1]['frames']
        if s != 'S04' or not teams:
            if s == 'S05':  # bridge (soft, solemn) opens S05: pastor/prayer first, worship next, lighter moments last
                LOUD = ('singing', 'music', 'applause_cheering', 'laughter')
                items.sort(key=lambda it: (0 if it.get('solemn') else
                                           (1 if it.get('audio_kind') not in LOUD else 2) if it.get('category') == 'worship_candlelight' else 3,
                                           it.get('order') or '', it.get('src_in', 0)))
            else:
                items.sort(key=lambda it: (it.get('order') or '', it.get('src_in', 0)))
        items = [it for it in items if it['frames'] >= to_frames(1.5) or it['type'] != 'clip']
        if s != 'S01':
            items = _declump(items)
        if s == 'S01':
            items = items + items_tail  # detail/reveal shots, then the title
        else:
            items = items + items_tail
        if song and items:
            _fill_exact(items, budget, s, log_lines)
        if not items:
            continue
        # transitions & effects (no time added): M02 parol wipe at each section start, M03 bursts on game peaks
        if cursor > 0:
            overlays.append({'asset': 'M02', 'at': 0, 'look': 'wash2'})  # 'look' bumps the section hash when the asset is re-rendered
        # owner 16:10: variety, not hard cuts only - three.js light sweep (M02/M02b) on every 3rd cut, never on solemn shots
        fpos, ncut = 0, 0
        for k, it in enumerate(items[:-1]):
            fpos += it['frames']
            nxt = items[k + 1]
            if it['type'] != 'clip' or nxt['type'] != 'clip' or it.get('solemn') or nxt.get('solemn'):
                continue
            if s == 'S05' and nxt.get('category') == 'worship_candlelight' and nxt.get('audio_kind') not in ('singing', 'music', 'applause_cheering', 'laughter'):
                continue  # keep the calm worship stretch clean
            ncut += 1
            if ncut % 3 == 0 and fpos > 12:
                overlays.append({'asset': ['M02b', 'M02'][(ncut // 3) % 2], 'at': max(0, fpos - 6), 'look': 'wash2'})
        if s == 'S03' and song and lay.get('S03', {}).get('burst_at_s'):
            # music-led: bursts on the measured refrain accents; a shortened S03 keeps the END of its music span
            sec_m = song['sections']['S03']
            shift = sec_m['frames'] - sum(it['frames'] for it in items)
            fulls = music['map']['versions']['full']['sections']['S03']['start_frame']
            for k, t in enumerate(lay['S03']['burst_at_s'][:2]):
                at = to_frames(t) - fulls - shift
                fpos, under = 0, None
                for it in items:
                    if fpos <= at < fpos + it['frames']:
                        under = it
                    fpos += it['frames']
                if at >= 0 and under and under['type'] == 'clip' and under.get('category') in BURST_OK:
                    overlays.append({'asset': ['M03a', 'M03c'][k], 'at': at})
        elif s == 'S03':
            fpos, bursts = 0, 0
            for it in items:
                if (it['type'] == 'clip' and it.get('peak') and bursts < 2 and it['frames'] >= 45
                        and it.get('category') in BURST_OK):  # never on worship/candlelight/'other'
                    overlays.append({'asset': ['M03a', 'M03c', 'M03b'][bursts], 'at': fpos + 5})
                    bursts += 1
                fpos += it['frames']
        fpos = 0
        for it in items:
            if it.get('title'):
                overlays.append({'asset': 'title:' + it['title'], 'at': fpos + (20 if it['asset'] == 'M01' else 8),
                                 'frames': it['frames'] - (30 if it['asset'] == 'M01' else 12)})
            fpos += it['frames']
        _GLOBAL_PICKS.extend(picks)
        frames_total = sum(it['frames'] for it in items)
        sections.append({'id': s, 'name': NAMES[s], 'start_frame': cursor, 'items': items, 'overlays': overlays,
                         'target_s': round(target[s], 2), 'actual_s': round(frames_total / FPS, 2)})
        cursor += frames_total
    total = cursor
    status = 'ok'
    if mode != 'pre_awards' and total < policy['short_fallback_frames']:
        status = 'needs_director_approval_short'
        alerts.append(f'DIRECTOR: runtime {total / FPS:.1f}s is below the 3:30 fallback; approve shorter cut or wait for footage.')
    if mode == 'pre_awards' and not (75 * FPS <= total <= 90 * FPS):
        alerts.append(f'pre-awards runtime {total / FPS:.1f}s outside 75-90 s')
    edl = {'version': 2, 'mode': mode, 'fps': FPS, 'width': 1920, 'height': 1080, 'total_frames': total,
           'total_s': round(total / FPS, 2), 'status': status, 'sections': sections, 'log': log_lines, 'alerts': alerts,
           'nominal_reference': 'preflight/timeline.json (36 blocks, 7650 frames) - reference only'}
    if song:
        edl['music_total_frames'] = song['total_frames']
        edl['music'] = {'mode': 'song', 'version': music['version'], 'song': music['map'].get('song')}
    for sec in sections:
        sec['hash'] = section_hash(sec)
    return edl


def _ok_to_use(c, picks, used_media):
    for p, a, f in picks + _GLOBAL_PICKS:
        if p['media_id'] == c['media_id']:
            pa, pb = a, a + f / FPS
            if not (c['out_s'] <= pa or c['in_s'] >= pb):
                return False
    # Variety cap: 2 shots per source clip, except director-approved windows (e.g. one continuous travel clip), max 6.
    if used_media.get(c['media_id'], 0) >= (6 if c.get('status') == 'approved' else 2):
        return False
    # owner 16:10: never two shots of the same clip in one section (repeats look like a mistake); director picks exempt
    if c.get('status') != 'approved' and any(p['media_id'] == c['media_id'] for p, _, _ in picks):
        return False
    used_media[c['media_id']] = used_media.get(c['media_id'], 0) + 1
    return True


_GLOBAL_PICKS = []


def _clip(c, a, f, manifest):
    e = manifest[c['media_id']]
    gain = 0.85 if c.get('audio') in ('clear_speech', 'applause_cheering', 'laughter', 'singing') else 0.3
    return {'type': 'clip', 'media_id': c['media_id'], 'src_in': a, 'frames': int(f), 'gain': gain,
            'score': c['score'], 'window': c['id'], 'role': c['role'], 'team_id': c['team_id'],
            'peak': c['peak_s'] is not None, 'order': c['order'], 'audio_kind': c.get('audio'), 'category': c.get('category'),
            'src_duration': e.get('duration'), 'solemn': bool(c.get('solemn'))}


def section_hash(sec):
    core = [{k: it.get(k) for k in ('type', 'media_id', 'src_in', 'frames', 'asset', 'asset_in', 'photos', 'title')}
            for it in sec['items']]
    return hashlib.sha256(json.dumps([core, sec.get('overlays', [])], sort_keys=True).encode()).hexdigest()[:16]


# ---------------- dynamic release validator ----------------
def validate_edl(edl, manifest, locked=None, teams=None, title_keys=None, policy=None):
    errs, warns = [], []
    cursor = 0
    seen = []
    for sec in edl['sections']:
        if sec['start_frame'] != cursor:
            errs.append(f'{sec["id"]}: gap/overlap at frame {cursor} vs {sec["start_frame"]}')
        n = 0
        for it in sec['items']:
            f = it.get('frames')
            if not isinstance(f, int) or f <= 0:
                errs.append(f'{sec["id"]}: non-positive frames')
                continue
            if it['type'] == 'clip':
                e = manifest.get(it['media_id'])
                if not e or e.get('status') != 'ok':
                    errs.append(f'{sec["id"]}: clip {it["media_id"]} missing/corrupt')
                    continue
                a, b = it['src_in'], it['src_in'] + f / FPS
                if a < 0 or b > e['duration'] - 0.03:
                    errs.append(f'{sec["id"]}: clip {it["media_id"]} out of source bounds ({a:.2f}-{b:.2f} > {e["duration"]})')
                for (m, x, y, sid) in seen:
                    if m == it['media_id'] and not (b <= x or a >= y):
                        errs.append(f'{sec["id"]}: repeated footage {m} {a:.1f}-{b:.1f} also in {sid}')
                seen.append((it['media_id'], a, b, sec['id']))
            if it['type'] in ('photo',) and it['media_id'] not in manifest:
                errs.append(f'{sec["id"]}: photo missing')
            if it['type'] == 'gallery':
                need = 3 if it['asset'] == 'M05' else 6
                ph = it.get('photos', [])
                if len(ph) < need or len(set(ph)) < need or any(manifest.get(p, {}).get('status') != 'ok' for p in ph):
                    errs.append(f'{sec["id"]}: {it["asset"]} has unfilled photo slot (placeholder would show)')
            if it['type'] in ('asset', 'gallery') and it.get('title') and title_keys is not None and it['title'] not in title_keys:
                errs.append(f'{sec["id"]}: title "{it["title"]}" not rendered/approved')
            if edl['mode'] == 'pre_awards' and it.get('media_id') and manifest.get(it['media_id'], {}).get('winner_reveal'):
                errs.append(f'{sec["id"]}: winner reveal in pre-awards mode')
            if it.get('media_id') and manifest.get(it['media_id'], {}).get('winner_reveal') and not manifest[it['media_id']].get('winner_verified'):
                errs.append(f'{sec["id"]}: unverified winner footage')
            n += f
        cursor += n
        if locked and sec['id'] in locked and section_hash(sec) != locked[sec['id']].get('hash', section_hash(locked[sec['id']])):
            errs.append(f'{sec["id"]}: locked section was changed')
    if cursor != edl['total_frames']:
        errs.append(f'total frames {cursor} != {edl["total_frames"]}')
    if teams:
        per = {}
        for sec in edl['sections']:
            for it in sec['items']:
                if it.get('type') == 'clip' and it.get('team_id'):
                    per[it['team_id']] = per.get(it['team_id'], 0) + it['frames']
        vals = [per.get(t['id'], 0) for t in teams]
        present = [v for v in vals if v > 0]
        if present and min(present) < 0.75 * max(present):
            errs.append(f'unfair team coverage: {dict(zip([t["id"] for t in teams], vals))}')
        if len(present) < len(teams):
            warns.append('a confirmed team has no footage in the cut (director decision recorded?)')
    cap = edl.get('music_total_frames') or 7650
    if edl['total_frames'] > cap and edl['mode'] != 'pre_awards':
        errs.append('longer than preferred 4:15' if cap == 7650 else f'longer than the music version ({cap} frames)')
    return {'valid': not errs, 'errors': errs, 'warnings': warns, 'total_s': round(cursor / FPS, 2)}
