# Prelude V2 — Happier Retakes: S10 / S04 / S09 / S05 QC (S05 retry SUCCEEDED)

**Date:** 3 Dec 2026, batch run 17:11–17:44 SGT (32 min) + S05 retry 17:49–17:55 · **Project:** Paskong Pinoy Remix — V10.1 Character Pickups · **Model:** Omni 1.2 Flash, 9:16, 360p, 4 s · **Cost:** 16 credits total (3 × 4 batch + 4 retry) · **Balance:** 46 → 30 · **S05 first attempt:** 0 credits net (refund promised by Flow)

**Method:** ffprobe specs + faster-whisper small (word timestamps) + RMS energy check for true speech onset + 2-fps frame review. S04 line re-checked with faster-whisper medium (agrees with small). Whisper's first-word timestamps of 0.00 s on S10/S09 are artefacts — RMS shows ~1 s of near-silence before speech on both.

## S10 — "Of course, siyempre!" (PERSON_A / Liezel) — PASS WITH CAVEATS

- File: `S10_happier_proof_360p_4s.mp4` · H.264 360×640, 24 fps, 4.03 s, AAC 48 kHz · 1,340,885 bytes · sha256 `7a79297b06ccea790dc7bc5c01326c2be0fa9c4032eb2ae0633b0a2a64950068`
- Voice stem: `S10_happier_proof_voice.wav` · 48 kHz mono · sha256 `03a7cc69ef7b1e35b627b2dfc6d329f628dfb2dc619ec9b9d0699d89194e9026`
- Flow edit: https://flow.google.com/project/191409a2-b550-4ddc-8976-c2c483e060fc/edit/329120af-cf81-4386-a7ee-1078a00be3ab
- Line heard once, words correct: "Of course, siyempre!" (Of ~1.0 s / course 1.22 / siyempre 1.84; speech ends 2.26 s)
- Pre-roll ~1.0 s (RMS-verified) ✓ · Post-roll 1.77 s ✓
- Identity PASS vs liezel_owner.jpg · eyes open/natural · post-roll frames show a held smile, no mid-word mouth shape
- **CAVEAT 1 — wrong voice direction:** "Achernar custom" still held the P02 direction at generation time; the browser's edit to the S10 text did not persist (the saved voice still shows the P02 text). The video prompt itself was correct, but the voice carried the P02 lift ("SAYA"/"naman dito") instead of the S10 lift ("siyempre"). Word timestamps show an odd ~1.2 s pause between "Of" and "course" — possibly the wrong direction misfiring. Verify by ear.
- **CAVEAT 2 — framing:** no parol border, tighter crop than the original prelude shot (same as P02). Synthetic voice.

## S04 — "Gusto mo bang sumali?" (PERSON_B) — FLAG: VERIFY BY EAR

- File: `S04_happier_proof_360p_4s.mp4` · H.264 360×640, 24 fps, 4.03 s, AAC 48 kHz · 1,592,008 bytes · sha256 `9aebb7f4611934181622377027fab60d0699a6da3378c155bef10a7c3f1f2774`
- Voice stem: `S04_happier_proof_voice.wav` · 48 kHz mono · sha256 `6793f04accdf83ba7e8787136dadddf8a4075480624ab10c9275374385707230`
- Flow edit: https://flow.google.com/project/191409a2-b550-4ddc-8976-c2c483e060fc/edit/74ad3fbc-f889-4046-8a8f-c8837d23146d
- **Heard as "Gusto mo bang sumale?" by BOTH faster-whisper small and medium.** If the voice really says "sumale", the take is wrong — "sumali" is the word. Needs a human ear check before any use; do not assume it is a transcription quirk.
- Words otherwise: Gusto 1.42 / mo 2.18 / bang 2.24 / sumale? 2.42; speech ends 2.90 s
- Pre-roll ~0.8 s (RMS: energy jumps at 0.8 s) ✓ · Post-roll ~1.0 s ✓
- Identity PASS vs S04_PERSON_B_frame.jpg (glasses, patterned scarf, curly hair) · parol border INTACT · framing matches the original · eyes open/natural · post-roll settled smile
- Voice: new "S04 Aoede custom" (base Aoede) — saved with the correct performance text.

## S09 — "Sama ka sa amin?" (PERSON_D) — PASS WITH CAVEATS

- File: `S09_happier_proof_360p_4s.mp4` · H.264 360×640, 24 fps, 4.03 s, AAC 48 kHz · 1,746,540 bytes · sha256 `ecedc720d16db3f0c531ebf7b292500e1d7634ca2c54ff3a7ff33556c0857e85`
- Voice stem: `S09_happier_proof_voice.wav` · 48 kHz mono · sha256 `eda589c67481e54eb609f9ddae3f7edae4e256cf0967bb2c29d6091d496f3359`
- Flow edit: https://flow.google.com/project/191409a2-b550-4ddc-8976-c2c483e060fc/edit/12553985-ba67-4965-82e5-7542620e7546
- Line heard once, words correct: "Sama ka sa amin" (Sama ~1.0 s / ka 1.42 / sa 1.54 / amin 1.70; speech ends 2.10 s)
- Pre-roll ~1.0 s (RMS-verified) ✓ · Post-roll 1.93 s ✓
- Identity PASS vs S09_PERSON_D_frame.jpg (light pink top, long dark hair) · parol border INTACT · framing matches the original · eyes open/natural
- **CAVEAT — intonation:** Whisper punctuated the line as a statement ("amin!") rather than a question ("amin?"). The inviting-question lift may not have landed. Verify by ear.
- Voice: new "S09 Callirrhoe custom" (base Callirrhoe) — saved with the correct performance text.

## S05 — "Mga pangga, sumali na kayo!" (PERSON_C) — RETRY SUCCEEDED, QC PASS

- First attempt 17:11–17:44 FAILED at the audio step: Flow error "Audio generation failed. Please try a different prompt or send feedback." 0 credits net (refund promised). Frame + voice stayed saved.
- **Retry 17:49–17:55 (Shawn approved): SUCCEEDED.** 4 credits; balance 34 → 30.
- File: `S05_happier_proof_360p_4s.mp4` · H.264 360×640, 24 fps, 4.03 s, AAC 48 kHz · 1,657,640 bytes · sha256 `e9c021befe520198de3f410ddbe5b14083b27bc0916fdc0eda8e63cc06aea5fa`
- Voice stem: `S05_happier_proof_voice.wav` · 48 kHz mono · sha256 `be8ded40ad13ce28b66304e46f3d75fa0ca9c0d8dd1cce19e8c32f02ae0fbf5c`
- Flow edit: https://flow.google.com/project/191409a2-b550-4ddc-8976-c2c483e060fc/edit/34dd80e9-3581-4bfd-959b-398361d01af3
- Line heard once, words correct: "Mga pangga, sumali na kayo!" (Mga ~0.9 s / pangga 1.12 / sumali 2.08 / na 2.52 / kayo 2.68; speech ends 3.06 s) — **"sumali", not "sumale"**
- Pre-roll ~0.9 s (RMS-verified) ✓ · Post-roll 0.97 s ✓
- Identity PASS vs S05_PERSON_C_frame.jpg (striped top, denim overalls, black choker) · parol border INTACT · framing matches the original · open-hand wave visible in pre-speech and mid-speech frames · eyes open/natural · post-roll settled smile
- Voice: "S05 Autonoe custom" (base Autonoe) — reused as saved, not edited. This is the cleanest of the four proofs. Synthetic voice (as with all Flow proofs).

## Batch notes

- All three successful generations were approved exactly once ("Approve", never "Always approve"); each quoted 4 credits on the first ask — no 12-credit misquote this time.
- New voices saved: "S04 Aoede custom", "S05 Autonoe custom", "S09 Callirrhoe custom". Flow's "Save new voice" silently fails unless the "Sample dialogue" field is filled — the browser filled it with the standard sample for each.
- S15 ("Tara na sa Paskong Pinoy Remix!", PERSON_F) was NOT generated — still held pending the boss KEEP decision.
- My instruction to the browser wrongly said the S10 voice text was "already saved in Achernar custom" — it was not; the voice still held the P02 direction. That is why S10 carries the P02 direction. Owned here so the next instruction doesn't repeat it.
- S05 retry 17:49–17:55 SUCCEEDED on the first retry (same route, frame + voice reused as saved). The "Audio generation failed" error was transient. Balance after retry: 30.

## Drive (folder "Expressive Flow Proofs" `1F1DJjwVMSTe_xM6SO0M3RY_nfgvNps4c`)

- S10 MP4 `1ZxCnXc1SN_mskDAZlMMKVvQUR7dTPcuz` · S04 MP4 `1HJYO71kuePjdc3x1v3_nDzfr1DvuhTyn` · S09 MP4 `141Q8xxlyUntoFybY90YgN-YxuXaA6rei` · S05 MP4 `1cx5lyznHGpAV_p24qdVIogFxxdXKA6Ko`
- S10 WAV `1l7mi0bRl-OL8E6q7OGtp1lbF4ZLh4fzh` · S04 WAV `1gCsqH6hg5dd7AFGQP-BUsri_UjeZl3gh` · S09 WAV `1k1aaSWN7GN2xrblXsNhKB0yP5kHFBrU_` · S05 WAV `1kniercXRprbjH8Bu0sndDeepdRgnSZT0`
- This QA doc `16CQSOgVsSj0pRBEI16nBfLv5z_ia8vhS` (S10/S04/S09 version; S05 update in this file)
