# P02 — Original vs Happier Proof: QA comparison (3 Dec 2026)

**Shot:** S02, "Ang saya naman dito!" (PERSON_A, ~2.3–4.2 s in the 60.33 s prelude).
**Original verdict (audit §4):** delivery is already joyful — broad smile, pitch rises
on "saya" into a delighted sigh. Bar for replacement is high.
**Proof:** image + audio only, Flow Omni 1.2 Flash, from `liezel_owner.jpg` + custom
voice "Achernar custom". Generated on the approved single retry, 3 Dec ~16:54 SGT.

## Proof file

- `P02_happier_proof_360p_4s.mp4` — H.264, **360×640 (9:16)**, 24 fps, **4.00 s**,
  AAC 48 kHz stereo, 1,396,533 bytes,
  sha256 `974b001dd378fb1bea960f4a7524b6db45d5ad0bd3be4b1e3662df7c5636ab81`
- `P02_happier_proof_voice.wav` — isolated voice stem, 48 kHz mono (extracted from the MP4)
- Flow edit link: https://flow.google.com/project/191409a2-b550-4ddc-8976-c2c483e060fc/edit/af1492db-c78e-4050-afa2-143d8d62f578
- **Cost: 4 credits** (balance 50 → 46; Google One history 16:54:46, −4). Note: on the
  retry the agent first quoted **12 credits** (its 720p price) — that quote was rejected
  and the plan corrected to 360p / 4 s / 4 credits before approving. Always read the
  quote; the agent may price the wrong resolution.
- Original for comparison: `P02_S02_reference_clip.mp4` (3.43 s, 512×910, from the
  prelude 1.10–4.53 s) and `P02_S02_reference_frame.jpg` (frame at 2.5 s).

## Audio QC (faster-whisper small, Tagalog, word timestamps)

- Transcript: **"Ang saya naman dito!" — heard exactly once.** "saya", not "sayo".
- Word timings: Ang 0.62 s · saya 1.22 s · naman 1.52 s · dito! 1.80 s; speech ends 2.38 s.
- **Pre-roll 0.62 s** (≥ 0.3 s ✓). **Post-roll 1.62 s** (≥ 0.4 s ✓).
- Language detected Tagalog, probability 1.0. No extra words, no second utterance.

## Visual QC (frames every 0.5 s, viewed)

- **Identity: PASS.** Same adult face as `liezel_owner.jpg` throughout — slicked-back
  dark hair, same features, dark top, no morphing or drift between frames.
- **Performance arc: PASS.** 0.0 s looking down at the phone with a small smile →
  ~1.0 s looks up with a broad, bright-eyed grin mid-line → after the line holds a
  warm smile to the end. Eyes open and natural in every checked frame.
- **Lip motion after the line: NONE.** Frames at ~2.5 s and ~3.5 s show held smiles,
  no speaking mouth shapes.
- **Framing: close-up, dark top, phone in hand, warm interior** — matches the S02
  setup. Two differences from the original:
  1. **No parol border frame.** The original S02 carries the decorative Christmas
     (parol / poinsettia) border; the proof has a plain warm interior. It is not a
     like-for-like cut-in — Adrian would need to frame-match it.
  2. **Tighter crop.** The phone drifts to the bottom edge and is partly cropped in
     the later frames.
- **Voice is synthetic** (Flow preset "Achernar custom") — not the actor's real voice.
  Lip sync looks plausible at 0.5 s frame spacing; frame-exact sync was not measured.

## Verdict: QC PASS, with two caveats — director's call

The proof clears every technical check in the handoff (line once, "saya", timing,
identity, no post-line lip motion, native 9:16, real 360×640). Happiness is
comparable to the original and arguably a touch more exuberant on the look-up.
It does **not** beat the original cleanly as a drop-in, because of the missing parol
border, the tighter crop, and the synthetic voice. **Recommendation: keep the original
unless the director accepts those three trade-offs** (Adrian can judge whether the
border/crop can be matched in the edit). Per the handoff rule, if it does not beat
the original on authentic happiness AND identity/lip fidelity, KEEP THE ORIGINAL —
on happiness + identity it is at least level; the deciding factors are the border,
the crop, and the voice, which are the director's call.

## Route history (for the lessons file)

1. Agent route with the S02 video file attached — refused (video files are not
   accepted as reference inputs).
2. "Edit a video with Omni" — failed on policy ("Our policies prevent editing or
   generating speech for people in uploaded videos"). 9 credits quoted, none spent.
3. Image + audio agent attempt — generic "Something went wrong. Please try again."
   (no policy wording), no generation, no charge.
4. Single approved retry of (3) — **succeeded**. The generic error was transient.
