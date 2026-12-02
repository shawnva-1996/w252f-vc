# Final Teaser v5: branded frame, tighter dance, new scenes and Muse/Flow brief

> **NEW LEADERS' V9 CASTING OVERRIDE — 2 DEC 2026:** **Ate Leizel is now the MAIN CHARACTER replacing Monica throughout the teaser.** All Monica roles in this older V5 document (including greeting, phone reactions, dance practice, accepted invitation and roll call) are historic story placeholders and must be replaced with new Leizel source footage; do **not** face-swap Monica and keep her voice. The [new owner-labeled Leizel JPEG](https://drive.google.com/file/d/1RbSGaHX5R_ybN1SptpdNJailfVmjOYBB/view) is verified. Read [V9 director's decision](V9_LEIZEL_MAIN_RECAST_DIRECTOR_DECISION_2026-12-02.md), [Muse V9 handoff](MUSE_HANDOFF_V9_LEIZEL_MAIN.md) and [Claude V9 handoff](CLAUDE_HANDOFF_V9_LEIZEL_MAIN.md). Preserve later V6 NO-running-subtitles/3D key-word rule. This paragraph overrides only casting; V5's broader cinematic structure remains useful.

> **AUDIO FILE DELIVERED — 2 DEC 2026:** The owner supplied an iPhone screen recording playing **“Paskong Pinoy Remix V5 — Gospel Funk Instrumental Score”**. Its audio was extracted and **both [AAC/M4A](https://drive.google.com/file/d/1RlVOXDk3-Vw_RoSfc3I-ExOIuGEV_juo/view?usp=drivesdk) (64.603s) and [editor WAV](https://drive.google.com/file/d/1-85LVk2noGVSlG-EhrnO_7D_0sbAXC1l/view?usp=drivesdk) (64.596s)** are now in the verified [Final Teaser / Music](https://drive.google.com/drive/folders/1_PzeISslEthQbS8IWZosvofAND8rWW7E) folder. **This supersedes all earlier statements in this document that no audio file has been uploaded.** Exact Take A/B identity is unverified because the screenshot shows no song ID. First ~0.795s is silent; peaks reach 0 dBFS (inspect for clipping). Free-plan non-commercial licensing remains unchanged. **Read [the audio extraction/Drive/Claude handoff ledger](V5_MUSIC_AUDIO_FILE_DELIVERY_2026-12-02.md)** before editing. No extra Suno credits used for extraction.

**Owner notes, 2 Dec 2026, 07:03 Manila:**
- Do not blur logos.
- No word may ever be cut off.
- Make "Past Christmas Highlights" more engaging than Monica just looking at her phone, and keep it short.
- New scenes are welcome.
- Every shot plays inside the branded frame (the poinsettia, parol and fan border from past teasers).
- Use Muse, or Muse's cloud browser in Google Flow, for new footage.

This replaces the matching parts of [PRODUCTION_SCRIPT_V4_v2_CUT.md](PRODUCTION_SCRIPT_V4_v2_CUT.md).

## 1. Branded frame (every shot)
- The owner's border image (cream window inside poinsettia garlands, parols, fans and lanterns) sits on top of every shot. The video plays in the window.
- The window is cut out automatically, garlands included, so the leaves overlap the video slightly. That gives it a "stage" depth.
- Captions sit inside the window, above the bottom lanterns (about y 1500 of 1920).
- Polish: the parol stars on the border twinkle gently, and a slow light shine crosses the border on the big beats.
- The end card keeps the poster on the M7 parol arch. No border is needed there, because it is already a frame.
- The source file is in project files (`w252f/final-teaser-v2-design/`) and stays out of this public repo.

## 2. Dialogue flows like a show: overlapping cuts, and no word is ever cut (owner, 2 Dec 07:11)
- **Overlapping cuts are the default at every speaker change.** The next person's voice starts 4–8 frames *before* the picture cuts to them (J-cut), or the last words of a line carry over the next picture (L-cut). The conversation runs on without gaps, like a TV show: Jessa → Susie, Susie → the phone, Margie → Monica, Monica → Tere, Tere → the trio.
- The overlap moves only the picture cut. The audio of every line stays whole from its first to its last syllable.
- Every in and out point comes from the word timings measured on the clean vocal stem ([caption_words_aligned.json](v2_project/caption_words_aligned.json)).
- A cut sits at least 8 frames before a line's first word and 10 frames after its last syllable.
- An overlapping (J or L) cut may carry a voice across the cut. It never cuts through a word.
- Audio joins get a 2-frame crossfade, so there are no clicks.
- **Automatic check before every render:** a script lists every cut and fails if any cut lands inside a word or less than 0.2 s from one. The proof also gets a listen.
- Lines still to confirm by ear: "Ang saya naman dito" (S02), whose word boundaries are uncertain.

## 3. "Past Christmas Highlights", about 7 s instead of 10 s, with a story reason
**Old version:** Monica looks at her phone, and the dance plays.

**New version:** Susie's invitation causes it, and the montage has a payoff.

| # | Shot | Length | Source |
|---|---|---|---|
| H1 | Ate Susie finishes "Mga Pangga, sumali na kayo!" and **turns her phone toward the camera**, grinning | 1.5 s | **NEW: Flow/Muse N1** |
| H2 | The phone screen fills the frame; the real dance plays (M2-style push on the green screen) | 1.0 s | Muse M2 + archive |
| H3 | Three quick beats on the drum hits: the Santa group, the stage dance, then a **triptych** (three moments side by side, like sample B2 but without the label) | 3.0 s | Archive 0.5–1.5, 43.4–44.4, triptych |
| H4 | The peak: the crowd on its feet with arms up, **no on-screen label** (owner, 2 Dec 07:11) | 1.5 s | Archive 79.0–80.5 |
| H5 | **Reaction payoff:** Monica on the sofa, laughing and dancing along in her seat | 2.0 s | **NEW: Flow/Muse N2** |

That leads straight into Margie: "Sama ka sa amin?" Then Monica: "Of course, siyempre!" The dance plays under the score only, and the archive audio stays muted.

## 4. Other new scenes for flow
1. **Cold open, 1.5 s (editor only):** a 1-second flash of the dance peak and a parol flare before Monica's first line. The viewer sees the payoff first, so the hook lands in the first second.
2. **Practice beat, after the rules poster (NEW: N3):** Monica tries a dance step in her living room, laughs at herself, then nails it. That leads into "Walang problema, madali lang 'yan!", so the line is shown as well as said.
3. **Roll call before the end card, 2.5 s (editor only):** 0.3 s flashes of every character waving or smiling (Monica, Jessa, Susie, Margie, Leizel, Tere and the trio), cut to the score's final run-up. It uses frames from their own clips, so nothing new is generated.

**New runtime: about 58 s.**

## 5. Technical elevation
- **Beat-locked edit.** Every picture cut and caption phrase snaps to the Suno 1A beat grid. Archive beats cut on drum hits, with speed ramps (0.85→1.15) into the phone push.
- **Motion and depth.**
  - A slow push-in on every talking shot, so nothing sits static.
  - A parallax garland border.
  - A light-leak or parol-flare wipe on the 3–4 biggest beats only.
- **Karaoke captions with kinetic pop.** A 1–3 word phrase at a time, each word scaling 0.85→1.0 over 3 frames, and the active word gold on a red pill, as in the approved samples.
- **Picture quality.**
  - One shared colour pass across all AI shots, with skin tones matched to Monica's S01.
  - Archive phone footage gets a light de-noise.
  - Real 24→30 fps motion interpolation instead of frame blending.
- **Sound design.**
  - A riser into the cold open.
  - Whooshes on the phone push and roll call.
  - A crowd-cheer sweetener under H4.
  - Room tone across joins.
  - Music ducked under every line.
  - −14 LUFS and −1 dBTP.
- **QA gates.**
  - The cut-in-word check.
  - A waveform-and-timecode proof of every caption phrase.
  - A face-in-caption-zone check.
  - A listen on a phone speaker.

## 6. Muse brief: new footage (the full handoff is in [MUSE_HANDOFF_V5.md](MUSE_HANDOFF_V5.md)) (Muse video, or Google Flow through Muse's cloud browser)
Rules as in [MUSE_BRIEF_V2_TRANSITIONS_3D.md](MUSE_BRIEF_V2_TRANSITIONS_3D.md):
- 9:16 at 1080×1920 (or 720×1280 upscaled), 24 or 30 fps, one take, no cuts.
- No new people, no on-screen text, **no new dialogue**: room tone or a natural laugh only.
- **Image-to-video from the exact start frame named below**, so the person looks the same. Check the face against that frame. Last night's P04 retake drifted younger, so reject a take whose face changes.
- Deliver to Drive `Final Teaser/Muse Transitions v2/` and log each take in the manifest.

| ID | Shot | Start frame (take it from this Drive clip at this time) | Length | Action |
|---|---|---|---|---|
| N1 | **Ate Susie shows her phone** | `P04_Susie_MgaPangga_take1.mp4` at 3.9 s (after the line) | 2 s | She smiles, lifts a phone from her lap and turns its screen to the camera. The screen is **flat #00FF00 green** and faces the lens squarely by 1.2 s. Same outfit, choker and tree, locked camera |
| N2 | **Monica dances along** | Draft `Paskong_Pinoy_Remix_Final_Teaser_APPROVED_DRAFT_70s` at 1.0 s (S01) | 2.5 s | Watching her phone, she laughs, bounces her shoulders to the music and raises one hand in a small cheer. Same glasses, red-and-white top and tree bokeh |
| N3 | **Monica tries a dance step** | Draft at 52.6 s (S13) | 3 s | She stands, tries a simple step (sway, clap, turn), stumbles playfully, laughs, then does it right. Same room and top. Medium-wide framing, so her whole upper body is in frame |

The editor composites the real dance footage onto N1's green screen. If a take fails the face check twice, skip it: the cut works without it (H1 becomes M2, H5 becomes S10).

## 7. Logos
Per the owner: **no blurring.** Clip B plays as delivered, with its Chevrolet, adidas, Manchester United and Reebok marks. This is a note for public posting only.
