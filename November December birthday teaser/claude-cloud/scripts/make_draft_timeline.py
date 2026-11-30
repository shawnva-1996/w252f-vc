#!/usr/bin/env python3
"""Build a DRAFT timeline (audio_lock.json schema) from the V2 lyric/timing map.

Word times here are evenly spaced GUESSES for layout testing only. The real
audio_lock.json must come from measured timings of the approved song
(scripts/align_words.py). Never ship a video rendered from this draft.
"""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
cast = json.load(open(ROOT / "cast.json"))

def words(text, start, end):
    ws = text.split(); step = (end - start) / len(ws)
    return [{"w": w, "start": round(start + i*step, 3), "end": round(start + (i+1)*step, 3)} for i, w in enumerate(ws)]

def line(text, start, end):
    return {"text": text, "start": start, "end": end, "words": words(text, start, end)}

def lines(texts, start, end):
    step = (end - start) / len(texts)
    return [line(t, round(start + i*step, 3), round(start + (i+1)*step, 3)) for i, t in enumerate(texts)]

sections = [
 {"id": "intro", "start": 0, "end": 5, "lines": lines(["November, December, celebrate tayo!", "W2, N4, Sunday groups, let's go!"], 0.4, 5)},
 {"id": "chorus", "start": 5, "end": 15, "lines": lines(["Happy birthday to you", "Happy birthday to you", "Happy birthday, dear friends", "Happy birthday to you"], 5, 15)},
]
celebs = []
for i, c in enumerate(cast["celebrants"]):
    s = 15 + 5*i
    celebs.append({"id": c["id"], "start": s, "end": s+5,
                   "lines": [line(f"{c['name']}, happy birthday!", s+0.1, s+2.5), line(c["line2"], s+2.5, s+4.9)]})
sections.append({"id": "bridge", "start": 80, "end": 85, "lines": lines(["Isang pamilya, sama-sama!", "God's love is here for you!"], 80, 85)})
sections.append({"id": "finale", "start": 85, "end": 95, "lines": lines(["God is blessing you now", "God is blessing you now", "May His joy be upon you", "God is blessing you now"], 85, 95)})
sections.append({"id": "endcard", "start": 95, "end": 99, "lines": []})
out = {"status": "DRAFT", "approved": False, "version": "draft-v2-map",
       "note": "Evenly spaced guessed word times from BIRTHDAY_MUSIC_VIDEO_V2.md. Layout test only.",
       "audio": {"path": sys.argv[1] if len(sys.argv) > 1 else None, "duration": 99.0, "sha256": None, "drive_id": None},
       "sections": sections, "celebrants": celebs}
json.dump(out, open(ROOT / "audio" / "draft_timeline.json", "w"), indent=1)
print("wrote audio/draft_timeline.json")
