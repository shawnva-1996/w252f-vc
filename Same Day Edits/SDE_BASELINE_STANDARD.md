# SDE / NDE baseline standard (owner-approved 7 Dec 2026)

Every same-day or next-day edit must pass **every line** below before the owner sees it as a candidate master. The
reference cut is the approved Paskong Pinoy NDE v5 ([record](APPROVED_NDE_2026-12-06_RECORD.md)). Where a rule came
from a mistake, [`LESSONS_LEARNED.md`](LESSONS_LEARNED.md) explains it.

## 0. Start from the owner's editing rules (owner, 17 Dec 2026)

- [ ] Before planning or building anything, read `shawnva-1996/shawnlemuel.ai` `content/youtube/EDITING_BRAIN.md`
      (sections A–H) and reuse its checks. The owner: "these are lessons we already learned before in the SHAWNLEMUEL
      source of truth." Its rules apply to every SDE/NDE. Working event-film implementations: `shawnva-1996/gun-reloaded`
      `nde2/`.

## 1. Delivery format

- [ ] One 16:9 master, 1920×1080, 30 fps CFR, H.264 High, yuv420p, BT.709 tags, AAC 48 kHz stereo.
- [ ] **Keyframe every 1 s** (`-g 30`, closed GOP), `+faststart`. Players then recover from any hiccup within a
      second and seek cleanly.
- [ ] Loudness **−16 LUFS integrated** (projector and personal viewing), true peak ≤ −1.5 dBTP. Use −14 LUFS only for
      an online-posting version, and only if the owner asks for one.
- [ ] Duration and frame count match the timeline exactly; audio and video lengths match within 1 frame.
- [ ] A **720p phone copy** (CRF 24, keyframe 1 s) alongside the master, for viewing on mobile data.
- [ ] Delivered where the owner asks (OneDrive or Drive folder), with sizes and hashes **verified on the remote**
      after upload.

## 2. Music

- [ ] Ask the owner **before cutting the song**. The default is the **original song flow, uncut**. The owner
      rejected an edit that cut the song into equal blocks ("you could have kept the original flow") and accepted
      unequal team screen time instead.
- [ ] Measure the song locally (`music_analyze.py`: BPM, beat grid, sections). Treat AI listening (Gemini) as an
      estimate until checked against the beat grid and by ear.
- [ ] Cuts land on measured beats; titles and cards land on downbeats or sung calls.
- [ ] Natural ending: no fade-out if the song resolves by itself.
- [ ] Live-sound lifts (applause, cheering) of 2–3 s use the **natural sound of the shot on screen**, with the music
      ducked under them. No room sound under prayer.

## 3. Story and order

- [ ] Follow the **real event order**: arrival → welcome and registration → worship → the Word, prayer and
      candlelight → performances → winner → gifts and birthdays → celebration → whole-event group photo → closing.
- [ ] Match pictures to lyrics where the song names a moment (escalator, gifts, raised hands, candles, the pastor
      praying, birthdays, the group photo).
- [ ] The pastor appears **only in calm sections** (the prayer bridge), never next to party shots.
- [ ] The hero shot on the emotional peak is the **whole-event group photo**, never a single team's photo.

## 4. Fairness between teams

- [ ] **Never show some teams while others are missing.** If any team has no usable footage, no team cards or team
      blocks at all.
- [ ] Every team gets a card (gold M11 card over its own colour weave) on the downbeat of **its own sung call**.
- [ ] Screen time follows the song. If the song gives teams unequal time, that is acceptable once the owner says so.
      Balance it elsewhere: an all-teams montage (two per frame) under shared choruses and an all-five strip for
      "limang grupo".
- [ ] Team colours are used consistently in cards, stickers and lyrics (W252F red `#C8312B`, Group Hope blue
      `#2F5FB3`, Group Faith yellow `#F2C230`, Group Love orange `#E8762C`, N420F green `#2E8B57` with gold
      `#E7B75A`).
- [ ] The winner is shown **only after the owner verifies it**, with the exact team and dance name and a "WINNER"
      label. Do not fake a live announcement. If no clip shows the actual announcement, say so and use an accurate
      title plus the winners' own footage.

## 5. Picture quality (the v5 gate)

- [ ] **No panning shots.** Every footage shot's median camera motion is ≤ 6 px/frame at 1920 wide, with short
      spikes ≤ 15 (`nde_shot_qc.py report` flags 0). Owner-requested motion (for example the arrival fast-forward) is
      the only exception, and it must be listed as exempt.
- [ ] **No broken frames.** Machine check on the finished master: `block_scan.py` reports 0 groups. Source check
      before render: no shot window has blockiness > 1.30.
- [ ] **No empty-chair or empty-room shots**, no blurry or dark-blur frames, no look-alike neighbours, and no repeat of
      the same moment. Check every replacement shot by eye on a contact sheet.
- [ ] Prefer **camera originals** over event-day working copies for any shot with movement.
- [ ] Grade: per-camera normalisation (iPhone HDR through the engine's `hdrlut`; Sony denoise and cooler balance),
      then one creative look (v5: Warm Pasko Gold with Fiesta Pop punch), light grain and vignette.
- [ ] Low-resolution sources (for example a 1024×576 clip): conservative Lanczos upscale with light sharpening, never
      AI-invented faces.

## 5a. Shot QC, B-roll variety, J-cuts and length (owner, 17 Dec 2026)

Added after the owner reviewed a next-day edit and flagged a headless body at the frame edge, a crop that missed
its subject, a group photo punched in until faces were cut in half, repetitive look-alike shots, and a cut that ran
too long. These rules apply to every SDE and NDE.

- [ ] **QC every shot as it will be framed, before it is used, and never use a bad shot.** Judge the shot after
      crop and scaling, not the source clip. Bad means any of: a half face or a cut-off face at the frame edge; a
      headless body in frame (especially in the foreground); framing that misses the subject (a corner, a wall, the
      ceiling); a group photo that does not show everyone fully; blurry, dark, smeared or obstructed; readable private
      information. An AI check on small stills is acceptable (Gemini, owner-approved for shot QC, 17 Dec); because a
      single AI vote is not stable, a shot passes only with **two independent "good" votes** (two models). The
      engine must refuse to render a timeline that contains a failed shot.
- [ ] **Never punch into a group photo.** Show the whole group with every face fully in frame (fit the photo at full
      height over a darkened blur of itself if the aspect ratio would otherwise crop people). For the finale the owner
      prefers a **slow continuous zoom** from the whole photo to a framing that keeps every face (ease-out into the next
      cut, never cut-in-and-hold), using the shot where everyone is properly posed; all its framings must pass the shot QC.
- [ ] **Classify the B-roll and do not overuse similar shots.** Give every shot a class (arrival, networking,
      audience, speaker, group photo, venue, food/detail, slide, AI insert) and a visual signature. Block: the same
      source moment twice; any source more than twice; two adjacent B-roll shots of the same class and size that also
      look similar (≥ 0.80); and any two shots that look alike (perceptual similarity ≥ 0.90). Use one group photo, not several near-identical ones.
- [ ] **J-cuts by default.** The speaker's voice starts over the previous picture and the cut to the speaker comes
      0.5–1.5 s later, on a beat.
- [ ] **Tight by default: about 3 minutes** for an event SDE/NDE unless the owner asks for longer. If the song must
      be shortened, edit it on bar lines at phrase boundaries (short equal-power crossfades on downbeats), keep the
      intro, one peak and the natural ending, and tell the owner the edit map.

## 5b. Kinetic captions: minimum baseline (owner, 17 Dec 2026)

The owner approved kinetic caption samples as "the minimum baseline kind of captions we should have". For any SDE/NDE
with speech:

- [ ] Built on the approved engine `shawnlemuel.ai/pipeline/doac_kinetic` from the first render, never a simplified
      fade layer (a fade caption layer failed review on 17 Dec).
- [ ] Every word pops on its spoken frame (110% → 100% in ~0.12 s, no fade, no ghosted upcoming words); word starts
      snapped to the waveform.
- [ ] Hierarchy in every phrase: small lead-in, big key word on its own line, serif concept word, caps statement
      lines. 2–3 words per line; the old phrase fades over 0.9 s while the next pops.
- [ ] Phrases sit on the empty side away from faces and alternate positions, so a fading phrase never sits under the
      next one.
- [ ] 3D lives inside the phrase (gold extruded hero word on the key moment, about one every 15–20 s), never as short
      separate pop-ups out of context.
- [ ] Mixing variants into a house style is encouraged (for example C motion and gold 3D + speaker accent colours + B
      shadows + serif concept words); the bullets above are the floor.

## 5c. Clean words, clean captions, real grade (owner, 17 Dec 2026)

- [ ] **No clipped or extra words at any dialogue edit.** Cut points come from the audio, not from ASR word times (they
      run early): a frame counts as silent only when the broadband level and the 3–8 kHz band (s, t, f, sh) are both
      quiet. Then every bite is re-transcribed exactly as cut; the expected first and last words must be the first and
      last words heard, or the cut moves and is re-checked. The render is refused if any bite still fails. (Found:
      "capit", "start", "Anyone?", and a stray "So I have a".)
- [ ] **Captions are proofread in context.** An AI context review of the full caption script flags likely mishearings
      ("stuff" for "staff"), and an owner corrections file is applied to every render ("rent for me" → "rent from
      me"). Product names are checked.
- [ ] **Captions never cover a face, a graphic (name plates, location tags, titles) or text in the picture (slides,
      signs, banners).** Place them around active graphics; after the render, check pixel overlap with the graphics
      layer and run an AI check per phrase for faces and on-screen text, and move any phrase that fails.
- [ ] **Every film gets a real colour grade**: per-camera normalisation, then one shared creative look. Photos and
      phone footage must not look washed out.

## 5d. Fillers out (owner, 17 Dec 2026)

- [ ] Remove fillers in the audio, not only in the captions: "so", "and", "now", "okay", "um", "uh", "right" at every line
      start and end (move the in-point and the film position together so lips stay in sync); a mid-line filler is a split,
      with a picture cut on the join when the speaker is on camera. Keep fillers that carry meaning ("it's okay").

## 6. Graphics, transitions and lyrics

- [ ] **Hard cuts** between scenes. No moving light-wash or streak transitions (the owner rejected them as "an
      artifact moving across the screen"). No bokeh, dust or particles.
- [ ] 3D titles and cards use alpha with a soft dark halo so gold never melts into gold backgrounds.
- [ ] Generated (AI) inserts show **no people**, no baked-in text, and nothing over the prayer bridge.
- [ ] Lyrics: rendered with PIL (ffmpeg here has no fontconfig, so never use `drawtext`). Stacked type wall
      (Poppins ExtraBold) with team colour in team blocks, chorus cycling all five colours, intro/verses/worship in
      gold and white, prayer bridge as a calm centred line fading from soft white to gold.
- [ ] Dark team colours (red, blue, green) get a white keyline plus a dark outer edge; bright colours get a dark edge.
      Check readability on real frames at 1:1.
- [ ] No lyric text while a title, card, winner reveal, the final belt or the closing title owns the frame. Never show
      garbled or wrong sung words (show the correct name on the card instead).

## 7. QA before the owner sees anything

- [ ] `ffmpeg -v error` decode of the master: 0 errors.
- [ ] Frame count, duration, keyframe spacing (max gap 1.0 s) and timestamps (monotonic, no gaps at segment joins).
- [ ] EBU R128 loudness and true peak.
- [ ] `block_scan.py`: 0 groups. `nde_shot_qc.py report`: flagged 0.
- [ ] Contact sheet every 3 s, looked at frame by frame: content, team colours, lyric colours, faces, empty rooms.
- [ ] A short test (about 30 s of the hardest section) goes to the owner before the full master.
- [ ] State plainly what was **not** checked (for example "no ear-check of the join at 2:50").

## 8. Machine and process

- [ ] Before heavy work: memory free ≥ 40%, disk free ≥ the repo reserve (10 GB, prefer 15 GB). If below, tell the
      owner and get an exception before rendering.
- [ ] One heavy job at a time, niced, x264 at ≤ 4 threads, **always under `watchdog.sh`** (it stops the job below 25%
      free memory).
- [ ] Never delete with wildcards; delete exact files only, with a reason, and never the screened master or drafts the
      owner has seen.
- [ ] Commit tools, maps and decisions as you go (no footage, audio, credentials or private links in this public
      repo), and end every session with an updated handoff.
- [ ] No spending without the owner's OK; free and open-source routes first.
