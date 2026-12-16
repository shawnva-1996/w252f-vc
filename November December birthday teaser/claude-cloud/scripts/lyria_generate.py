#!/usr/bin/env python3
"""Generate the birthday song with Google Lyria through the Gemini API.

PAID: Lyria has no free tier (docs, 2026-11-30: Clip ~US$0.04/song, full song
~US$0.08/song). Only run after the owner approves the spend. Key comes from the
GEMINI_API_KEY environment variable; it is never printed, logged or saved.

  export GEMINI_API_KEY=...            # never commit it
  python3 lyria_generate.py --list     # which Lyria models this key can use (free call)
  python3 lyria_generate.py --stage proof --takes 2    # 30 s name test
  python3 lyria_generate.py --stage full  --takes 2    # full song

Each take is saved to --out with a JSON log (model, prompt, time, returned lyrics).
Per AGENTS.md: models come from a fallback list, every call has a timeout, and a
per-day 429 or 'limit: 0' moves on to the next model instead of retrying.
"""
import argparse, base64, json, os, pathlib, sys, time, urllib.request, urllib.error

ROOT = pathlib.Path(__file__).resolve().parent.parent / "audio"
API = "https://generativelanguage.googleapis.com/v1beta"
FULL_MODELS = ["lyria-3.5", "lyria-3-pro-preview"]
CLIP_MODELS = ["lyria-3-clip-preview"]
TIMEOUT = 150

def call(method, path, body=None):
    key = os.environ.get("GEMINI_API_KEY")
    if not key: sys.exit("GEMINI_API_KEY is not set")
    req = urllib.request.Request(API + path, method=method,
                                 data=json.dumps(body).encode() if body else None,
                                 headers={"x-goog-api-key": key, "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as r:
        return json.load(r)

def list_models():
    names, tok = [], ""
    while True:
        r = call("GET", "/models?pageSize=200" + (f"&pageToken={tok}" if tok else ""))
        names += [m["name"].split("/", 1)[1] for m in r.get("models", [])]
        tok = r.get("nextPageToken")
        if not tok: break
    return [n for n in names if "lyria" in n]

def prompt(stage, s):
    lyr = open(ROOT / s[stage]["lyrics_file"]).read().strip()
    length = "about 30 seconds long" if stage == "proof" else "about 1 minute 40 seconds long (100 seconds)"
    return (f"Create a {length} original song: {s['caption']}. Tempo {s['bpm']} BPM, 4/4, key of {s['keyscale']}. "
            "Sing EXACTLY these lyrics in this order, do not change, add or drop any words. "
            "Sing every person's name slowly and clearly on the downbeat; each name gets its own two-bar line. "
            "Open the chorus on the traditional public-domain 'Happy Birthday to You' melody, then switch to a new original melody. "
            "Lyrics:\n\n" + lyr)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--list", action="store_true"); ap.add_argument("--stage", choices=["proof", "full"])
    ap.add_argument("--takes", type=int, default=1); ap.add_argument("--out", default="lyria_out")
    a = ap.parse_args()
    if a.list:
        print("\n".join(list_models()) or "no lyria models visible to this key"); return
    s = json.load(open(ROOT / "generation_settings.json"))
    models = CLIP_MODELS + FULL_MODELS if a.stage == "proof" else FULL_MODELS
    os.makedirs(a.out, exist_ok=True)
    p = prompt(a.stage, s)
    for take in range(1, a.takes + 1):
        for m in list(models):
            body = {"model": m, "input": p}
            if m != "lyria-3-clip-preview": body["response_format"] = {"type": "audio"}
            t0 = time.time()
            try:
                r = call("POST", "/interactions", body)
            except urllib.error.HTTPError as e:
                msg = e.read().decode(errors="replace")[:400]
                print(f"{m}: HTTP {e.code} {msg}", file=sys.stderr)
                if e.code in (404, 400) or "limit: 0" in msg or (e.code == 429 and "PerDay" in msg):
                    models.remove(m)
                continue
            except Exception as e:
                print(f"{m}: {type(e).__name__} {e}", file=sys.stderr); continue
            audio = (r.get("output_audio") or {}).get("data")
            if not audio:
                print(f"{m}: no audio in response keys={list(r)}", file=sys.stderr); continue
            mime = (r.get("output_audio") or {}).get("mime_type", "")
            ext = "wav" if "wav" in mime else "mp3"
            base = f"{a.out}/{a.stage}_take{take}_{m}"
            open(f"{base}.{ext}", "wb").write(base64.b64decode(audio))
            json.dump({"model": m, "stage": a.stage, "take": take, "elapsed_s": round(time.time() - t0, 1),
                       "prompt": p, "returned_lyrics": r.get("output_text"), "mime": mime,
                       "time_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())},
                      open(f"{base}.json", "w"), indent=1)
            print("saved", f"{base}.{ext}")
            break
        else:
            sys.exit("no model produced audio")

if __name__ == "__main__":
    main()
