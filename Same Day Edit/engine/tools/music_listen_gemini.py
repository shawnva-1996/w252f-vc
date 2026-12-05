"""Gemini structural listen of the soundtrack (eyes and ears only; Claude decides the cue sheet).

  GEMINI_API_KEYS=... python3 tools/music_listen_gemini.py <audio> <lyrics.txt> <out.json> [--models 2]

Sends ONLY the soundtrack audio (no attendee media). Rotates keys and models (strongest first, AGENTS.md rule), every
call has a timeout, and asks >= 2 different models so their timestamps can be cross-checked against local analysis.
Never prints keys.
"""
import argparse
import base64
import json
import sys
import time
from pathlib import Path

ENG = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ENG))
from sde.gemini import API, NEVER, _get, _keys, _post, rank_models  # noqa: E402

PROMPT = """You are listening to a %(dur).1f-second song (Filipino Christmas fusion: acoustic/indigenous-inspired intro,
Budots dance sections, Tagalog rap, a sentimental bridge, a female OPM "birit" belting climax, and an outro).
The intended lyric sheet is below; the singer may repeat, skip or reorder lines. Timestamps are seconds from the start of
THIS audio file. Be precise; if unsure, give your best estimate and lower confidence. Do not invent lines you cannot hear.

LYRIC SHEET:
%(lyrics)s

Return JSON only:
{"sections":[{"start":0.0,"end":0.0,"label":"intro|refrain|budots_drop|rap|instrumental_break|bridge|birit_climax|outro|other",
  "description":"instruments, energy, vocal type","confidence":0.0}],
 "lyrics":[{"start":0.0,"end":0.0,"text":"line as actually sung","section":"label","confidence":0.0}],
 "sustained_high_notes":[{"start":0.0,"end":0.0,"description":"word/vowel, how high/long","confidence":0.0}],
 "accents":[{"t":0.0,"type":"drop|hit|riser_peak|stop|key_change|gong","description":""}],
 "tempo":{"bpm":0,"feel":"","changes":[{"t":0.0,"bpm":0,"note":""}]},
 "ending":{"last_vocal_end":0.0,"resolution_start":0.0,"final_sound_end":0.0,"description":""}}"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('audio')
    ap.add_argument('lyrics')
    ap.add_argument('out')
    ap.add_argument('--models', type=int, default=2)
    ap.add_argument('--duration', type=float, required=True)
    a = ap.parse_args()
    keys = _keys()
    if not keys:
        raise SystemExit('no GEMINI_API_KEYS')
    names = [m['name'].split('/')[-1] for m in _get(f'{API}/models?pageSize=200', keys[0]).get('models', [])
             if 'generateContent' in m.get('supportedGenerationMethods', [])]
    cands = rank_models([n for n in names if n.startswith('gemini') and not any(x in n for x in NEVER)], False)
    data = base64.b64encode(Path(a.audio).read_bytes()).decode()
    mime = 'audio/mp4' if a.audio.lower().endswith(('.m4a', '.mp4')) else 'audio/wav'
    body = {'contents': [{'parts': [{'inline_data': {'mime_type': mime, 'data': data}},
                                    {'text': PROMPT % {'dur': a.duration, 'lyrics': Path(a.lyrics).read_text()}}]}],
            'generationConfig': {'responseMimeType': 'application/json', 'temperature': 0.1}}
    results, log = {}, []
    for m in cands:
        if len(results) >= a.models:
            break
        for ki, k in enumerate(keys):
            t = time.monotonic()
            st, js = _post(f'{API}/models/{m}:generateContent', k, body, timeout=150)
            el = round(time.monotonic() - t, 1)
            msg = json.dumps(js.get('error', {}))[:160]
            log.append({'model': m, 'key': ki, 'status': st, 's': el, 'err': msg if st != 200 else ''})
            if st == 200:
                try:
                    txt = js['candidates'][0]['content']['parts'][0]['text']
                    results[m] = json.loads(txt[txt.find('{'):txt.rfind('}') + 1])
                except Exception as e:
                    log[-1]['err'] = 'parse: ' + str(e)[:80]
                break
            if st == 429 and ('limit: 0' in msg or 'PerDay' in msg):
                break  # this model is out for the day on this key family: next model
            if st in (400, 404):
                break
        print(json.dumps(log[-1]), flush=True)
    Path(a.out).write_text(json.dumps({'models': list(results), 'results': results, 'calls': log}, indent=1))
    print(json.dumps({'ok_models': list(results), 'calls': len(log)}))


if __name__ == '__main__':
    main()
