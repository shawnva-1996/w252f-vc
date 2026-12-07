# Final Teaser v2 — Muse asset manifest

Brief: `Final Teaser/MUSE_BRIEF_V2_TRANSITIONS_3D.md` (w252f-vc branch claude/final-teaser-v2-muse-brief, a6bb3786).
Delivery: Drive `Final Teaser/Muse Transitions v2/` (this folder).
Tool: Muse video generation. Cost: $0.00 for every file (no paid credits spent).
Native generation 720×1280, 24 fps; finals upscaled to 1080×1920 (lanczos), CRF 17, no audio.
See QC_NOTES.md in the local working copy for per-take verdicts and post-processing notes.

| ID | File | Duration | Resolution | Drive file ID | Prompt (short) | QC |
|----|------|----------|------------|---------------|----------------|----|
| M3 in | M3_memory_frame_in_take1.mp4 | 3.08 s | 1080×1920, 24 fps | 1T1LmnLqWyH1rzyDlpB8Rn4LVVUPlEq_Q | Gold-edged keepsake frame in warm bokeh/parol space; slow dolly into flat green window, full by 2.6 s | PASS — window full green at 2.6 s (RGB 0,246,9). Retimed from 10 s generation. |
| M3 out | M3_memory_frame_out_take1.mp4 | 2.08 s | 1080×1920, 24 fps | 11pZG6vs1qIQREqo0gXuLaHHG5qUqiVyj | Reverse of the in-shot: pull back out of green window, frame shrinks into bokeh | PASS — rebuilt as exact reverse of in-shot (generated take 1 failed: window morphed into a room interior). No gold streak; use M4 on the joint. |
| M2 | M2_phone_pushin_take1.mp4 | 2.00 s | 1080×1920, 24 fps | 1VQTY2UTcQbxaCoVB7kB1ib0ADO6knBUL | Hand holds phone before blurred warm tree; push into flat green screen, full at 1.6 s | PASS — screen flat green (RGB 0,247,4), no UI/text/logos. |
| M4 | M4_parol_light_sweep_take1.mp4 | 1.58 s | 1080×1920, 24 fps | 1NwcQc60a8jOOEVXclohNLHerzyTqACcl | Golden light streak with parol-star flare, diagonal, on pure black | PASS with note — streak sweeps full diagonal on pure black; no distinct star-flare shape, streak + sparkles only. Retimed from 10 s. |
| M5 | M5_gold_bokeh_loop_take1.mp4 | 9.00 s | 1080×1920, 24 fps | 1XUWrnpvkWfgf7_wAaH6jYrbDNb4ZN75f | Gold/warm-white bokeh drifting up on pure black, clean loop | PASS — loop crossfade-fixed (seam diff 5.2, = one frame step). 9 s, not 10 s. |
| M6 | M6_confetti_burst_take1.mp4 | 2.58 s | 1080×1920, 24 fps | 16AkHzLOm4cZbAUxPwN9J1v031MUkgAi5 | Gold/red confetti + sparkles burst from lower centre on pure black | PASS — retimed from 10 s. |
| M7 | M7_endcard_bg_take1.mp4 | 10.00 s | 1080×1920, 24 fps | 1ehQeY8yzilWPqwHiM4rFSxgz9n_CGDZy | Parol star tunnel / Christmas stage with banderitas; centre third calm and darker for the poster; clean loop | PASS — delivered file is generation take 2 (take 1 failed: camera drifted, centre busy by t5, loop diff 39.4). Centre dark navy, identical stats at t0.5/t5.0/t9.9; loop seam diff 2.9. |
| M1 | M1_monica_bridge_take1.mp4 | 1.58 s | 1080×1920, 24 fps | 1N4V6ob0JSW6p-SBd-UYBORuJ1SX8keOW | Monica bridge: first-and-last-frame from the draft at 6.90 s → 6.97 s; glance down at phone, smile, lean slightly forward | PASS with note — delivered file is generation take 2 (take 1 failed: camera pushed into a tight close-up by the end). Framing and identity hold; end pose is close to but not pixel-identical with the 6.97 s still (phone centre-bottom vs frame-left). Stills in this folder: M1_monica_bridge_start_6.90s.png (1qln0DF30RLxLQNh1AlnSTLUo-UQVCE4z), M1_monica_bridge_end_6.97s.png (15a7EJiD1f1XzhALmdNFuZ9mVXo21xnlR). Retimed 2.0 s → 1.5 s. |
| M8 | P04_Susie_MgaPangga_take1.mp4 | 6.00 s | 1080×1920, 24 fps | 1zUNMIQtH6y7OFZQ7CTgJDvgHUq7hVt5p | P04 retake — Ate Susie: "Mga Pangga, sumali na kayo!" (image-to-video from a p04_susie.mp4 frame) | PASS — line verified by transcription ("Mga pangga, sumali na kayo." 0.00–3.64 s; brief wanted 1.0–3.0 s). Beckon once, smile to the end, same outfit/choker/tree. Trimmed 10 s → 6 s. Delivered to Drive Final Teaser/Labeled Source Clips/, NOT this folder. |

## v5 batch (2 Dec 2026) — N1, N2, N3, A1, A3, A4

Brief: Claude handoff 2 Dec 07:15 (Final Teaser v5). Owner-approved: Muse video generation. No paid credits.
Tool: Muse video generation (model not reported by the tool). Cost: $0.00 for every file.
People shots: image-to-video from the draft start frame + identity refs from the 70 s approved draft (`Paskong_Pinoy_Remix_Final_Teaser_APPROVED_DRAFT_70s_2026-12-01.mp4`), with the owner's verbatim agent instruction in every prompt. Face check by eye at 0/25/50/75/100% (no ArcFace available on this side; Claude runs the InsightFace pass after delivery). Raw generations 704×1232 (people) / 720×1280 (animations), 24 fps; finals upscaled to 1080×1920 (lanczos), CRF 17, no audio (N1 raw audio mean −45.7 dB, effectively silent room tone).
Refs in this folder under `refs/` (folder 1t90sS9l7Y01pSvVQiBAu0nLDkC-06bkK).

| ID | File | Duration | Resolution | Drive file ID | Prompt (short) | QC |
|----|------|----------|------------|---------------|----------------|----|
| N1 | N1_susie_shows_phone_take1.mp4 | 2.00 s | 1080×1920, 24 fps | 1et5qO7KSPDS1AUq0dWE-gHYCxVwvC7pw | Ate Susie lifts phone, turns flat green screen to camera by 1.2 s, holds to 2.0 s; start frame draft 28.50 s, refs 26.20/27.00/28.80 s | PASS — face holds at all 5 checkpoints by eye, no morphing; phone up by ~1.0 s, held to end; screen flat green hue (interior RGB ~0,195,0; R/B ≈ 0; G ≈ 195 not 255 — keys cleanly). Note: framing slightly tighter than the draft still (tool reframes, as with M1). |
| N2 | N2_monica_dances_along_take1.mp4 | 2.50 s | 1080×1920, 24 fps | 1dVSHKhjp1a0boCm1w8f8hNT-9zNjeTFp | Monica seated, laughs and dances in her seat, raises one hand in a cheer; start frame draft 1.00 s, refs 4.62/41.50 s | PASS — face holds at all checkpoints by eye; laugh + hand cheer land ~5.0 s in the raw. Slice t4.0–6.5 of the 10 s raw generation. |
| N3 | N3_monica_practice_step_take1.mp4 | 3.00 s | 1080×1920, 24 fps | 1FAACYhBnEG10vTQHocZ2H6epUyE0P5BM | Monica stands, tries a fiesta step (sway, clap, half turn), stumbles, laughs, does it right; start frame draft 52.60 s, refs 1.00/41.50 s | PASS with notes — face holds at every visible checkpoint by eye, no morphing; face turned away 1.5–2.25 s during the scripted half-turn; eyes closed at 0.75 s in laughter; framing tighter than the briefed medium-wide. |
| A1 | A1_border_twinkle_loop_take1.mp4 | 10.00 s | 1080×1920, 24 fps | 1mi0Hjgkt24ZxEMzKUvRuubGUotfOhev8 | Warm-gold twinkles + star glints on pure black, only top band + bottom corners, centre black, seamless loop | PASS — centre mean 0.0 at every checkpoint; loop seam 2.18 after a 0.5 s fade-out tail (raw seam 13.63; twinkles pop in fast — raw t0.25 mean 13.9 — so a crossfade alone could not close it). |
| A3 | A3_light_leak_take1.mp4 | 0.58 s | 1080×1920, 24 fps | 1PB3GNE7e5C882WcZJigGLdl1uSMQP23k | Warm amber-and-red film light leak blooms and fades on pure black | PASS — retimed the 7.5 s bloom-fade arc to 0.58 s (mean 1.2 → 163.8 → 24.9); a 0.6 s slice of the slow raw would not bloom AND fade. |
| A4 | A4_coldopen_parol_flare_take1.mp4 | 1.21 s | 1080×1920, 24 fps | 1JW0iSL8uN_WOrawYLoTe4Lb0IaGLuFyZ | Single glowing parol star rushes at camera and blooms white-gold on pure black | PASS — slice t5.0–6.2 of the slow 10 s build (mean 104.5 → 196.2); the parol star shape is real (pink/gold/green panels) at full bloom. |
| A2 | A2_border_shine_take1.mp4 | 1.50 s | 1080×1920, 24 fps | 1sgfmygQs-XmfdevAXaFc6ibgbUvrjNHG | Soft thin diagonal band of warm golden light sweeps left → right on pure black | PASS — retimed the 9 s sweep arc to 1.50 s (mean 0.0 → 34.2 → 1.8); thin and elegant, not a big flare. Generated in the follow-up message. |
| N4 | N4_phone_pushin_b_take1.mp4 | 2.00 s | 1080×1920, 24 fps | 1Jzf87kI6JI7EzEqFyG2cxLPTGU3BmNl1 | Phone in hand by the tree, second angle: over Monica's shoulder, red-and-white sleeve visible, push into flat green screen | PASS with note — over-shoulder angle exactly as briefed (grey-streaked hair, red/white top, gold watch, tree bokeh); screen flat green (interior RGB 13,253,6 at end; 16,234,9 at t1.6); screen large and dominant by 1.6 s but not 100% full-frame at the end (bokeh + hair + sleeve remain at the edges, as with M2). Reference: draft 1.00 s frame (identity/outfit anchor; no face visible by design). Generated in the follow-up message. |

**v5 batch complete — all 8 shots delivered, no shot failed the face check.**

## v6 batch (2 Dec 2026) — V1 parol tunnel, V2 banderitas wipe, V3 poster out of phone, V4 falling parols loop, V5 light hit

Brief: Claude handoff 2 Dec 10:20 (Final Teaser v6; Kathryn approved the whole elevation list 10:11/10:14 — title in poster lettering, no running subtitles, 0:22 dance shot becomes a parol tunnel). Assets only — no video edits until Kathryn says go.
Tool: Muse video generation. Cost: $0.00 for every file.
Delivery: Drive `Final Teaser/Muse V6/` (folder 1ihRNBjRZrnex7UEdUQmwwuxnd1rD8fVA), NOT the v2 folder. Full prompts + measurements: local `transitions-v2/v6/MANIFEST.md`.
Native generation 720×1280 (V3: 704×1232), 24 fps; finals upscaled to 1080×1920 (lanczos), CRF 17, no audio.

| ID | File | Duration | Resolution | Drive file ID | Prompt (short) | QC |
|----|------|----------|------------|---------------|----------------|----|
| V1 t1 | V1_parol_tunnel_take1.mp4 | 3.33 s | 1080×1920, 24 fps | 1hTftQ1jLhEifT5HOD384KmFvkd-XnAr0 | Camera pulls through a flat green phone screen into a glowing capiz-parol tunnel, flies through 3 large parol stars with flat green windows, ends in a white-gold bloom | PASS — frame 0 full green (97% green); bloom at end; green flat #00FF00-class. Note: star approaches measured ~0.8/1.5/2.5 s vs briefed 1.1/2.2/3.0 — slip dance clips ~0.3–0.5 s in the edit. |
| V1 t2 | V1_parol_tunnel_take2.mp4 | 3.29 s | 1080×1920, 24 fps | 1FEeDB43-nn0UFgLtOgfjV-J9CpwripYf | Same prompt as take 1 | FAIL — only one star approach; no closing bloom, ends inside the green window. Single-star variant only. |
| V2 t1 | V2_banderitas_wipe_take1.mp4 | 0.83 s | 1080×1920, 24 fps | 1jHuH3oVSOU9WnIngnncYZyou-IkkWEJI | Fiesta banderitas string swings left → right in 3D on pure black, covers most of the frame at midpoint | PASS — coverage 15% → 76% at midpoint → 0% at end; peak 85%. Note: flags mixed rectangles/swallowtails, not all triangular; orange appears. |
| V2 t2 | V2_banderitas_wipe_take2.mp4 | 0.83 s | 1080×1920, 24 fps | 1WKvfY9nDmlJWbIShgmIUEQjuGCsJwxG2 | Same prompt as take 1 | FAIL — coverage rises to 67% with no exit; midpoint 54% (under 70%). A cover, not a wipe. |
| V3 t1 | V3_poster_out_of_phone_take1.mp4 | 2.00 s | 1080×1920, 24 fps | 1xU3jVh10iO7_kh-qjxZeaBcCrmsD9ex1 | Card rises out of the phone screen in 3D, flips toward camera, fills ~80% of frame; flat green face; arm/sleeve only, no face (ref: draft 1.00 s frame) | FAIL — Monica's face visible throughout; card ends ~50% width. |
| V3 t2 | V3_poster_out_of_phone_take2.mp4 | 2.00 s | 1080×1920, 24 fps | 1lIBrl6uQVK-Z2dnqDmLWBYmYK3aKV00P | Same prompt as take 1 | FAIL — face visible throughout; card ends ~65% width. Better card motion of the two. |
| V4 t1 | V4_falling_parols_take1.mp4 | 10.00 s | 1080×1920, 24 fps | 1k75vDCgt2ApbTGCJV7Q-r1a4bWQHrnDf | Small capiz parols, gold confetti + sparkles drift down at three depths on pure black, seamless loop | PASS — loop seam 0.94 after 1 s fade-in/out (raw seam 37.56). |
| V4 t2 | V4_falling_parols_take2.mp4 | 10.00 s | 1080×1920, 24 fps | 1QliiO95fTQ2mrHX08p9AQGeS7VXRgW0Y | Same prompt as take 1 | PASS with notes — seam 0.95. Bells + holly sprigs are off-brief extras; opening frame half-empty on the left. Take 1 is cleaner. |
| V5 t1 | V5_light_hit_take1.mp4 | 0.42 s | 1080×1920, 24 fps | 1eKx7H1IEgYgVmbOwEPTcUVSZJVZdhsik | Short warm-gold lens flash with star glint on pure black, peak by frame 3 | PASS — peak at frame 3 (YAVG 74.6). Note: starts already bright, no black lead-in. |
| V5 t2 | V5_light_hit_take2.mp4 | 0.42 s | 1080×1920, 24 fps | 1yRjoeBkn2sDssiXNbnL9OfsAKR1tz5rP | Same prompt as take 1 | PASS — peak at frame 3 (YAVG 104.3). Bigger, brighter multi-ray starburst; the stronger hit. Same no-black-lead-in note. |
| V3 r1 | V3_poster_out_of_phone_retake1.mp4 | 2.00 s | 1080×1920, 24 fps | 1ppCjPChAnLYg6dJeFJH6nra9Sz44fH6O | Same prompt as take 1, cropped arms/phone-only reference (no face in ref) | FAIL — opening is clean (neck-down, no face) and the card rises/flips flat green, but a lips/chin sliver enters the top edge from ~1.5 s; card ends 73% width. |
| V3 r2 | V3_poster_out_of_phone_retake2.mp4 | 2.00 s | 1080×1920, 24 fps | 129ijjzUroCfFrLXCfKT0Q8N2ATH7VWYu | Same prompt as retake 1 | PASS with notes — delivered final is the face-free window raw t7.5–9.5 s: no face at first or last frame, flat green centre (0,236,10), card ~89% width, all four corners sharp. NOTE: static hold, not the rise+flip — the rise happens earlier in the raw while the face is visible. Usable for pinning the poster; the rise is still undelivered. |

**v6 batch complete — V1–V5 all generated (12 files). V3's rise motion was delivered by the text-to-video retry below.**

## V3 — Poster out of the phone, TEXT-TO-VIDEO RETRY (2 Dec 2026)

Brief: follow-up to the v6 batch — pure text-to-video, NO image reference (the method change that fixed the face problem). Assets only — no video edits until Kathryn says go.
Tool: Muse video generation. Cost: $0.00 for every file.
Delivery: Drive `Final Teaser/Muse V6/` (folder 1ihRNBjRZrnex7UEdUQmwwuxnd1rD8fVA). Full prompt + measurements: local `transitions-v2/v6/MANIFEST.md`.
Native generation 720×1280, 24 fps; finals upscaled to 1080×1920 (lanczos), CRF 17, no audio.

| ID | File | Duration | Resolution | Drive file ID | Prompt (short) | QC |
|----|------|----------|------------|---------------|----------------|----|
| V3 to1 | V3_poster_out_of_phone_textonly_take1.mp4 | 2.00 s | 1080×1920, 24 fps | 1bNDZhtFtuVQwEZiNH1tftf51AzhxHuyq | Pure text-to-video, no reference. Camera frames chest-down only — no face, no head, no shoulders. Card rises out of the phone screen in 3D, flips toward camera, fills ~80% of frame; flat green face; corners sharp | PASS — NO FACE in any frame (0/25/50/75/100% by eye); card rises/flips, flat green (centre RGB 13,253,8), corners sharp. Card ends 72% width (brief ~80% — close). **The V3 rise is delivered.** |
| V3 to2 | V3_poster_out_of_phone_textonly_take2.mp4 | 2.00 s | 1080×1920, 24 fps | 1bk_cWH5JFe-MUqQKF6srH9r5pG32VlPF | Same prompt as take 1 | FAIL — no face, flat green, corners sharp, rise+flip correct — but the card ends only ~48% width vs briefed ~80%: too small to carry the poster. |

**Method verdict:** dropping the reference image fixed the face problem — neither text-only take shows a face at any point, where all four reference-based takes did.

## Still to come
- **V1 take 1 timing** — star approaches measured ~0.8/1.5/2.5 s vs briefed 1.1/2.2/3.0 s; slip the dance clips ~0.3–0.5 s in the edit, or re-time the tunnel if Kathryn wants exact hits.

## v8 batch (2 Dec 2026) — L8 Ate Leizel talking clip, "Kayang kaya, tara sali na!"

Brief: Claude handoff 2 Dec 12:30 (owner Kathryn approved 12:26). Leizel now says "Kayang kaya, tara sali na!" at ~0:39 in the V8 cut, replacing Monica's "Walang problema, madali lang yan!", just before Mommy Tere's "Tara na sa Paskong Pinoy Remix!". Assets only — no video edits made.
Tool: Muse video generation (model not reported by the tool). Voice: Gemini TTS (gemini-2.5-flash-preview-tts, voice Leda). Cost: $0.00 for every file (no paid credits spent).
Delivery: Drive `Final Teaser/Muse V8/` (folder 1FbcI16fCS6K9jGI-SAxOmUhYtJ5XMLVV). Full prompts + measurements: local `transitions-v2/v8/MANIFEST.md`.
Image-to-video from the P11 frame at 1.00 s (`P11_AteLeizel_phone_source_D_v1.mov`, Drive 1HfWpG73UmyXe3OZrHXgtQxqDgWFSjRQl); no updated Leizel photo had arrived in Drive by 12:38. Face check by eye at first/middle/last frames vs the start frame; voice verified by faster-whisper transcription.
Native generation 640×1168, 24 fps; finals upscaled to 1080×1920 (lanczos), CRF 17, voice muxed in (generated audio replaced).

| ID | File | Duration | Resolution | Drive file ID | Prompt (short) | QC |
|----|------|----------|------------|---------------|----------------|----|
| L8 t1 | L8_leizel_t1.mp4 | 3.50 s | 1080×1920, 24 fps | 1f0GmBuZywGnW5v9Q0cuyhYangVxsll8c | Same woman, dark navy top, warm Christmas tree bokeh living room; chest-up, looks into lens, smiles, lowers phone out of frame, says "Kayang kaya, tara sali na!" with a small "come on" wave on "tara"; face exactly as in the reference frame | PASS — face holds at first/middle/last by eye, no younger/rounder drift; phone already out of frame; open-palm wave up mid-clip on "tara"; ends on a big smile. Voice (2.56 s) delayed 0.38 s, onset ~0.40 s. Note: mouth runs ~0.3 s past the voice at the tail. |
| L8 t2 | L8_leizel_t2.mp4 | 4.21 s | 1080×1920, 24 fps | 1YeRsP36fvQVSiD_zcNbQ3t96-KGsvMTF | Same prompt as take 1 | PASS with notes — face holds at first/middle/last; the "come on" wave is the clearer of the two (open palm, held up at the end). Notes: (1) phone still up in the first ~1.5 s, showing the teaser poster — the source frame's own prop, not added text; it lowers by ~t3. Take 1 is the phone-free option. (2) Mouth runs ~1.1 s past the voice at the tail (slower delivery). |
| L8 t1 wav | L8_leizel_t1_voice.wav | 2.56 s | 48 kHz mono | 1bgN7rd0ClH0QzGT0w51nNbQLE3C-PaqJ | Gemini TTS Leda — "Kayang kaya, tara sali na!" | Voice only — transcribed back "Kayang kaya. Tara, sali na!". |
| L8 t2 wav | L8_leizel_t2_voice.wav | 2.48 s | 48 kHz mono | 1M0tz9J2YiTLjGwRuZ0eWbkRhwJpTk5r- | Gemini TTS Leda — "Kayang kaya, tara sali na!" | Voice only — transcribed back "Kayang kaya, Tara, sali na." (take 2's call hit the free-tier 429 on gemini-1 and gemini-2 first, succeeded on gemini-3). |

**Duration note:** brief asked ~2.6 s, but the generator speaks the line slower than the 2.5 s TTS voice (t1 2.8 s, t2 3.6 s), so the honest windows covering the whole line with a smile at both ends are 3.5 s (t1) and 4.2 s (t2). No retiming applied — speeding a talking person would look wrong. The editor can trim head/tail to fit the ~0:39 slot.

**v8 batch complete — both takes pass the face check (2 video files + 2 voice WAVs).**

## V10.1 proofs (2 Dec 2026) — L10-01 Liezel, A10-02 Ate Ana, W10-01 Ate Weng / Rowena

Brief: Google Flow handoff `Final Teaser/MUSE_GOOGLE_FLOW_HANDOFF_V10_1.md` (V10.1: Liezel replaces Monica as lead; Ate Ana takes the P11 line "Kayang kaya, tara sali na!"; Ate Weng = Rowena replaces Tita Tere at P13). Master editor is Adrian, not Claude — Muse delivers source clips + voices + manifest only, never stitches. Owner-approved budget: 360p proofs, max 15 credits; retakes approved 9 credits.
Tool: Google Flow, project "Paskong Pinoy Remix — V10.1 Character Pickups" (https://flow.google.com/project/191409a2-b550-4ddc-8976-c2c483e060fc), model Omni 1.2 Flash, 9:16 vertical, 360p, 1 output, Ingredients-to-Video with each performer's own owner-supplied reference photo. Free plan — 50 credits, refresh daily 02:00. Spent: 26 credits (14 proofs + 9 retakes + 3 for the A10-01 proof). Remaining: 24.
Delivery: Drive `Final Teaser/Muse V10 Recast/` (folder 1eTK4q06C0vc_aijwLKXV3rBRP246-u3C). Isolated voice WAVs are 48 kHz mono stems extracted from the generated videos (Flow-generated speech). Full record: `Final Teaser/MUSE_V10_1_REGISTER_2026-12-02.md`. Local copies: `~/workspace/w252f-v101/proofs/`.
Identity refs: Liezel owner photo 1RbSGaHX5R_ybN1SptpdNJailfVmjOYBB; Ate Ana ate_ana.jpeg 1EnZ08L8JhYSd_XRpfhvOg5jTPWdtnaa8; Ate Weng owner photo 1qpz7FwexMXEr38Hb_eV3IHHwOma06I9t. Face check by eye at first/middle/last frames vs the reference photo.

| ID | File | Duration | Resolution | Drive file ID | Spoken line | QC |
|----|------|----------|------------|---------------|-------------|----|
| L10-01 t1 | L10_01_Liezel_Greeting_T1.mp4 | 5.03 s | 360×640, 24 fps | 196fPnT0UWFXR5bmUyJ-pCATdirmPWTWC | "Merry Christmas sa inyo, miss na miss ko na kayo." | SUPERSEDED — face match strong, but Flow burned in subtitles despite "no captions" in the prompt. Voice WAV 1AmyQXTQYr_IGWv3IkdjdS-X-C4Fd80Ku. |
| L10-01 t2 | L10_01_Liezel_Greeting_T2.mp4 | 5.03 s | 360×640, 24 fps | 1tlmNYEa3bbQ-y2qt8fw-G1Z674nyYLPS | Same line | PASS — no subtitles/captions/text anywhere (verified at 2.5 s and 4.0 s); face match strong, hands out of frame, natural lip-sync, held smile. Voice WAV 195KVIQ_wp22EBELOBj3zk9DTP-WqmZ8w. |
| A10-02 t1 | A10_02_AteAna_Line_T1.mp4 | 4.03 s | 360×640, 24 fps | 1cKnhdXLnHTkI1dsQlUzlw1W3l-eUbdp5 | "Kayang kaya, tara sali na!" | SUPERSEDED — identity drift: long loose hair, slimmer younger-looking face vs tied-back hair and rounder face in the reference; mostly profile framing. Voice WAV 1Vd50P9VCO536fsb0m4Lq2jgRLYQWVYaZ. |
| A10-02 t2 | A10_02_AteAna_Line_T2.mp4 | 4.03 s | 360×640, 24 fps | 1Dna-GBxOoBpDefMMlu1082rWjWusscS3 | Same line | PASS — hair pulled back and tied, face-on from the first frame, rounder fuller face much closer to the reference; clear line, good front-facing lip-sync, broad held smile. Note: hands gesture into the bottom of the frame mid-line (natural delivery). Voice WAV 1WfZyWhHPwQRNva0nDBn23e36Mz_NoU9d. |
| W10-01 t1 | W10_01_AteWeng_Line_T1.mp4 | 5.03 s | 360×640, 24 fps | 1bvbL_u2yVQDip1SrS1JtunSqRlM3l4SO | "Tara na sa Paskong Pinoy Remix!" | PASS — best of the three: tied-back hair, small hoop earrings, yellow top, brown cardigan, Christmas tree; clear line, welcoming open-palm gesture, warm smile held. Not retaken. Voice WAV 1wg7ZTwPoQPeuhSChvpoT9GswNlDrc6q4. |
| A10-01 t1 | A10_01_AteAna_Phone_T1.mp4 | 3.03 s | 360×640, 24 fps | 1A_8zeW01qXHGb_oeKGmQtqIOw4-cGWqV | (silent — no line; phone hold for P11) | PASS — face match strong; phone front display a flat chroma green panel with sharp stable corners, ready for Adrian to key the real rules; silent, no text. Voice WAV 1xNybMstARC1YStnpRuDIEOHkO794_6zn (silent stem, room tone only). |

QA manifest in the Drive folder: V10_1_PROOFS_QA_MANIFEST.md (current copy 17q9ZWLEdCvjm6oLFsiIZdSxa-ysAJ4nY, 4,904 bytes; an older 3,352-byte copy 1N_QnEGXd5T12Aqn2Xbb_BYvGlqIkfr32 also sits in the folder and is superseded).

**V10.1 proofs complete — all three PASS (Liezel T2, Ana T2, Weng T1).** Take 2 is the maximum per shot under the handoff — no third takes. Update 3 Dec: the A10-01 proof (3 s silent phone hold for P11) was generated 2 Dec ~19:04 and PASS — see the table row above. Next: director approval of the proofs, then the full 9-shot queue (L10-02..06, A10-01, W10-01 full take) — NOT generated yet. Nothing published or posted.
