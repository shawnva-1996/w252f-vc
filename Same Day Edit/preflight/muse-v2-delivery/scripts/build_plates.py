#!/usr/bin/env python3
# NOTE (staging, 5 Dec 2026): paths below were made portable for the
# public repo — no hardcoded home directory (portable execution contract).
# Media is NOT in the repo: point the SDE_* variables at the local copy of
# the verified assets (Drive folder "W252F SDE 2026-12-06 — Muse Motion
# Assets M01-M06", staged locally) and at the proof working folder.
# Defaults resolve relative to this script's own directory.
"""Build the six SDE segment plates + the cinematic proof — V2 (Master Mission).
Plates are CLEAN: no placeholder labels, no banners, blank slot cards.
The proof is identified by ONE opening title card, not burned-in labels.
Inputs: verified M01-M06 finals + bokeh_base (hashes match VERIFIED_ASSET_MANIFEST.md)
        + PIL overlays from build_overlays.py / rotate_m06_cards.py.
Outputs: segment_plates/S0N_plate.mp4 (1920x1080, 30fps CFR, H.264 CRF 17, silent)
         cinematic_proof.mp4 (30.2 s: 2 s opening card + six 5 s excerpts,
         9-frame dissolves throughout)
Nothing is regenerated from the M01-M06 finals; they are only trimmed/looped/overlaid.
"""
import subprocess, sys, os

_HERE = os.path.dirname(os.path.abspath(__file__))
A = os.environ.get("SDE_ASSETS", os.path.join(_HERE, "assets"))
O = os.environ.get("SDE_OVERLAY", os.path.join(_HERE, "overlay"))
W = os.environ.get("SDE_PROOF", _HERE)
os.makedirs(f"{W}/segment_plates", exist_ok=True)

ENC = ["-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p",
       "-r", "30", "-an", "-movflags", "+faststart"]

def run(name, cmd):
    print(f"== {name} ==", flush=True)
    p = subprocess.run(cmd, capture_output=True, text=True)
    if p.returncode != 0:
        print(p.stdout[-2000:])
        print(p.stderr[-3000:])
        sys.exit(f"FAILED: {name}")
    print("ok", flush=True)

# ---------------------------------------------------------------- S01 (13.8 s, 414 f)
# M01 0-7s + hold last frame 30f (covers S01-01+02, 8 s) | M02 wipe 0.8 s |
# M01 0-5s with scrimmed event title (confirmed event name; S01-04 window)
run("S01_plate", [
    "ffmpeg", "-y",
    "-i", f"{A}/M01_gold_opening.mp4",
    "-i", f"{A}/M02_parol_transition.mp4",
    "-i", f"{A}/M01_gold_opening.mp4",
    "-loop", "1", "-i", f"{O}/title_S01.png",
    "-filter_complex",
    "[0:v]trim=end_frame=210,loop=loop=30:size=1:start=209,setpts=N/30/TB[v0];"
    "[1:v]trim=end_frame=24,setpts=N/30/TB[v1];"
    "[2:v]trim=end_frame=150,setpts=N/30/TB[v2];"
    "[v0][v1][v2]concat=n=3:v=1:a=0[base];"
    "[3:v]fade=t=in:st=8.8:d=0.8:alpha=1[title];"
    "[base][title]overlay=0:0:enable='between(t,8.8,13.8)',fps=30,format=yuv420p[out]",
    "-map", "[out]", "-t", "13.8",
    *ENC, f"{W}/segment_plates/S01_plate.mp4"])

# ---------------------------------------------------------------- S02 (10.0 s, 300 f)
# bokeh 9s + hold 30f | M02 wipe at 0-0.8s and 9.2-10s | blank footage frames 1-9s
run("S02_plate", [
    "ffmpeg", "-y",
    "-i", f"{A}/bokeh_base.mp4",
    "-i", f"{A}/M02_parol_transition.mp4",
    "-loop", "1", "-i", f"{O}/card_footage_A.png",
    "-loop", "1", "-i", f"{O}/card_footage_B.png",
    "-filter_complex",
    "[0:v]trim=end_frame=270,loop=loop=30:size=1:start=269,setpts=N/30/TB[base];"
    "[1:v]trim=end_frame=24,setpts=N/30/TB,split=2[m02a][m02b];"
    "[m02b]setpts=PTS+9.2/TB[m02b2];"
    "[base][m02a]overlay=0:0:enable='between(t,0,0.8)'[b1];"
    "[b1][m02b2]overlay=0:0:enable='between(t,9.2,10)'[b2];"
    "[2:v]fade=t=in:st=1.0:d=0.5:alpha=1,fade=t=out:st=8.5:d=0.5:alpha=1[ca];"
    "[3:v]fade=t=in:st=1.0:d=0.5:alpha=1,fade=t=out:st=8.5:d=0.5:alpha=1[cb];"
    "[b2][ca]overlay=200:380:enable='between(t,1.0,9.0)'[b3];"
    "[b3][cb]overlay=1080:380:enable='between(t,1.0,9.0)',fps=30,format=yuv420p[out]",
    "-map", "[out]", "-t", "10",
    *ENC, f"{W}/segment_plates/S02_plate.mp4"])

# ---------------------------------------------------------------- S03 (12.0 s, 360 f)
# bokeh 9s + hold 90f | M03a @1.0s, M03b @5.0s, M03c @9.0s (alternating variants)
# No kinetic text in the plate: real 3D kinetic type comes from the frontier pipeline.
run("S03_plate", [
    "ffmpeg", "-y",
    "-i", f"{A}/bokeh_base.mp4",
    "-i", f"{A}/M03a_starburst.mp4",
    "-i", f"{A}/M03b_ring_pulse.mp4",
    "-i", f"{A}/M03c_confetti.mp4",
    "-filter_complex",
    "[0:v]trim=end_frame=270,loop=loop=90:size=1:start=269,setpts=N/30/TB[base];"
    "[1:v]trim=end_frame=45,setpts=PTS+1.0/TB[a];"
    "[2:v]trim=end_frame=45,setpts=PTS+5.0/TB[b];"
    "[3:v]trim=end_frame=45,setpts=PTS+9.0/TB[c];"
    "[base][a]overlay=0:0:enable='between(t,1.0,2.5)'[b1];"
    "[b1][b]overlay=0:0:enable='between(t,5.0,6.5)'[b2];"
    "[b2][c]overlay=0:0:enable='between(t,9.0,10.5)',fps=30,format=yuv420p[out]",
    "-map", "[out]", "-t", "12",
    *ENC, f"{W}/segment_plates/S03_plate.mp4"])

# ---------------------------------------------------------------- S04 (10.0 s, 300 f)
# M04 looped 2x (loop verified clean) | BLANK winner lower-third plate 2-10s (no text)
run("S04_plate", [
    "ffmpeg", "-y",
    "-i", f"{A}/M04_spotlight_frame.mp4",
    "-loop", "1", "-i", f"{O}/lowerthird_S04.png",
    "-filter_complex",
    "[0:v]loop=loop=1:size=150:start=0,setpts=N/30/TB[base];"
    "[1:v]fade=t=in:st=2.0:d=0.5:alpha=1,fade=t=out:st=9.0:d=0.5:alpha=1[lt];"
    "[base][lt]overlay=0:0:enable='between(t,2.0,10.0)',fps=30,format=yuv420p[out]",
    "-map", "[out]", "-t", "10",
    *ENC, f"{W}/segment_plates/S04_plate.mp4"])

# ---------------------------------------------------------------- S05 (8.0 s, 240 f)
# M05 5s + hold frame 149 for 90f (S05-27 fit) | blank cards in slots 3.5-8s
run("S05_plate", [
    "ffmpeg", "-y",
    "-i", f"{A}/M05_gallery_transition.mp4",
    "-loop", "1", "-i", f"{O}/card_M05_S1.png",
    "-loop", "1", "-i", f"{O}/card_M05_S2.png",
    "-loop", "1", "-i", f"{O}/card_M05_S3.png",
    "-filter_complex",
    "[0:v]trim=end_frame=150,loop=loop=90:size=1:start=149,setpts=N/30/TB[base];"
    "[1:v]fade=t=in:st=3.5:d=0.4:alpha=1[c1];"
    "[2:v]fade=t=in:st=3.5:d=0.4:alpha=1[c2];"
    "[3:v]fade=t=in:st=3.5:d=0.4:alpha=1[c3];"
    "[base][c1]overlay=143:346:enable='between(t,3.5,8.0)'[b1];"
    "[b1][c2]overlay=700:343:enable='between(t,3.5,8.0)'[b2];"
    "[b2][c3]overlay=1257:346:enable='between(t,3.5,8.0)',fps=30,format=yuv420p[out]",
    "-map", "[out]", "-t", "8",
    *ENC, f"{W}/segment_plates/S05_plate.mp4"])

# ---------------------------------------------------------------- S06 (14.0 s, 420 f)
# M06 9s + clean-bokeh tail LOOP (last 1 s, frames 240-269, looped 5x = 5 s)
# under the final title. The 1 s loop is the V2 endcard treatment: M06's clean
# last second is NOT an 8 s endcard on its own (known gap — Phase 2/3 must build
# a proper looping clean-bokeh endcard). Blank rotated cards in slots 4.0-7.0s.
M06_CARDS = [  # (input index, x, y) from rotate_m06_cards.py
    (1, 123, 112), (2, 572, 86), (3, 1244, 106),
    (4, 178, 611), (5, 767, 659), (6, 1294, 598),
]
inputs = ["ffmpeg", "-y", "-i", f"{A}/M06_photo_wall.mp4"]
for n in range(1, 7):
    inputs += ["-loop", "1", "-i", f"{O}/card_M06_S{n}_rot.png"]
inputs += ["-loop", "1", "-i", f"{O}/title_S06_final.png"]
fc = ("[0:v]trim=end_frame=270,setpts=N/30/TB[wall];"
      "[0:v]trim=start_frame=240:end_frame=270,loop=loop=4:size=30:start=0,"
      "setpts=N/30/TB[tail];"
      "[wall][tail]concat=n=2:v=1:a=0[base];")
for n in range(1, 7):
    fc += (f"[{n}:v]fade=t=in:st=4.0:d=0.4:alpha=1,"
           f"fade=t=out:st=6.6:d=0.4:alpha=1[c{n}];")
prev = "base"
for i, (n, x, y) in enumerate(M06_CARDS):
    out = f"b{i+1}"
    fc += f"[{prev}][c{n}]overlay={x}:{y}:enable='between(t,4.0,7.0)'[{out}];"
    prev = out
fc += ("[7:v]fade=t=in:st=10.5:d=0.8:alpha=1[ft];"
       f"[{prev}][ft]overlay=0:0:enable='between(t,10.5,14.0)',"
       "fps=30,format=yuv420p[out]")
run("S06_plate", inputs + ["-filter_complex", fc,
    "-map", "[out]", "-t", "14",
    *ENC, f"{W}/segment_plates/S06_plate.mp4"])

# ---------------------------------------------------------------- proof (30.2 s, 906 f)
# 2 s opening title card + 5 s excerpt per plate, 9-frame (0.3 s) dissolves.
run("cinematic_proof", [
    "ffmpeg", "-y",
    "-framerate", "30", "-loop", "1", "-t", "2", "-i", f"{O}/opening_card.png",
    "-i", f"{W}/segment_plates/S01_plate.mp4",
    "-i", f"{W}/segment_plates/S02_plate.mp4",
    "-i", f"{W}/segment_plates/S03_plate.mp4",
    "-i", f"{W}/segment_plates/S04_plate.mp4",
    "-i", f"{W}/segment_plates/S05_plate.mp4",
    "-i", f"{W}/segment_plates/S06_plate.mp4",
    "-filter_complex",
    "[0:v]fps=30,setpts=N/30/TB,settb=1/30[card];"
    "[1:v]trim=start=8.8:end=13.8,setpts=PTS-STARTPTS,settb=1/30[v0];"
    "[2:v]trim=start=2.5:end=7.5,setpts=PTS-STARTPTS,settb=1/30[v1];"
    "[3:v]trim=start=0.8:end=5.8,setpts=PTS-STARTPTS,settb=1/30[v2];"
    "[4:v]trim=start=2.0:end=7.0,setpts=PTS-STARTPTS,settb=1/30[v3];"
    "[5:v]trim=start=3.0:end=8.0,setpts=PTS-STARTPTS,settb=1/30[v4];"
    "[6:v]trim=start=9.0:end=14.0,setpts=PTS-STARTPTS,settb=1/30[v5];"
    "[card][v0]xfade=transition=fade:duration=0.3:offset=1.7[x0];"
    "[x0][v1]xfade=transition=fade:duration=0.3:offset=6.4[x1];"
    "[x1][v2]xfade=transition=fade:duration=0.3:offset=11.1[x2];"
    "[x2][v3]xfade=transition=fade:duration=0.3:offset=15.8[x3];"
    "[x3][v4]xfade=transition=fade:duration=0.3:offset=20.5[x4];"
    "[x4][v5]xfade=transition=fade:duration=0.3:offset=25.2[x5];"
    "[x5]fps=30,format=yuv420p[out]",
    "-map", "[out]",
    *ENC, f"{W}/cinematic_proof.mp4"])

print("ALL PLATES + PROOF DONE (V2 clean)")
