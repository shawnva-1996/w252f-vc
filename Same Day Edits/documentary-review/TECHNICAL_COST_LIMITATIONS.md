# Technical quality, production cost and limitations report (W252F-VC documentary)

**Date:** 9–10 Dec 2026. **Status:** DRAFT review package — no render, no publication. *(10 Dec update: Sony register landed and folded into script v2.2.)*

## 1. Technical quality — what was actually checked

### AI inserts (G13–G16) — checked by eye on 11-timestamp contact sheets

| Asset | Format | QC result | Usable window | Flags |
|---|---|---|---|---|
| G13 smoke in glass | 1280×720 24 fps 10.0 s raw → 1920×1080 30 fps conformed | PASS | clip 3.0–9.5 s (script uses 4.0–9.0 s) | Opening 0–3 s reads very red — check against Warm Pasko Gold grade |
| G14 five rings | 1280×720 24 fps 10.0 s raw → conformed | PASS WITH FLAGS | clip 4.0–7.0 s | Exactly 5 rings read only in clip 4–8 s; slow lateral camera drift (proposed motion exception); alignment only partial |
| G15 woven fibres | 1280×720 24 fps 10.0 s raw → conformed | PASS | clip 2.0–9.0 s (script uses 2.0–5.0 s) | Colours vivid vs team hex values; slow lateral drift (proposed motion exception) |
| G16 crystal prism | 1280×720 24 fps 10.0 s raw → conformed | PASS | clip 1.0–7.5 s (script v2.1 used 1.0–4.0 s; **v2.2 replaced by real C0363.MP4 at D01 — G16 now fallback only**) | Tail 8–10 s too dark/abstract — not used |
| G17 guitar/gong | — | NOT GENERATED | — | Real footage does the job — replacement CONFIRMED by the Sony register (C0319 guitarists, C0364 keyboard, C0346 guitar close-ups) + existing G09 |
| G18 parol | — | NOT GENERATED | — | Reuse G02/G12 (existing, QC PASS) |

All four generated clips: no people, no hands, no text, no logos, no baked-in text, no particles, no flicker, no morphing, no broken frames observed across the 11 sampled timestamps each. Conformed files verified: 1920×1080, 30 fps CFR, 10.000 s, H.264 yuv420p, faststart, no audio. SHA-256 recorded in `ai-inserts/sha256.txt` and the asset register.

### Reference video (REF-SDE-001) — checked

- Local copy verified: 640×360, 24 fps, video 354.83 s / audio 355.03 s, SHA-256 `a118445ff3dcd2d6e21d52dca252022e2d765b168270fe73feb1141695197a06` (matches the 8 Dec acquisition record).
- Prior 8 Dec analysis retrieved and used: 177-frame contact pass, 101 scene-detection candidates verified, 1 s RMS audio envelope, EBU R128 (−16.97 LUFS, true peak +0.18 dB).
- This worker viewed key frames K01, K02, K05, K07, K08, K11, K13 and a 24-frame montage (one frame every 15 s). Confirmed: rings on a thread (K02), ring drop slow motion (K07), macro detail with two-plane focus (K05), intentional defocus (K08), doors reveal (K11), B&W opening (K01). **No smoke-in-glass shot exists in the reference** (verified against the 98-row shot timeline, the contact pass and the montage) — G13 is an owner-supplied concept in the reference's spirit, not a reproduction.

### Sermon quotations (C0349) — checked

- Verified transcript (Whisper two-pass + Gemini re-listen, 441 segments) read for all three proposed windows and the E7 alternate.
- Independent 2nd opinion: the four excerpts were extracted from the local 16 kHz mono WAV and re-transcribed via Gemini File API (`gemini_verify_audio.py`). Q1, Q2, Q3, E7 all agree with the verified transcript (one retry needed for Q1 after a transient 503; one extended listen needed for Q3 to confirm the final word "us" is clean).
- One audible ambiguity: Q2 "should" vs "shall have everlasting life" — use "should" per the verified transcript; captioner to re-check by ear at conform.
- Q3 out-point 1054.16 lands exactly at the end of "us" — allow a +0.2 s tail for the edit handle.

### Soundtrack (Option G) — NOT measured (blocker)

- The authorized MP3 export was **not found** in the connected Google Drive (searched title, "instrumental", "Suno", and all audio/mpeg files modified after 2026-12-08; zero matches). The cue map (`cue-map-option-g.json`) is therefore PROVISIONAL, built from the 9 Dec Suno audio-listen audit of the actual generated clips — listening estimates, not waveform/beat-grid measurements. No BPM, beat grid, downbeat list or section boundary has been measured. The script's cues must be re-anchored to measured phrase boundaries/downbeats once the MP3 arrives. No download from Suno was attempted (no download credits authorised; the audition doc forbids bypass).

### Real footage — Sony originals motion-verified (register landed 10 Dec 2026); v5 windows still documented-only

- **Sony register COMPLETE:** 61 of 69 Sony originals downloaded (3.65 GB) and contact-sheet reviewed; all 21 ranked shots dense-verified at native rate (3–5 fps strips), plus one Gemini video cross-check (C0335). Full register: `sony-review/creative-shot-register.md` + `.csv` (70 rows). Measured Sony bitrate ~18.4 Mbps (not ~35 Mbps as noted early in the session). **8 large files unreviewed** (C0370, C0347, C0369, C0371, C0345, C0344, C0349, C0348; 0.52–2.70 GB) — review one at a time outside the 4 GB cap. C0386 confirmed missing.
- **What the register changed:** G16 replaced by real C0363 at D01 (G16 now fallback); G17 replacement confirmed (C0319/C0364/C0346); media cd0fc81e resolved to C0328.MP4 (v5 "pan" label was wrong — the move is a tilt-down); e94f2fc8 possibly = C0364 (unconfirmed). G13/G14 not replaceable (no smoke, no rings in the footage); G15/G18 complemented by real texture. 30 pan-only candidates await owner approval. C0355 was demoted in the final pass (contact-sheet read was wrong; dense check caught it).
- The 66 v5 windows remain documented (subjects, technique labels, pan/blockiness QC values) but every row carries "focus/zoom classification unverified" for the non-Sony coverage. This worker did not re-watch the originals beyond the Sony set.
- Team mapping for the dance blocks (F01–F05) is a provisional inference from the vocal-song team-call times — confirm by viewing before locking team cards.
- Media-ID → filename resolution: no manifest was found mapping the NDE engine's short media IDs to Drive filenames. Partially resolved 10 Dec 2026 (cd0fc81e → C0328.MP4; e94f2fc8 → C0364.MP4 unconfirmed). The conform editor must resolve each remaining ID via the engine's clip manifest before assembly.
- Unreviewed folders: JOHN (15), KATH_CAM (34), RONN (24), BTS (13), PRAYER_WORSHIP (10), AWARDS (10), TALENT_* (5) — 112 of 181 inventory entries beyond the v5 windows have not been reviewed for this cut.

## 2. Cost

| Item | Cost |
|---|---|
| AI video generation (G13–G16, native Muse pipeline) | $0, 0 credits |
| ffmpeg conform (lanczos upscale + fps=30, 4 clips) | $0 |
| Gemini sermon 2nd-opinion transcripts (4 short WAVs, free quota) | $0 |
| Gemini video cross-check, Sony register (1 clip, C0335, free quota) | $0 |
| Google Drive reads (search + list only; Sony downloads 3.65 GB) | $0 |
| Suno | $0 (no new generation; G1/G2 already exist; 10 credits spent 9 Dec for the authorised batch, 40 remaining — not touched) |
| vidIQ | $0 (not used; EP13's 12 reserved credits untouched) |
| GitHub | $0 (no push made by this worker) |
| **Total additional spend** | **$0** |

Video budget: 4 of 6 used for this task; 2 remain if the owner requests G17 or a G18 re-generation. G16 is no longer a primary in the script (replaced by real footage); no new generation is needed for any replacement.

## 3. Limitations and open questions

1. **Option G MP3 missing** — the single biggest blocker for a measured cue map. Owner action: supply the authorized MP3 export (or its Drive location) and confirm G2 vs G1.
2. **Sony register landed and folded in (10 Dec 2026)** — G16 replaced, G17 replacement confirmed, cd0fc81e resolved. Still open from it: the 8 large unreviewed files, the 30 pan-only candidates, and the G13/G14 keep-or-cut decision.
3. **Team mapping provisional** — F01–F05 team identities inferred, not viewed. Must be confirmed before locking team cards.
4. **Media-ID resolution** — no filename manifest found; conform-time step (cd0fc81e resolved; e94f2fc8 unconfirmed).
5. **Unreviewed footage** — 112 inventory entries outside the v5 windows and Sony originals have not been reviewed; the strongest real footage may include shots not in this script.
6. **C0386 missing** — confirmed absent from the inventory; do not assume it contains creative material.
7. **Motion exceptions need owner approval:** G14/G15 lateral drift; the ea498f51 group-still pan; (hyperlapse B01/B02 already owner-exempt in v5). The reference's dissolves are NOT adopted (baseline hard cuts win).
8. **G13 opening colour** — first ~3 s read very red; check against the Warm Pasko Gold grade at conform.
9. **G14 ring alignment** — the "gradual alignment" is partial; the usable window is clip 4–8 s only.
10. **Q2 "should" vs "shall"** — captioner to re-check by ear at conform.
11. **No 30-second proof cut yet** — the baseline requires the hardest section (D01–D04: candle → Q2 → silence) to be shown to the owner before full assembly. Not done; awaiting soundtrack + quote approval.
12. **Reference rights** — REF-SDE-001 is public on Facebook but no licence beyond public posting has been verified. Study-only; nothing from it is reproduced in any production file.

## 4. Baseline compliance checklist (for the conform editor)

- [ ] 1920×1080, 30 fps CFR, H.264 High yuv420p BT.709, AAC 48 kHz stereo
- [ ] Keyframe every 1 s (`-g 30`, closed GOP), `+faststart`
- [ ] −16 LUFS integrated, true peak ≤ −1.5 dBTP (EBU R128)
- [ ] Duration/frame count exact; audio and video lengths match within 1 frame
- [ ] 720p phone copy alongside the master
- [ ] Hard cuts only; no light-wash transitions; no bokeh/dust/particles
- [ ] No panning shots except the explicitly approved exceptions (list in §3.7)
- [ ] No broken frames (`block_scan.py` 0 groups; `nde_shot_qc.py` 0 flags)
- [ ] No empty-chair/empty-room shots; no repeat of the same moment
- [ ] Team cards: gold M11 card over the team's own colour weave, on its own downbeat; winner shown only after owner verification (already verified: Group Love)
- [ ] Hero shot is the whole-event group photo, never a single team's photo
- [ ] Pastor appears only in calm sections, never next to party shots
- [ ] No lyric text while a title, card, winner reveal, final belt or closing title owns the frame
- [ ] Contact sheet every 3 s, looked at frame by frame, before the owner sees the master
- [ ] 30 s proof of the hardest section (D01–D04) to the owner before full assembly
- [ ] Disk free ≥ 10 GB (prefer 15 GB) before heavy work; one heavy job at a time under watchdog
- [ ] No footage, audio, credentials or private links in the public repo; private media in approved private storage only
