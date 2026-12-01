# CLAUDE HANDOFF — FINAL TEASER V3
## Assembly, editorial finishing, selective InsightFace, QA and export

> **ASSET STATUS UPDATED — 2026-12-01:** Download confirmed originals from Drive: **A = Tere P13** (file ID `1U9gcGC6IrOCx8NPc4pXiTQDu-JcNMvGR`), **B = Ate Joy LEFT / Renee male CENTER / Ate Ana RIGHT P14** (`1OlisR42bSUJsncxIXcN9JXvcBBdP8nNV`), **C = Ate Margie P09** (`1D7A8fBvyDljMxY2iHED_ndHRJ0mr4zbp`), **D = Ate Leizel P11** (`1HfWpG73UmyXe3OZrHXgtQxqDgWFSjRQl`). All in [Labeled Source Clips](https://drive.google.com/drive/folders/1cCUWWyxb86dOLEd9glfu5hibWLi8BVqV). **Owner-approved 70-second baseline** in Drive: `1a1mdDDcQskUbo2YCV_BmY2phJu3cqHLa`. Do not mistake old P09/P11/solo P14 for current cast. Verify actor-speech alignment and compare exact source windows against approved 70s draft before replacement. Audio acceptance pending; do not claim final export yet. See [verified intake](APPROVED_70S_DRAFT_AND_MEDIA_INTAKE_2026-12-01.md).

> **LATEST OVERRIDE — 2026-12-01:** The approved visual baseline is now the user's **latest uploaded 70-second cut**, not a tentative version choice. See [APPROVED_70S_DRAFT_AND_MEDIA_INTAKE_2026-12-01.md](APPROVED_70S_DRAFT_AND_MEDIA_INTAKE_2026-12-01.md) for actual 70s source hash and four unlabelled A–D MOV clips. **Do not shorten to 58 seconds unless owner later directs.** Claude has Gemini API keys, per owner. Prebuild a 70s editable project with accurate source timing; after owner labels and Drive upload, use those new clips only if approved to replace particular sections. **W252F birthday approved QC** is the minimum; final 9:16 output at 1080×1920/30fps (upscaled where needed), impeccable mouth/audio, natural faces, color, transitions and caption safe zones. InsightFace optional only after consent/licensing check. Suno instrumental may be used for an internal preview but must be selected and cleared for public-use licensing first.

**Director:** ChatGPT | **Generative video operator:** Muse | **Editor/technical executor:** Claude
**Latest production workflow owner direction:** 2026-12-01.
**Project:** Paskong Pinoy Remix — FINAL TEASER.
**Read in order:** `Final Teaser/PRODUCTION_SCRIPT_V3.md`; `Final Teaser/README.md`; `Final Teaser/MUSE_HANDOFF_AI_VIDEO_V3.md`; `Final Teaser/SUNO_INSTRUMENTAL_OPTIONS_2026-12-01.md`; older `Teaser 3/PICKUP_TIMING_MANIFEST.json` only for shot IDs/technical history.

## Important version conflict — preserve both, do not silently resolve

The **current script is V3**, whose detailed story timeline is **58 seconds (under 60s)**; an **owner-uploaded, later rough cut is 70.00 seconds**, `f4b904ce-a656-4efd-abcd-8587eb5247b7.mp4`, 512×908, ~30fps, in the ChatGPT project conversation. The older V2 POC in Drive (`Paskong_Pinoy_Remix_Final_Teaser_V2_POC.mp4`) is 58.023s. Treat the 70s video as the *latest visual reference*, while preserving **V3 actors, wording, posters and group finale**. Record any genuine differences found after direct inspection. Create an internal editing map reconciling 70s reference with V3 narrative and **propose both ~70s and 58s review options** if needed, without overwriting either source; ask the owner to select final duration only at review gate. Do not label a 70s export "58 seconds."

## Zero-guess / media rules

- Pull actual video media from W252F Media Team Google Drive and Muse-delivered new clips. Keep original MP4/JPEG files in Drive, retain stable source filenames and checksum or file ID. Do not upload images or footage to the public GitHub repo.
- Do not treat filename as verified person's identity. The owner must recognize/approve any consented member's likeness. Do NOT create an invented impersonation of any performer.
- Reuse **existing** verified footage before generating or face-swapping. Real `sa_dance_past_vids.mp4` remains real; show label **PAST CHRISTMAS HIGHLIGHTS** and do not face-swap actual documentary footage.
- The official program poster `paskong_pinoy_remix_program.jpeg` and current real contest poster `contest_rules_poster.jpeg` must be composited from originals. Never generate or paraphrase rules/date/venue.
- Scenes with speech need exact listening verification. The scripted words are **not** a transcript of generated clips. If AI lip-sync does not match audio, use a consented real recorded voiceover or alternate genuine footage, do not conceal the mismatch.

## Editing responsibility / sequence

1. **Ingest and audit:** gather all existing Flow media (P01–P14), real Susie archive, poster JPGs, owner-authorized portraits and Muse’s new approved footage. Inspect source length, resolution, frame rate, audio/speech, orientation, and continuity. Output `ASSET_QA_V3.md` with VERIFIED / REVIEW / MISSING and no invented statuses.
2. **Build a beat sheet from the 70s reference** and compare against V3 locked 58-second editorial decision list. Keep program and rules text exactly.
3. **Create editable timeline** using any available local workflow (FFmpeg, Remotion, DaVinci Resolve, or equivalent) and a repeatable script; separate speech/music/SFX/video/posters into labeled tracks. This should be editable rather than a single opaque flattened source.
4. **Place new Muse shots when actually supplied/approved:** P04 Ate Susie new "Mga Pangga" line; P09 **Ate Margie** (not Jessa); P11 **Ate Leizel** (not Jessa; hold if approved photo missing); P14 **one group shot of Kuya Rene, Ate Ana and Ate Joy together**. Ana and Joy solo clips are existing possible references, not an acceptable substitute for the group unless owner directs a different edit. Kuya Rene prior solo failed integrity: no retries of same failed Flow generation.
5. **P05:** derive 2s smiling moment from existing approved Ate Susie scene, composite editor-generated gentle push-in/brief white-gold Christmas-light flash to authentic archive at P06; do not generate another P05 or use old Mischie footage.
6. **Dance P06–P08:** use owner-supplied true archive `sa_dance_past_vids.mp4`, not the older practice footage; respect true archive sound rights (mute source music unless clearance documented) and avoid inventing names for people not verified.
7. **Graphics:** 09–11s program poster from the genuine source; P11 phone front glass faces audience with genuine poster (editor composite); rules insert uses `contest_rules_poster.jpeg`; ending is temporary until owner provides exact official end-card or approves a derived official poster card.
8. **Music:** The previous Suno session generated three instrumental concepts, 2 takes each, logged in `SUNO_INSTRUMENTAL_OPTIONS_2026-12-01.md`. No user-selected soundtrack yet. Do not assume free Suno tracks cleared for commercial promotion; do not download/publish contrary to licensing. Make muted/reference temporary audio options from authorized files only; if no license/authorized file available, leave placeholder and note BLOCKER. Duck music 10–18 dB beneath spoken lines, listen on phone speakers, fix background clashes and dialogue intelligibility, peak-safe mix.
9. **Captions:** captions from verified source speech; natural Tagalog/Taglish; 1–2 lines max; 9:16 safe margins from platform UI top/bottom and right side; avoid faces, phone and event poster.
10. **Grade and sound:** warm golden Christmas glow, natural skin tones, preserve matching Jessa/Margie/Leizel identity and outfits across the approved story. Normalize very low-resolution archival clips carefully, do not AI-sharpen until faces distort. Add subtle transitions only (avoid many aggressive flares).

## InsightFace — optional identity consistency post process, not blanket face-swap

**Meaning:** If a generated shot shows a subtle facial mismatch relative to the actor's **owner-approved** original portrait, Claude may evaluate a consented **face consistency correction** using InsightFace/inswapper tooling on locally processed AI video. This is NOT permission to impersonate unconsenting people or falsify actual past-event documentary footage.

### Gate before any work
- Confirm **explicit approval/permission of the person whose face is represented**, of use of their photo and its use in AI video; identify source portrait exactly. If undocumented, HOLD face modification and use actual owner-approved media instead.
- Confirm the **chosen model weights' license** for the intended use. InsightFace *code* may be MIT, but pretrained InsightFace/inswapper models can have **non-commercial research-only** restrictions, with separate commercial licenses. Source: https://github.com/deepinsight/insightface (official project), https://www.insightface.ai/. Do not assume deploying a repo grants license to downloaded weights or public promotional rights.
- If terms disallow use, do **not** use those pretrained weights. Prefer natural editing, approved re-generation, genuine shot, or explicitly licensed alternative.
- Before face correction, capture before/after sample frames for private owner approval; keep lineage of inputs and outputs in Drive. Never swap faces in authentic archive, medical/govt documents or any non-consenting people.

### Correct technical order (if all gates pass)
1. Generate source video with Muse.
2. Claude locates only the **approved, AI-generated** segments with identity mismatch, evaluates consistent face landmarks and frame-to-frame tracking; no processing on other persons.
3. Test a 1–2 second sample using a **properly licensed** model; correct mask boundaries, lighting, complexion, head pose, occlusions, hairline, teeth/lips, eye reflections. Maintain natural age, identity and skin texture.
4. Inspect temporal flicker and motion, glasses/hand occlusions, mouth-to-speech alignment. If correction makes it worse, **revert**.
5. Render corrected video at original fps, preserve original audio in alignment, then assemble with captions and post assets.
6. Mark modified clips as **AI-assisted** in an internal assets log, follow platform/event disclosure requirements and obtain owner review.

**No promise that InsightFace is available in Claude's environment.** Check Python/ONNX runtime/system RAM and video pipeline before choosing implementation. On Mac M4 or a cloud workstation, choose compatible CPU/CoreML or explicitly available runtime; do not make unsupported claims about GPU acceleration. Face correction is OPTIONAL and only follows tests.

## Director's identity & dialogue lock (V3)

| ID | Actor | Source / script |
|---|---|---|
| P01 | Monica | “Merry Christmas sa inyo… miss na miss ko na kayo.” |
| P02 | Monica | “Ang saya naman dito…” |
| P03 | Jessa | “Gusto mo bang sumali?” |
| P04 | Ate Susie | **“Mga Pangga, sumali na kayo!”**, not previous “Besh!” |
| P05 | Ate Susie | **Silent** zoom/light flash editing from P04 |
| P06–P08 | Actual past event footage | Archive montage; authentic and labeled |
| P09 | **Ate Margie** | “Gusto mo ba sumama?” |
| P10 | Monica | “Of course, siyempre!” |
| P11 | **Ate Leizel** | Silent; screen toward camera; poster inserted in post |
| P12 | Monica | “Walang problema, madali lang 'yan!” |
| P13 | Mommy Tere | “Tara na sa Paskong Pinoy Remix!” |
| P14 | **Kuya Rene + Ate Ana + Ate Joy** | ONE GROUP SHOT, together: “See you there!” |
| Outro | Exact approved event information | 6 Dec 2026; Suntec Rm 606A&B; 1–5 PM; check official supplied graphic |

## Deliverables / review gate

- `FINAL_TEASER_V3_ASSET_QA.md`: verified assets, actual voice/face QA and blocker list, rights, file IDs/links.
- `FINAL_TEASER_V3_EDIT_MAP.md`: proposed 70s vs 58s source timeline and timing decisions.
- Editable project + non-destructive processing scripts in designated GitHub branch/folder (code/text only), preserving provenance.
- `Paskong_Pinoy_Remix_Final_Teaser_V3_Review_70s.mp4` if justified by current rough cut and `..._Review_58s.mp4` if both versions are generated, clearly labeled, **only once requisite footage exists**.
- Upload authorized review MP4(s) to W252F Media Team Google Drive; verify the file IDs, metadata, duration, playback. Do not overwrite V2.
- Director and owner review: source identity match; dialog; group finale; authentic dance archive; actual graphics; music rights; mobile captions/safe zone; final duration. No public publishing or “Approved” filename until explicit approval.

**Parallelism:** Claude may ingest assets, establish edit project, make beat sheets, test visual QC and prepare placeholders **while Muse generates**. Final face correction and final stitch depend on **Muse-approved actual video files**. Share file manifest first; never operate concurrently on the same timeline master.
