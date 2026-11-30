#!/usr/bin/env python3
"""Measure real sung word timings for the approved song and write audio_lock.json.

Needs model downloads, so run it where Hugging Face / PyTorch hosts are reachable
(Colab, the GPU box that made the song). The Claude cloud sandbox cannot reach them.

  pip install torch torchaudio librosa soundfile
  python3 align_words.py --audio master_48k.wav --lyrics ../audio/lyrics_acestep.txt \
      --out ../audio/audio_lock.json --drive-id <DRIVE_FILE_ID> --version v1

Method: torchaudio MMS_FA forced alignment of the known lyric text (no guessing,
no ASR rewriting). Every word gets start/end from the audio. Afterwards a person
must listen with the karaoke preview and confirm each name lands on the right word;
set "approved": true and "status": "AUDIO_LOCKED" only after the owner approves.
"""
import argparse, hashlib, json, re, pathlib
import torch, torchaudio, librosa

ROOT = pathlib.Path(__file__).resolve().parent.parent

def norm(w):
    return re.sub(r"[^a-z']", "", w.lower().replace("’", "'")).replace("'", "")

def parse_lyrics(path):
    sections, cur = [], None
    for raw in open(path):
        s = raw.strip()
        if not s: continue
        m = re.match(r"\[(.+)\]", s)
        if m:
            cur = {"tag": m.group(1), "lines": []}; sections.append(cur)
        else:
            cur["lines"].append(s)
    return sections

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--audio", required=True); ap.add_argument("--lyrics", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--drive-id"); ap.add_argument("--version", default="v1")
    a = ap.parse_args()
    cast = json.load(open(ROOT / "cast.json"))["celebrants"]
    secs = parse_lyrics(a.lyrics)
    lines = [(s["tag"], l) for s in secs for l in s["lines"]]
    words = [(li, w) for li, (_, l) in enumerate(lines) for w in l.split()]
    tokens_text = [norm(w) or "a" for _, w in words]

    bundle = torchaudio.pipelines.MMS_FA
    model = bundle.get_model(with_star=False); dic = bundle.get_dict(star=None)
    wav, sr = torchaudio.load(a.audio); wav = wav.mean(0, keepdim=True)
    wav = torchaudio.functional.resample(wav, sr, bundle.sample_rate)
    with torch.inference_mode():
        emission, _ = model(wav)
    toks = [[dic[c] for c in w if c in dic] for w in tokens_text]
    flat = [t for w in toks for t in w]
    ali, scores = torchaudio.functional.forced_align(emission, torch.tensor([flat], dtype=torch.int32), blank=0)
    spans = torchaudio.functional.merge_tokens(ali[0], scores[0].exp())
    ratio = wav.shape[1] / emission.shape[1] / bundle.sample_rate
    out_words, k = [], 0
    for (li, w), t in zip(words, toks):
        sp = spans[k:k+len(t)]; k += len(t)
        out_words.append({"line": li, "w": w, "start": round(sp[0].start*ratio, 3), "end": round(sp[-1].end*ratio, 3),
                          "score": round(float(sum(s.score for s in sp)/len(sp)), 3)})
    L = []
    for li, (tag, text) in enumerate(lines):
        ws = [x for x in out_words if x["line"] == li]
        L.append({"tag": tag, "text": text, "start": ws[0]["start"], "end": ws[-1]["end"],
                  "words": [{k2: x[k2] for k2 in ("w", "start", "end", "score")} for x in ws]})

    dur = librosa.get_duration(path=a.audio)
    by_tag = {}
    for l in L: by_tag.setdefault(l["tag"], []).append(l)
    def sec(id_, tag, nxt_start):
        ls = by_tag.get(tag, [])
        return {"id": id_, "start": 0.0 if id_ == "intro" else round(ls[0]["start"] - 0.3, 3), "end": nxt_start, "lines": ls}
    # celebrant slots: from 0.3 s before the name word to 0.3 s before the next name (never trim a sung name)
    verse = [l for l in L if l["tag"].startswith("Verse")]
    celebs = []
    for i, c in enumerate(cast):
        l1, l2 = verse[2*i], verse[2*i+1]
        assert norm(l1["words"][0]["w"]) == norm(c["name"].split()[0]), (l1["text"], c["name"])
        celebs.append({"id": c["id"], "lines": [l1, l2], "start": round(l1["start"] - 0.3, 3)})
    for i, c in enumerate(celebs):
        c["end"] = celebs[i+1]["start"] if i+1 < len(celebs) else round(by_tag["Bridge"][0]["start"] - 0.3, 3)
    chorus_start = round(by_tag["Chorus"][0]["start"] - 0.3, 3)
    bridge_start = round(by_tag["Bridge"][0]["start"] - 0.3, 3)
    outro_start = round(by_tag["Outro"][0]["start"] - 0.3, 3)
    outro_end = round(by_tag["Outro"][-1]["end"] + 0.5, 3)
    sections = [sec("intro", "Intro", chorus_start), sec("chorus", "Chorus", celebs[0]["start"]),
                sec("bridge", "Bridge", outro_start), sec("finale", "Outro", min(outro_end, dur)),
                {"id": "endcard", "start": min(outro_end, dur), "end": round(dur, 3), "lines": []}]
    sha = hashlib.sha256(open(a.audio, "rb").read()).hexdigest()
    low = [w for l in L for w in l["words"] if w["score"] < 0.3]
    out = {"status": "MEASURED_UNAPPROVED", "approved": False, "version": a.version,
           "method": "torchaudio MMS_FA forced alignment of known lyrics", "low_confidence_words": low,
           "audio": {"path": pathlib.Path(a.audio).name, "duration": round(dur, 3), "sha256": sha, "drive_id": a.drive_id},
           "sections": sections, "celebrants": celebs}
    json.dump(out, open(a.out, "w"), indent=1)
    print(f"wrote {a.out}: {len(L)} lines, {len(out_words)} words, {len(low)} low-confidence words")

if __name__ == "__main__":
    main()
