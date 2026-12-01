# Final Teaser V3 — 70 s Director Review v1: edit decisions (EDL)

**Date:** 2 Dec 2026 (Asia/Manila) · **Editor:** Claude · **Status:** REVIEW CUT, not approved for publishing.
**Reference (unchanged, read-only):** `Paskong_Pinoy_Remix_Final_Teaser_APPROVED_DRAFT_70s_2026-12-01.mp4`, Drive `1a1mdDDcQskUbo2YCV_BmY2phJu3cqHLa`, SHA-256 `cf32c413…4785a` (verified on download).
**Editable project:** [`v3_70s_project/`](v3_70s_project/) — `edl.json` (every cut, still, caption, label, dissolve, grade), `render.py` (picture), `mix.py` (audio). Media stays in Drive.

The owner's storyline, order and 70.000 s runtime are kept. Every cut point is the draft's own, except one (S14/S15, moved 1.73 s later to remove a letterbox defect). The old 58 s storyboard was not used.

## What changed vs the approved draft

| # | Change | Why |
|---|---|---|
| 1 | **P11 replaced** with the owner-confirmed Ate Leizel clip D (`P11_AteLeizel_phone_source_D_v1.mov`, src 0.90–4.93 s) | The draft's P11 shows a different woman (brown cardigan) whose face does not match the owner-labelled clip D. Clip D is silent, like the draft's P11, so no dialogue changes. |
| 2 | **P14 letterbox removed.** The draft's group shot opened with a black-bar "photo zoom-in" (60.17–62.1 s). Picture now cuts to the trio at 61.9 s with a 1.06 scale that hides the last 2.6 % of bar; Mommy Tere's shot runs 1.73 s longer from the **same source clip** (src 4.33→6.14 s) to fill it. | Visible defect. "See you there!" starts at 61.9 s, so the cut lands on the first word. |
| 3 | **Posters re-composited from the original high-res files** (941×1671) instead of the draft's 512 px frames: program reveal, rules insert, end card, each with a slow push-in. A warm parol light flash opens the program reveal. | Crisp, real text at 1080×1920. No AI-made lettering. |
| 4 | **Rules insert uses `contest_rules_poster.jpeg` ("Contest Rules")**, the V3 director's current rules. The draft showed the older `contest_rules.jpg` ("Gentle Reminder", whose "submit soundtrack by 30th Nov 2026" deadline has passed). | **Owner decision pending** — one-line swap in `edl.json` (`rules` source) if the owner prefers the draft's poster. |
| 5 | "PAST CHRISTMAS HIGHLIGHTS" label redrawn crisp (the draft's low-res burned-in bar is cropped off the archive footage; archive pixels otherwise untouched). | Readability; authentic footage unchanged. |
| 6 | Dialogue captions added, verbatim as heard, word-by-word pop (0.6 → 1.12 → 1), Poppins ExtraBold, gold for "Paskong Pinoy Remix", centred at y≈1365 (inside 9:16 UI safe zone, clear of faces and the right-side buttons). | Frontier-style item 5–7 adapted for a talking-head vertical. |
| 7 | Christmas grade on every video shot (warm highlights, +8 % saturation, +4 % contrast), soft highlight bloom, fine grain; Lanczos upscale + light unsharp. | Consistent look across Flow clips. **Sources are 512×908 / 478×850 and are upscaled — not native 1080p.** |
| 8 | Soft 4–8 frame dissolves into/out of graphics, the archive and P11; straight cuts kept between dialogue shots. Ending fades to black over the last 1.4 s. | Frontier items 11–12. |
| 9 | Audio: the draft's own audio, separated (Demucs) and re-mixed — dialogue untouched, draft music ducked ~4.5 dB under speech, archive +2 dB, original synthesized chimes/pad over the three silent poster holds, soft chord ending. −14 LUFS, −1 dBTP. | No new score yet: owner will add Suno 1A after the storyline is final (2 Dec, 00:12). |

## Timeline (output seconds, 30 fps)

| Shot | Out time | Story | Source | Decision |
|---|---|---|---|---|
| S01 | 0.000–6.933 | P01 Monica greeting | draft | KEEP |
| S02 | 6.933–14.967 | P02 Monica reacts to phone | draft | KEEP |
| S03 | 14.967–17.267 | Phone shows past event | draft | KEEP (phone screen moiré, minor) |
| S04 | 17.267–20.400 | Program reveal | `paskong_pinoy_remix_program.jpeg` | UPGRADED (hi-res, flash, push-in) |
| S05 | 20.400–24.967 | P03 Jessa | draft | KEEP |
| S06 | 24.967–30.933 | P04 Ate Susie | draft | KEEP — **says "Besh", flagged** |
| S07–S08 | 30.933–35.933 | Past dance archive (authentic) | draft | KEEP, label redrawn, +2 dB |
| S09 | 35.933–39.267 | P09 Ate Margie | draft (= clip C src 4.13–7.42, frame-identical) | KEEP |
| S10 | 39.267–43.400 | P10 Monica "Of course" | draft | KEEP |
| S11 | 43.400–47.433 | P11 Ate Leizel, phone | **clip D** src 0.90–4.93 | **REPLACED** |
| S12 | 47.433–51.733 | Rules insert | `contest_rules_poster.jpeg` | UPGRADED (owner choice pending) |
| S13 | 51.733–55.800 | P12 Monica "Walang problema" | draft | KEEP |
| S14 | 55.800–61.900 | P13 Mommy Tere | clip A src 0.04–6.14 (draft used 0.04–4.33) | KEEP + 1.73 s extension |
| S15 | 61.900–65.133 | P14 Ate Joy, Renee, Ate Ana | draft 61.9–65.13 ×1.06 | KEEP, letterbox removed |
| S16 | 65.133–70.000 | Closing event card | `paskong_pinoy_remix_program.jpeg` | UPGRADED, soft fade |

## The four new clips: KEEP / REPLACE / HOLD

| Clip | Already in draft? | Decision | Evidence |
|---|---|---|---|
| **P09 Ate Margie (C)** | Yes, 35.93–39.27 = src 4.13–7.42, frame-matched (MSE ~66 on 48×84 luma) | **KEEP draft** | Line heard: "Sama ka sa amin?" (not the script's "Gusto mo ba sumama?") — good lip sync, natural. |
| **P11 Ate Leizel (D)** | No — draft used a different take/face | **REPLACE** | Silent (Whisper finds no speech; music bed only). Phone shows an AI-rendered rules poster (garbled small text); the real poster follows 4 s later. |
| **P13 Mommy Tere (A)** | Yes, 55.80–60.17 = src 0.04–4.33 | **KEEP + extend** | "Tara na sa Paskong Pinoy Remix!" clear, in sync. |
| **P14 group (B)** | No — draft has the **same three people in black outfits** | **HOLD as alternate** | B shows prominent **Chevrolet / adidas / Manchester United** marks on the centre shirt (plus a Reebok cap), and the same letterbox opening. Draft take carries both "See you there!" lines and only a small cap logo. Swap is one line in `edl.json` if the owner prefers B's red/yellow/teal colours. |

## P04 "Mga Pangga, sumali na kayo!"

Searched all of Drive. The only Ate Susie P04 take is `flow-vids/p04_susie.mp4` (`1ZlbmQve6y_bwypo3iiWUbmtQNDDJsxTV`, 14 Nov), which the draft uses. Gemini 3 Flash and the separated vocal stem both confirm it says **"Besh, sumali na kayo!"** (Besh 26.4–27.0 s, "sumali na kayo" 27.25–28.3 s). **No "Mga Pangga" take exists.** The review keeps the approved draft's take and captions it as actually spoken; it is not presented as the new line. Owner/director decision needed — see the shot request in [FINAL_TEASER_70S_MEDIA_QA.md](FINAL_TEASER_70S_MEDIA_QA.md#p04-shot-request-for-musechatgpt).

## Not done (by design)

- **No InsightFace.** No AI shot showed a wrong identity that needed correction, and the InsightFace `buffalo_l` / `inswapper` weights are licensed for non-commercial research only, so they are not cleared for a public church promo. Archive footage untouched.
- **No new AI generations, no Suno/Muse/paid credits.**
- **No upload over the approved draft; nothing published.**
