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

## Still to come
- Nothing — all 8 shots M1–M8 are delivered. M1's stills and M8's P04 clip are logged above.
