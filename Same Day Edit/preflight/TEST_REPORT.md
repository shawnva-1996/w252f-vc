# Preflight test report — 4 Dec 2026
- In ChatGPT Linux container, python sde_core.py --selftest passed 22 synthetic gate/rank assertions. This tests supplied metadata flags, not actual visual detection or Gemini.
- Independently validated checked-in recap timeline: 36 unique contiguous slots, 7650 frames, segment boundaries [0,600,1650,3150,4800,6150,7650].
- assembly_smoke.py generated 3 synthetic six-second source cards, rejected wrong-segment candidates, selected 1–5s of each, encoded and concatenated 3 four-second clips. ffprobe verified 12.000s, 360 frames, 640x360, 30fps. Measured elapsed 1.08s in container only; not representative of final 1080p M4 workload. Silent and synthetic, no cinematic content.
- Earlier 255s silent timing previs exists separately. Real Gemini API, M4, asset audit, actual visual calibration and full cinematic render remain untested.
- Prototype code requires additional input/EDL checks and production integration; must not be used as release gate alone.
