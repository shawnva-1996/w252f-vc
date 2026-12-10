# Option G — measured audio map of the delivered file (11 Dec 2026, Claude)

## File and identity
- Drive: `Option G Instrumental - me.m4a` (uploaded 11 Dec 01:30 SGT, reported by Muse as the Option G audio). Private copy on the edit Mac: `~/SDE/private/option_g/` (not in this public repo).
- SHA-256 `69269472f729cc8e3c42119161a552d7039e157f3707a49731a7436e1b09e318`, AAC 44.1 kHz stereo, 66 kbps, **294.94 s**.
- **Identified as G2** (not G1): key estimate C major r=0.95 (F major, G1's reported key, r=0.57); tempo 115.7 BPM (G2 reported 116). Duration is 2.62 s shorter than G2 metadata (297.56 s).
- **The ending is clipped**: the last 4 s decay from −14 to −29 dB and the file stops before silence. The head starts at 0.53 s (no clipped intro detected). The resolved final chord tail is therefore partly missing.
- Integrated loudness −13.8 LUFS, LRA 7.0 LU (before mix).
- Tool: `engine/tools/music_analyze.py` (numpy, local) → `engine/music_maps/option_g2_measured_analysis.json` (beats, per-second energy, novelty boundaries). Numbers are machine evidence; no human ear-check yet, and no downbeat/bar grid has been verified.

## Measured shape (5 s RMS windows)
| Time | Level | Reading |
|---|---|---|
| 0:00–0:00.5 | silence | file start |
| 0:00.5–1:12 | ~−16 dB, steady | gentle opening plateau |
| 1:13–2:22 | −12.5 to −15 dB | fuller build; **not** a quiet passage |
| **2:24–2:44** | dips to −24 dB | **first real valley (~20 s)** |
| 2:45–3:38 | −12 to −14 dB | loudest sustained section |
| **3:39–4:12** | −18 to −24 dB | **second valley (~33 s)** |
| 4:13–4:31 | −12.5 dB | swell |
| 4:33–4:40 | −20 dB | short breath |
| 4:44–4:49 | −11.8 dB | peak |
| 4:50–4:54.94 | −17 → −29 dB | decaying ending, clipped |

Novelty boundaries (s): 4.64, 13.44, 27.93, 40.33, 63.09, 73.44, 83.78, 112.22, 123.09, 148.45, 158.24, 165.54, 178.96, 212.07, 220.33, 228.11, 237.49, 251.33, 260.55, 271.95, 281.24. 569 beats detected.

## Conflict with V3 / v2.2 timing (which used Suno-listen estimates)
- V3 places Q2 (17.04 s sermon) at 1:40–1:57 and a 6 s silence at 1:57–2:03. In this file 1:40–2:03 is one of the **louder** stretches (−14 to −15 dB). There is no thinning there.
- V3 places Q3 at 4:22–4:30.68 and a pause to 4:35. In this file 4:20–4:30 is a **swell** (−12.5 dB); the breath is 4:33–4:40.
- V3 runs to 4:57.56; the file ends at 4:54.94, clipped.
- Measured quiet valleys are 2:24–2:44 and 3:39–4:12.

## Options for the director (owner decision; no song edits without approval)
- A. **Keep V3 order, mix around the music**: duck or near-mute the score under Q2/Q3 at their V3 times (allowed: "central passage may mute music to near-silence"). Simple, but the quiet comes from the mix, not the music.
- B. **Re-map the story to the measured shape, song uncut (recommended)**: arrival/fellowship/worship 0:00–2:24; Q2 sermon in the 2:24–2:44 valley (17.04 s fits); five performances on the loud 2:45–3:38 section (~10.6 s each, shorter than V3's 16.6 s); winner/awards/birthdays and Q3 in the 3:39–4:12 valley; group gathering on the 4:13–4:31 swell, hero photo on the 4:44 peak, title over the decay.
- Ending: either the owner re-records the last ~10 s so the natural tail is complete, or approves a short fade on the clipped tail (a song edit, so it needs approval).

Next for Claude after decisions: ear-check join points, build the frame grid (294.94 s × 30 = 8848 frames), stream only the needed Sony windows from Drive (Mac disk 8.5 GiB free, below the 10 GiB reserve), 30 s proof before any full render.
