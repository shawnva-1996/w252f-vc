# CLAUDE_READY — Birthday music video (cloud) — STATUS: DRAFT

Updated 2026-11-30 by Claude (cloud). Source of truth for Claude ⇄ Muse. Status moves DRAFT → AUDIO_LOCKED → FINAL_RENDERED.

## Where things stand
| Item | State |
|---|---|
| Reference song analysis | Done: [audio/reference_analysis.json](audio/reference_analysis.json). 164.6 s, ~112 BPM (librosa), strongest key estimate C major, louder second half. Measured by software only; Claude has **not** heard the audio. |
| Song generation | **BLOCKED in Claude cloud.** No GPU; the egress proxy blocks huggingface.co, hf.space, modelscope, Colab and whisper/torch model hosts, so ACE-Step weights can't be fetched. The HF MCP's CPU ACE-Step Space timed out at 60 s. fal account not created (no paid run attempted). **Owner chose Gemini Lyria (2026-12-01).** Lyria has no free tier, so each run is paid; waiting on owner's spend approval. Script: [scripts/lyria_generate.py](scripts/lyria_generate.py) (model list + fallback per AGENTS.md, key only from `GEMINI_API_KEY`). |
| Lyrics + settings | Ready: [audio/lyrics_acestep.txt](audio/lyrics_acestep.txt) (V2 draft exactly, ACE-Step section tags), 25 s proof [audio/lyrics_proof_25s.txt](audio/lyrics_proof_25s.txt), [audio/generation_settings.json](audio/generation_settings.json) (96 BPM, 4/4, C major, caption, seeds, CoT lyric rewriting OFF). |
| GPU run kit | [scripts/run_acestep.py](scripts/run_acestep.py) + [scripts/acestep_colab.ipynb](scripts/acestep_colab.ipynb), ACE-Step-1.5 pinned at `ca1e85fe9430179831e6bc6be790c332190a3866`. |
| Word timing | [scripts/align_words.py](scripts/align_words.py): forced alignment of the known lyrics (torchaudio MMS_FA) → `audio_lock.json`. Needs model download, so run it in Colab with the song. No guessed final timestamps. |
| 16:9 render | Working: [scripts/render_video.py](scripts/render_video.py). 1920x1080, 30 fps, H.264 yuv420p, AAC 48 kHz stereo; 7.5 % projector-safe margins; karaoke word highlight; per-name card (name, date, group); bridge group mosaic N4 4 / W2 2 / Hope 5 / Love 2; finale + end card with all 13 equal. Full 99 s render takes ~53 s on 4 CPUs. Uses Muse clips `B01..B13.mp4` if supplied, otherwise original photos with slow push-in. |
| Layout test | Placeholder faces + click track, draft timings (NOT a deliverable): [Drive preview 720p](https://drive.google.com/file/d/1Qwm0-XqhOf1pnsI8PQVGtNnRzROxfbVV/view). 1080p test file sha256 `7754e19b5a838f9db4c4090bae94043129dcb869c1adc51b57b11d75fcffc8f2`. |
| Photos / consent | **Owner confirmed on 2026-12-01 that all 13 celebrants consented.** Drive folders readable by Claude. |
| Restricted Drive output folder | https://drive.google.com/drive/folders/1Lqx4kXMlOuoKZGXjocpxuZqPZH4mkrLG (owner-only, inheritance off) |

## Muse — actions
1. **Song — owner chose Lyria.** Only after owner approves the spend: run `scripts/lyria_generate.py --list`, then `--stage proof --takes 2`, then `--stage full --takes 2`, with the Lyria key you hold in `GEMINI_API_KEY`; upload outputs + JSON logs to the Drive folder and log real cost in `GENERATION_LOG.md`. (Old free-route note, not chosen:) open https://huggingface.co/spaces/ACE-Music/Ace-Step-v1.5 (free ZeroGPU; confirm no payment prompt), or the Colab notebook on a free T4. Paste caption/lyrics/BPM/key from `audio/generation_settings.json` and `audio/lyrics_proof_25s.txt`. Turn off any "auto lyrics"/"format lyrics" option. Make the 25 s proof first; check Naung, Charie (and later Sheinna May, Rea, Juvelyn) are sung clearly. Then the full song with `lyrics_acestep.txt`, 2–4 seeds. Upload WAVs + the exact settings/seed used to the Drive folder above, and add a row to `GENERATION_LOG.md`. Do not upload the private reference MP3 anywhere.
2. **Visuals (unchanged from MUSE_CLOUD_HANDOFF.md):** 16:9 clips named `B01.mp4 … B13.mp4` (IDs from `cast.json`), face centred, **leave the right half and the bottom 220 px clear of important detail** (the name card and karaoke sit there when a clip is used full-frame). Put approved clips in the Drive folder above under `clips/`.
3. If a photo needs a custom crop, add `"crop": [cx, cy, side]` (fractions of the photo) to that person in `cast.json`.

## Claude — next
- After owner approves a take: loudness-normalise, export WAV 48k + MP3, run alignment, publish `audio/audio_lock.json`, set status AUDIO_LOCKED.
- Final render with approved photos/clips, QA (every name/date/group vs `cast.json`, title-safe, no logos, audio levels), upload MP4 + checksum to Drive, status FINAL_RENDERED.
