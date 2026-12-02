# Final Teaser V5 — Extracted Suno score DELIVERED to Google Drive
**Date:** 2026-12-02 (Philippines/Singapore UTC+8)  
**Status:** Actual editor-usable audio files uploaded and VERIFIED in Google Drive. The original Suno connector download was blocked by 0 download credits, but the owner subsequently uploaded an independently obtained **iPhone screen recording of the V5 Suno player**, and authorized extracting its soundtrack for the edit.

## Source / provenance

**Owner-supplied screen recording:** `ScreenRecording_12-02-2026 09-04-04_1.mp4`, SHA-256 `e8df54952067025ae032605bce20600cb6d16132de3dcf4deda9a6431d412f06`. It was locally inspected: screen shows Suno app playing **“Paskong Pinoy Remix V5 — Gospel Funk Instrumental Score”** from start through the last musical seconds. It contains a **64.603s AAC-LC stereo audio stream** at **44,100 Hz, nominal ~111 kbps**, plus 512×1110 / 30fps screen video.

**IMPORTANT:** Both Suno takes have the SAME song title and artwork. The screen capture does **not** show a unique Suno song URL or ID, so it is **UNVERIFIED whether this recording is Take A (`a0e23d17-8bb2-4d94-a75c-3c283b2d3039`) or Take B (`50394e3f-8b26-4879-9633-e50f51fc9691`)**. Do not put A/B in the filename or assert which take is in the recording without a later verified comparison or owner's explicit confirmation. It is the current **user-supplied V5 score reference**.

## Verified Drive delivery

Folder **[W252F Media Team → Final Teaser → Music](https://drive.google.com/drive/folders/1_PzeISslEthQbS8IWZosvofAND8rWW7E)**:

| Asset | Google Drive link / ID | Format | Original encoding and duration | Bytes | SHA-256 |
|---|---|---|---|---:|---|
| **EDITING SOURCE — M4A** | [`1RlVOXDk3-Vw_RoSfc3I-ExOIuGEV_juo`](https://drive.google.com/file/d/1RlVOXDk3-Vw_RoSfc3I-ExOIuGEV_juo/view?usp=drivesdk) | AAC-LC stereo in M4A, `-c:a copy`, no lossy re-encode | 44.1kHz / **64.603s** | **912,643** | `f177926800a9ca9d4f661f39d47f8f8dcc8a731d6e844489e5feefe6ab3fef93` |
| **EDITOR-FRIENDLY WAV** | [`1-85LVk2noGVSlG-EhrnO_7D_0sbAXC1l`](https://drive.google.com/file/d/1-85LVk2noGVSlG-EhrnO_7D_0sbAXC1l/view?usp=drivesdk) | PCM signed 16-bit stereo 44.1kHz, decoded from original AAC | **64.596s** | **11,394,894** | `71c64b377447ad2abff1b7f02212e9298af77f7688b0c9861de0e1504c7d4bcc` |

Both files were uploaded via Google Drive connector with `success=true` and **each file's ID, title, MIME, size, and correct Music-folder parent read back and verified**. No duplicate generation occurred; no additional Suno creation credits spent. WAV is convenient for editing but **does not recover fidelity** lost by the original compressed iPhone screen-recording AAC stream. The M4A is a bitstream-preserving rewrap and should be archived as the extract master.

## Audio QA & instructions for Claude

- **Start trim**: `silencedetect=-45dB:d=0.4` found initial silence from **0.000 to approximately 0.795s**. Remove or offset this lead-in when aligning a cold-open hit to video frame 0.
- **Full extracted track** is about **64.6s**, which provides a ring-out/tail beyond the planned **~58-second** V5 cut. Preserve the real ending and musical phrase if picture length can be adjusted without damaging the story. Do **not** unconditionally cut its tail at 58s, and do not apply a destructive source fade.
- **Peak caution**: ffmpeg `volumedetect` finds **max sample peak 0.0 dBFS**, mean approx **−12.1 dBFS**, with a large number of full-scale-level samples. This may reflect screen-recording clipping/limiting; do a waveform, true-peak and headphone audition before using. If audible distortion cannot be corrected, ask for an authorized high-quality original download; merely reducing level does not undo clipping.
- **Identity caution**: waveform/screenshots have not yet reliably resolved whether this is A or B. Decide using actual listening/beat comparisons and record the proof if it matters. Don't claim `Suno Take A` merely because Take A was recommended editorially.
- **Music only**: inspect the actual supplied recording for any notification ping, screen-capture noise, unexpected UI audio, or word-like sound; don't assume a clean original just because the Suno generation was instrumental.
- **Soundtrack editing**: use one continuous extracted track under all scenes, J/L dialogue overlaps and archive dance. Use dialogue ducking and selective EQ to maintain clear Tagalog speech (300 Hz–3 kHz), align dance energy with the beat grid, and finish around **−14 LUFS integrated / −1 dBTP** according to the V5 mix specification.
- **Picture continuity**: latest authoritative creative is [V5_STORY_AND_MUSE_BRIEF.md](V5_STORY_AND_MUSE_BRIEF.md), with N1–N4 and A1–A4 Muse footage complete per [Muse manifest](v2_project/MUSE_V2_ASSET_MANIFEST.md). Avoid old 70-second V3 runtime.
- **License**: the original Suno V5 generation was on the **Free** plan. Extraction from an owner-supplied screen recording does **not** expand rights; this remains **non-commercial-use audio unless separately licensed**. Owner/organizer decides whether the intended church post is permitted; boosted/paid advertising or business use requires appropriately licensed material. Do not represent it as a paid-plan master or assume upgrading retroactively covers it.

## Source files and editing commands

Exact local extraction steps (for reproducibility):

```bash
ffmpeg -i "ScreenRecording_12-02-2026 09-04-04_1.mp4" -map 0:a:0 -vn -c:a copy "Paskong_Pinoy_Remix_V5_Suno_GospelFunk_ScreenRecording_Extracted.m4a"
ffmpeg -i "ScreenRecording_12-02-2026 09-04-04_1.mp4" -map 0:a:0 -vn -ar 44100 -ac 2 -c:a pcm_s16le "Paskong_Pinoy_Remix_V5_Suno_GospelFunk_ScreenRecording_Extracted.wav"
```

**Next execution for Claude:** Download the VERIFIED **M4A** (or WAV for an NLE that prefers uncompressed), compare against the actual V5 EDL and soundtrack beat, check clipping, trim ~0.795s lead-in in the project **without altering source files**, mix into an internal director review, and link the resulting review MP4 in Drive. **No further Suno work is needed for the internal editing proof.** The V5 final picture and release rights remain subject to director/owner approval.
