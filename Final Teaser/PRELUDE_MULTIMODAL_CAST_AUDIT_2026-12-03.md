# PRELUDE — MULTIMODAL CAST & DIALOGUE AUDIT
## W252F Paskong Pinoy Remix — 60.33s Prelude, 3 Dec 2026

**Status:** READ-ONLY evidence audit. No footage generated, no credits spent, no edit made, nothing published.
**Auditor:** Muse (Gemini multimodal video understanding + faster-whisper + frame-level verification).
**Date of audit:** 3 Dec 2026.

## 0. Source file — verified

| Field | Value |
|---|---|
| File | `Paskong_Pinoy_Remix_PRELUDE_60s_OWNER_UPLOAD_2026-12-03.mp4` |
| Google Drive file ID | `1WKqB4h9nuWOJ4WxHBp4Zpab4NO0SUFTs` |
| Drive link | https://drive.google.com/file/d/1WKqB4h9nuWOJ4WxHBp4Zpab4NO0SUFTs/view |
| SHA-256 | `5b971a4015a762737531d45ee8b6d2300929f1a5701e295040827a1a2b53aea0` |
| Size | 37,314,574 bytes |
| Duration | 60.333333 s (1810 video frames) |
| Video | H.264, 512×910, 30 fps, bt709 |
| Audio | AAC stereo, 48,000 Hz |
| Audio loudness (measured) | Integrated −13.76 LUFS, true peak −0.26 dBTP, LRA 7.5 LU; mean volume −16.2 dB, max −0.3 dB |
| Cross-check | SHA-256, size, duration, resolution and fps match the boss-review record (`PRELUDE_60S_SOURCE_CAST_BOSS_REVIEW_2026-12-03.md` §1) exactly. This is the same file, not a substitute. |
| NOT confused with | Separate 16.533 s teaser (Drive `1Pmjxdeob_oGnlelcF82Ce2Y2BV7yVEp2`) — not used. |

## 0.1 Method (hierarchy of truth)

1. **Pass 1 — visual only, roster unseen.** Gemini 2.5 Flash watched the video with audio ignored; shot boundaries, neutral PERSON_* IDs and descriptions recorded. Then verified independently: 1-fps frame review of all 60 seconds by the auditor, plus frame-difference analysis (mean absolute difference between consecutive frames on a centre crop) to pin cut/dissolve boundaries. Gemini's shot list was corrected where frames contradicted it (notably its S01–S03 split and its PERSON_A screen-time arithmetic).
2. **Pass 2 — audio only.** Three independent transcriptions: faster-whisper `small` with VAD, faster-whisper `small` without VAD, faster-whisper `medium` (int8, CPU) on the two contested segments (36–44 s and 52–60 s); plus two Gemini audio passes (full video, then a focused 52–60 s + onset check). Where models disagreed, the report says so and marks the phrase uncertain rather than picking a winner.
3. **Pass 3 — reconciliation only.** Only after Passes 1–2 were the boss-review roster, `PRODUCTION_SCRIPT_V3.md` and `Final Teaser/README.md` read. No name was assigned from facial appearance; no facial recognition was used anywhere.
4. **Evidence.** Contact sheets are original frames with shot IDs/timestamps burned in (1 fps, all 60 s). Evidence pairs are original full-resolution frames. No faces were published outside the project Drive; the GitHub copy of this report carries neutral descriptions only, no reference portraits.

**Tools/models:** Gemini 2.5 Flash (video understanding, via custom gemini-1 connector File API); faster-whisper 1.2.1 (`small` + `medium`, Systran, CPU int8); ffmpeg/ffprobe (metadata, frames, loudness); Python/PIL (contact sheets). Gemini file `files/asb23k6dbezz`.

**Known limitations.**
- Gemini's first audio pass produced a garbled speaker log (nonsense timestamps such as "0.8s–0.11s"); that section was discarded. Only its line-by-line timings were used, and only where Whisper agreed.
- Gemini's first visual pass mis-split the opening (it reported S01 0.0–0.5 s as PERSON_A; frames show 0.0–1.1 s is the phone) and undercounted PERSON_A's screen time (~4.5 s claimed vs ~10.7 s measured). The timeline below is the frame-verified version.
- Shot boundaries inside dissolves/wipes are midpoints (±0.2 s); hard cuts are frame-accurate (±1 frame). Speech onsets carry ±0.3 s model disagreement (noted per line).
- "Footage type" is stated as UNKNOWN for the framed portrait clips: there is no concrete evidence of AI generation (no visible artefact) and no concrete evidence of real filming either. Only the stage footage and the closing duo are called REAL (handheld shake, natural light, physical locations, real crowds).
- The 54.0–55.2 s closing phrase could not be resolved by any of the three transcription models — it is marked UNINTELLIGIBLE with candidates, not guessed.

## 1. Headline answers (for the owner)

**How many unique visible people?** **11 distinct foreground performers** observed (PERSON_A–I plus CLOSING_PERSON_1 and CLOSING_PERSON_2), with a possible range of **9–11** if two uncertain same-person links were ever proven (PERSON_G = PERSON_C, PERSON_I = PERSON_E — both currently UNVERIFIED, evidence leans separate). Plus uncounted real archival dancers and a seated audience in the stage footage (individuals not identifiable).

**Which people recur?** PERSON_A appears **4 times** (S02, S08, S10, S13 — ~10.7 s, the clear lead). PERSON_E appears **twice** (S11 silent with phone, S14 speaking — ~5.5 s). Everyone else appears once. The archival stage footage recurs across the phone screens (S01/S03/S06) and full-screen (S07).

**What is actually said?** 18 spoken lines (see §3 and `PRELUDE_ACTUAL_DIALOGUE.srt`). Every V3-script line is accounted for in §5 — several are ABSENT (notably the Monica P01 greeting and the P12 "Walang problema" line), and several lines sit at very different times than the V3 script.

**Who appears at the end?** Two women in front of a red/black "CITY HARVEST CHURCH" wall, 53.0–60.33 s. They are **CLOSING_PERSON_1** (left, blue denim dress) and **CLOSING_PERSON_2** (right, black blazer and skirt). **Their names are NOT verified and they are NOT Kath and Cristy** (owner correction, 3 Dec 2026). They speak — this is not a silent ending: 8 spoken phrases including three "See you there!" lines.

**What changed from the old assumptions?** The uploaded prelude is a substantially different cut from the V3 script (58 s, Monica-led). It is the newer 60 s prelude track: no Monica, no P01 greeting, the program poster sits at 45–53 s instead of 09–11 s, the phone screens show stage footage instead of the poster, there is no "PAST CHRISTMAS HIGHLIGHTS" label, the trio's right-hand person does not match the Ate Ana performer, and there is an entirely new real closing segment (53–60 s) that V3 never had. Full comparison in §5.

## 2. Scene timeline

Boundaries are midpoints for dissolves/wipes (±0.2 s) and frame-accurate for hard cuts (±1 frame). Frame = round(seconds × 30). TC is HH:MM:SS:FF at 30 fps. Full per-shot detail (including on-screen text and issues) is in `PRELUDE_SHOT_TIMELINE.csv`.

| Shot | Start–End (s) | Frames | TC start–end | People | What is seen / heard |
|---|---|---|---|---|---|
| S01 | 0.00–1.10 | 0–33 | 00:00:00:00–00:00:01:03 | hand + dancers on phone | Hand holds phone showing stage dance; "Paskong Pinoy REMIX" logo overlay top-left. No speech. |
| S02 | 1.10–4.53 | 33–136 | 00:00:01:03–00:00:04:16 | PERSON_A | Close-up, black tee, slicked-back hair; looks at phone, then speaks. **"Ang saya naman dito!" (~2.3–4.2 s).** |
| S03 | 4.53–7.00 | 136–210 | 00:00:04:16–00:00:07:00 | hand + dancers on phone | Hand holds phone showing stage dance. Dissolve 6.67–7.30 into S04. No speech. |
| S04 | 7.00–8.73 | 210–262 | 00:00:07:00–00:00:08:22 | PERSON_B | Close-up, glasses, patterned scarf, curly hair. **"Gusto mo bang sumali?" (6.85–8.27 s).** |
| S05 | 8.73–11.10 | 262–333 | 00:00:08:22–00:00:11:03 | PERSON_C | Medium, striped top, denim overalls, black choker; waves. Gold/red "SUMALI NA" text ~10.0 s. **"Mga pangga, sumali na kayo!" (8.55–10.79 s).** |
| S06 | 11.10–13.17 | 333–395 | 00:00:11:03–00:00:13:05 | PERSON_C (phone) | TRANSITION: PERSON_C holds phone to camera; phone screen (stage) zooms to full frame. No speech. |
| S07 | 13.17–21.10 | 395–633 | 00:00:13:05–00:00:21:03 | ~4–5 dancers + audience | Full-screen REAL stage dance, audience view, purple curtains. No speech. **No "PAST CHRISTMAS HIGHLIGHTS" label.** Dissolve 20.9–21.9. |
| S08 | 21.10–23.60 | 633–708 | 00:00:21:03–00:00:23:18 | PERSON_A | PERSON_A with phone; pink/red fabric wipe 23.3–23.8 s. No speech. |
| S09 | 23.60–25.17 | 708–755 | 00:00:23:18–00:00:25:05 | PERSON_D | Close-up, light pink top, long dark hair, points to self. **"Sama ka sa amin?" (23.81–24.75 s).** |
| S10 | 25.17–26.93 | 755–808 | 00:00:25:05–00:00:26:28 | PERSON_A | Close-up, excited. **"Of course, siyempre!" (25.09–26.51 s).** |
| S11 | 26.93–29.10 | 808–873 | 00:00:26:28–00:00:29:03 | PERSON_E | PERSON_E holds phone; orange ornament wipe 28.5–29.1 s. No speech. Phone shows STAGE, not poster. |
| S12 | 29.10–33.30 | 873–999 | 00:00:29:03–00:00:33:09 | — (poster) | Contest Rules poster; rules highlight R1→R4 in sequence. No speech. |
| S13 | 33.30–36.33 | 999–1090 | 00:00:33:09–00:00:36:10 | PERSON_A | PERSON_A fist pumps, enthusiastic, silent. No speech. |
| S14 | 36.33–39.67 | 1090–1190 | 00:00:36:10–00:00:39:20 | PERSON_E | Close-up, smiling/waving. **"Kayang kaya!" (~36.8–38.4 s) + "Tara, sali na!" (~38.6–39.6 s) — P12 LINE TO REMOVE.** |
| S15 | 39.67–42.20 | 1190–1266 | 00:00:39:20–00:00:42:06 | PERSON_F | Close-up, beige cardigan over yellow top; "TARA NA!" text. **"Tara na sa Paskong Pinoy Remix!" (~39.6–42.0 s).** |
| S16 | 42.20–45.37 | 1266–1361 | 00:00:42:06–00:00:45:11 | PERSON_G, H, I | Trio, Christmas tree background; "SEE YOU THERE!" text. **"See you there!" ×2 (42.40–43.52, 44.08–44.96 s).** |
| S17 | 45.37–53.00 | 1361–1590 | 00:00:45:11–00:00:53:00 | — (poster) | Program poster full screen (6th Dec 2026, Suntec Rm 606A&B, 1–5 PM, program list). No speech. |
| S18 | 53.00–60.33 | 1590–1810 | 00:00:53:00–00:01:00:10 | CLOSING_PERSON_1 + 2 | REAL two-person footage, "CITY HARVEST CHURCH" wall. 8 spoken phrases (see §3). |

On-screen text verified at full resolution: "Paskong Pinoy REMIX" logo (throughout, top-left); "SUMALI NA" (S05, ~10 s); "TARA NA!" (S15); "SEE YOU / THERE!" (S16); Contest Rules poster (§4); program poster (§4). The festive border frame (poinsettias, parols, lanterns, fans) is present throughout S01–S17 and absent in S18.

## 3. As-spoken transcript (verbatim, reconciled)

Speaker IDs are neutral. "PERSON_*" = the visual ID from §2; "TRIO" = PERSON_G + PERSON_H + PERSON_I in unison. Times are the consensus of Whisper small (VAD + no-VAD) and Whisper medium; Gemini agreed on all lines except where noted. The full SRT is `PRELUDE_ACTUAL_DIALOGUE.srt` (analysis copy only — V6 rule: no running subtitles in the final prelude).

| # | Time (s) | Shot | Speaker | Verbatim line |
|---|---|---|---|---|
| 1 | 2.30–4.20 | S02 | PERSON_A | Ang saya naman dito! |
| 2 | 6.85–8.27 | S04 | PERSON_B | Gusto mo bang sumali? |
| 3 | 8.55–10.79 | S05 | PERSON_C | Mga pangga, sumali na kayo! |
| 4 | 23.81–24.75 | S09 | PERSON_D | Sama ka sa amin? |
| 5 | 25.09–26.51 | S10 | PERSON_A | Of course, siyempre! |
| 6 | 36.80–38.40 | S14 | PERSON_E | Kayang kaya! |
| 7 | 38.60–39.60 | S14 | PERSON_E | Tara, sali na! |
| 8 | 39.60–42.00 | S15 | PERSON_F | Tara na sa Paskong Pinoy Remix! |
| 9 | 42.40–43.52 | S16 | TRIO | See you there! |
| 10 | 44.08–44.96 | S16 | TRIO | See you there! |
| 11 | 53.20–53.92 | S18 | CLOSING_PERSON_1 | Mga kapatid! |
| 12 | 54.04–55.16 | S18 | CLOSING_PERSON_1 | [UNINTELLIGIBLE — see note] Christmas party na! |
| 13 | 55.26–55.88 | S18 | CLOSING_PERSON_1 | Ready na ba kayo? |
| 14 | 56.06–56.24 | S18 | CLOSING_PERSON_2 | Kami? |
| 15 | 56.54–57.10 | S18 | CLOSING_PERSON_2 | Ready, ready na! |
| 16 | 57.26–58.02 | S18 | CLOSING 1+2 | See you there! |
| 17 | 58.26–58.80 | S18 | CLOSING 1+2 | See you there! |
| 18 | 59.02–60.10 | S18 | CLOSING 1+2 | Yes, see you there! |

**Speech-free windows (verified, no words):** 0.00–2.30, 10.79–23.81, 26.51–36.80, 45.0–53.20, 60.10–60.33. Music bed is continuous throughout (no silence ≥0.5 s below −40 dB anywhere).

**Line 12 — UNINTELLIGIBLE, three models disagree.** The phrase at 54.04–55.16 s (before "Christmas party na!") could not be resolved: Whisper small heard "today subang lang", Whisper medium heard "Today si ko nalang", Gemini pass 2 heard "December 6 na lang", Gemini focused pass heard "Tuloy-tuloy na lang" (alternatives "Tuloy-sulong / Tuloy-sunod na lang") and explicitly said no date is spoken. The words are fast, under loud music, with room reverb. **Owner to confirm by ear.** Do not print any version as fact until then. (Context note only: the event is 6 December, so "December 6 na lang" is plausible, but plausibility is not evidence.)

**Line 1 onset.** "Ang" begins ~2.3 s (Whisper no-VAD 2.30, VAD 2.74; consensus ~2.3–2.7). Gemini's 1.0 s claim is rejected: the t=1.0 s frame shows PERSON_A's mouth closed, looking at her phone.

**Line 6/7 split.** "Kayang kaya!" and "Tara, sali na!" are two phrases from the same speaker (PERSON_E) in one shot (S14), not two speakers. Whisper small's no-VAD pass briefly hallucinated a "Mga pangga, sumali na kayo" repeat at 36.78–37.22 overlapping "Kayang kaya" — Whisper medium does not hear it, and two phrases cannot occupy the same audio; treated as a mis-hearing and excluded.

**Line 8/9 boundary.** "Tara, sali na!" ends ~39.6 s and "Tara na sa Paskong Pinoy Remix!" begins ~39.6 s — the dialogue boundary coincides with the hard visual cut at 39.63–39.70 s (S14→S15). This is what makes the P12 removal a clean cut (see §6).

**Line 18.** The final "See you there!" is preceded by "Yes" (Whisper medium word timing "Yes," 59.02–59.24; Gemini agrees). Whisper small heard it as a plain third "See you there!" — the "Yes" is retained as heard by two of three models.

**Audio notes.** Music: upbeat Christmas pop remix instrumental, continuous 0–60.33 s, ducks slightly under speech but never stops; crowd murmur audible under the stage footage (~12–21 s); whoosh/swish SFX on the fabric wipe (~23.5 s) and ornament wipe (~28.8 s). No sung vocals. No dropouts, no clipped syllables, no distortion. True peak −0.26 dBTP (hot but not clipping); integrated −13.76 LUFS. Speech is close-mic, clear, in a quiet indoor room except the closing segment (53–60 s), which has slight room reverb against the wall backdrop. Lip-sync: all on-screen lines are synchronised within normal tolerance; no measurable drift observed (no frame-level A/V offset measurement was possible at 512×910, so this is a visual judgement, not a measured value).

## 4. Poster / graphic text (transcribed from full-resolution frames)

**Contest Rules poster (S12, 29.10–33.30 s) — verified at frame t=31.5:**
Title: "Contest Rules". 1 — "Each team to present a creative fusion of traditional Filipino folk dance and modern pop dance." 2 — "The performance should tell a story of how our Filipino heritage can blend with today's generation while keeping Christ at the center of our celebration." 3 — "Maximum of 5 minutes per group." 4 — "Every member should join!" Rules highlight one at a time (R1 ~29–30 s, R2 ~30–31 s, R3 ~31–32 s, R4 ~32–33 s). Bottom: cartoon dancers illustration.

**Program poster (S17, 45.37–53.00 s) — verified at frame t=47.0:**
"N420F & W252F INVITES YOU TO Paskong Pinoy REMIX — WHERE TRADITION MEETS INNOVATION — 6TH DECEMBER 2026, SUNTEC RM.606A&B | 1PM - 5PM — PROGRAM: Food Fellowship, Praise & Worship, Christmas Carols, Candlelight Service, Gifts / Raffle Draw, Dance Contest." Left side: woman in traditional Filipino dress illustration; bottom: cartoon dancers. This matches the supplied `paskong_pinoy_remix_program.jpeg` as described in V3 §4.

## 5. People ledger (neutral IDs only)

Descriptions are plainly visible features for editorial review. No personal names are assigned from appearance. "Proposed named actor" is the boss review's working assignment (owner-confirmed role mapping in older production files), NOT a video identification — status is PROPOSED until the owner/boss confirms.

| Neutral ID | First seen | Shots | Visible description | Appearances | On-screen time | Proposed named actor (hypothesis) | Identity status |
|---|---|---|---|---|---|---|---|
| PERSON_A | 1.10 s, S02 | S02, S08, S10, S13 | Black t-shirt; slicked-back dark hair; centre frame; broad smile, animated expressions; fist pumps in S13 | 4 | ~10.7 s | Ate Liezel (lead) | PROPOSED — lead by screen time + lines, not face-matched |
| PERSON_B | 7.00 s, S04 | S04 | Glasses; patterned green/purple scarf over white top; curly brown hair; centre frame | 1 | ~1.7 s | Jessa (P03) | PROPOSED — outfit matches V3 P03 description |
| PERSON_C | 8.73 s, S05 | S05, S06 | Striped top, denim overalls, black choker; long dark hair; waves, holds phone to camera | 1 (+transition) | ~3.0 s | Ate Susie (P04/P05) | PROPOSED |
| PERSON_D | 23.60 s, S09 | S09 | Light pink top; long dark hair; points to self | 1 | ~1.6 s | Ate Margie (P09) | PROPOSED |
| PERSON_E | 26.93 s, S11 | S11, S14 | Short bob with blonde highlights; gold/beige sheer patterned jacket over black top; smiles, waves | 2 | ~5.5 s | Ate Ana (P11/P12) | PROPOSED for P11/P12 — see mismatch row 6 |
| PERSON_F | 39.67 s, S15 | S15 | Beige/taupe cardigan over light yellow top; dark hair tied back | 1 | ~2.5 s | Ate Weng / Rowena (P13) | PROPOSED |
| PERSON_G | 42.20 s, S16 | S16 | Red top, black choker; dark hair; left of trio; laughs, looks at PERSON_H | 1 | ~3.2 s | Ate Joy (P14 left) | PROPOSED |
| PERSON_H | 42.20 s, S16 | S16 | Man; glasses; beige Reebok cap; yellow Manchester United Adidas Chevrolet jersey; centre of trio | 1 | ~3.2 s | Kuya Rene (P14 centre, male) | PROPOSED |
| PERSON_I | 42.20 s, S16 | S16 | Green patterned dress; short brown hair; right of trio; laughs | 1 | ~3.2 s | Ate Ana (P14 right, per boss review) | CONTRADICTED — see §6 row 6 |
| CLOSING_PERSON_1 | 53.00 s, S18 | S18 | Blue denim button-down dress, white flat shoes; long brown hair; left; points, gestures, speaks, dances | 1 | ~7.3 s | UNKNOWN | UNVERIFIED — NOT Kath/Cristy (owner correction) |
| CLOSING_PERSON_2 | 53.00 s, S18 | S18 | Black blazer + black skirt, brown loafers; long dark hair; right; peace sign, points, laughs, claps, waves, speaks, dances | 1 | ~7.3 s | UNKNOWN | UNVERIFIED — NOT Kath/Cristy (owner correction) |
| Archival dancers + audience | 0.00 s (phone), 13.17 s (full) | S01, S03, S06, S07 | ~4–5 dancers on stage (purple curtain backdrop), seated audience; individuals not identifiable from wide shots | — | ~13.5 s of stage visibility | Uncredited real performers | NOT COUNTED as named cast |

**Possible same-person links (all UNVERIFIED, evidence leans separate):**
- PERSON_G = PERSON_C? Both wear a black choker. Against: different tops (red vs striped), different setting (group photo-style trio vs solo portrait), different hair styling. Keep separate.
- PERSON_I = PERSON_E? Both have short bobs. Against: different hair colour (brown vs blonde-highlighted), different outfits (green dress vs gold jacket), different settings. Keep separate.
- The unidentified hand holding the phone in S01/S03 is not assigned to any PERSON_* (could be PERSON_A, who holds a phone in S08, or PERSON_C, who holds one in S06 — no evidence either way).

**Footage-type summary.** REAL (concrete evidence): S07 stage footage and S18 closing duo — handheld camera shake, natural indoor lighting, physical locations, real crowds, realistic clothing/movement. UNKNOWN (no concrete evidence either way): all framed portrait clips S02/S04/S05/S08/S09/S10/S11/S13/S14/S15/S16 — no visible AI artefact and no verifiable real-world anchor; do not call them AI or real from style alone. Supplied graphics: S12/S17 posters (exact supplied images per V3 §4).

## 6. Cast mismatch table — old roster vs actual video

"Old" = boss-review working roster (3 Dec 2026) + V3 script (15 Nov 2026). Verdicts: KEEP (video supports the assignment) / WRONG (video contradicts it) / NOT VERIFIED (cannot be proven from the video) / NOT PRESENT (assumed element absent from the video).

| # | Old assumed actor / element | Old slot | Actual video (PERSON_*) | What is heard / seen | Evidence | Verdict |
|---|---|---|---|---|---|---|
| 1 | Ate Liezel — main, P01/P02/P10 | ~1–6 s, ~21–27 s | PERSON_A: S02 (1.10–4.53), S08 (21.10–23.60), S10 (25.17–26.93), S13 (33.30–36.33) | "Ang saya naman dito!" (S02), "Of course, siyempre!" (S10); silent reactions in S08/S13 | Lead by 4 appearances + ~10.7 s; lines match P02/P10 intent | KEEP as working assignment; identity NOT VERIFIED from video |
| 2 | Monica — V3 lead (P01/P02/P10/P12) | V3 00:00–00:47 | No Monica in this cut | P01 greeting "Merry Christmas sa inyo… miss na miss ko na kayo" never spoken; P12 "Walang problema, madali lang 'yan!" never spoken | No speech 0–2.3 s; no matching lines anywhere | NOT PRESENT — V3 lead is gone; prelude is a different cut |
| 3 | Jessa — P03 | ~7–10 s | PERSON_B: S04 (7.00–8.73) | "Gusto mo bang sumali?" (6.85–8.27) | Glasses + scarf match V3 P03 description | KEEP as working assignment; identity NOT VERIFIED |
| 4 | Ate Susie — P04/P05 | ~10–13 s | PERSON_C: S05 (8.73–11.10) + S06 transition | "Mga pangga, sumali na kayo!" (8.55–10.79) | Line + timing match P04 intent | KEEP as working assignment; identity NOT VERIFIED |
| 5 | Archival dancers — P06–P08 | ~14–21 s | Stage footage S07 (13.17–21.10) + phone screens | No speech; crowd murmur; NO "PAST CHRISTMAS HIGHLIGHTS" overlay | Full-res frame t=16.0 shows no label | KEEP footage; overlay NOT PRESENT (V3 required it) |
| 6 | Ate Margie — P09 | ~24–26 s | PERSON_D: S09 (23.60–25.17) | "Sama ka sa amin?" (23.81–24.75) | Resolves V3's open question (alternate wording confirmed as the actual line) | KEEP as working assignment; identity NOT VERIFIED |
| 7 | Ate Ana — P11 phone/rules, P12 line, P14 right | ~28–39 s, ~44–46 s | PERSON_E: S11 (26.93–29.10, phone) + S14 (36.33–39.67, speaking) | P12 line present in S14; phone in S11 shows STAGE footage, not program poster; trio right is PERSON_I, not PERSON_E | S11 phone screen verified at t=12.5 (stage); PERSON_I vs PERSON_E differ in hair colour, outfit, setting (evidence pair E5/E3) | MIXED: P11/P12 KEEP as working assignment; P14-right mapping WRONG (or at best NOT VERIFIED); P11 poster-on-phone WRONG |
| 8 | Ate Weng / Rowena — P13 | ~40–43 s | PERSON_F: S15 (39.67–42.20) | "Tara na sa Paskong Pinoy Remix!" (39.6–42.0) | Line + timing match | KEEP as working assignment; identity NOT VERIFIED. She DOES appear despite earlier removal feedback — boss to confirm KEEP vs CUT |
| 9 | Ate Joy — P14 left | ~44–46 s | PERSON_G: S16 left (42.20–45.37) | "See you there!" (unison) | Trio present at 42.2–45.4, not 44–46 | KEEP as working assignment (timing ~2 s earlier than roster); identity NOT VERIFIED |
| 10 | Kuya Rene — P14 centre (male) | ~44–46 s | PERSON_H: S16 centre (42.20–45.37) | "See you there!" (unison) | Man in yellow Man Utd jersey + cap | KEEP as working assignment (timing ~2 s earlier); identity NOT VERIFIED. Note: boss review writes "Renee" in one row; V3 corrected this to Kuya Rene (male) |
| 11 | Trio — P14 group shot | V3 52–55 s | S16 (42.20–45.37) | "See you there!" ×2 (42.40–43.52, 44.08–44.96) | Two utterances, not one; ~10 s earlier than V3 | KEEP (present, with differences noted) |
| 12 | Closing duo — names UNVERIFIED, NOT Kath/Cristy | ~53–60 s | CLOSING_PERSON_1 + 2: S18 (53.00–60.33) | 8 spoken phrases (see §3); both speak, gesture, dance | Real footage, CITY HARVEST CHURCH wall; names not assigned | KEEP as unnamed — identity OWNER INPUT NEEDED |
| 13 | V3 invitation poster at 09–11 s | V3 00:09–00:11 | No full-screen poster at 09–11 s; program poster appears at 45.37–53.00 instead | Music only at 09–11 s (PERSON_C + phone zoom) | Frames t=9–12 | NOT PRESENT at that position (poster moved to S17) |
| 14 | V3 P05 Susie smile bridge (separate shot) | V3 00:19–00:21 | No separate P05 shot; S06 is a continuous phone-zoom transition (11.10–13.17) | No speech | Frame-difference analysis shows continuous zoom, no cut | NOT PRESENT as a separate shot |
| 15 | V3 end card (temporary mockup, 3 s) | V3 00:55–00:58 | S17 program poster hold 45.37–53.00 (7.6 s) + S18 closing duo 53.00–60.33 | No speech on poster; closing duo speaks | Frames t=45–59 | WRONG as specified — replaced by long poster hold + real closing segment not in V3 |

**Proposed omissions/additions vs the old 8-person list:** No named person from the old list is missing from the video (all eight working assignments have a plausible on-screen counterpart). Additions: the two closing speakers (unnamed) and the uncredited archival dancers/audience. The old list's "8 distinct named actors" count stands as a working hypothesis; the video itself supports **11 distinct foreground performers** (9 PERSON_* + 2 closing), with the PERSON_G/PERSON_I identity links unresolved.

## 7. Specific edit flags

### 7.1 Remove "Kayang kaya, tara sali na!" (P12) — exact cut

- **Line:** "Kayang kaya!" (~36.8–38.4 s) + "Tara, sali na!" (~38.6–39.6 s), spoken by PERSON_E in shot S14.
- **Shot to remove:** **S14 in full, 36.33–39.67 s (frames 1090–1190, 3.33 s).** Do not mute the audio only — PERSON_E's mouth is visibly moving through the whole line, and muting mid-speech would leave an obvious talking mouth (the boss review forbids this).
- **Cut points (both are existing hard cuts):** IN at **36.33 s** (frame 1090, hard cut S13→S14); OUT at **39.67 s** (frame 1190, hard cut S14→S15). No handles need to be created — the boundaries are already clean.
- **Continuity after removal:** S13 (PERSON_A fist pumps, silent, music only) cuts directly to S15 (PERSON_F beginning "Tara na sa Paskong Pinoy Remix!" at ~39.6 s). The next line starts essentially at the cut, so there is no dead air and no missing syllable. The music bed is continuous underneath, so no J/L audio bridge is required (a short 2–3-frame audio crossfade on the music is optional polish).
- **What is lost / kept:** Removing S14 removes PERSON_E's only spoken line, but PERSON_E **remains visible** silently holding the phone in S11 (26.93–29.10 s), so the person is not deleted from the prelude — only the line goes, as requested. Runtime after removal: ~57.0 s.
- **Do not cut:** Do not trim into S13 (PERSON_A's fist pump ends exactly at the 36.33 cut) or into S15 (PERSON_F's first word "Tara" lands at ~39.64, i.e. on the cut itself — cutting later would clip it).

### 7.2 "Ang saya naman dito!" — emotional delivery assessment

- **Line:** "Ang saya naman dito!" (~2.3–4.2 s), PERSON_A in S02. Speaker's mouth fully visible, lip-sync synchronised.
- **Assessment: the current delivery is already joyful, not flat.** Visual: broad smile, bright eyes, animated expression, head lifts from the phone with evident delight (frames t=2–4). Audio (Gemini): energetic and warm, pitch rises on "saya", trailing into a delighted sigh/gasp; moderately fast, expressive pace. Whisper confirms the exact words ("saya", not "sayo" — the small model's "sayo" is a mis-hearing; "saya" = joy fits the context and Gemini's hearing).
- **Implication for the requested "more joyful" re-performance:** there is no flat read to fix. If the director still wants more, the levers are a bigger pitch upswing on "saya" and a held smile after "dito!" — but the current take should be the reference for energy, not replaced as if it were dull. A 3–5 s proof (per the boss request) should be judged against this take, not against the old Monica P02.

### 7.3 Other edit notes

- **"See you there!" ×2 (S16):** the trio says it twice (42.40–43.52 and 44.08–44.96). If the editor wants a single utterance, the second instance (44.08–44.96) can be cut with the poster transition at 45.37 as the out-point — but confirm with the boss first; the repeat reads as deliberate enthusiasm, not an error.
- **Closing phrase 54.0–55.2 s:** do not subtitle or re-voice until the owner confirms the words by ear (see §3, line 12).
- **Program poster hold (S17, 7.6 s):** long for a poster with no speech; if pacing is tightened, this is the natural place to trim — but it is the only place the date/venue/program are readable, so keep at least ~4 s.
- **"PAST CHRISTMAS HIGHLIGHTS" label:** absent from the stage footage although V3 required it. If the label is still wanted, it must be added in post — it is not in the compiled video.
- **Phone screens (S01/S03/S06/S11):** all show stage footage, never the program poster. If the P11 intent (poster on the phone) still stands, that is a re-edit/replacement, not a trim.

## 8. What is known vs tentative — and questions for the owner

**KNOWN (directly seen/heard):** file identity (§0); all 18 shot boundaries and their contents (§2); the full verbatim transcript except line 12's middle phrase (§3); poster texts (§4); the 11-performer count and recurrence pattern (§5); the P12 cut points (§7.1); the closing duo's appearance, actions and dialogue — but not their names; the absence of the V3 P01 greeting, P12 Monica line, 09–11 s poster, "PAST CHRISTMAS HIGHLIGHTS" label, and poster-on-phone.

**TENTATIVE (needs owner/boss confirmation):** every PERSON_* → named-actor mapping (all eight are working hypotheses from older production files, not video identifications); whether PERSON_G = PERSON_C or PERSON_I = PERSON_E (evidence leans separate); whether PERSON_A is Liezel; whether the trio's right-hand person is Ate Ana; the exact words of the 54.0–55.2 s closing phrase; the "Yes" before the final "See you there!" (two of three models); the "Ang" onset (2.3 vs 2.74 s).

**OWNER INPUT NEEDED:**
1. Names of CLOSING_PERSON_1 (left, blue denim dress) and CLOSING_PERSON_2 (right, black blazer) — and confirmation they consented to appear. Do not use Kath/Cristy.
2. Confirm the eight PERSON_* → named-actor mappings (especially PERSON_A = Liezel, PERSON_E = Ate Ana, PERSON_I = Ate Ana in the trio or a different person).
3. Confirm the exact words at 54.0–55.2 s by ear ("December 6 na lang" vs "Tuloy-tuloy na lang" vs other).
4. KEEP vs CUT for Ate Weng / PERSON_F (P13) and for the trio (P14) — both appear in this upload although earlier feedback sought removal.
5. Confirm the P12 removal as specified (whole shot S14, 36.33–39.67 s) and whether PERSON_E should keep any silent presence (she remains in S11).
6. Confirm whether the "PAST CHRISTMAS HIGHLIGHTS" label and the poster-on-phone (P11) are still wanted, since both are absent from this cut.

## 9. Verdicts

### CONFIRMED from video
- File identity (hash, size, 60.333 s, 512×910, 30 fps, AAC 48 kHz) — matches the boss-review record exactly.
- 18 shots (S01–S18) with the boundaries in §2; 11 distinct foreground performers; PERSON_A recurs 4×, PERSON_E 2×.
- The full dialogue list in §3 (except line 12's middle phrase).
- "Kayang kaya, tara sali na!" is present, spoken by PERSON_E in S14 (36.33–39.67 s), and is cleanly removable as a whole shot.
- "Ang saya naman dito!" is present, spoken by PERSON_A in S02 (~2.3–4.2 s), delivered joyfully.
- Ate Weng's line and the original trio ARE in this upload (S15, S16).
- The closing duo speak (8 phrases), are real footage, and are NOT Kath/Cristy.
- The program poster (6 Dec 2026, Suntec Rm 606A&B, 1–5 PM) and Contest Rules poster texts as transcribed in §4.
- Audio is clean: no dropouts, no clipped syllables, no distortion; −13.76 LUFS, −0.26 dBTP.

### CONTRADICTED (old assumptions vs video)
- V3 is not the current cut: Monica is absent; the P01 greeting and P12 Monica line are absent; the 09–11 s poster is absent; the P05 separate shot is absent; the end card is replaced by a 7.6 s poster hold + a real closing segment V3 never had.
- The phone screens show stage footage, not the program poster (V3 P11).
- No "PAST CHRISTMAS HIGHLIGHTS" label on the stage footage (V3 required it).
- The trio's right-hand person (PERSON_I) does not match the Ate Ana performer (PERSON_E) in appearance — the boss review's P14-right = Ana mapping is contradicted on visual evidence.
- Gemini's first-pass S01–S03 split and PERSON_A screen-time figure were wrong (corrected by frames).

### UNCERTAIN
- All eight PERSON_* → named-actor mappings (hypotheses only).
- PERSON_G = PERSON_C and PERSON_I = PERSON_E same-person links.
- The 54.0–55.2 s closing phrase ("December 6 na lang" vs "Tuloy-tuloy na lang" vs other).
- Whether the framed portrait clips are AI-generated or real filmed footage (no concrete evidence either way — stated UNKNOWN, not inferred from style).
- The "Yes" before the final "See you there!" (two of three models).
- Exact "Ang" onset (2.3 vs 2.74 s).

### OWNER INPUT NEEDED
See §8 questions 1–6 (closing names + consent; eight name mappings; 54.0–55.2 s words; KEEP vs CUT for Weng + trio; P12 removal confirmation; label + poster-on-phone decisions).

## 10. Files in this audit

- `PRELUDE_MULTIMODAL_CAST_AUDIT_2026-12-03.md` — this report.
- `PRELUDE_SHOT_TIMELINE.csv` — one row per shot (18 shots), frame-accurate timings, neutral person IDs, actual spoken text, provenance.
- `PRELUDE_ACTUAL_DIALOGUE.srt` — as-spoken dialogue, 18 lines (analysis copy only).
- `PRELUDE_CONTACT_SHEET_1_00-19s.jpg` — 1-fps original frames 0–19 s with shot IDs/timestamps.
- `PRELUDE_CONTACT_SHEET_2_20-39s.jpg` — 1-fps original frames 20–39 s.
- `PRELUDE_CONTACT_SHEET_3_40-59s.jpg` — 1-fps original frames 40–59 s.
- `EVIDENCE_phone_stage.jpg` — t=12.5 s (phone shows stage) vs t=16.0 s (stage, no "PAST HIGHLIGHTS" label).
- `EVIDENCE_p12_line.jpg` — t=36.8 s (PERSON_E, "Kayang kaya") vs t=39.5 s (cut point into PERSON_F).
- `EVIDENCE_trio_closing.jpg` — t=44.5 s (trio) vs t=53.5 s (closing duo).
- `EVIDENCE_posters.jpg` — t=31.5 s (Contest Rules) vs t=47.0 s (program poster).

Working notes (not part of the deliverable set): `handoff.md`, `whisper_transcript.txt`, `whisper_novad.txt`, `gemini_pass1_visual.txt`, `gemini_pass2_audio.txt`, `gemini_pass2b_closing.txt`, `mad_report.txt`, `prior/boss_review.md`, `prior/script_v3.md`, `prior/readme.md`.
