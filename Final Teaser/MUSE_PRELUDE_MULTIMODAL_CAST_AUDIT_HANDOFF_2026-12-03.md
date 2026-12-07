# MUSE — VIDEO-FIRST MULTIMODAL CAST & DIALOGUE AUDIT
## W252F Paskong Pinoy Remix — 60.33s Prelude, 3 Dec 2026

**Purpose:** The owner will upload the compiled video directly into your Muse environment for a **fresh multimodal analysis**. Previous assistant and GitHub cast lists may be WRONG. **Treat the actual uploaded MP4 as primary evidence; do not fit it to the old cast map.**

**This is READ-ONLY analysis, NOT a request to regenerate footage, spend Flow credits, modify the video, or publish.**

### Exact video to audit
1. **PRIMARY:** the MP4 just uploaded by the owner **in this Muse conversation/session**. If multiple videos are attached, ask which is the compiled prelude, or match against the known 60.333s MP4 before proceeding.
2. **Fallback only if the user's upload is unavailable:** [Owner's 60.33s prelude on Google Drive](https://drive.google.com/file/d/1WKqB4h9nuWOJ4WxHBp4Zpab4NO0SUFTs/view), file ID `1WKqB4h9nuWOJ4WxHBp4Zpab4NO0SUFTs`. Prior source reports **60.333s, 512×910, 30fps, AAC audio**. Verify characteristics against the ACTUAL uploaded file; don't quietly substitute another clip.
3. **Do NOT confuse** the **separate 16.533s teaser** [here](https://drive.google.com/file/d/1Pmjxdeob_oGnlelcF82Ce2Y2BV7yVEp2/view) with the 60s prelude.

### Hierarchy of truth
**(A)** What can be directly seen/heard in the newly uploaded MP4, including exact frames/audio -> **(B)** embedded file metadata and actual cut positions -> **(C)** actor IDs and owner-approved source provenance in Drive -> **(D)** older GitHub scripts/rosters, for comparison ONLY. If (A) contradicts (D), report the contradiction. **Do NOT relabel footage to make the old script seem accurate**.

Read the prior cast working draft **only after the first pass**:
- [Previous boss-check roster — may contain mistakes](PRELUDE_60S_SOURCE_CAST_BOSS_REVIEW_2026-12-03.md).
- [Historical P-number scripts for context only](PRODUCTION_SCRIPT_V3.md).
- [Current source-of-truth index](README.md).

**Important owner correction: Kath and Cristy are NOT the real-life closing people. Do NOT apply those names to the last two people or treat them as confirmed cast.** Do not guess the correct identities by how they look.

### Pass 1 — independent visual-only timeline (without consulting the roster)

1. Open/play the actual whole video, with audio off for visual pass. Verify real duration, resolution, fps, timestamp offset, file hash when possible.
2. Create timecoded shot/scene boundaries **accurate to a video frame**. Number consecutive unique shots `S01, S02...`; list exact start and end `HH:MM:SS:FF` at real fps, plus seconds. Include every phone shot, poster insert, archive/real footage, generated portrait, montage and final two-person scene.
3. For **each visible human subject**, assign a **neutral local tracking ID `PERSON_A`, `PERSON_B`, ...**, based on observable continuity only (same uninterrupted shot or explicit source provenance). Distinguish real footage from AI-generated character footage only when grounded (manifest or evident artifact); don't assert certainty based just on visual style.
4. Describe plainly visible features useful for editorial review (e.g. clothes, hairstyle, screen position, gestures, expressions, background) WITHOUT assigning a personal name or claiming identity based on facial recognition. A person who appears in two shots can be linked as a *candidate recurring performer* with confidence and evidence, but not named solely from a face match.
5. Give real count of **visible people per scene**, number of onscreen appearances, and **minimum/possible range of distinct performers** if continuity is uncertain. Group extras/archival dancers separately, and never confuse a person appearing twice with two people. Mark each person's on-screen entry/exit.
6. Generate **contact sheets with timestamps/scene IDs** (1–3 samples per shot including first/middle/last when possible), plus separate evidence crops of ambiguous scenes. Preserve original video and avoid publishing extracted faces outside the authorized project Drive.

### Pass 2 — independently listen/transcribe actual audio

7. Listen to **the actual compiled audio**, not old scripts. Provide a **verbatim Tagalog/Taglish transcription with punctuation**, including false starts, repeated words, missed syllables and any actual “Ang saya naman dito!” and **“Kayang kaya, tara sali na!”**. Do NOT silently standardize into the planned script.
8. **Time-align every audible phrase**, and if possible each word, to exact seconds and associated visible shot; record which voice/neutral speaker ID is audible, whether lips are visible, whether the voice is on-screen or off-screen, and any obvious lip-sync drift.
9. Distinguish **live speech**, synthetic/generated voice (if verifiable by source provenance, else unknown), singing, music, atmosphere, and sound effects. If a line is absent, say ABSENT. If unclear, mark **UNINTELLIGIBLE** with exact time and an excerpt of the uncertainty; do not invent words.
10. Identify background music continuity, audio dropouts, abrupt cutoffs, clipped syllables, and suspected distorted peaks. Measure loudness/true peak if tools permit; report measured versus subjective issues separately.

### Pass 3 — reconcile with source provenance, NOT facial identification

11. **Now** read the older GitHub cast documents and the owner's known source file naming/Drive records. Create a **proposed slot mapping** from `PERSON_*` to historical scene `P01...P14` only where supported by actual visual/audio **and** traceable clip/project/source placement. Record a provenance field `owner_confirmed_asset_id`, `file_name`, `scene_pos`, `confidence/evidence`; do not present suggested actor names as confirmed just because they look similar to uploaded reference photos.
12. Keep the **original eight named working assignments** as hypotheses, NOT ground truth: Liezel (main), Jessa, Ate Susie, Ate Margie, Ate Ana (also trio), Ate Weng / Rowena, Ate Joy, Renee. Actor identity must come from owner-confirmed file provenance or owner review. There may be other characters, absent people, scene substitutions, and AI extras.
13. Check all **old roster vs actual video mismatches** in a comparison table: old assumed actor, shot number, real observed `PERSON_*`, what is heard, what evidence verifies or disputes the assignment, **KEEP / WRONG / NOT VERIFIED / NOT PRESENT**. Avoid any definitive name inference based solely on a face.
14. Last filmed closing duo: **must remain `CLOSING_PERSON_1` and `CLOSING_PERSON_2` (not Kath/Cristy)** until owner explicitly supplies names. Record each one's position, outfit and exact dialogue if audible; request owner labels rather than guessing.
15. Review whether **Ate Weng and the original trio** truly appear. Earlier client feedback said remove them but a previous draft appeared to retain their scenes. Distinguish what the owner WANTS from what the MP4 ACTUALLY CONTAINS.
16. Verify whether the historical P11 phone image is on screen, whether the P12 line appears and the precise cut ranges for removing it, whether the lead P02 “Ang saya...” exists and is expressed happily or flatly.

### Deliverable format — evidence that ChatGPT can independently review

**A. `PRELUDE_MULTIMODAL_CAST_AUDIT_YYYY-MM-DD.md`**
- Header: actual file ID/link, file hash, runtime, fps, tool/model and any limitations.
- **Scene timeline table:** `S-ID | start | end | visible people (neutral IDs) | observed actions/background | exact audible transcript | speaker ID | footage type and confidence | old P-number if supported | issues`.
- **People ledger:** `neutral person ID | first seen | subsequent shots | visible description/position | total appearances | source asset provenance | proposed named actor if externally verified | identity status`.
- **Cast mismatch table:** compare against the old 8-person list, include proposed omissions/additions; final duo unconfirmed.
- **Specific edit flags:** where to remove Ana’s “Kayang kaya...”; which person/scene says “Ang saya naman dito!”; visible mouth and suitable transition handles.
- **What is known vs tentative** and questions for owner. State a minimum/possible range rather than an invented exact unique cast count.

**B. `PRELUDE_SHOT_TIMELINE.csv`**
One row per shot, with frame-accurate timings, neutral person IDs, actual spoken text and any source ID/provenance.

**C. `PRELUDE_ACTUAL_DIALOGUE.srt`** (analysis copy only, not final on-screen subtitles)
Timestamped as-spoken dialogue. V6 rule remains **no running subtitles in final edited prelude**.

**D. Original-frame `PRELUDE_CONTACT_SHEET.jpg`** (may split into multiple images)
Meaningful sampled frames with shot IDs and timestamps, no fabricated stills. Separate evidence thumbnails for confusing appearances and identity overlap.

**E. File handoff**
- Upload audit and contact sheets to a suitably named folder under the owner’s [Current Prelude 60s Drive folder](https://drive.google.com/drive/folders/131_zGvA0Tt1kq_Psah8xlvJTf45DFbBn), preserving private actor source media. GitHub contains markdown/CSV/script/citation links and neutral descriptions, not private reference portraits.
- If GitHub writes available, add new audit file under `Final Teaser/` and link it from `Final Teaser/README.md`; **do NOT overwrite the current boss-check roster without owner sign-off**. Otherwise return a complete report here with directly clickable Drive links/IDs so ChatGPT can review it.
- Finish with concise **CONFIRMED from video / CONTRADICTED / UNCERTAIN / OWNER INPUT NEEDED** sections, and answer: "**How many unique visible people, which people recur, what is actually said, who appears at the end, and what changed from our old assumptions?**"

### Safety, permissions, cost
- This is **visual/audio analysis only**. **Do not call Google Flow generation**, don't spend video credits, don't create synthetic actor likeness or voice, don't edit/publish the prelude.
- Use existing authorized Muse/Gemini video-understanding tools if practical. Protect human identities and media access; do not publish private faces in public GitHub or reveal API keys.
- If an exact person-name mapping cannot be proven, leave **UNKNOWN** and ask the owner to match neutral person IDs. **Do not use facial recognition to identify people from photos or video.**

**Final output priority: evidence-backed timeline and roster correction, not an aesthetic opinion or approval of previous ChatGPT guesses.**
