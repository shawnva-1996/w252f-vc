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

## Still to come
- Nothing — v2 shots M1–M8 and all 8 v5 shots (N1/N2/N3/N4/A1/A2/A3/A4) are delivered.
