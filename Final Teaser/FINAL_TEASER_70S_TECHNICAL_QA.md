# Final Teaser V3 — 70 s Director Review v1: technical QA

**Rendered:** 2 Dec 2026, ~00:30 Manila, cloud box (4 CPU, no GPU), from [`v3_70s_project/`](v3_70s_project/). **Review cut — not for publishing.**

## Source integrity (downloaded from Drive, read-only)
| File | Drive ID | SHA-256 (matches ledger) | Spec |
|---|---|---|---|
| Approved 70 s draft | 1a1mdDDcQskUbo2YCV_BmY2phJu3cqHLa | cf32c413…4785a ✔ | 512×908, 30 fps, 70.000 s, AAC 44.1 k |
| P09 Ate Margie (C) | 1D7A8fBvyDljMxY2iHED_ndHRJ0mr4zbp | 1da04254…3866 ✔ | 478×850, 24 fps, 10 s |
| P11 Ate Leizel (D) | 1HfWpG73UmyXe3OZrHXgtQxqDgWFSjRQl | 301a4e5c…1cc2 ✔ | 478×850, 24 fps, 10 s |
| P13 Mommy Tere (A) | 1U9gcGC6IrOCx8NPc4pXiTQDu-JcNMvGR | 975b7bae…2442 ✔ | 478×850, 24 fps, 10 s |
| P14 group (B) | 1OlisR42bSUJsncxIXcN9JXvcBBdP8nNV | 4cb658c1…597d ✔ | 478×850, 24 fps, 5 s |
| Program poster | 1E4eXfRAQXBx1AaqWUx0LQU1s3hrgkeF5 | — | 941×1671 JPEG |
| Contest Rules poster | 1MGcz1yPqZmqrmLkqxZc-mPuAz7zqv_SO | — | 941×1671 JPEG |

## Export (ffprobe + full decode)
`Paskong_Pinoy_Remix_Final_Teaser_V3_70s_DIRECTOR_REVIEW_v1.mp4`
- SHA-256 `5c93f454c94db2e9b15290010431ddc9bd922c565e9cd1669ffa32ef810ad4c1`, 139,604,672 bytes
- Video: H.264 High, **1080×1920**, yuv420p, **30/1 fps, 2,100 frames**, CRF 19 (max 16 Mb/s); overall 15.95 Mb/s
- Audio: AAC-LC, 48 kHz stereo, 256 kb/s
- Duration **70.000 s**; full decode with `ffmpeg -f null`: **no errors**
- Resolution note: every source is 512×908 or 478×850, **upscaled** (Lanczos + light unsharp). Posters are 941×1671 originals (1.15×). Nothing is native 1080p.

Phone preview copy (for sharing only): `…_PREVIEW_720p.mp4`, 720×1280, ~1 Mb/s, 9.7 MB, SHA-256 `7cc6de9f…6eb2`.

## Audio (ebur128 / volumedetect on the final file)
- Integrated **−14.1 LUFS**, true peak **−1.0 dBTP**, LRA 12.6 LU, mean −18.8 dB (draft was −16.7 LUFS with a **0.0 dBTP clip**).
- No silent holes: the draft went silent on the program reveal (17.2–20.4 s), rules insert (47.4–51.7 s) and end card (65.1–70 s); these now carry original chimes/pad. Last frame is silent (−94 dB at 69.9 s).
- Dialogue untouched (Demucs vocal stem at unity); draft music ducked ~4.5 dB under speech; archive +2 dB.
- Not yet tested on a real phone speaker; please listen on a phone.

## Picture checks
- Contact sheet every 3 s and frames at every cut and caption checked by eye: no black bars, no stretched faces, no AI text in captions, posters crisp, captions inside the safe area and clear of faces.
- Caption zone: centred, y≈1290–1440 of 1920 (above the bottom 20 % UI band, ≥120 px from the right-side buttons).
- Frame rate: 24 fps sources conformed with frame blending (`framerate` filter), draft sections already at 30 fps.

## Gemini / AI usage (measured, not estimated)
- 14 successful Gemini calls (12 on `gemini-3-flash-preview` or `gemini-3.5-flash-lite`, all on the owner's **free-tier** keys, no billing): 25,121 input + 15,548 output tokens. Many more attempts were refused with 503/429 before a model answered. **$0 billed.**
- Whisper (local) and Demucs (local) — no cost. No Suno, Muse, Flow, Lyria or other generation credits used.

## Delivery status
- Full-quality review MP4 + contact sheet: project files `w252f/final-teaser-review-v1/`.
- Drive: folder **Final Teaser / Director Reviews** created (`1voGFSVnTEJlwrzTipLL-kIeHpdSDUMtY`), but **the video is NOT in Drive yet** — the Drive connector refuses uploads over 10 MB, and the 9.7 MB preview also exceeds its 4.2 MB request cap. Upload the MP4 into that folder by hand (or reconnect the Mac so it can be copied through Google Drive for desktop). The approved draft was not touched.
