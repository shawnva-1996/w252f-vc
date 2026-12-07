"""Gemini = Claude's eyes and ears. Observations only: no ratings, no EDL, no approval.

- Model discovery + tiny probe per model (AGENTS.md "check every model"), ranked strongest first
  (or fastest first with fast=True for the post-cutoff fast lane).
- Per key+model exhaustion: per-day 429 and 'limit: 0' are never retried today.
- Every call has a timeout. Observations cached by (sha256, model, PROMPT_VERSION) so identical
  footage is never analysed twice, across restarts and machines (cache travels with job state).
- No key value is ever printed, logged or written to disk.
"""
import base64
import json
import os
import re
import time
from pathlib import Path

from .util import log, read_json, write_json, run

PROMPT_VERSION = 'obs-v3-2026-12-05'  # v3: + worship_candlelight category
API = 'https://generativelanguage.googleapis.com/v1beta'
ENUMS = {
    'framing': ['wide', 'medium', 'close', 'detail', 'mixed'],
    'focus': ['sharp', 'soft', 'blurred'],
    'exposure': ['good', 'dark', 'bright', 'mixed'],
    'stability': ['locked', 'smooth', 'handheld', 'shaky'],
    'obstruction': ['none', 'minor', 'major'],
    'expression': ['joyful', 'emotional', 'focused', 'neutral', 'none_visible'],
    'audio': ['clear_speech', 'singing', 'music', 'applause_cheering', 'laughter', 'ambient', 'muffled', 'silent', 'wind_noise'],
    'category': ['decor_venue', 'arrivals_greetings', 'games', 'performance', 'audience_reaction', 'food_fellowship',
                 'gifts_birthday', 'group_photo', 'hosts_announcement', 'worship_candlelight', 'other'],
}
NEVER = ('argon', 'carbon', 'image', 'tts', 'lyria', 'embedding', 'aqa', 'veo', 'imagen', 'customtools', 'live', 'audio',
         'transcribe', 'computer-use', 'robotics', 'nano-banana', 'omni', 'learnlm', 'gemma')

PROMPT = """You are a camera assistant logging event footage for a human editor. Report ONLY what is visible or audible.
Do NOT name or identify any person, team, group, winner or result. Do NOT guess who won. Do not rate artistic value.
Timestamps are seconds from the start of this file. Duration is %(dur).1f s.
Return JSON exactly in this shape:
{"windows":[{"in_s":0.0,"out_s":0.0,"category":"%(cat)s","framing":"%(framing)s","focus":"%(focus)s",
 "exposure":"%(exposure)s","stability":"%(stability)s","obstruction":"%(obstruction)s","expression":"%(expression)s",
 "audio":"%(audio)s","action":"short plain description of the visible action","peak_s":null,
 "people_visible":0,"faces_clear":true,"defects":["short defect codes, e.g. lens_flare, head_cut, motion_blur, finger_on_lens, vertical_video, clipped_highlights, out_of_focus, mic_rubbing"],
 "evidence_timecodes_s":[0.0]}],
 "file_notes":["anything an editor must know, e.g. long dead section from 12-40 s"]}
Rules: 1-8 windows, each 2-8 s long, non-overlapping, covering the most usable moments (and any obvious defect stretches).
worship_candlelight = praise & worship singing, prayer, a sermon/talk, candle lighting.
peak_s = the single best action/emotion moment inside the window, or null. For a still photo use one window with in_s=0 and out_s=0."""


def _keys():
    raw = os.environ.get('GEMINI_API_KEYS') or os.environ.get('GEMINI_API_KEY') or ''
    return [k.strip() for k in re.split(r'[,;\s]+', raw) if k.strip()]


def _post(url, key, body, timeout):
    import urllib.request
    import urllib.error
    req = urllib.request.Request(url, data=json.dumps(body).encode(), method='POST',
                                 headers={'Content-Type': 'application/json', 'x-goog-api-key': key})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, json.loads(r.read().decode())
    except urllib.error.HTTPError as e:
        try:
            return e.code, json.loads(e.read().decode())
        except Exception:
            return e.code, {}
    except Exception as e:  # timeout, DNS, offline
        return 0, {'error': {'message': type(e).__name__ + ': ' + str(e)[:120]}}


def _get(url, key, timeout=30):
    import urllib.request
    req = urllib.request.Request(url, headers={'x-goog-api-key': key})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def rank_models(names, fast=False):
    def score(n):
        m = re.search(r'gemini-(\d+(?:\.\d+)?)', n)
        ver = float(m.group(1)) if m else 0
        tier = 3 if 'pro' in n else 1 if 'lite' in n else 2
        if fast:
            tier = {3: 1.5, 2: 3, 1: 1}[tier]
        return (tier, ver, 'preview' not in n)
    return sorted(names, key=score, reverse=True)


class GeminiPool:
    def __init__(self, work, fast=False, offline=False):
        self.work = Path(work)
        self.keys = [] if offline else _keys()
        self.state_path = self.work / 'gemini_state.json'
        self.state = read_json(self.state_path, {})
        today = time.strftime('%Y-%m-%d')
        if self.state.get('day') != today:
            self.state = {'day': today, 'exhausted': {}, 'probe': {}, 'models': []}
        self.fast = fast
        self.cache_dir = self.work / 'obs_cache'
        self.cache_dir.mkdir(parents=True, exist_ok=True)
        self.calls = 0
        self.strikes = {}
        import threading
        self._lock = threading.Lock()

    def _save(self):
        with self._lock:
            write_json(self.state_path, self.state)

    @property
    def available(self):
        return bool(self.keys)

    def discover(self, probe=True, max_age_s=3600):
        """List models (first working key), probe each candidate (next key on per-day 429). Cached for an hour."""
        if not self.keys:
            return []
        # Fast lane (post-cutoff): never stall on re-discovery; reuse a list up to 6 h old, fastest models first.
        age_ok = 6 * 3600 if self.fast else max_age_s
        if self.state.get('models') and time.time() - self.state.get('probed_at', 0) < age_ok:
            return rank_models(self.state['models'], True) if self.fast else self.state['models']
        js = None
        for k in self.keys:  # any working key can list models (key 1 may be revoked or limited)
            try:
                js = _get(f'{API}/models?pageSize=200', k)
                if js.get('models'):
                    break
            except Exception as e:
                log('gemini model list failed', err=str(e)[:100])
        if not js or not js.get('models'):
            return self.state.get('models') or []  # keep the last good list
        names = [m['name'].split('/')[-1] for m in js.get('models', [])
                 if 'generateContent' in m.get('supportedGenerationMethods', [])]
        cands = [n for n in names if n.startswith('gemini') and not any(x in n for x in NEVER)]
        cands = rank_models(cands, self.fast)
        ok = []
        if not probe:
            ok = list(cands)
        # probes run in parallel (was serial: 13 models x up to 30 s = 2+ min on 5 Dec Mac test)
        from concurrent.futures import ThreadPoolExecutor
        body = {'contents': [{'parts': [{'text': 'Reply with the single word OK.'}]}], 'generationConfig': {'maxOutputTokens': 8}}
        with ThreadPoolExecutor(max_workers=8) as ex:
            def probe_one(n):  # per-day 429 on one key: try the next key before giving up on the model
                for ki, k in enumerate(self.keys[:4]):
                    st, js = _post(f'{API}/models/{n}:generateContent', k, body, timeout=20)
                    msg = json.dumps(js.get('error', {}))[:300]
                    if st == 429 and ('limit: 0' in msg or 'PerDay' in msg):
                        self.state['exhausted'][f'{ki}|{n}'] = 'probe:' + ('limit0' if 'limit: 0' in msg else 'day')
                        continue
                    return n, st, js
                return n, st, js
            results = list(ex.map(probe_one, cands if probe else []))
        for n, st, js in results:
            msg = json.dumps(js.get('error', {}))[:300]
            self.state['probe'][n] = st
            if st == 200 or (st == 429 and 'limit: 0' not in msg and 'PerDay' not in msg) or st in (500, 502, 503, 504, 0):
                ok.append(n)  # busy/5xx/timeout models stay at the end: demand spikes pass, strikes handle repeats
        # models that answered the probe first (strongest first), rate-limited ones last
        ok = [n for n in ok if self.state['probe'].get(n) == 200] + [n for n in ok if self.state['probe'].get(n) != 200]
        if not ok and self.state.get('models'):
            ok = list(self.state['models'])  # never replace a working list with an empty one
        self.state['models'] = ok
        self.state['probed_at'] = time.time()
        self._save()
        log('gemini models usable', n=len(ok), top=ok[:4])
        return ok

    def cache_path(self, sha, model):
        return self.cache_dir / f'{sha[:24]}_{model}_{PROMPT_VERSION}.json'

    def cached(self, sha):
        hits = sorted(self.cache_dir.glob(f'{sha[:24]}_*_{PROMPT_VERSION}.json'))
        return read_json(hits[0]) if hits else None

    def observe(self, sha, media_bytes, mime, duration, deadline_s=150):
        """Return validated observation dict, or None (caller falls back to manual review)."""
        hit = self.cached(sha)
        if hit:
            return hit
        if not self.keys:
            return None
        models = self.state.get('models') or self.discover()
        prompt = PROMPT % {'dur': duration, **{k: '|'.join(v) for k, v in ENUMS.items() if k != 'audio'},
                           'cat': '|'.join(ENUMS['category']), 'audio': '|'.join(ENUMS['audio'])}
        body = {'contents': [{'parts': [{'inline_data': {'mime_type': mime, 'data': base64.b64encode(media_bytes).decode()}},
                                        {'text': prompt}]}],
                'generationConfig': {'responseMimeType': 'application/json', 'temperature': 0.2}}
        t_end = time.monotonic() + deadline_s
        live = [m for m in models if self.strikes.get(m, 0) < 2] or models
        for model in live:
            for ki, key in enumerate(self.keys):
                if f'{ki}|{model}' in self.state['exhausted']:
                    continue
                left = t_end - time.monotonic()
                if left < 10:
                    log('gemini deadline reached', sha=sha[:12])
                    return None
                self.calls += 1
                t_call = time.monotonic()
                st, js = _post(f'{API}/models/{model}:generateContent', key, body, timeout=min(60, left))
                if st == 200:
                    try:
                        text = js['candidates'][0]['content']['parts'][0]['text']
                        obs = validate(json.loads(text), duration)
                    except Exception as e:
                        log('gemini bad json', model=model, err=str(e)[:80])
                        break  # same model will likely repeat: try next model
                    obs.update({'model': model, 'prompt_version': PROMPT_VERSION, 'sha256': sha,
                                'at': time.strftime('%Y-%m-%dT%H:%M:%S')})
                    obs['latency_s'] = round(time.monotonic() - t_call, 1)
                    write_json(self.cache_path(sha, model), obs)
                    log('gemini ok', model=model, s=obs['latency_s'], windows=len(obs['windows']))
                    return obs
                msg = json.dumps(js.get('error', {}))[:400]
                if st == 429:
                    log('gemini 429', model=model, key=ki, per_day=('PerDay' in msg or 'limit: 0' in msg))
                    per_day = 'PerDay' in msg or 'per day' in msg.lower() or 'limit: 0' in msg
                    if per_day:
                        self.state['exhausted'][f'{ki}|{model}'] = 'day'
                        self._save()
                    continue  # next key
                log('gemini error', model=model, status=st, detail=msg[:100])
                self.strikes[model] = self.strikes.get(model, 0) + 1  # 2 strikes: skip model for this run
                break  # 5xx / 400 / timeout -> next model
        return None


def validate(obs, duration):
    """Strict-ish validation; unknown enum values become None (=> manual review), windows clamped."""
    out = {'windows': [], 'file_notes': [str(x)[:200] for x in (obs.get('file_notes') or [])][:10]}
    for w in obs.get('windows') or []:
        try:
            a, b = float(w['in_s']), float(w['out_s'])
        except Exception:
            continue
        a, b = max(0.0, a), min(float(duration), b) if duration else b
        if duration and b - a < 1.0:
            continue
        rec = {'in_s': round(a, 2), 'out_s': round(b, 2)}
        for k, allowed in ENUMS.items():
            v = w.get(k)
            rec[k] = v if v in allowed else None
        rec['action'] = str(w.get('action') or '')[:200]
        pk = w.get('peak_s')
        rec['peak_s'] = float(pk) if isinstance(pk, (int, float)) and a <= pk <= b else None
        rec['people_visible'] = int(w['people_visible']) if isinstance(w.get('people_visible'), (int, float)) else None
        rec['faces_clear'] = w.get('faces_clear') if isinstance(w.get('faces_clear'), bool) else None
        rec['defects'] = [str(d)[:40] for d in (w.get('defects') or []) if d][:8]
        out['windows'].append(rec)
    out['windows'].sort(key=lambda r: r['in_s'])
    # drop overlaps
    clean, last = [], -1
    for r in out['windows']:
        if r['in_s'] >= last:
            clean.append(r)
            last = r['out_s']
    out['windows'] = clean
    if not clean and duration:
        raise ValueError('no valid windows')
    return out


def make_proxy(src, dst, entry):
    """Small analysis proxy: 480p, 6 fps, mono 16 kHz audio, HDR tonemapped cheaply. Max 180 s."""
    from .render import video_filter
    vf = video_filter(entry, 854, 480, fps=6, fit='fit')
    import platform
    hw = ['-hwaccel', 'videotoolbox'] if platform.system() == 'Darwin' else []  # falls back to software by itself
    cmd = ['ffmpeg', '-v', 'error', '-y', *hw, '-t', '180', '-i', src, '-vf', vf, '-c:v', 'libx264', '-preset', 'veryfast',
           '-crf', '32', '-g', '60']
    cmd += (['-c:a', 'aac', '-ac', '1', '-ar', '16000', '-b:a', '32k'] if entry.get('audio') else ['-an'])
    run(cmd + ['-movflags', '+faststart', dst], timeout=600)
    return dst


def photo_bytes(path, max_side=1280):
    from PIL import Image, ImageOps
    import io
    with Image.open(path) as im:
        im = ImageOps.exif_transpose(im).convert('RGB')
        im.thumbnail((max_side, max_side))
        b = io.BytesIO()
        im.save(b, 'JPEG', quality=85)
        return b.getvalue()
