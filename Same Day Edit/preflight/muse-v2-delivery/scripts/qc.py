#!/usr/bin/env python3
# NOTE (staging, 5 Dec 2026): paths below were made portable for the
# public repo — no hardcoded home directory (portable execution contract).
# Media is NOT in the repo: point the SDE_* variables at the local copy of
# the verified assets (Drive folder "W252F SDE 2026-12-06 — Muse Motion
# Assets M01-M06", staged locally) and at the proof working folder.
# Defaults resolve relative to this script's own directory.
"""QC the six clean plates + the cinematic proof.
- ffprobe every output: duration, frames, fps, resolution, codec, stream count (must be 1 video stream, no audio)
- Extract QC frames: start/mid/end per plate + proof, dissolve midpoints, S06 loop-seam frames
- Write QC_REPORT.md (probe table + frame list; eye-check verdicts appended by hand)
"""
import json, os, subprocess

W = os.environ.get("SDE_PROOF", os.path.dirname(os.path.abspath(__file__)))
QC = f"{W}/qc"
os.makedirs(QC, exist_ok=True)

FILES = {
    "S01_plate": ("segment_plates/S01_plate.mp4", 13.8, 414),
    "S02_plate": ("segment_plates/S02_plate.mp4", 10.0, 300),
    "S03_plate": ("segment_plates/S03_plate.mp4", 12.0, 360),
    "S04_plate": ("segment_plates/S04_plate.mp4", 10.0, 300),
    "S05_plate": ("segment_plates/S05_plate.mp4", 8.0, 240),
    "S06_plate": ("segment_plates/S06_plate.mp4", 14.0, 420),
    "cinematic_proof": ("cinematic_proof.mp4", 30.2, 906),
}

def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                        "stream=codec_type,codec_name,width,height,r_frame_rate,"
                        "avg_frame_rate,nb_frames",
                        "-show_entries", "format=duration",
                        "-of", "json", path],
                       capture_output=True, text=True)
    return json.loads(r.stdout)

results = {}
for name, (rel, exp_dur, exp_frames) in FILES.items():
    p = f"{W}/{rel}"
    d = probe(p)
    streams = d["streams"]
    v = [s for s in streams if s["codec_type"] == "video"][0]
    a = [s for s in streams if s["codec_type"] == "audio"]
    dur = float(d["format"]["duration"])
    frames = int(v["nb_frames"])
    ok = (len(streams) == 1 and not a and v["codec_name"] == "h264"
          and v["width"] == 1920 and v["height"] == 1080
          and v["r_frame_rate"] == "30/1"
          and abs(dur - exp_dur) < 0.05 and frames == exp_frames)
    results[name] = dict(file=rel, size=os.path.getsize(p), streams=len(streams),
                         audio=len(a), codec=v["codec_name"],
                         res=f"{v['width']}x{v['height']}",
                         fps=v["r_frame_rate"], duration=round(dur, 3),
                         frames=frames, exp_dur=exp_dur, exp_frames=exp_frames,
                         verdict="PASS" if ok else "FAIL")
    print(f"{name}: {results[name]['verdict']}  {dur:.3f}s / {frames}f / "
          f"{v['width']}x{v['height']} / {v['codec_name']} / streams={len(streams)} "
          f"/ audio={len(a)} / {os.path.getsize(p):,} bytes")

# ---------------------------------------------------------------- QC frames
GRABS = [
    # (file, time, label)
    ("segment_plates/S01_plate.mp4", 0.1, "S01_start"),
    ("segment_plates/S01_plate.mp4", 6.9, "S01_mid_M01"),
    ("segment_plates/S01_plate.mp4", 8.4, "S01_M02_wipe"),
    ("segment_plates/S01_plate.mp4", 11.0, "S01_title"),
    ("segment_plates/S02_plate.mp4", 0.4, "S02_M02_wipe_in"),
    ("segment_plates/S02_plate.mp4", 5.0, "S02_mid_frames"),
    ("segment_plates/S03_plate.mp4", 1.7, "S03_M03a_burst"),
    ("segment_plates/S03_plate.mp4", 5.7, "S03_M03b_burst"),
    ("segment_plates/S03_plate.mp4", 9.7, "S03_M03c_burst"),
    ("segment_plates/S04_plate.mp4", 5.0, "S04_mid_lowerthird"),
    ("segment_plates/S05_plate.mp4", 4.5, "S05_cards_settled"),
    ("segment_plates/S06_plate.mp4", 5.5, "S06_cards_settled"),
    ("segment_plates/S06_plate.mp4", 8.97, "S06_seam_before"),
    ("segment_plates/S06_plate.mp4", 9.03, "S06_seam_after"),
    ("segment_plates/S06_plate.mp4", 10.0, "S06_loop_mid"),
    ("segment_plates/S06_plate.mp4", 12.0, "S06_final_title"),
    ("cinematic_proof.mp4", 1.0, "proof_opening_card"),
    ("cinematic_proof.mp4", 1.85, "proof_dissolve_0_mid"),
    ("cinematic_proof.mp4", 4.0, "proof_S01_title"),
    ("cinematic_proof.mp4", 6.55, "proof_dissolve_1_mid"),
    ("cinematic_proof.mp4", 13.0, "proof_S03_burst"),
    ("cinematic_proof.mp4", 17.0, "proof_S04_lowerthird"),
    ("cinematic_proof.mp4", 22.0, "proof_S05_gallery"),
    ("cinematic_proof.mp4", 25.35, "proof_dissolve_5_mid"),
    ("cinematic_proof.mp4", 28.5, "proof_S06_final_title"),
]
for rel, t, label in GRABS:
    out = f"{QC}/{label}.jpg"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-ss", str(t), "-i",
                    f"{W}/{rel}", "-frames:v", "1", "-q:v", "2", out],
                   check=True)
    print("grabbed", label, f"t={t}s")

json.dump(results, open(f"{QC}/probe_results.json", "w"), indent=1)
print("QC PROBE + GRABS DONE")
