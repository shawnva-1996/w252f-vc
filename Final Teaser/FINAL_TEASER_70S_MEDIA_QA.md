# Final Teaser V3 — 70 s Director Review v1: media QA

**Date:** 2 Dec 2026 · **Method:** ffprobe + SHA-256 on every source; scene-cut detection; contact sheets at start/middle/end of every shot and around every cut; Gemini multimodal audit (gemini-3-flash-preview, all 6 keys; 3.5–3.8 flash and 4.x were returning 503/429 at the time); Whisper (faster-whisper medium) and a Demucs vocal stem for word timing; frame matching of the new clips against the draft. **No face recognition was used to name anyone** — all names come from the owner's labels.

Gemini was used as an assistant, not as approval. Two of its claims were checked and rejected:
- Flash-lite and Gemini 3 disagreed on P11 (silent vs "Maligayang Pasko sa inyong lahat"). Whisper and the audio level show **no speech** in clip D.
- Gemini 3 said the draft's rules poster contradicts itself ("modest, and seductive"). The poster actually reads "culturally appropriate, modest, and respectful". False alarm.

Human listening for Tagalog fidelity is still required before release (see "Owner checks").

## Shot by shot (output timecodes)

| Shot | Time | On screen (owner names) | Heard (verbatim, timed from vocal stem) | Lip sync | QA |
|---|---|---|---|---|---|
| S01 | 0.00–6.93 | Monica (red-white top, glasses) | "Merry Christmas sa inyo, miss na miss ko na kayo." 2.1–5.45 | Good | PASS |
| S02 | 6.93–14.97 | Monica | "Ang saya naman dito!" 9.45–12.1 | Good | PASS |
| S03 | 14.97–17.27 | Over-shoulder phone, past event on screen | event audio from the phone | n/a | PASS (minor moiré on phone screen) |
| S04 | 17.27–20.40 | Official program poster (original file) | chime + pad (new, original) | n/a | PASS — 6 Dec 2026 · Suntec Rm 606A&B · 1–5 PM matches the poster |
| S05 | 20.40–24.97 | Jessa (scarf, glasses) | "Gusto mo bang sumali?" 22.35–23.45 | Good | PASS |
| S06 | 24.97–30.93 | Ate Susie (striped top, overalls) | "Besh, sumali na kayo!" 26.4–28.3, then a laugh | Good | **FLAG: not the V3 "Mga Pangga" line** |
| S07–08 | 30.93–35.93 | Authentic past-event dance (archive) | archive audio | n/a | PASS — real footage, unaltered except label |
| S09 | 35.93–39.27 | Ate Margie (pink top) | "Sama ka sa amin?" 36.1–37.05 (+ laugh 38.5) | Good | PASS — wording differs from script ("Gusto mo ba sumama?"); owner to confirm |
| S10 | 39.27–43.40 | Monica | "Of course, siyempre!" 41.3–43.35 | Good | PASS |
| S11 | 43.40–47.43 | **Ate Leizel (navy top), phone — NEW clip D** | silent (music bed) | n/a | PASS with note: phone shows an AI-rendered poster, small text illegible |
| S12 | 47.43–51.73 | Contest Rules poster (original file) | chime + pad | n/a | PASS — **owner to pick this or the draft's Gentle Reminder poster** |
| S13 | 51.73–55.80 | Monica | "Walang problema, madali lang 'yan!" 52.7–54.9 | Good | PASS |
| S14 | 55.80–61.90 | Mommy Tere (teal embroidered top) | "Tara na sa Paskong Pinoy Remix!" 57.1–59.2 | Good | PASS |
| S15 | 61.90–65.13 | Ate Joy (L), Renee (C), Ate Ana (R) — draft's black-outfit take | "See you there!" 61.9–63.05 · "See you there!" 63.45–64.9 | Fair–good (AI rigidity) | PASS — letterbox fixed; small Reebok cap logo remains |
| S16 | 65.13–70.00 | Closing program card | chime arpeggio → C-major chord, silent by last frame | n/a | PASS |

### Visual checks (contact sheets)
- No black bars anywhere in v1 (draft had bars at 60.17–62.1 s).
- No stretched faces: every source is scaled to cover 9:16 at its own aspect (0.564 → 0.5625, <0.3 % crop).
- Eyes: no closed-eye freeze frames (nothing is frozen except the 8-frame handles under dissolves, which sit on graphics).
- Hands: P13 open-palm gesture slightly soft at 1–2 s (source); P14 shoulder hands slightly blended (source). Not distracting at phone size.
- Captions never cover a face (y≈1365 of 1920; faces sit above y≈1100 in every shot), and stay left of the right-side app buttons and above the bottom caption/CTA band.

### Identity / consent / likeness
- All four new clips are **owner-labelled**; no AI identification was used. The P11 swap follows the owner's label (clip D = Ate Leizel).
- InsightFace was **not** used (no shot needed it; model-weight licence is non-commercial). If a correction is wanted later, it needs the participant's consent and commercially licensed weights first.

### Rights
- **Music:** v1 uses only the approved draft's own audio (from the Flow clips) plus original chimes synthesized in `mix.py`. The Suno 1A score is **not** in v1 — the owner will add it after the storyline is final. Suno Free-plan output is limited to non-commercial use; clear the licence before any public posting.
- **Archive dance audio** (30.9–35.9 s): if it contains a commercial song, it may trigger platform copyright matching. Owner to confirm or replace with the score.
- **Logos:** clip B (held, not used) shows Chevrolet / adidas / Manchester United; v1's P14 shows a small Reebok cap logo.
- **AI disclosure:** most character shots are AI-generated (Google Flow). Consider the platform's "AI-generated" label when posting.

## Owner checks still needed
1. P04 line ("Besh" vs "Mga Pangga") — see below.
2. Rules poster choice (Contest Rules vs Gentle Reminder).
3. P14 take (draft black outfits vs clip B colours with brand logos).
4. Native Tagalog listen of every line and the P09 wording.
5. Final spelling of "Renee" if names are ever shown on screen (not shown in v1).
6. Suno 1A score and its licence, then the final render.

## P04 shot request for Muse/ChatGPT
Only if the owner wants the new line on screen. One generation, image-to-video from the same Ate Susie reference the existing `p04_susie.mp4` was made from:

> **P04 — Ate Susie, "Mga Pangga, sumali na kayo!"** 9:16 portrait, ≥ 720×1280, 24–30 fps, 5–6 s, one take, locked camera with a very slow push-in. Same woman, same outfit (white-and-black striped off-shoulder top under denim overalls, black choker with crescent pendant), same warm Christmas-tree bokeh living room as the existing P04 clip so it cuts in without a jump. **Start on her face already in frame — no photo zoom-in, no letterbox, no black bars.** She looks into the lens, warm and inviting, beckons once with one hand, and says clearly in Tagalog/Cebuano: **"Mga Pangga, sumali na kayo!"** — words spoken at 1.0–3.0 s, natural lip sync, then a smile to the end. No music bed (or very quiet), no on-screen text, no logos, no extra people. Deliver to Drive `Final Teaser/Labeled Source Clips/` as `P04_Susie_MgaPangga_take1.mp4`.

If generation is refused (as P05 was), the fallback is to keep "Besh" as approved in the draft; the editor will not fake the voice.
