# CLAUDE — TECHNICAL FINISHING / CODE-DRIVEN EDITING HANDOFF
## Current owner-selected 16.53s Final Teaser (3 December 2026)
**This is a NEW assignment, not resumption of the old V3/V5/V10 multi-person cut.**  
**Video owner/director:** W252F team / ChatGPT. **Claude:** technical editing, compositing and proof generation. **ADRIAN:** human master editor, controls final assembled project and sign-off.

> **SOURCE UPDATE — ORIGINAL UNEDITED FOOTAGE DELIVERED (3 DEC 2026):** Before any technical edit, download **TWO DIFFERENT VERIFIED MP4s**: (1) **[owner-described ORIGINAL UNEDITED, 12.800s](https://drive.google.com/file/d/1g1b14z-4IrQeMrDxADA4NXVsx9K_X-fK/view)**, Drive ID `1g1b14z-4IrQeMrDxADA4NXVsx9K_X-fK`, SHA256 `79e81a2a20e9c3a0b1728b10a4719fe61443bfdea4dd4a9d3c00695c5ea7a610`; and (2) **[current selected EDITED TEASER, 16.533s](https://drive.google.com/file/d/1Pmjxdeob_oGnlelcF82Ce2Y2BV7yVEp2/view)**, Drive ID `1Pmjxdeob_oGnlelcF82Ce2Y2BV7yVEp2`. First compare pictures and actual recordings/timecodes. Original 12.8s source is potentially useful for authentic clean speech, longer handles and less baked-in graphics; **do not assume its quality/content before watching/listening**. Retain the 16.53s video as creative/picture authority, original as raw reference. Full read: [ORIGINAL_UNEDITED_SOURCE_2026-12-03.md](ORIGINAL_UNEDITED_SOURCE_2026-12-03.md). **A/B proofs should use the original wherever better than the baked-in current cut.** Adrian remains master; no full render or credits without approval.

### Source of truth — read in order
1. [Current 16.53s owner-upload baseline and QA](CURRENT_16S_TEASER_2026-12-03.md).
2. [W252F birthday frontier standard](../video-standard/FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md): 3D words, natural face detail, transitions, audio and rigorous QA.
3. [V6 reusable Muse effects brief](MUSE_HANDOFF_V6.md) and [existing asset manifest](v2_project/MUSE_V2_ASSET_MANIFEST.md).
4. [Muse new-asset decision brief](MUSE_16S_ASSET_DECISION_BRIEF_2026-12-03.md).

**DIRECT NEW MEDIA LINK, VERIFIED:** https://drive.google.com/file/d/1Pmjxdeob_oGnlelcF82Ce2Y2BV7yVEp2/view  
Filename: \`Paskong_Pinoy_Remix_CURRENT_16s_TEASER_OWNER_UPLOAD_2026-12-03.mp4\`. Google Drive parent [Current Teaser Baseline](https://drive.google.com/drive/folders/1Q1ZDqbe5ivGgDMIkNGaBbiM2F4W2hQd8).  
SHA-256 \`bc0ad44827a71a4427ea27f8343cdce168430837dbab07841450b24f9acceb0b\`. **16.533333s**, 512×910, 30fps H.264; stereo 44.1k AAC. This IS the CURRENT teaser, not the previously approved 70s film.

### Measured and visually inspected observations
- **0–~3.8s:** red velvet Christmas envelope, wax seal opens, red smoke into gold sparkle/firework.
- **~3.8–13.53s:** genuine **two-person** footage in front of CITY HARVEST CHURCH step-and-repeat, framed with Christmas parol/fan/poinsettia border. User previously planned to film Kath and Cristy but the names are **not independently verified from this upload**; don't insert name tags until owner confirms.
- **13.53–16.53s:** transition to festive event poster(s), with at least two visually different poster layouts seen in final seconds; inspect exact intended choice and mobile readability.
- **No verified verbal transcript yet**. Extract and listen to actual 16.46s audio, mark word boundaries, audibly check whether the existing text says "2 days to go"; this is only accurate if uploaded Friday 4 December for Sunday 6 December. Do not create/swap words without explicit approval.
- **Measured loudness = −8.13 LUFS, true peak +1.63dBTP**, sample peak 0dBFS; possibility of overlimiting/clipping. Diagnose and repair before final mastering; **don't claim lowering volume repairs clipped source**.

## First-pass work — USE EXISTING ASSETS, NO GENERATION

**1. Baseline EDL & decode**  
Download source unchanged, hash it, examine with ffprobe and full playback. Segment exact cut frames (the currently observed major end-card transition is near frame 407 / 13.57s). Record speaker audio and exact source entrance/exit frames. Identify current intro envelope asset, existing ornate border and original final poster files from older V5/V6 repos/Drive. Create \`CURRENT_TEASER_16S_ACTUAL_EDL.csv\` and \`CURRENT_TEASER_16S_SOURCE_AUDIT.md\`. Do not infer lip sync or speech solely from file title.

**2. Two controlled opening treatments (creative A/B)**  
- **A — preservation:** keep red envelope, but keyframe a subtle 1–2 second speed curve / trim where it is safe; reveal real people on a musical accent; no jarring flash.
- **B — dialogue-first hook:** test authentic 0.5–1.5s of recorded two-person dialogue as a **J-cut UNDER the envelope** to establish humans in first second, then firework/border match-cut to reveal. **Keep speaker mouth and voice continuity accurate**. Do not add new fake voiceover.
- For both, keep total review approx 16s unless a proven speech/ending need requires a director-approved extension.

**3. Two-person section: human energy before effects**
- Preserve REAL people, faces, voices and authentic backdrop; NO generative reenactment or face-swap.
- 3–5% purposeful digital push-ins / reaction punch-ins on the actual line accents *only if the 512px source remains acceptable*; do not stretch pixels, distort faces or add jitter. Consider a **2–4 frame masked cut on natural gesture** rather than many camera switches.
- Maintain original red-and-gold border consistent with the main footage; no over-sharpening that produces plastic faces; face/eyes/hands QC.
- Grade/fix only obvious exposure/WB and compression differences. Real-life emotion is the star. The V6 parol/banderitas/shine overlay library can be used *lightly* if it sharpens cuts, not as wall-to-wall filler.

**4. Frontier-quality 3D hero words — OPTIONAL and DETERMINISTIC**
- One or two short **actual extruded/bevelled 3D text** moments at most: \`ARE YOU READY?\` / \`CHRISTMAS PARTY NA!\`, or (ONLY for a Friday 4 Dec post) \`2 DAYS TO GO!\`.
- Implement in existing Remotion/Three.js/Motion Canvas/Adobe workflow as editable keyed layers; gold foil face with a dark contrasting bevel; real three-point highlights and 8–10 subframe motion-blur technique from birthday standard; 0.35–0.5s entrance with depth and small overshoot, quick exit. Never blanket running karaoke subtitles (V6 rule).
- First locate faces and maintain generous 9:16 UI-safe areas; text must not occlude mouths, step-and-repeat faces or important info. No incorrect event date words; final official poster remains the factual source.

**5. Ending flyer**
- Inspect the original current 13.53–16.53 sequence in frames, confirm whether multiple flyers appear. Prefer ONE approved original flyer hero image for a stable final hold of **at least ~2 seconds**.
- Correct small-phone readability by a carefully chosen **overlay generated in the editor FROM the authorized poster**, e.g. \`6 DEC\`, \`Suntec Rm 606A&B\`, \`1–5 PM\` *only when exact official graphic supports them*. Avoid inventing event facts or falsely describing dynamic effect text.
- Use existing V6/M7 parol arch and bokeh in a light, legible way; don't generate replacement flyer text through Flow.
- End with audio ring-out or controlled 1–2s end-card hold; no unintentional black flash.

**6. Sound engineering**
- Separate sources if available: original two-person speech, recorded music, SFX, and existing Suno instrumental. **Don't overlay an older 64.6s score automatically**: first identify what music is actually in this clip and its rights. Owner's Free-plan Suno remains noncommercial; event publishing rights must be confirmed before release.
- Fix any hot/clipped audio if practical; use conservative vocal cleanup and equalization, duck bed under every spoken phrase (speech fundamentals around 300Hz–3kHz), add only 1–2 motivated accent sounds.
- Candidate final integrated loudness **−14 LUFS**, true peak **≤−1dBTP**, check by ffmpeg EBU R128 and true peak; actual line intelligibility on iPhone speaker and projector beats numeric perfection.
- The 16.46s source audio may end slightly before last picture; ensure last A/V samples/tail are intentionally mastered.

**7. Technical QA — match/exceed birthday frontiers**
- 9:16 **1080×1920 30fps** review render; source native **512×910**, so clearly label **upscaled**; no invented 4K/1080p source claims.
- H.264 high-quality, AAC 48k stereo ~256kbps, sRGB/Rec.709 SDR compatible; ideally CRF~17 and no unexpected VFR.
- Frame-sample every 1–2s, inspect first/middle/last frames plus ALL edit boundaries for black frames, wrong crop, distorted eyes/hands, subtitle ghosts, logos, text safe zones, event detail legibility, excessive noise and skin tone.
- Whole-file decode check, ffprobe output specs, EBU loudness and true peak and manual phone playback check.
- Preserve source file and prior versions; no face recognition of unknown individuals to name them.
- Keep all effects/assets on separated editable tracks (or code-based layers) so **Adrian** can import, modify or reject each element.

### Deliverables now (NO full master without director go)
1. 1–2 **4–6-second A/B preview proofs** comparing current vs improved envelope→two-person reveal and/or improved end card. Use truthful source footage.
2. \`CURRENT_TEASER_16S_SOURCE_AUDIT.md\` with exact heard dialogue and times, first-hand observed defects, measured audio/tech, chosen end poster.
3. \`CURRENT_TEASER_16S_PROPOSED_EDL.csv\` + layered project code/overlays, output technical specs and any legal considerations.
4. [Drive Director Reviews](https://drive.google.com/drive/folders/1voGFSVnTEJlwrzTipLL-kIeHpdSDUMtY) — upload proof MP4s with verified IDs, NOT automatically a new published final.
5. One clear handover to **Adrian**: actual source filenames, technical treatment instructions, proof links, changes list, and one question if new paid Muse asset truly would improve.

### Ownership boundaries
- **Claude:** TECHNICAL EXECUTOR for selected previsualization, compositing, sound, EDL and portable editor assets. No need to generate new people or replace the authentic duo.
- **Adrian:** SOLE HUMAN MASTER EDITOR for final manual master timeline, director reviews, full render and release-prep checks.
- **Muse:** optional additional NON-PERSON CGI transition AFTER existing library test and owner approval, not a full new cast.
- **Owner/ChatGPT:** creative go/no-go, date-sensitive language, artist permissions, approval for paid credits and release.

**Nothing in this handoff is authorization to spend Muse Flow credits, publish the video, or to claim an edit has been rendered.**
