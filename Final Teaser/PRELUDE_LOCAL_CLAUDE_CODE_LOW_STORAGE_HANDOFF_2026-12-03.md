# W252F prelude — local Claude Code reconstruction, storage-safe
**Date:** 2026-12-03 (SGT) · **State:** planning / machine preflight, not a rendered cut. **Claude Code account may differ from earlier Claude account; local folder and source-of-truth GitHub/Drive remain authoritative.**

## Current owner objective
Reconstruct the **60.333s PRELUDE** into a more engaging, lively, finished ~57s presentation with selective already generated Muse emotional alternatives; **remove entire S14 (P12) `Kayang kaya! / Tara, sali na!`**, keep authentic historical dance + recorded two-person ending intact, preserve real program/rules, and match the repo's **[birthday frontier technical standard](../video-standard/FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md)**. This is **not** the separate 16.533s edited short teaser. No new Flow generations or paid credits without explicit direction. **Adrian is the human master editor**, while local Claude Code prepares and technically renders review candidates under director/owner oversight.

### Newest MUSE pushes verified from GitHub/Drive (3 Dec)
- [Flow refusal and workflow lessons](PRELUDE_V2_FLOW_LESSONS_LEARNED.md): Video-to-video with speech from a filmed person was refused; image+audio from authorized still source was the working route. Do not repeat refused strategies. 360p 4s source ≈4 Flow credits; 720p quote ≈12 for 4s. Muse account **last logged 30 Flow credits remaining** after the successful S05 retry; not a live balance.
- [P02 original vs happier QA](P02_ORIGINAL_VS_HAPPIER_QA.md): a QC-pass proof but NOT automatic drop-in: 360×640 24fps, no parol border, tighter crop and synthetic voice; original was already happy.
- [S10/S04/S09/S05 retakes QA](RETAKES_S10_S04_S09_QA.md): **S10 pass with awkward pause and inherited P02 voice direction; S04 flag “sumale” pronunciation; S09 pass but may lack question intonation; S05 eventually SUCCESSFUL on owner-approved retry, cleanest of batch.**
- Latest Muse recorded 5 MP4 proofs and 5 isolated WAV stems in [Drive Expressive Flow Proofs](https://drive.google.com/drive/folders/1F1DJjwVMSTe_xM6SO0M3RY_nfgvNps4c), confirmed physical Drive file listing.
- [Completed multimodal audit](PRELUDE_MULTIMODAL_CAST_AUDIT_2026-12-03.md) with 18 scene boundaries, neutral person ledger, ~−13.76 LUFS / −0.26dBTP source audio, undeciphered phrase 54–55s, real final duo UNKNOWN and NOT Kath/Cristy. **P14-right may not match P11 person visually; no naming by faces.**

### Exact Drive ingest map: source and candidate retakes
| Role | Drive link | Reference verdict |
|---|---|---|
| Original prelude, 60.333s 512×910/30fps, 37.3MB | [MP4](https://drive.google.com/file/d/1WKqB4h9nuWOJ4WxHBp4Zpab4NO0SUFTs/view) | EDIT BASELINE, never overwrite |
| P02 S02 happier 4s 360p/24fps | [MP4](https://drive.google.com/file/d/1oMfYxcMYygws8LKA_egzTUYzOBwKuNTd/view), [WAV](https://drive.google.com/file/d/1CERes9rnumyfRRSvcmc0mEQSAmyuC7uE/view) | PASS with crop/border/synthetic voice caveats; original may be better |
| S10 `Of course, siyempre!` | [MP4](https://drive.google.com/file/d/1ZxCnXc1SN_mskDAZlMMKVvQUR7dTPcuz/view), [WAV](https://drive.google.com/file/d/1l7mi0bRl-OL8E6q7OGtp1lbF4ZLh4fzh/view) | PASS with voice-direction and unnatural pause caveats |
| S04 `Gusto mo bang sumali?` | [MP4](https://drive.google.com/file/d/1HJYO71kuePjdc3x1v3_nDzfr1DvuhTyn/view), [WAV](https://drive.google.com/file/d/1gCsqH6hg5dd7AFGQP-BUsri_UjeZl3gh/view) | FLAG “sumale”; reject if human ear confirms incorrect word |
| S09 `Sama ka sa amin?` | [MP4](https://drive.google.com/file/d/141Q8xxlyUntoFybY90YgN-YxuXaA6rei/view), [WAV](https://drive.google.com/file/d/1k1aaSWN7GN2xrblXsNhKB0yP5kHFBrU_/view) | PASS, question delivery by ear |
| S05 `Mga pangga, sumali na kayo!` | [MP4](https://drive.google.com/file/d/1cx5lyznHGpAV_p24qdVIogFxxdXKA6Ko/view), [WAV](https://drive.google.com/file/d/1kniercXRprbjH8Bu0sndDeepdRgnSZT0/view) | PASS after approved retry; compare vs original |
| Historic published edit sources and caption audit | [Drive Prelude folder](https://drive.google.com/drive/folders/131_zGvA0Tt1kq_Psah8xlvJTf45DFbBn) | 18-shot CSV / audit / contact sheets |

## Local machine: HARD storage preflight BEFORE downloading
**Remote read-only inspection 3 Dec:** Desktop Commander reports **no connected device**, so free Mac space is UNKNOWN. User has a MacBook Air M4/16GB (reported in project context, not reverified on device). Claude Code must measure actual host.

Run from Mac terminal (no uploads or mutations to start):
```bash
df -h "$HOME"
df -Pk "$HOME" | tail -1
uname -m
sysctl -n hw.memsize
command -v ffmpeg; command -v ffprobe; command -v node; command -v claude
git status --short
```
Check original working repo path and disk budget `du -sh <project>`, `du -sh <project>/node_modules`, plus temporary dir free space. Report **actual available GiB** and **expected scratch usage** before rendering.

**Budget policy:** target **20 GiB free if possible**; **stop any 1080p heavy render if <10 GiB free** until space is reclaimed or external SSD/cache is selected by owner. Keep local **scratch/cache <=5 GiB** as practical project budget, excluding user's pre-existing unrelated data. Do not auto-delete caches/projects of other work; only delete files created inside a clearly named prelude TEMP directory after user approval.

**Avoid default birthday pipeline frame extraction**: 57s×30fps = ~1710 frames. RGBA 1080×1920 is ≈8.3MB/frame, **~14GB for just ONE full uncompressed frame sequence**; masks, 3D passes and PNG/JPEG intermediates compound that. The birthday's `run_all.sh` full sequence approach is a **QUALITY REFERENCE**, **not a storage-safe implementation** for this Mac.

### Implementation constraints
- Clone/update repo code **without binary media**; source actors/photos remain outside public GitHub in private local media folder or ignored path.
- Reuse an existing local worktree if present; don't clone full repo repeatedly or install entire alternate package versions unnecessarily.
- Put small source MP4 and 5 proof MP4s/WAVs in one local `media/` folder, **outside public repo** or in gitignored directory.
- Build a manifest keyed by **S01...S18** actual timecodes, frame indices and distinct original vs new proof assets. Never invent speakers; the duo remain UNKNOWN names, and don't treat P14-right as proved same person as P11.
- For clips, run ffprobe QA. Convert 24fps proof to 30fps for export using compatible conform, ensuring **dialogue isn't sped up** and lips stay aligned. Upscale 360×640 and 512×910 sources to delivery 1080×1920 only using honest interpolation (not invented native 1080p).
- **FIRST deliver 57s base cut**: remove original frames `[1090,1190)`, i.e. **100 frames** at 30fps. New length **1710 frames = 57.000s**. Join S13 (PERSON_A silent fist-pump) directly to S15 (PERSON_F speaks `Tara` from first frame). Source music is baked in compiled file: simply splicing may create beat/harmonic discontinuity; repair music continuity from available isolated bed if identical or with carefully aligned short transitions. **Do not use `-c copy` for frame-accurate H264 edits**.
- **SECOND audition five retakes against original** in a low-res 540×960 proof/grid; per scene decide `KEEP_ORIGINAL / USE_MUSE / HOLD_FOR_REVIEW` based on intelligibility, emotional improvement, likeness, voice consistency, framing, facial/lip sync, parol border. Do not automatically choose latest.
- **THIRD uplift** with existing birthday-frontier ingredients: selective 3D extruded hero words with motion blur, parol/banderitas/previously approved effects, 4–10 frame natural cut treatment, no running subtitles, authentic historic dance, one factual official program poster, clean voice/music mastering. Strong emotion comes from natural pace/acting and audio, not excessive CGI.
- Implement code-driven effects with **streaming FFmpeg / limited-length Three.js / Remotion renders**, no persistent full-frame JPEG/PNG sequence of whole video. Keep render intermediates bounded and avoid >2 Chromium workers on a 16GB Mac for initial proofs. Use existing on-disk FFmpeg if installed.
- Fast A/B exports may use FFmpeg `h264_videotoolbox` **if actually available** (hardware encoding is not proof that compositing is accelerated). For **final quality** use H.264 `libx264 -crf 17` or measured, equivalent-quality VideoToolbox setting. Check actual encoder support and file size, don't mix CRF with VideoToolbox. 48kHz AAC 256kbps output, 9:16 **1080×1920 30fps**, Rec.709 SDR; clearly mark output as source upscale.
- Source loudness **−13.76 LUFS, −0.26 dBTP**; review mix loudness within ±0.5dB of original mean when possible and true peak **≤−1dBTP** if supported by a measured mastering chain; protect complete Filipino speech and smooth ending. Don't over-compress or claim the source clipping without evidence.
- Authentic original stage dance and closing real-person footage stay unchanged in identity/content. **No face-swap** by default: benchmark's `face_swap.py` should only be considered for approved synthetic characters with separate consent and verified model-weight license, never archival real people. The repo's ArcFace numerical target is not a substitute for visual performer QC.
- Do not launch automatic Muse Flow generations or spend credits. The logged Muse proof balance is **30 as of 17:55 Singapore time on 3 Dec**, not a live credit query.
- **Adrian remains owner of the final master and review**, Claude Code's local tech proof and scripts can be handed to Adrian unless owner explicitly reassigns final editing responsibility.

## Minimal phases / delivery gates
**Phase 0: read-only:** report Mac total/free disk, RAM, ffmpeg/encoder/node/Claude versions, repo dirty status, original media access and proposed cache budget; no downloading until go.
**Phase 1: small ingest** (~50MB source+proofs, actual app/cache variable): download original + 5 MP4 proof + optionally 5 short WAV stems and audit docs; hash and probe files; create a small contact sheet and audible QC.
**Phase 2: 5s proof**: scene transition around S13→S15 after P12 removal, comparing source audio continuity; no full 1080p 57s batch first.
**Phase 3: 540×960 draft**: full 57.00s working cut using **only approved QC source clips**; collect one batched decision list for keep/replace.
**Phase 4: 1080×1920 final review**: only on owner's GO after proof, technical QC (ffprobe, whole-file decode, every 3s contact sheet + boundary frames, volumedetect/EBU, phone/projector). Preserve original and private media.
**Phase 5: deliver editable project, final review MP4 to verified Drive, source-to-scene manifest/QA to GitHub.** Do not commit human photos, MP4, voice stems or secrets to public GitHub.

## Separate Claude account — context-agnostic
Claude Code's local workspace/Git repo are not automatically reset because a different Claude login is used. Re-authenticate through the CLI (in a session use `/logout`, `/login`, `/status`; or shell `claude auth login`) with the user's newer account, then `git pull --ff-only` **only after reviewing dirty state**. Do not depend on the previous Claude web chat context; read this handoff, above audit and Muse QA docs explicitly.
