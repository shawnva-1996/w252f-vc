# Final Teaser V3 — 70 s editable project

Rebuilds the owner-approved 70 s draft as a 1080×1920 / 30 fps review cut. Code and text only; all media stays in Google Drive.

| File | What it holds |
|---|---|
| `edl.json` | The whole edit: sources (Drive IDs + SHA-256), 16 shots with in/out/at, stills with push-in, dissolves, the archive label, captions (verbatim, timed), grade values |
| `render.py` | Picture: decodes each shot with ffmpeg, Lanczos-upscales, grades, bloom + grain, dissolves, flash, word-pop captions, label, end fade → H.264 CRF 17 |
| `mix.py` | Audio: re-mixes the draft's own Demucs stems (ducking under speech, archive lift), adds original synthesized chimes on poster holds and a soft chord ending, loudnorm −14 LUFS / −1 dBTP |

## Inputs (download from Drive into one folder, `SRC_DIR`)
`master70.mp4` (1a1mdDDcQskUbo2YCV_BmY2phJu3cqHLa), `P11_leizel.mov` (1HfWpG73UmyXe3OZrHXgtQxqDgWFSjRQl), `P13_tere.mov` (1U9gcGC6IrOCx8NPc4pXiTQDu-JcNMvGR), `program.jpeg` (1E4eXfRAQXBx1AaqWUx0LQU1s3hrgkeF5), `rules.jpeg` (1MGcz1yPqZmqrmLkqxZc-mPuAz7zqv_SO). Files over 10 MB: `curl -L "https://drive.usercontent.google.com/download?id=ID&export=download&confirm=t"`.
Fonts (`FONT_DIR`, OFL): Poppins-ExtraBold.ttf from google/fonts.
Python: numpy, Pillow; demucs for stems.

## Run (4-core box: picture ~15 min in 4 chunks, audio ~1 min)
```bash
export SRC_DIR=~/ft/src FONT_DIR=~/ft/fonts
for r in 0,525 525,1050 1050,1575 1575,2100; do ONLY_RANGE=$r python3 render.py edl.json chunk_$r.mp4 & done; wait
printf "file '%s'\n" chunk_0,525.mp4 chunk_525,1050.mp4 chunk_1050,1575.mp4 chunk_1575,2100.mp4 > list.txt
ffmpeg -f concat -safe 0 -i list.txt -c copy picture.mp4
ffmpeg -i $SRC_DIR/master70.mp4 -ar 44100 master.wav && python3 -m demucs --two-stems=vocals -n htdemucs -o sep master.wav
python3 mix.py sep/htdemucs/master/vocals.wav sep/htdemucs/master/no_vocals.wav mix.wav
ffmpeg -i picture.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 256k -ar 48000 -movflags +faststart \
  Paskong_Pinoy_Remix_Final_Teaser_V3_70s_DIRECTOR_REVIEW_v1.mp4
```

## Common edits
- **Swap the rules poster** back to the draft's "Gentle Reminder": download `contest_rules.jpg` (1CYWmnDs7K9Olx6O_cJxyR1fELiZ6HPsB) as `rules.jpeg`.
- **Use P14 clip B** (colour outfits, brand logos): add a `P14` source and set S15 to `{"src":"P14","in":1.85,"out":5.0}` (it has the same letterbox opening; shift `at` and S14 `out` together).
- **Add the Suno 1A score:** replace the `mus` stem in `mix.py` with the score (keep the ducking gain), and drop the synthesized pads.
- **New P04 take:** add it as a source and point S06 at it; update the S06 caption.
