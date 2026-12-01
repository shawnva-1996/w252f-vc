# Frontier-style pipeline (v5 of the W2/N4 Nov–Dec birthday video)

The steps, inputs and gotchas are in [`../FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md`](../FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md), section 3.

| File | Job |
|---|---|
| `face_swap.py` | Face-swaps the real photo onto AI clips (InsightFace inswapper) |
| `eye_scan.py` | Scores eye openness on every 2nd frame, to find open-eye windows and blinks |
| `make_stickers.py` | Makes white-outline die-cut stickers from the original photos |
| `render_kinetic.py` | Scene renderer. With `K3D=<dir>` set, it writes base frames, person cut-outs and the word layout |
| `kinetic.py` | Word layout: avoids faces, places hero words behind people, reading-order flow (also the 2D fallback) |
| `bgfx.py` | Muse loop player (ping-pong, darken, calm centre) and the old drawn backgrounds |
| `design_kit.py` | Fonts and shared drawing helpers |
| `full.html` + `drive_full.js` | Three.js 3D kinetic type in headless Chromium, with motion blur from subframe averaging |
| `comp_full.py` | Composites base, back words, person, front words and shadows |
| `run_all.sh` | Runs 4 renderers in parallel, then composites and encodes (set `S` to your work folder) |

Needs: Python 3 with Pillow, numpy, opencv, rembg, insightface and onnxruntime; Node 20+ with `three@0.170.0`, `opentype.js@1.3.4` and Playwright Chromium; ffmpeg.
The fonts are Anton, Poppins ExtraBold and Poppins SemiBold, plus DM Serif Display and Pacifico for the 2D parts.
Never commit photos, clips, renders or `cast.json`; this repo is public.
