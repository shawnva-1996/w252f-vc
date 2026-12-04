"""SDE v1: deterministic offline shot gate, ranking and timeline validation.
Gemini observations are advisory; Claude owns ratings and selection.
No API calls, media uploads, or rendering dependencies in this module.
"""
import argparse
import json
import math
from pathlib import Path

WEIGHTS = dict(technical=25, composition=20, narrative=25, emotion=20, editability=10)
BOUNDARIES = [0, 600, 1650, 3150, 4800, 6150, 7650]


def score(candidate, slot, mode='post_awards_recap'):
    """Return an explicit hard gate and weighted score; never infer missing facts."""
    required = ('media_id', 'segment', 'permission', 'decode_ok', 'authentic',
                'private_material', 'winner_reveal', 'source_duration', 'in_s', 'out_s',
                'severe_defect', 'ratings', 'framing', 'team_verified')
    missing = [k for k in required if k not in candidate or candidate[k] is None]
    if missing:
        return {'status': 'review', 'score': None, 'reason': 'missing: ' + ', '.join(missing)}
    c = candidate
    if mode not in ('post_awards_recap', 'pre_awards'):
        return {'status': 'review', 'score': None, 'reason': 'unknown screening mode'}
    flags = ('permission', 'decode_ok', 'authentic', 'private_material', 'winner_reveal', 'severe_defect', 'team_verified')
    if any(type(c[k]) is not bool for k in flags) or not isinstance(c['media_id'], str) or not c['media_id']:
        return {'status': 'review', 'score': None, 'reason': 'invalid metadata types'}
    gates = [('permission' , c['permission'] is not True), ('decode', c['decode_ok'] is not True),
             ('authenticity', c['authentic'] is not True), ('privacy', c['private_material'] is not False),
             ('segment mismatch', c['segment'] != slot['segment']),
             ('severe defect', c['severe_defect'] is not False),
             ('premature winner reveal', c['winner_reveal'] is not False and mode == 'pre_awards'),
             ('unverified winner', c['winner_reveal'] is True and c.get('winner_verified') is not True)]
    if slot.get('team_id'):
        gates.append(('wrong or unverified team', c.get('team_id') != slot['team_id'] or c['team_verified'] is not True))
    bad = [name for name, failed in gates if failed]
    if bad:
        return {'status': 'reject', 'score': None, 'reason': ', '.join(bad)}
    numbers = [c[k] for k in ('in_s', 'out_s', 'source_duration')]
    if not all(type(x) in (int,float) and math.isfinite(x) for x in numbers):
        return {'status': 'reject', 'score': None, 'reason': 'invalid source timing'}
    a,b,d = numbers
    need = slot.get('min_source_s', 2)
    if not (0 <= a < b <= d and b-a >= need):
        return {'status': 'reject', 'score': None, 'reason': 'invalid or insufficient usable interval'}
    if slot.get('required_framing') and c['framing'] != slot['required_framing']:
        return {'status': 'review', 'score': None, 'reason': 'framing mismatch'}
    r = c['ratings']
    if not isinstance(r, dict) or any(type(r.get(k)) not in (int,float) or not math.isfinite(r[k]) or not 0 <= r[k] <= 5 for k in WEIGHTS):
        return {'status': 'review', 'score': None, 'reason': 'incomplete or invalid Claude ratings'}
    n = round(sum(r[k]*w/5 for k,w in WEIGHTS.items()), 2)
    return {'status': 'shortlist' if n >= 85 else 'review' if n >= 70 else 'reject', 'score': n, 'reason': 'weighted rubric'}


def rank(candidates, slot, mode='post_awards_recap'):
    """Only automatic shortlists; no silent promotion of review items."""
    results = [(c, score(c,slot,mode)) for c in candidates]
    return sorted([{'media_id':c['media_id'], 'in_s':c['in_s'], 'out_s':c['out_s'], **r} for c,r in results if r['status']=='shortlist'], key=lambda x:(-x['score'],x['media_id'],x['in_s']))


def validate_timeline(t):
    errors=[]; cursor=0; seen=set(); transitions=[0]; last=None
    if (t.get('fps'),t.get('width'),t.get('height'),t.get('duration_frames'))!=(30,1920,1080,7650):
        errors.append('incorrect recap delivery spec')
    slots=t.get('slots',[])
    if len(slots)!=36: errors.append('expected 36 recap blocks')
    for s in slots:
        if s['id'] in seen: errors.append('duplicate slot '+s['id'])
        seen.add(s['id'])
        if s['start_frame']!=cursor or s['end_frame']<=s['start_frame']: errors.append('gap, overlap or invalid length '+s['id'])
        if s['end_frame']-s['start_frame']!=s['duration_seconds']*30: errors.append('duration mismatch '+s['id'])
        if last is not None and s['segment']!=last: transitions.append(s['start_frame'])
        cursor=s['end_frame'];last=s['segment']
    transitions.append(cursor)
    if transitions!=BOUNDARIES: errors.append('incorrect segment boundaries')
    if cursor!=7650: errors.append('incorrect final frame')
    return errors


def selftest():
    import copy
    slot={'segment':'S04','team_id':'T1','required_framing':'wide','min_source_s':3}
    good={'media_id':'fixture-good','segment':'S04','permission':True,'decode_ok':True,'authentic':True,
          'private_material':False,'winner_reveal':False,'source_duration':10,'in_s':1,'out_s':6,
          'severe_defect':False,'ratings':dict.fromkeys(WEIGHTS,5),'framing':'wide','team_id':'T1','team_verified':True}
    cases=[('ideal',{},'shortlist'),('corrupt',{'decode_ok':False},'reject'),('no consent',{'permission':False},'reject'),
           ('wrong team',{'team_id':'T2'},'reject'),('unknown team',{'team_verified':False},'reject'),
           ('wrong segment',{'segment':'S03'},'reject'),('blur',{'severe_defect':True},'reject'),
           ('private scores',{'private_material':True},'reject'),('fake event',{'authentic':False},'reject'),
           ('bad trim',{'out_s':11},'reject'),('short trim',{'out_s':2},'reject'),
           ('missing permission',{'permission':None},'review'),('close instead of wide',{'framing':'close'},'review'),
           ('mediocre ratings',{'ratings':dict.fromkeys(WEIGHTS,4)},'review'),('low ratings',{'ratings':dict.fromkeys(WEIGHTS,2)},'reject'),
           ('bad rating',{'ratings':dict.fromkeys(WEIGHTS,8)},'review'),('unverified winner',{'winner_reveal':True},'reject'),('invalid winner flag',{'winner_reveal':'true'},'review')]
    for name,changes,expected in cases:
        c={**good,**changes}; actual=score(c,slot)['status']; assert actual==expected,(name,actual,expected)
    assert score({**good,'winner_reveal':True,'winner_verified':True},slot,'pre_awards')['status']=='reject'
    assert score(good,slot,'invalid')['status']=='review'
    assert rank([good,{**good,'media_id':'bad','decode_ok':False}],slot)[0]['media_id']=='fixture-good'
    assert len(rank([good,{**good,'media_id':'bad','decode_ok':False}],slot))==1
    print(f'PASS: {len(cases)+4} synthetic gate/rank assertions (not visual calibration)')


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--selftest',action='store_true');p.add_argument('--timeline',type=Path);a=p.parse_args()
    if a.selftest:selftest()
    if a.timeline:
        errors=validate_timeline(json.loads(a.timeline.read_text()));print(json.dumps({'valid':not errors,'errors':errors},indent=2));raise SystemExit(bool(errors))
