# Paskong Pinoy SDE v2: handoff (post-event, from 6 Dec 2026, 17:20)

Read `CLAUDE_RESUME_HERE.md` first for the job, processes and rules. The owner's brief artifact is "Taking the SDE to v2"
(a private claude.ai artifact, mirrored in this file).

## Starting point

- **Screened master:** `~/SDE/job/out/w252f-sde-2026-12-06_post_awards_recap_170804.mp4` (also
  `~/Desktop/SDE_FINAL_MASTER.mp4`).
  - 4:14.7, owner-approved C2 recording (standard version), QA pass, −15.1 LUFS.
  - **Keep it unchanged.** v2 is a new master.
- **Target bar:** the Birthday "Biyaya Ka" teaser (`November December birthday teaser/BIRTHDAY_MUSIC_VIDEO_V2.md`):
  - a timeline driven by measured audio;
  - lyric lines with **measured word timing plus a karaoke highlight**;
  - reveals on the downbeat;
  - 1080p30 H.264/AAC.
- The watcher is running (single writer) with Gemini re-enabled (150 s deadline). Gemini is allowed again.

## Work items (in order)

1. **5th performance.** Copy Sony C0348–C0371 (14:29–16:00), plus any phone clips from about 15:10–15:35. Use
   `camera_pull_loop.sh`, newest-first batches; watch disk.
   - Identify each performance by the dance name on the stage screen.
   - The name mapping is PRIVATE: it goes in `~/SDE/private/teams.json` (T01–T05, `confirmed: true`) and in tags,
     never in this repo.
   - When all 5 performances are present, switch S04 from the neutral montage to fair team blocks with the 3D team
     cards (`team_T0x.mov`). Card 2 lands on the Budots drop at 79.9 s.
2. **Lyrics.**
   - Line timing for all 29 lines is in `engine/music_maps/c2_iisang_pasko.json` (`lyrics`).
   - Add word timing: a Gemini listen per section, snapped to `beats_s`, then a check by ear on the bridge and finale.
   - Render as a lower third (max 2 lines, title font, gold karaoke fill). Bridge lines use soft fades only. No
     lyrics in the final birit.
   - Burn in at assemble time as an overlay track. ffmpeg here has no fontconfig, so render text with PIL or
     three.js, not `drawtext`.
3. **Colour grade** (owner to pick a look; Warm Pasko Gold is recommended).
   - Normalise iPhone HLG (gentler tone map, saturation trim) and Sony 709 (white balance, shadow denoise).
   - Fit per-camera match LUTs from pairs where both cameras filmed the same moment (e.g. a 15:49 performance).
   - Apply one creative LUT, then grain and vignette. Check skin on a vectorscope.
4. **Unused 3D assets:**
   - closing title at 259.1 s;
   - M03 bursts at 47.4 / 58.0 s (festive shots only);
   - M04 spotlight for the awarding (winner must be verified by the owner);
   - M06 wall at 243.97 s and hero group photo at 249.17 s.
5. **AI extras** (owner to choose; free route first, quote before paid):
   - a parol-lighting opener (three.js);
   - candle and light B-roll under the bridge;
   - RIFE slow-motion on the 235.6 s biggest hit (cloud);
   - selective denoise of the darkest Sony shots (cloud).
   - **Never generate people or events.**
6. **Audio:** −14 LUFS for online and −16 for the projector. Add 2–3 s live-sound lifts on applause and the winner
   reveal; no live sound under the bridge.
7. **Before public posting:**
   - organiser consent;
   - minors' faces;
   - opt-outs;
   - music rights: Suno plan tier (free tier is non-commercial);
   - no "W252F" branding (joint event).
8. **Deliverables:**
   - 16:9 v2 master;
   - 9:16 cut of 60–90 s (frame 0 is the cover);
   - 15 s teaser;
   - thumbnail;
   - credits card (names only with consent).
9. **Archive:** camera originals to Drive (`VIDEOS/SDE_CAMERA_BACKUP`; the upload loop starts after the event) and
   masters to OneDrive (the owner drags in `~/SDE/onedrive_out`).

## Owner decisions pending

- the look;
- permission to copy the remaining Sony clips;
- the lyric style (karaoke or calm);
- which AI extras;
- whether v2 will be posted online;
- whether to purge team names from git history (commit 0418481), which needs a force-push.

## Rules carried over

- Pastor shots are solemn: S05 bridge only.
- No empty-chairs shots.
- No repeats or look-alike neighbours.
- No bokeh or dust in transitions (clean three.js light wash only).
- Never show some teams while others are missing.
- No `rm` with wildcards.
- One watcher only.
- Disk floor 5 GB.

## Update 17:30: performances identified (the owner allows team names in the repo)

Identified from the dance name on the stage screen. The programme order matched exactly.

| Entry | Team | Dance | Footage |
|---|---|---|---|
| 1 | W252F (card "W2") | Sisiwit | **No footage found.** Nothing was filmed 15:04–15:35 on any device. Ask the phone shooters. |
| 2 | Group Hope | Kuratsa Pantomina | 15:35, Drive `2293701f` (219 s) |
| 3 | Group Faith | Itik-Itik | 15:49–15:50, Sony C0368 `5ffdccd1` and C0369 `f0c2ff45` |
| 4 | Group Love | Dayang Dayang | 15:58, Sony C0370 `90d05404` (also the 15:59 Drive clip `c5df169c`) |
| 5 | N420F (card "N4") | Singkil | 16:13 Sony C0371 `29f40328`, and 16:15 Drive `0bc8350e` (second angle) |

- **Fairness:** until Sisiwit footage exists, no team cards go in. Keep the neutral S04 montage, or ask the owner.
  `teams.json` T04 is now "Group Love", confirmed.
- **Candlelight found:** Sony C0350–C0364 (14:48–15:02) hold the REAL candlelight service:
  - candle close-ups, the room holding candles in the dark;
  - the pastor praying over people (C0350 `c47f2bab`, C0351 `a8dc0727`, added to `solemn.json`);
  - a singer and the keyboard player by candlelight.
  - Use these under the S05 bridge in v2. No AI candle B-roll is needed.
  - These clips are not Gemini-analysed (manual windows), so approve them with `section_override=S05`.
- **Drive:** 131 media, all ingested (17:28). All 70 Sony clips from today are in the job.

## Owner decisions (17:23, via artifact comments)

- **Look: Warm Pasko Gold.** Normalise and shot-match first (15:49 Itik-Itik pairs), then the gold look in highlights and midtones, a skin vectorscope check, grain plus vignette, and a projector check.
- **Winner: Dayang Dayang (Group Love)**, verified by the owner. The M04 spotlight and result footage are now allowed. Tag award or winner clips with `winner_reveal=yes,winner_verified=yes,verified_by=owner` once the announcement clip is identified (16:20–16:28 Sony hosts and gifts clips are the likely candidates).
- Still open: Sisiwit footage (or keep the neutral montage), lyric style, AI extras, and whether v2 goes online.

## Owner decisions (17:25, via artifact comments)

- **v2 is for personal viewing only and will NOT be posted publicly.** Consent and music-rights steps are no longer blockers (apply only if it ever goes public). Audio target is −16 LUFS (projector and personal playback).
- **Deliverable: one 16:9 v2 master only.** No 9:16 vertical, teaser or thumbnail.

## Archive (21:27, owner request)

- Today's 70 Sony originals (13.02 GB, list in `~/SDE/.archive_list.txt`) are uploading from the card to Drive `VIDEOS/SDE_CAMERA_BACKUP/Sony_ZV-E10_originals_2026-12-06` (rclone sde-gdrive, 3 transfers, md5 verified by rclone; log `~/SDE/archive_upload.log`). The rate is about 0.28 MB/s (~13 h on this network).
- **Delete ONLY after `rclone check --one-way` passes:**
  - from the card, only today's 70 clips (266 older files stay; never format);
  - from the Mac, the camera copies in `job/originals` and `incoming_camera`.
- The earlier 6 Mbps working-copy uploader was stopped. Its `V1_*_6Mbps` files on Drive are redundant.
- No credits card in v2 (owner); the edit ends on the closing 3D title.

## 21:40: Sisiwit found (owner upload); all 5 performances in

- Drive `VIDEOS/a3b5e96e-…mp4` → media `f98fc617075247f2`: Sisiwit (W252F), 4:23, **only 1024×576**, so ask for the original. It has no creation_time; S04 team blocks follow team order (T01–T05), so placement is still correct.
- Team tags are in the private `tags.csv` for all five teams (team_verified, verified_by owner).
- **S04 is now fair team blocks:** exactly 4 approved shots per team (`review/fair_s04.csv`), and the compile is valid at the **full 4:16** (all sections full).
- **Card text problem:** the pre-rendered `team_T0x.mov` still read W2, Group Hope, Group Faith, **ENTRY 4**, N4. The M11 refresh is needed (owner to confirm text) before any v2 master is final.
- v2 draft 1 is being rendered to `~/Desktop/SDE_V2_DRAFT1.mp4` for review.

- 21:45 owner: **the 1024×576 Sisiwit clip is final, no better source exists.** For v2, upscale it to 1080p (lanczos plus light sharpen, or a cloud AI upscale such as Real-ESRGAN; never invent faces), then grade-match it to the other performances inside the Warm Pasko Gold pass, with grain to unify. It keeps its equal 4 shots in S04.

## 21:50 owner decisions and samples

- **AI extras: all three, with limits** (owner: "you decide").
  - M07 parol opener goes to Muse.
  - Claude does slow-mo on the 3:55.6 hit: free ffmpeg interpolation first, quote RIFE before paying.
  - Claude does selective denoise on 2–3 dark Sony clips, skipped if the grade's shadow denoise is enough.
- **Audio mix (Claude, free ffmpeg):**
  - −16 LUFS;
  - 2–3 s live-sound lifts on applause and the winner reveal;
  - no room sound under the bridge.
- **Lyric style samples:** made with `lyrics/make_samples.py` (PIL text over real footage plus the song; Poppins ExtraBold). They are on the brief page. The owner is choosing 1 karaoke, 2 calm, or 3 word-pop.

- 21:55: **card text confirmed:** W252F · Sisiwit, Group Hope · Kuratsa Pantomina, Group Faith · Itik-Itik, Group Love · Dayang Dayang, N420F · Singkil. It is stored as `card_text` in private `teams.json`. M11 can be re-rendered.

- 22:00: visual samples were made for the owner.
  - `looks/make_looks.py` renders 3 real frames (iPhone HDR via the engine's hdr_filter, Sony stage, Sony candlelight), ungraded and in Warm Pasko Gold, Clean Natural and Film Nostalgia. It includes a per-camera normalisation step (iPhone saturation trim; Sony light denoise and cooler balance). These filter values are the starting point for the v2 grade.
  - Lyric style stills were also made. Both are on the brief page.

- 22:10: **v2 draft 1 is done:** `~/Desktop/SDE_V2_DRAFT1.mp4` (`out/..._214110.mp4`), 4:16.3, all 5 teams, song, QA pass, −15.3 LUFS. The team cards still show the OLD text until M11. Not graded, no lyrics yet.
- Kinetic lyric samples 4–6 (Scattered Collage, Beat Bounce, Stacked Type Wall) were made with `lyrics/make_kinetic.py`. Kinetic styles are for Budots/rap only; the bridge stays a calm fade. A 3D fly-through lyric would need Muse (three.js). The owner is choosing among 1–6, or a mix.

## HOLD (22:15, owner): NO render or assemble of v2 until Muse delivers the AI and 3D animations (M07–M12).

The watcher is stopped. Sample frames and boards are fine, but no section renders or master assembly. When Muse delivers: stage the assets, compile, render, assemble, QA, then owner playback.

- 22:20: **three visual direction boards** (`directions/make_directions.py`, real frames), on the brief page:
  - **A. Parol Cinema:** 2.39:1 letterbox, lyrics in the bar, Warm Pasko Gold, Anton titles with a gold rule.
  - **B. Fiesta Pop:** full frame, punchier gold, split screens, sticker team cards, kinetic lyrics on the Budots and rap.
  - **C. Memory Reel:** tilted photo prints, Film Nostalgia and grain, Georgia Italic time-stamped captions.
  - The owner is choosing. The direction will shape Muse M08–M12 styling, so tell Muse once chosen.

## 22:30 owner: NEW MUSIC for the next-day edit (NDE)

- The owner will commission a new Suno song via ChatGPT. Handoff: `Same Day Edit/NDE_SUNO_CHATGPT_HANDOFF_2026-12-06.md`, built from `MATERIALS_INDEX.md`.
- Target: 4:45–5:15, 105–118 BPM, solemn beat-out bridge for the prayer and candlelight, five equal 8-bar dance blocks with downbeat hits for the cards, winner not named, no fade-out.
- **Everything timing-related waits for the new song:** the C2 song map, Muse cue times (M07 flare, card landings, closing title), lyrics (new words) and the S04 block length.
- When the song arrives: analyse it with `tools/music_analyze.py` and `build_music_map_c2.py` (adapt to a new map), re-map sections, then render. The HOLD for Muse assets still applies.

## Previous owner selection: NDE Option C Take 2 (superseded)

See [NDE C2 Claude handoff](../../NDE_C2_CLAUDE_HANDOFF_2026-12-06.md). This is a NEW song (Suno ID aa44996f-2e2d-4733-8757-98f7d3d093eb), not SDE C2. Creative selection locked. Group Love / Dayang Dayang winner reveal by name supersedes the older 'winner not named' note. Exact dance blocks, pronunciation and drumless bridge require repair; no further spending. Preserve 22:15 HOLD for Muse M07–M12, do not render or assemble until released; no public posting. Authorized local audio file remains outstanding.

## Latest owner selection: NDE Option D Take 2 — Rock Festival

Official NDE soundtrack is D2, replacing NDE C2. See [D2 execution handoff](../../NDE_D2_CLAUDE_HANDOFF_2026-12-06.md). Suno ID a0810116-02de-4e24-8367-14f2f58cbd5b; 297.52s metadata, reported 116 BPM/G major. All prior cue timestamps superseded. Correct team calls and explicit Group Love winner, equalize all five eight-bar blocks, sacred bridge and final belt QC. No additional spending; authorized file pending. Preserve Muse M07–M12 render HOLD, one 16:9 personal-viewing master, no public posting. Screened SDE and draft unchanged.
- 22:35 archive status: **69 of 70 Sony originals are on Drive and checksum-verified** (rclone check: 69 match, 0 differ). **C0386.MP4 is missing:** the uploading Google account (rclone `sde-gdrive`, free 15 GiB) is FULL (storageQuotaExceeded). The owner's 5 TB is a different account. **Do not delete anything from the card or the Mac until C0386 is uploaded and verified.** Options: re-auth rclone with the 5 TB account, or free ~1 GB by deleting the redundant `V1_*_6Mbps` copies (owner OK needed).

## 22:45 owner: NDE creative lock and D2 audio located

- **Visual direction: B. Fiesta Pop.**
  - Full frame, punchier gold grade (Warm Pasko Gold base).
  - Split screens of two angles.
  - Sticker-style team cards.
  - Kinetic type on rock/rap; calm on the prayer.
- **Lyric style: 6, Stacked Type Wall**, mixed with 4/5 where useful. The prayer bridge stays a calm fade.
- **Per-team colours** (taken from each team's costumes; used for that team's cards and its stacked lyrics):

  | Team · Dance | Colour | Hex |
  |---|---|---|
  | W252F · Sisiwit | red | `#C8312B` |
  | Group Hope · Kuratsa Pantomina | blue | `#2F5FB3` |
  | Group Faith · Itik-Itik | yellow | `#F2C230` |
  | Group Love · Dayang Dayang | orange | `#E8762C` |
  | N420F · Singkil | green with gold | `#2E8B57` / `#E7B75A` |

- **D2 audio:** Muse's Drive extract (file ID `1x7wN8dQWaSPkDYYbVvnYnSwBbHWhCVsT`) is downloaded to `~/SDE/private/nde/D2_screenrec_audio.m4a`.
  - sha256 matches `5fe9077c…342693`.
  - AAC 44.1 kHz, about 63 kbps, 302.07 s.
  - The owner says to use it; it is still a screen-recording extract, so it is a quality limit for the final mix.
- **Local analysis** (`~/SDE/private/nde/d2_local.json`):
  - 116.2 BPM, 581 beats.
  - Audio starts at about **3.6 s** in this file (screen-recording lead-in; song length 297.52 s), so all D2 cues need this offset.
  - Quieter stretch around 114–132 s (file time), likely the bridge. Dip around 240 s, likely the breakdown. Decay 282–300 s.
- A Gemini structural and lyric listen (2 models) is running: `~/SDE/private/nde/d2_gemini.json`.

- 22:50 owner: **lyrics take each team's colour too.** Rules:
  - **Dance block:** that team's colour.
  - **Winner reveal:** Group Love orange with gold.
  - **Chorus and final chorus** ("Iba-ibang Landas, Iisang Pamilya"): words cycle through all five team colours (one family).
  - **Intro, verses, worship:** Warm Pasko Gold (gold and white).
  - **Prayer bridge:** soft white and warm gold, calm fade, no team colours.

## 7 Dec 00:05: owner decisions and step 1 done

- Cards: gold M11 over each team's colour weave (approved).
- M12 closing title kept as delivered.
- M10 gets a WINNER label.
- Step 1 (corrected D2 audio) is done; see `NDE_NEXT_SESSION_HANDOFF_2026-12-07.md`.
