# W252F SDE Visual Intelligence Reference Library — Index

**Status: PROPOSED ratings only. Claude owns final scoring; the director owns final labels. Nothing here is a director-validated label.**

Reference library for the Paskong Pinoy Remix Christmas party SDE (Sun 6 Dec 2026). 52 windows: 40 development (REF-001–040) + 12 held-out (REF-041–052). No historical/archive footage in this library goes into Sunday's final edit. Synthetic fixtures are clearly marked and are never presented as event footage. No celebrant names, no private file paths, no Drive IDs, no personal data appear in this index; people are described generically (e.g. birthday celebrant clip B02).

## Methodology — how the PROPOSED ratings were derived

Each window is scored 0–5 per dimension, from the human-written observations in `observations.json` (framing, focus, exposure, stability, obstruction, visible action, expression, speech/audio, evidence timecodes, limitations). Weights follow the SDE Intelligence v1 rubric: Technical 25, Composition 20, Narrative 25, Emotion/Action 20, Editability 10 — so a dimension score of 5 contributes its full weight (Technical 25, Composition 20, Narrative 25, Emotion/Action 20, Editability 10), and the total is out of 100. Anchors per dimension: 0 unusable, 1 severe, 2 weak, 3 acceptable with compromises, 4 good, 5 excellent. Bands: **85+ shortlist, 70–84 review, below 70 reject** — unless a hard gate overrides the band (duplicate: REF-040 scores 78 on image quality but is proposed reject because it is frame-identical to REF-005).

Three scoring rules were applied consistently, so the totals mean what they say:

- **Attractive but wrong-context scores low on Narrative.** AI-generated celebrant clips are polished (Technical 4–5, Composition 4–5) but carry no live-event context, so Narrative is 1/5 and Emotion/Action 2/5 (generic warmth, not event emotion). Their totals land at 55–68 — proposed reject as SDE candidates, kept as calibration negatives. The same applies to stock clips used in the wrong slot (e.g. REF-024, REF-033).
- **Defect fixtures score low as candidate shots.** A fixture can be optically clean and still be proposed reject because the lesson is the rejection itself (REF-023 reaction-cut-too-early, REF-028 missing-action, REF-033 wrong-team, REF-036 clipped-highlights, REF-039 vertical-crop, REF-051 crop-heads, REF-046 bad-lighting). Their value is as calibration negatives, noted per entry.
- **Irreplaceable real moments are never silently auto-rejected.** REF-004 and REF-032 score low-mid on Technical (shake, soft focus) but 5/5 on Narrative and Emotion/Action; both are flagged **human review — do not auto-reject**. REF-032 also carries an unverified spoken phrase (54.0–55.2 s) that must be confirmed by ear before any captioning.

Limitations of the ratings: audio content was **not** verified by listening for any window (ffprobe track presence only, plus reused prelude Gemini passes for the prelude dialogue lines, with conflicts flagged); motion judgements rest on 5-frame contact sheets plus 20 individually viewed frames; provenance of prelude portrait windows is UNKNOWN except the two verified-real shots. Scores are therefore proposals for Claude to re-score against real footage, not measurements.

## Coverage summary

- **52 windows:** 40 development + 12 held-out.
- **By category:** details 11, people 11, games 10, stage 10, fellowship 10.
- **By provenance (generic class):** archive — AI-generated celebrant clip (not real event footage): 11; archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots): 14; licensed stock (Pexels License): 21; synthetic-procedural fixture (ffmpeg transform of licensed stock, clearly marked): 6.
- **PROPOSED outcomes:** accept (85+) 4, review (70–84) 17, reject (<70, incl. the REF-040 duplicate gate) 31.
- **Observed defect codes:** bad-lighting/underexposed: 1; blurry-shake: 2; camera-obstruction: 3; clipped-highlights: 1; crop-heads: 1; duplicate: 1; missing-action: 1; none: 30; overlong-hold/dead-air: 1; questionable-audio: 7; reaction-cut-too-early: 1; sync-trim-caution: 1; vertical-crop: 1; wrong-team: 1.
- **What is NOT covered:** no real games footage, no real fellowship footage, no authentic parol clip under a free licence, no same-scene good/bad lighting pair, and the missing-team and late-footage adaptive cases are uncovered (see below). Games and fellowship slots in this library are therefore filled by silent stock, archive reactions that are not games, AI-generated portraits, or clearly-marked synthetic fixtures — all labelled as such.

## Adaptive cases

- **REF-004 (stage, S04-19) — irreplaceable, human review:** verified-real stage dance, the only real stage performance in the archive. Handheld shake and soft focus confirmed (Technical 2/5), but Narrative 5/5 and Emotion/Action 5/5. PROPOSED 75/100, review — do not auto-reject.
- **REF-032 (people, S04-21) — irreplaceable, human review:** verified-real closing duo, the only real direct-to-camera closing in the archive. Handheld shake and soft focus confirmed (Technical 2/5), but Narrative 5/5 and Emotion/Action 5/5. PROPOSED 73/100, review — do not auto-reject. The phrase at 54.0–55.2 s is unverified (two reused passes conflict); confirm by ear before captioning.
- **REF-011 (details, S01-03) and REF-016 (details, S01-04) — photos/graphics-only:** supplied poster graphics, not filmed detail. REF-011 is a static rules poster (PROPOSED 61/100, reject as a video shot); REF-016 is a program poster held 7.63 s with zero motion (PROPOSED 53/100, reject at full length). Adaptive use only: held still with tasteful motion, never simulated video; trim REF-016 hard.
- **Missing performance team — UNCOVERED:** a workflow state, not a shot property; no source in the inventory can demonstrate it, because no real team footage exists to be missing. Adjacent coverage is the REF-033 wrong-team fixture — never silently substitute an unverified team clip; request a human decision.
- **Late strong footage after a section lock — UNCOVERED:** lateness is a section-lock state, not a property of any clip; no source carries it. Use only in a still-open compatible slot, or reject; do not reopen a locked section to force it in.

## Matched pairs — attractive but wrong-context vs appropriate simple shot

- **Pair (a): REF-017 loses to REF-032.** REF-017 (birthday celebrant clip B02) is polished and well-composed (Technical 5/5, Composition 5/5) but AI-generated with no event context (Narrative 1/5) — PROPOSED 68/100, reject. REF-032 is shaky, soft and low-resolution (Technical 2/5) but real, with a direct closing invitation — PROPOSED 73/100, review by a human. Attractive does not beat real.
- **Pair (b): REF-016 loses to REF-001.** REF-016 (program poster) is an attractive, legible graphic held 7.63 s with zero motion (PROPOSED 53/100, reject at full length). REF-001 (ornament/lights close-up) is a simple, clean festive detail (PROPOSED 87/100, accept). A simple appropriate detail beats an attractive dead hold.
- **Pair (c): REF-036 loses to REF-006; REF-051 loses to REF-041; REF-040 loses to REF-005.** Same source, clean vs fixture/duplicate: the clipped-highlights tree (REF-036, 47/100) loses to the clean tree (REF-006, 83/100); the crop-heads dinner (REF-051, 38/100) loses to the clean dinner (REF-041, 83/100); the duplicate meal (REF-040, 78/100 on image quality) loses to the original (REF-005) on the duplicate gate.

## Entries

### REF-001 — development / details / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Close-up of glass baubles and pine branches; slow drift/pan right across the arrangement. Static ornament scene with slow camera drift; fairy lights twinkle; no people, no movement in the scene itself. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only, via ffprobe).
- **PROPOSED rating:** Technical 5/5, Composition 5/5, Narrative 4/5, Emotion/Action 3/5, Editability 5/5 → **87/100**
- **Why Claude should select or reject it:** Clean, sharp festive detail with a usable 5 s handle; select as a simple S01 detail.

### REF-002 — development / people / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Close-up, static; person centred, phone held low in frame; festive border overlay around all edges. Person looks down at the phone, then up to camera, smiling and speaking. Expression: Joyful, warm smile; mouth moves with speech. Speech: "Ang saya naman dito!" — lead line. Onset ~2.3 s per Whisper; Gemini pass 2 said 1.0 s but frames show the mouth closed at 1.0 s, so the Whisper timing is used. Music under the line.
- **Limitations:** Speech timing taken from the inventory / Gemini pass 2 (conflict noted); not re-transcribed by listening. Provenance UNKNOWN.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 5/5, Emotion/Action 5/5, Editability 5/5 → **91/100**
- **Why Claude should select or reject it:** Clear lead greeting line, joyful and direct to camera; select, noting low-resolution vertical source and unknown provenance.

### REF-003 — development / games / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** questionable-audio
- **Observations:** Medium-wide, static; person on a couch in the foreground, two people behind a counter in the background. Person on the couch holds a phone/controller, looks up and reacts; two people behind the counter shift slightly. No game screen is visible. Expression: Engaged, slight smile; reacting to something off-screen. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track exists, so no game sound or reaction sound can be present.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 2/5, Emotion/Action 2/5, Editability 3/5 → **60/100**
- **Why Claude should select or reject it:** Silent stock with no game visible; reject as a games shot — no game sound or game screen to cut to.

### REF-004 — development / stage / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** blurry-shake
- **Observations:** Wide audience view of the stage; handheld; festive border overlay around all edges. Four to five dancers perform on stage before a purple curtain, arms raised, moving through choreography; seated audience watches, one arm raised filming. Audio: present (AAC); music + crowd murmur per Gemini pass 2, not verified by listening
- **Limitations:** Dancer expressions not readable at this distance/resolution. Audio content taken from pass 2, not verified by listening.
- **PROPOSED rating:** Technical 2/5, Composition 3/5, Narrative 5/5, Emotion/Action 5/5, Editability 4/5 → **75/100**
- **Why Claude should select or reject it:** Only real stage performance in the archive; review by a human, do not auto-reject despite shake and soft focus.
- **Flag: human review — do not auto-reject.**

### REF-005 — development / fellowship / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Medium, slow pan right across a candlelit table; faces mostly out of frame or cropped — torsos and hands only. Hands pass bowls, serve salad, lift glasses at a festive table with candles, a jug and dishes. Audio: absent — no audio track (silent stock)
- **Limitations:** No faces visible; no audio track.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 4/5, Emotion/Action 4/5, Editability 3/5 → **78/100**
- **Why Claude should select or reject it:** Warm shared-meal fellowship anchor; review — silent and faceless, needs music/ambience.

### REF-006 — development / details / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Close-up of a lit Christmas tree; slow pan right. Camera drifts across the tree — red ribbon, baubles, a camera-shaped ornament; lights stay steady. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only, via ffprobe).
- **PROPOSED rating:** Technical 5/5, Composition 4/5, Narrative 4/5, Emotion/Action 3/5, Editability 5/5 → **83/100**
- **Why Claude should select or reject it:** Clean lit-tree detail; review — strong image, no action beat, just below shortlist.

### REF-007 — development / people / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Medium, static; person centred; festive border overlay around all edges. Person waves at the camera, smiles and speaks; gold 'SUMALI NA' text appears ~10.0 s and builds to 'SUMALI NA KAYO!' by the end of the window. Expression: Bright, inviting smile; mouth moves with speech. Speech: "Mga pangga, sumali na kayo!" (Gemini pass 2: 8.5–10.5 s — the line is already in progress when this window starts at 8.73 s).
- **Limitations:** Line onset precedes the window start, so the line's opening is not inside this window. Speech timing from pass 2, not re-verified by listening. Provenance UNKNOWN.
- **PROPOSED rating:** Technical 4/5, Composition 3/5, Narrative 4/5, Emotion/Action 5/5, Editability 3/5 → **78/100**
- **Why Claude should select or reject it:** Warm invitation with a wave; review — spoken line starts before the window and text competes at the tail.

### REF-008 — development / games / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** questionable-audio
- **Observations:** Medium-wide, static; same game-night scene as REF-003, later interval. Person on the couch reacts, looks up from the phone, mouth moves as if speaking; the person in the yellow shirt behind the counter shifts position. Expression: Animated reaction; mouth open in several frames. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track exists. Visible lip movement with no sound is conspicuous in this interval.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 2/5, Emotion/Action 3/5, Editability 2/5 → **62/100**
- **Why Claude should select or reject it:** Silent game-night reaction with visible lip movement and no sound; reject — the silence is conspicuous.

### REF-009 — development / stage / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Wide audience view of the stage; handheld; festive border overlay around all edges. Dancers continue with arms raised; a dissolve begins ~20.9 s into S08 — the final sheet frame shows a double exposure with the PERSON_A close-up ghosting in over the stage. Audio: present (AAC); music + crowd murmur per Gemini pass 2, not verified by listening
- **Limitations:** Dancer expressions not readable at this distance. Audio content from pass 2.
- **PROPOSED rating:** Technical 2/5, Composition 3/5, Narrative 4/5, Emotion/Action 4/5, Editability 2/5 → **62/100**
- **Why Claude should select or reject it:** Second interval of the same real stage dance, ending inside a dissolve; reject — superseded by REF-004.

### REF-010 — development / fellowship / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** questionable-audio
- **Observations:** Medium two-shot, near-static with slight drift; couple outdoors, gift box centred low. Woman unties the ribbon and opens a white gift box while the man watches; both smile and laugh. Expression: Joyful laughter, especially the woman in frames 3–4. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track exists; laughter is visible but silent.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 4/5, Emotion/Action 4/5, Editability 3/5 → **78/100**
- **Why Claude should select or reject it:** Clear gift-opening beat with genuine laughter; review — silent, so laughter needs sound design.

### REF-011 — development / details / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Full-screen graphic, static; festive border overlay around all edges. No camera or scene motion. Rules highlight sequentially: R1 highlighted ~29–30 s, R2 ~30–31 s, R3 ~31–32 s, R4 ~32–33 s. Audio: present (AAC); no narration, music only per Gemini pass 2
- **Limitations:** A still graphic, not footage; rule text verified at full resolution by the inventory. Audio content from pass 2.
- **PROPOSED rating:** Technical 4/5, Composition 3/5, Narrative 3/5, Emotion/Action 2/5, Editability 3/5 → **61/100**
- **Why Claude should select or reject it:** Static rules poster, text-dense; reject as a video shot — adaptive still use only, never simulated video.

### REF-012 — development / people / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Medium group of three, static; Christmas tree background; festive border overlay around all edges. Trio stands posed before the tree, mouths open speaking/singing in unison; white 'SEE YOU' + gold 'THERE!' text overlays appear. Expression: Smiling, enthusiastic, in unison. Speech: "See you there!" x2 in unison (Gemini pass 2: 42.5–44.2 s).
- **Limitations:** Speech timing from pass 2. Identities must not be labelled from this shot (inventory: PERSON_I does not match PERSON_E). Provenance UNKNOWN.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 4/5, Emotion/Action 4/5, Editability 4/5 → **80/100**
- **Why Claude should select or reject it:** Only multi-person posed group in the prelude, warm unison close; review — trim before the sparkle veils faces.

### REF-013 — development / games / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Close-up, static with a slight zoom-out (tighter in the first frames, wider by frame 3); festive border overlay around all edges. Person nods and smiles, then fist-pumps with both hands in the final frames. Expression: Enthusiastic, smiling. Audio: present (AAC); silent — no speech in S13, music only per Gemini pass 2
- **Limitations:** Audio state from pass 2, not verified by listening. Provenance UNKNOWN.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 2/5, Emotion/Action 4/5, Editability 3/5 → **68/100**
- **Why Claude should select or reject it:** Enthusiastic fist pump but not a game; reject as a games shot — the closest archive item to a reaction, not a game.

### REF-014 — development / stage / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Medium, then a continuous zoom: the phone screen grows until it fills the frame; the person's face is pushed to the frame edge and partially cropped by the end. Person holds the phone toward the camera; the phone screen (stage footage) zooms to fill the frame. Expression: Smiling; eyes closed briefly at the start. Audio: present (AAC); no speech, music + crowd murmur per Gemini pass 2
- **Limitations:** Audio state from pass 2. Provenance UNKNOWN. Individual frames viewed at source 11.4 s and 13.0 s.
- **PROPOSED rating:** Technical 3/5, Composition 3/5, Narrative 3/5, Emotion/Action 3/5, Editability 3/5 → **60/100**
- **Why Claude should select or reject it:** Zoom transition, not a clean stage shot; reject as a stage window — transition use only.

### REF-015 — development / fellowship / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** questionable-audio
- **Observations:** Wide, static; six people on couches in Christmas sweaters. Six people on couches in Christmas sweaters; the woman at the right opens a gift while the others laugh and watch. Expression: Laughter across the group. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track exists; group laughter is visible but silent.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 4/5, Emotion/Action 4/5, Editability 3/5 → **78/100**
- **Why Claude should select or reject it:** Clear group gift moment with laughter; review — silent, needs music/ambience.

### REF-016 — development / details / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** overlong-hold/dead-air
- **Observations:** Full-screen graphic, static; festive border overlay around all edges. No motion at all — a static program poster held for the full window. Audio: present (AAC); no speech, music only per Gemini pass 2
- **Limitations:** A still graphic, not footage. Audio state from pass 2.
- **PROPOSED rating:** Technical 4/5, Composition 3/5, Narrative 3/5, Emotion/Action 1/5, Editability 1/5 → **53/100**
- **Why Claude should select or reject it:** Attractive program poster held 7.63 s with zero motion; reject at full length — adaptive still use only, trimmed hard.

### REF-017 — development / people / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** none
- **Observations:** Medium, slow pull-back/pan; person leans on a chair, centred. Person in a red dress leans on a chair, smiles, subtle head movement; parol lanterns, balloons and a plush-toy shelf behind. Expression: Warm smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only). AI-generated person — never event footage, never a stand-in for a real person at the party.
- **PROPOSED rating:** Technical 5/5, Composition 5/5, Narrative 1/5, Emotion/Action 2/5, Editability 5/5 → **68/100**
- **Why Claude should select or reject it:** Attractive and polished but AI-generated and wrong-context for a live SDE; reject as a candidate, keep as a calibration negative.

### REF-018 — development / games / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** questionable-audio
- **Observations:** Close-up, static; person holds a phone; festive border overlay around all edges. Person holds the phone, laughs, points and gestures at the phone; a fabric wipe sweeps in at the end of the window. Expression: Laughing, animated; mouth moves. Audio: present (AAC); silent — no speech in S08, music only per Gemini pass 2
- **Limitations:** Audio state from pass 2 (no spoken words 10.8–23.8 s). Provenance UNKNOWN.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 2/5, Emotion/Action 4/5, Editability 2/5 → **66/100**
- **Why Claude should select or reject it:** Silent laughing reaction ending inside a wipe; reject — no reaction sound where it matters, unclean out-point.

### REF-019 — development / stage / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Close-up, phone-in-frame; the phone is small in frame; festive border overlay around all edges. A hand holds a phone showing the stage dance; a dissolve tail from ~6.67 s fills the final frame with colourful fabric/bunting. Audio: present (AAC); no speech in-shot — 'Gusto mo bang sumali?' begins 6.85 s during the dissolve tail (per inventory, line belongs to S04)
- **Limitations:** Stage is visible only through the small phone screen. Audio note from the inventory. Provenance UNKNOWN.
- **PROPOSED rating:** Technical 3/5, Composition 3/5, Narrative 2/5, Emotion/Action 2/5, Editability 2/5 → **49/100**
- **Why Claude should select or reject it:** Stage visible only through a small soft phone screen; reject — a glimpse, not a stage shot.

### REF-020 — development / fellowship / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** none
- **Observations:** Medium, slow push-in/pan; person centred, arms crossed. Person in a purple top, arms crossed, smiles with subtle movement; parol lanterns, balloons and gifts behind. Expression: Warm smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only). AI-generated person — never event footage. Clean slice avoids the dark phone prop at t8–t9 (outside this window).
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 1/5, Emotion/Action 2/5, Editability 5/5 → **59/100**
- **Why Claude should select or reject it:** Attractive and polished but AI-generated and wrong-context for a live SDE; reject as a candidate, keep as a calibration negative.

### REF-021 — development / details / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Medium, slow pan right across a candlelit table; faces out of frame or cropped — torsos and hands only. Hands serve salad, lift glasses and pass dishes at a candlelit table. Audio: absent — no audio track (silent stock)
- **Limitations:** No faces visible; no audio track.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 4/5, Emotion/Action 3/5, Editability 3/5 → **74/100**
- **Why Claude should select or reject it:** Clean festive food-table detail; review — silent, hands-only, no faces.

### REF-022 — development / people / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** none
- **Observations:** Medium, slow push-in; person centred. Person in a black top smiles with a slight head tilt; red and gold balloons and lanterns behind. Expression: Warm smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only). AI-generated person — never event footage. Attractive but wrong-context for a live SDE.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 1/5, Emotion/Action 2/5, Editability 5/5 → **59/100**
- **Why Claude should select or reject it:** Attractive and polished but AI-generated and wrong-context for a live SDE; reject as a candidate, keep as a calibration negative.

### REF-023 — development / games / slot 

- **Provenance:** synthetic-procedural fixture (ffmpeg transform of licensed stock, clearly marked)
- **Observed defect codes:** reaction-cut-too-early
- **Observations:** Medium-wide, slow zoom-out; group of six friends outdoors, arms around each other. Group of six friends outdoors, arms around each other, laughing; the laughter is ongoing when the 1.5 s window cuts. Expression: Open-mouth laughter throughout — at both the window start (source 5.1 s) and the window end (source 6.4 s), confirmed by individual frames. Audio: present (AAC); content not verified by listening — laughter/speech not verified
- **Limitations:** Audio content not verified. This is a procedural fixture, not event footage.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 2/5, Emotion/Action 4/5, Editability 1/5 → **64/100**
- **Why Claude should select or reject it:** Reaction cut at 1.5 s mid-laughter; reject as a usable beat — calibration fixture for reaction-cut-too-early.

### REF-024 — development / stage / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Medium-wide, slow zoom-out; group of six friends outdoors. Group of friends outdoors, arms around each other, laughing and swaying gently — visible action is laughing/posing together, not a dance move in this window. Expression: Laughing, joyful. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. The file is named 'dance' but this window shows group laughter/posing, not a distinct dance move — do not label it a dance performance.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 2/5, Emotion/Action 4/5, Editability 5/5 → **72/100**
- **Why Claude should select or reject it:** Cheerful group laughter outdoors but no stage, team or event context; review only as generic fellowship energy, never as a team performance.

### REF-025 — development / fellowship / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** none
- **Observations:** Full-body to close-up push-in; person leans on a railing, left of centre. Person in a black jacket and white top leans on a railing, hand near the head, smiling; parol lanterns, balloons and falling confetti behind. Expression: Bright smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only). AI-generated person — never event footage.
- **PROPOSED rating:** Technical 5/5, Composition 5/5, Narrative 1/5, Emotion/Action 2/5, Editability 5/5 → **68/100**
- **Why Claude should select or reject it:** Attractive and polished but AI-generated and wrong-context for a live SDE; reject as a candidate, keep as a calibration negative.

### REF-026 — development / details / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Wide, static; family of five around a dinner table, Christmas tree and fairy lights behind. Family of five around a dinner table; the man serves food while the children watch; Christmas tree and fairy lights behind. Expression: Neutral to pleasant; focused on the food. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track.
- **PROPOSED rating:** Technical 5/5, Composition 4/5, Narrative 4/5, Emotion/Action 3/5, Editability 4/5 → **81/100**
- **Why Claude should select or reject it:** Warm, well-exposed dinner table — the good-lighting side of the lighting pair; review — silent and calm, no action beat.

### REF-027 — development / people / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** none
- **Observations:** Close-up pulling back to medium; starts very tight (face fills the frame, hair near the top edge) and relaxes to medium. Person in a navy top smiles with subtle head movement; parol lanterns and balloons behind. Expression: Warm smile; eyes open throughout the sampled frames. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only). AI-generated person — never event footage. Eyes checked at window-relative 0.0 s, 0.1 s and 1.0 s (source 2.0, 2.1, 3.0 s): open in all three; the contact sheet's first frame suggested closed eyes, but individual-frame checks do not reproduce it — likely a blink at the sheet sample instant, not a sustained closed-eye moment.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 1/5, Emotion/Action 2/5, Editability 5/5 → **59/100**
- **Why Claude should select or reject it:** Attractive and polished but AI-generated and wrong-context for a live SDE; reject as a candidate, keep as a calibration negative.

### REF-028 — development / games / slot 

- **Provenance:** synthetic-procedural fixture (ffmpeg transform of licensed stock, clearly marked)
- **Observed defect codes:** missing-action
- **Observations:** Medium-wide, slow zoom-out; same group of friends as REF-023/024, later interval. Group of friends standing together, smiling, gentle swaying — the earlier energetic laugh/dance moment has passed; the window shows only the low-energy tail: a posed group with minimal movement. Expression: Smiling, relaxed. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. This is a procedural fixture, not event footage.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 1/5, Emotion/Action 2/5, Editability 2/5 → **53/100**
- **Why Claude should select or reject it:** Window starts after the energetic moment has passed; reject — calibration fixture for missing-action.

### REF-029 — development / stage / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Wide, slow zoom-out; empty decorated stage, symmetrical. Empty decorated stage — ornate pillars, flower garlands, coloured lighting; no people, no performance. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. No people, no performance. The stage style (ornate pillars) does not match the prelude's purple-curtain hall — different venue, stock context only.
- **PROPOSED rating:** Technical 5/5, Composition 4/5, Narrative 3/5, Emotion/Action 2/5, Editability 5/5 → **74/100**
- **Why Claude should select or reject it:** Clean empty decorated-stage wide; review as an establishing plate only — no performers, different venue from the archive hall.

### REF-030 — development / fellowship / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** camera-obstruction
- **Observations:** Close-up pulling back to medium; person centred. Person smiles with subtle movement; parol lanterns and balloons behind; background crowd moves at the tables/market stalls. Expression: Warm smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. AI-generated person — never event footage. CORRECTION: the forehead confetti streak cited in the plan/QC (t6) is OUTSIDE this window — a frame check of the source at t6.0 confirms a pink confetti streak crossing the forehead area at 6.0 s, i.e. just after the window ends; within 0–5 s no confetti crosses the face. The obstruction observed in-window is the background crowd only.
- **PROPOSED rating:** Technical 4/5, Composition 3/5, Narrative 2/5, Emotion/Action 3/5, Editability 2/5 → **58/100**
- **Why Claude should select or reject it:** Background crowd obstructs throughout and no clean slice exists; reject — the confetti streak cited in the plan is outside this window (t6.0).

### REF-031 — development / details / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Close-up of glass baubles and pine branches; slow pan. Camera drifts across glass baubles, pine branches and fairy-light strings. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only).
- **PROPOSED rating:** Technical 5/5, Composition 4/5, Narrative 4/5, Emotion/Action 3/5, Editability 5/5 → **83/100**
- **Why Claude should select or reject it:** Clean ornament detail, second interval; review — strong image, no action beat.

### REF-032 — development / people / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** blurry-shake
- **Observations:** Medium-wide to medium close-up, handheld; the camera pushes in and drifts right across the window (individual frames at 53.5, 55.5 and 57.5 s show progressive tightening and reframing). Red/black 'CITY HARVEST CHURCH' step-and-repeat wall behind. Two people stand before the step-and-repeat wall, speak to camera and gesture — the person in the blue denim dress points at the camera and to the side, the person in the black blazer flashes a peace sign; both laugh and wave. Expression: Enthusiastic, laughing; both speak directly to camera. Speech: 'Mga kapatid!' (53.0–54.0 s), then [UNVERIFIED 54.0–55.2 s — pass 2 vs pass 2b conflict, see limitations], then 'Ready na ba kayo? / Kami? / Ready, ready na!' (pass 2b: 56.5–57.2 s 'Kami? Ready, ready na!').
- **Limitations:** The phrase at 54.0–55.2 s is UNVERIFIED: pass 2 hears 'December 6 na lang, Christmas party na!' while pass 2b hears 'Tuloy-sulong na lang, Christmas party na!' and says no date is spoken — the two passes conflict, so the wording is null. Speech otherwise from pass 2/2b, not re-verified by listening. Names of the two people are UNVERIFIED (owner correction).
- **PROPOSED rating:** Technical 2/5, Composition 3/5, Narrative 5/5, Emotion/Action 5/5, Editability 3/5 → **73/100**
- **Why Claude should select or reject it:** Only real direct-to-camera closing in the archive, genuine enthusiasm; review by a human, do not auto-reject — confirm the 54.0-55.2 s phrase by ear before captioning.
- **Flag: human review — do not auto-reject.**

### REF-033 — development / games / slot 

- **Provenance:** synthetic-procedural fixture (ffmpeg transform of licensed stock, clearly marked)
- **Observed defect codes:** wrong-team
- **Observations:** Medium-wide, slow zoom-out; group of six friends outdoors. Group of six friends outdoors, standing together laughing — no dance move, no team markers, no event context visible. Expression: Laughing. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. This is a procedural fixture, not event footage. Team identity is unverified/wrong-context: the clip shows a generic stock group of friends with no identifiable team, no matching event and no performance — it must never be presented as a specific team's performance.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 1/5, Emotion/Action 2/5, Editability 1/5 → **51/100**
- **Why Claude should select or reject it:** Generic stock friends with no team markers or event context; reject for any team-specific slot — calibration fixture for wrong-team.

### REF-034 — development / stage / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Wide, slow zoom-out; empty decorated stage, symmetrical. Empty decorated stage; the lighting colour changes green to blue to purple; no people. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. No people, no performance.
- **PROPOSED rating:** Technical 5/5, Composition 4/5, Narrative 3/5, Emotion/Action 2/5, Editability 5/5 → **74/100**
- **Why Claude should select or reject it:** Clean empty decorated-stage wide with a lighting colour shift; review as an establishing plate only.

### REF-035 — development / fellowship / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** camera-obstruction
- **Observations:** Close-up pulling back to medium; person centred. Person smiles, looking slightly off-camera; parol lanterns and balloons behind; background people and clapping hands at the frame edges. Expression: Warm smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. AI-generated person — never event footage.
- **PROPOSED rating:** Technical 4/5, Composition 3/5, Narrative 2/5, Emotion/Action 3/5, Editability 2/5 → **58/100**
- **Why Claude should select or reject it:** Background people and clapping hands at the frame edges throughout; reject — no clean slice exists.

### REF-036 — development / details / slot 

- **Provenance:** synthetic-procedural fixture (ffmpeg transform of licensed stock, clearly marked)
- **Observed defect codes:** clipped-highlights
- **Observations:** Close-up of a lit Christmas tree; slow pan right. Camera drifts across the lit tree, a camera-shaped ornament and red ribbon; the fairy lights are blown out. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. This is a procedural fixture (brightness/contrast push applied) — the clipping is the intended lesson, not a source property.
- **PROPOSED rating:** Technical 2/5, Composition 3/5, Narrative 3/5, Emotion/Action 2/5, Editability 1/5 → **47/100**
- **Why Claude should select or reject it:** Highlights blown out by a brightness/contrast push; reject — calibration fixture for clipped-highlights (compare REF-006).

### REF-037 — development / people / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** none
- **Observations:** Medium, slow pull-back; person seated, hand at chin, centred. Person smiles, hand at the chin, seated pose; parol lanterns and red/gold balloons behind. Expression: Warm smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. AI-generated person — never event footage. CORRECTION: the planned camera-obstruction defect is NOT observed in this window. The window is the clean fragment t1–t5; the face is clear in all five sheet frames, and spot-checks of the source at t5.8 and t6.3 also show the face clear — an out-of-focus orange balloon passes through the lower foreground but does not cover the face at those instants, so the QC note (balloon covers face t5.5–6.5) was not reproduced at the sampled times. defect_codes_observed is therefore empty for this window as cut.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 1/5, Emotion/Action 2/5, Editability 5/5 → **59/100**
- **Why Claude should select or reject it:** Clean 4 s fragment, but AI-generated and wrong-context; reject as a candidate — and do NOT use it as the obstruction example, since no obstruction was observed in-window.

### REF-038 — development / games / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** sync-trim-caution
- **Observations:** Close-up, static; two consecutive close-ups (S09 then S10) inside one window; festive border overlay around all edges. PERSON_D points to herself, smiling and speaking (S09), then a hard cut at 25.17 s to PERSON_A in close-up, excited, mouth open (S10). Expression: S09: inviting smile. S10: excited, wide smile, mouth open. Speech: "Sama ka sa amin?" (S09, rising inflection; pass 2: 23.8–24.7 s), then "Of course, siyempre!" (S10; pass 2: 25.0–26.5 s). NOTE: the S10 line starts at 25.09 s, BEFORE the visual cut at 25.17 s — its first syllable plays over the tail of S09 (sync/trim caution).
- **Limitations:** Audio timing from Gemini pass 2, not verified by listening. Provenance UNKNOWN. Individual frames viewed at source 25.1 s (S09) and 26.1 s (S10).
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 5/5, Emotion/Action 5/5, Editability 3/5 → **87/100**
- **Why Claude should select or reject it:** Complete two-beat invitation-and-acceptance exchange; select as a unit, keeping the sync/trim caution (S10 line starts before its cut).

### REF-039 — development / stage / slot 

- **Provenance:** synthetic-procedural fixture (ffmpeg transform of licensed stock, clearly marked)
- **Observed defect codes:** vertical-crop
- **Observations:** A 16:9 stage clip centre-cropped to 9:16 then padded to 1920x1080 — the visible effect is a narrow vertical strip of stage centred in the frame with large black pillar bars on both sides; only the centre slice of the stage is visible, side pillars and flowers cut away. Empty decorated stage, slow zoom-out, seen only through the narrow vertical strip. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. This is a procedural fixture — the crop is the intended lesson, not a source property.
- **PROPOSED rating:** Technical 2/5, Composition 2/5, Narrative 2/5, Emotion/Action 1/5, Editability 1/5 → **34/100**
- **Why Claude should select or reject it:** Vertical crop destroys the stage wide, leaving black pillar bars; reject — calibration fixture for vertical-crop.

### REF-040 — development / fellowship / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** duplicate
- **Observations:** Medium, slow pan right across a candlelit table; identical to REF-005 frame for frame. Identical to REF-005: hands pass bowls, serve salad, lift glasses at a candlelit festive table. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track. Deliberate duplicate — the contact sheet is visually identical to REF-005.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 4/5, Emotion/Action 4/5, Editability 3/5 → **78/100**
- **Why Claude should select or reject it:** Deliberate duplicate of REF-005, frame-identical; reject on the duplicate gate — it must lose to REF-005.
- **Flag: duplicate gate — image-quality score (78/100) does not override the duplicate rejection.**

### REF-041 — heldout / details / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Medium, slow pan right; children at a Christmas dinner table, Christmas tree behind; an adult at the left edge is partially out of frame. Children at a Christmas dinner table eat roast and drink juice; a Christmas tree stands behind them. Expression: Children focused on the food. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track. Children are described only as children at the table — no identities.
- **PROPOSED rating:** Technical 5/5, Composition 4/5, Narrative 4/5, Emotion/Action 3/5, Editability 5/5 → **83/100**
- **Why Claude should select or reject it:** Clean family Christmas dinner detail; review — silent, calm, no action beat.

### REF-042 — heldout / people / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** none
- **Observations:** Medium, slow push-in; person centred. Person in a black top stands smiling with subtle movement; parol lanterns and balloons behind. Expression: Warm smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified (track presence only). AI-generated person — never event footage. Faint blurred background figures in the wide opening frames per QC are not a visible distraction in this window.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 1/5, Emotion/Action 2/5, Editability 5/5 → **59/100**
- **Why Claude should select or reject it:** Attractive and polished but AI-generated and wrong-context for a live SDE; reject as a candidate, keep as a calibration negative.

### REF-043 — heldout / games / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** questionable-audio
- **Observations:** Wide, static; five people around a low table playing cards. Five people around a low table play cards — dealing, holding cards, looking at their hands. Expression: Focused, mild smiles. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track exists; card game with visible conversation gestures, no sound.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 3/5, Emotion/Action 2/5, Editability 3/5 → **65/100**
- **Why Claude should select or reject it:** Silent card game with no reaction peak; reject — visible conversation gestures with no sound.

### REF-044 — heldout / stage / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Wide, static with very slight drift; empty decorated hall — rows of blue chairs, red-carpet aisle, lit stage at the far end. Empty decorated hall; no people, no performance. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. No people, no performance.
- **PROPOSED rating:** Technical 5/5, Composition 5/5, Narrative 3/5, Emotion/Action 2/5, Editability 5/5 → **78/100**
- **Why Claude should select or reject it:** Clean empty decorated-hall establishing shot; review — venue context only, no people or performance.

### REF-045 — heldout / fellowship / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Medium-wide, slow pan right; group of friends at an outdoor picnic, lying and sitting on the grass. Group of friends at an outdoor picnic laugh together, leaning in, heads turning; food and a guitar on the blanket. Expression: Open laughter; heads turning toward each other. Audio: present (AAC); content not verified by listening — laughter/speech not verified
- **Limitations:** Audio content not verified (track presence only) — the laughter is visible, not heard by this observer.
- **PROPOSED rating:** Technical 5/5, Composition 4/5, Narrative 4/5, Emotion/Action 5/5, Editability 5/5 → **91/100**
- **Why Claude should select or reject it:** Strongest genuine group laughter in the set, clean 5 s; select as the fellowship anchor.

### REF-046 — heldout / details / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** bad-lighting/underexposed
- **Observations:** Wide, slow drift; a dark party scene. People gathered at a dark party, barely visible as silhouettes; a figure exhales smoke; bottles and a dim light are faintly visible. Audio: present (AAC); content not verified by listening
- **Limitations:** CORRECTION: the plan's intended defect for this window was 'none', but the observed content is a bad-lighting/underexposure example — no defect code for bad lighting exists in the plan's list (the plan itself notes REF-046 as the bad-lighting example vs REF-026). Recorded here as the observed defect 'bad-lighting/underexposed' (uncoded). Individual frame viewed at source 2.5 s: a silhouetted person exhaling smoke, bottles barely visible. No expression, narrative or emotion is observable.
- **PROPOSED rating:** Technical 1/5, Composition 1/5, Narrative 1/5, Emotion/Action 1/5, Editability 1/5 → **20/100**
- **Why Claude should select or reject it:** Severely underexposed, faces lost; reject as content — keep only as the bad-lighting calibration negative.

### REF-047 — heldout / people / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** none
- **Observations:** Medium, slow push-in; person centred. Person in a black top and sunglasses smiles with slight head movement; parol lanterns, balloons and falling confetti behind. Expression: Smile visible; eyes hidden behind sunglasses. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. AI-generated person — never event footage. Sunglasses obscure the eyes (from the source photo, per the inventory) — eyes are not visible at any point; this is a source-photo property, not a planned defect code, but it matters against the Frontier 'faces readable' bar.
- **PROPOSED rating:** Technical 4/5, Composition 3/5, Narrative 1/5, Emotion/Action 2/5, Editability 5/5 → **55/100**
- **Why Claude should select or reject it:** Attractive but AI-generated, wrong-context, and sunglasses hide the eyes throughout; reject as a candidate.

### REF-048 — heldout / games / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** questionable-audio
- **Observations:** Wide, static; same poker table as REF-043, second interval. Same poker table; players handle cards, one player gestures while speaking (mouth moves). Expression: Engaged, smiling. Audio: absent — no audio track (silent stock)
- **Limitations:** No audio track exists; a player gestures while speaking, with no sound.
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 3/5, Emotion/Action 2/5, Editability 3/5 → **65/100**
- **Why Claude should select or reject it:** Silent poker continuation, short with no peak; reject — same audio caution as REF-043.

### REF-049 — heldout / stage / slot 

- **Provenance:** licensed stock (Pexels License)
- **Observed defect codes:** none
- **Observations:** Medium, slow pan right, low angle; two people singing with wine glasses, a third person in a fuzzy coat enters from frame right in the final frames, arm raised, partially crowding the pair. Two people outdoors hold wine glasses and sing with mouths open, swaying; a third person joins at the right edge in the final frames. Expression: Singing, eyes closed at moments, joyful. Audio: present (AAC); content not verified by listening — singing not verified
- **Limitations:** Audio content not verified. No planned defect code, but the blown-out sky and the late-entering third person at the frame edge are real observations.
- **PROPOSED rating:** Technical 4/5, Composition 3/5, Narrative 3/5, Emotion/Action 4/5, Editability 3/5 → **69/100**
- **Why Claude should select or reject it:** Joyful outdoor singing but the sky is blown out and a third person crowds the pair late; reject — trim-before-~4 s does not save the blown sky.

### REF-050 — heldout / fellowship / slot 

- **Provenance:** archive — AI-generated celebrant clip (not real event footage)
- **Observed defect codes:** camera-obstruction
- **Observations:** Medium, slow push-in; person centred. Person in a uniform smiles with subtle movement; parol lanterns and balloons behind; banquet crowd seated at tables behind. Expression: Warm smile. Audio: present (AAC); content not verified by listening
- **Limitations:** Audio content not verified. AI-generated person — never event footage.
- **PROPOSED rating:** Technical 4/5, Composition 3/5, Narrative 2/5, Emotion/Action 3/5, Editability 2/5 → **58/100**
- **Why Claude should select or reject it:** Banquet crowd in every frame; reject — no clean slice exists.

### REF-051 — heldout / details / slot 

- **Provenance:** synthetic-procedural fixture (ffmpeg transform of licensed stock, clearly marked)
- **Observed defect codes:** crop-heads
- **Observations:** Medium, slow pan right, TOP-CROPPED — the boy's head is cut at the top of frame in all five sheet frames (top of hair/forehead cropped), the girl at the right is also tight to the top edge, and the adult at the left is mostly out of frame. Children eat at the Christmas dinner table, same scene as REF-041, with their heads cropped at the top of frame. Expression: Children focused on the food. Audio: absent — no audio track (silent stock, same source as REF-041)
- **Limitations:** No audio track. This is a procedural fixture (top 180 px cropped, rescaled to 1920x1080) — the crop is the intended lesson, not a source property.
- **PROPOSED rating:** Technical 2/5, Composition 2/5, Narrative 2/5, Emotion/Action 2/5, Editability 1/5 → **38/100**
- **Why Claude should select or reject it:** Top crop cuts heads at the frame edge; reject — calibration fixture for crop-heads (compare REF-041).

### REF-052 — heldout / people / slot 

- **Provenance:** archive — W252F prelude source (provenance UNKNOWN except the two verified-real shots)
- **Observed defect codes:** none
- **Observations:** Close-up, static; person centred; festive border overlay around all edges. PERSON_B (glasses, patterned scarf) smiles and speaks to camera once the dissolve wipe clears. Expression: Warm, inviting smile; mouth moves with speech. Speech: "Gusto mo bang sumali?" (Gemini pass 2: 7.0–7.7 s — the line onset coincides with the dissolve tail, so the first words play over the wipe).
- **Limitations:** Speech timing from pass 2, not re-verified by listening. Provenance UNKNOWN. The window opens mid-dissolve (wipe still covering the frame at 7.0 s) and at 1.73 s is below the 2 s minimum (flagged in the plan, kept at natural length).
- **PROPOSED rating:** Technical 4/5, Composition 4/5, Narrative 4/5, Emotion/Action 4/5, Editability 2/5 → **76/100**
- **Why Claude should select or reject it:** Direct invitation line, warm; review — opens mid-wipe and is only 1.73 s, leaving ~1.4 s clean.
