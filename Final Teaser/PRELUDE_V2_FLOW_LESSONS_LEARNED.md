# Prelude V2 — Google Flow lessons learned (3 Dec 2026)

Record of what Flow can and cannot do for retakes of real people, so the next
proof starts from the route that works instead of re-trying a refused one.
Source of truth for the findings: Muse's multimodal audit
(`PRELUDE_MULTIMODAL_CAST_AUDIT_2026-12-03.md`) and the post-audit handoff
(`PRELUDE_V2_POST_AUDIT_HAPPY_FLOW_HANDOFF_2026-12-03.md`).

## What happened — P02 "Ang saya naman dito!" (PERSON_A / S02)

Approved 3 Dec 16:29: ONE P02 proof, 4 s, 360p, ~4 credits, references = S02
original clip + `liezel_owner.jpg`.

- **Route 1 — agent prompt route with the video file attached: REFUSED.**
  Flow: "The attached video file … cannot be used as a reference input for
  video generation." No video produced, no credits charged.
- **Route 2 — dedicated "Edit a video with Omni" with the uploaded clip as
  source: FAILED on policy.** The tool accepted the clip as a source and
  started generating, then failed: "Our policies prevent editing or
  generating speech for people in uploaded videos." No video produced.
  The editor stated 9 credits upfront (no resolution/duration picker exists
  in the editor); balance stayed at 50 (refunded or never deducted).
- **Route 3 — image + audio only (the V10.1 method):** `liezel_owner.jpg` +
  saved custom voice "Achernar custom", agent prompt route, NO video file
  attached. First attempt 3 Dec ~16:45 FAILED with a generic agent error —
  "Something went wrong. Please try again." after ~45 s of thinking, before
  any confirmation or generation. No policy wording, no reason given. **Single
  approved retry 3 Dec ~16:50 SUCCEEDED — the generic error was transient.**
  Proof: 4 s, 360×640, 4 credits (balance 50 → 46). Note: on the retry the
  agent first quoted 12 credits (its 720p price); that quote was rejected and
  the plan corrected to 360p / 4 s / 4 credits before approving. QC:
  `P02_ORIGINAL_VS_HAPPIER_QA.md` (Drive "Expressive Flow Proofs" folder);
  verdict QC PASS with caveats — no parol border, tighter crop, synthetic
  voice; director's call, default keep-original.

## Rules for next time — do not repeat these mistakes

1. **NEVER plan a retake around an uploaded video of a real person speaking.**
   Flow's policy blocks editing/generating speech for people in uploaded
   videos, on BOTH the agent route and the dedicated editor. Assume any
   video-to-video retake of a real speaking performer will fail. Do not
   budget, promise, or schedule around it.
2. **The working route is image-to-video from a STILL photo.** Proven 2 Dec
   (V10.1: Liezel/Ana/Weng proofs all passed from owner photos). Plan
   retakes as: still photo + voice direction. Never the source clip.
3. **Verify the exact route during the inspection step, BEFORE the owner
   approves a budget.** Confirm (a) which tool will run it (agent prompt vs
   dedicated editor), (b) that the intended reference type is accepted by
   THAT tool, and (c) the price shown IN that tool. The 3 Dec inspection
   confirmed "references exist" in general but did not catch that video files
   are rejected as reference inputs by the agent route — and the editor prices
   differently (9 credits stated, no resolution/duration picker) vs the agent
   route (1 credit/s at 360p, 3 credits/s at 720p).
4. **Flow voices are preset synthetic voices only — no cloning of the actor's
   voice.** "Customize performance" requires saving a custom voice first
   (e.g. "Achernar custom", base Achernar, female, soft, high pitch). Never
   present a Flow voice as the actor's real voice.
5. **Do not retry a refused generation with a different model or voice, and
   do not silently drop a reference the approval was based on.** Both need
   the owner's explicit call first.
6. **A stated price before generation is not a charge.** Verify the balance
   after the run. Both refusals cost nothing; balance stayed at 50.
7. **The original S02 take is already joyful (audit §4).** The bar for
   replacing it is high: if the working route cannot beat the original on
   authentic happiness AND identity/lip fidelity, KEEP THE ORIGINAL.
8. **A generic "Something went wrong. Please try again." is NOT a policy
   refusal.** It carries no reason and may be transient — but it is still a
   stop-and-report, not an automatic retry. A single retry of the identical
   approved generation after a generic error is the owner's call; a policy
   refusal is never retried. (3 Dec: the retry succeeded — the error was
   transient.)
9. **Read the credit quote before approving.** On the P02 retry the agent
   quoted 12 credits (its 720p price) for an approved 360p plan. Reject a
   wrong quote and have the plan corrected rather than paying for a
   resolution you did not approve.
10. **"Save new voice" silently fails unless the "Sample dialogue" field is
    filled.** Flow gives no error — the voice just doesn't save. Fill the
    standard sample dialogue for every new voice, and confirm the voice
    appears in the project's Voices list (the list only refreshes after
    closing/reopening the ingredients panel) before generating with it.
11. **A generation can fail at the audio step with a refund.** 3 Dec: S05
    failed with "Audio generation failed. Please try a different prompt or
    send feedback." — 0 credits net, refund promised. The frame and the
    saved voice stay in place, so a retry is a fresh 4-credit generation
    and needs the owner's call; never click Retry on a Failed card without
    it.
12. **Editing a saved custom voice's direction may not persist — verify the
    read-back before generating.** 3 Dec: "Achernar custom" was edited to
    the S10 direction and saved, but still showed the P02 direction
    afterwards, so S10 was generated carrying the P02 direction. Check the
    voice text reads back correctly; never assume an edit stuck, and never
    write in an instruction that a voice text is "already saved" without
    having verified it.
13. **Whisper first-word timestamps of 0.00 s are unreliable — verify speech
    onset with audio energy before calling a pre-roll a fail.** 3 Dec:
    S10 and S09 both showed a first word at 0.00 s, but RMS energy showed
    ~1 s of near-silence before speech on both. Measure the onset; don't
    trust the timestamp alone.

## What happened — retake batch, 3 Dec 17:11–17:44 (S10, S04, S05, S09)

Shawn: "Your P02 passes is more expressive so let's do the same for the
rest." Four P02-style generations, image + audio only, Omni 1.2 Flash,
9:16, 360p, 4 s. **Three succeeded, S05 failed at the audio step (see
rule 11). Cost 12 credits; balance 46 → 34.** S15 not generated (held
pending the boss KEEP decision). QC: `RETAKES_S10_S04_S09_QA.md`
(Drive "Expressive Flow Proofs" folder).

- **S10 "Of course, siyempre!" (Liezel): PASS with caveats** — line once,
  pre-roll ~1.0 s, post-roll 1.77 s, identity pass. Caveats: generated
  with the P02 voice direction, not the S10 direction (rule 12); odd
  ~1.2 s pause between "Of" and "course" — verify by ear; no parol
  border, tighter crop.
- **S04 "Gusto mo bang sumali?" (PERSON_B): FLAG, verify by ear** — heard
  as "Gusto mo bang sumale?" by both faster-whisper small AND medium. If
  the voice really says "sumale", the take is wrong. Everything else
  passes (pre-roll ~0.8 s, post-roll ~1.0 s, identity pass, parol border
  intact).
- **S09 "Sama ka sa amin?" (PERSON_D): PASS with caveats** — words
  correct, pre-roll ~1.0 s, post-roll 1.93 s, identity pass, parol
  border intact. Caveat: transcribed as a statement ("amin!") rather
  than a question — the inviting-question lift may not have landed;
  verify by ear.
- **S05 retry 17:49–17:55 (Shawn approved): SUCCEEDED on the first retry**
  — same route, frame + "S05 Autonoe custom" voice reused as saved,
  quoted exactly 4 credits, balance 34 → 30. The "Audio generation
  failed" error was transient. QC PASS (cleanest of the four proofs):
  "Mga pangga, sumali na kayo!" once, "sumali" not "sumale", pre-roll
  ~0.9 s, post-roll 0.97 s, identity pass, parol border intact. See
  `RETAKES_S10_S04_S09_QA.md` (updated).

## Artefacts left in place

- S02 reference clip `P02_S02_reference_clip.mp4` (3.43 s, 512×910, with
  original audio) and still frame `P02_S02_reference_frame.jpg` — local audit
  folder `~/workspace/w252f-prelude-audit/`; the clip is also uploaded in the
  Flow project under Uploads. Do NOT reuse the clip as a generation
  reference; it is evidence only.
- `liezel_owner.jpg`, `ate_ana.jpg`, `ate_weng_rowena.jpg` remain in the Flow
  project "Paskong Pinoy Remix — V10.1 Character Pickups"; custom voice
  "Achernar custom" remains saved in the project.
- Flow balance at time of writing: 30 credits (3 Dec ~17:55, after the
  S05 retry; free plan, refreshes 02:00). P02-era balance was 50 → 46;
  batch 17:44 balance was 34.
- P12/S14 removal stands: whole shot out (36.33–39.67 s, frames 1090–1190),
  57.00 s EDL in `PRELUDE_V2_57S_EDL.md` (local; Claude/Adrian own the edit).
