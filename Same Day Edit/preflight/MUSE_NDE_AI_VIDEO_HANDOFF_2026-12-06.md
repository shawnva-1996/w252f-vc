# Muse: AI-generated supplementary video for the NDE (6 Dec 2026, 23:10)

**Read first:**
- `../NDE_D2_CUE_SHEET_2026-12-06.md` (measured D2 cues; FILE times, song starts about 3.6 s in);
- `MUSE_V2_HANDOFF_2026-12-06.md` (M07–M12, colours, rules);
- `../NDE_D2_CLAUDE_HANDOFF_2026-12-06.md`.

**Song:** "Iba-ibang Landas, Iisang Pamilya", Rock Festival, Take 2 (116.2 BPM, 1 bar = 2.065 s).

**Look:**
- **Fiesta Pop** on a Warm Pasko Gold base.
- Per-team colours:

  | Team | Colour | Hex |
  |---|---|---|
  | W252F | red | `#C8312B` |
  | Group Hope | blue | `#2F5FB3` |
  | Group Faith | yellow | `#F2C230` |
  | Group Love | orange | `#E8762C` |
  | N420F | green with gold | `#2E8B57` / `#E7B75A` |

## Purpose

Short AI-generated inserts that **supplement** the real footage: symbols, places, light, textures and energy. They fill
musical moments the real footage can't carry, and they add Filipino cultural colour.

**Real people and real moments always come from our footage.**

## Hard rules

1. **No people, faces, hands, crowds or dancers** in any generated shot. Never depict or imitate the real attendees,
   teams or performances.
2. **No text or logos** baked into the video. Claude adds all titles and lyrics.
3. **No bokeh discs, dust or particles that read as dirt.** Use clean light, glows, streaks and sparks with shape.
4. **The prayer bridge (110.5–135.0) gets NO generated festive content.** The real candlelight footage carries it.
5. **No spending without the owner's explicit OK.** The D2 handoff says no additional spending. For each shot:
   - try the free route first: three.js, as used for the titles, plus Muse's existing free allowances;
   - quote any paid credits (Veo, Kling, Flow or other) beside the free option in `ACCOUNT_CREDIT_LEDGER.csv`;
   - wait for approval before running anything paid.
6. **Delivery:**
   - 1920×1080, 30 fps (or higher, resampled to 30), 16:9, ProRes or high-bitrate H.264, neutral grade;
   - each clip **2–4 bars long** (4.1–8.3 s), plus 1 s of handle at each end;
   - a manifest row per clip (`SDE_ASSET_MANIFEST.md`) with sha256, the prompt and the seed (`GENERATION_LOG.md`).

## Shot list (D2 file times; Claude places each clip on the bar grid)

| ID | Shot | Lands at | Prompt direction (adapt to the tool) |
|---|---|---|---|
| **G01** | Islands lighting up | Intro 0–21 and the rap line "Mula Luzon, Visayas, Mindanao" at **209.6** | Stylised night map of the Philippine archipelago from above. Luzon, the Visayas and Mindanao light up one after another in warm gold, with thin light-paths arcing toward Singapore. Slow push-in, elegant, no labels |
| **G02** | Capiz parol close-up | Intro, into the **21.0** title hit (pairs with M07) | Macro of a handmade capiz-shell parol star lantern glowing amber in darkness. Shell panels catch light, slow rotation, shallow depth of field without bokeh balls, warm gold |
| **G03** | Rock energy burst | Chorus drop at **59.2** and final chorus drop at **233.5** | Abstract gold and amber light streaks exploding outward on the downbeat, with an electric-guitar-string glow and sparks with defined shapes. High contrast on black. Loopable after the burst |
| **G04–G08** | Team pattern backgrounds (one per team, 8 bars each) | Behind each M11 card at the first downbeat of each rebuilt block | Slow-moving woven-textile pattern in the team's colour, inspired by Filipino weaving (banig/malong-style geometry), gently shifting. Flat, rich, loopable. Use as a card or split-screen background, **not** as a replacement for dance footage. G04 red with black (W252F), G05 blue with white (Group Hope), G06 yellow with purple (Group Faith), G07 orange stripes (Group Love), G08 green with gold okir-style curves (N420F) |
| **G09** | Gongs resonating | Showcase fills and the 300.2 outro gong | Close-up of a row of brass kulintang gongs and a large agung, polished brass, vibrating, soft ripples of warm light. **No hands or mallets**; the gong is already sounding. Dark background |
| **G10** | Winner gold rain | Winner reveal at **215.5** | Shower of orange and gold light ribbons and confetti shapes (crisp, not dusty) falling through warm light, centred for the M10 winner card. Group Love orange plus gold |
| **G11** | Parol and fireworks | Biggest hit at **277.0** | Night sky over an abstract city skyline silhouette (no landmarks, no text). A giant parol star blooms into golden fireworks on the hit. Wide, celebratory |
| **G12** | Parol dimming | Outro **290.2–302.1** | The capiz parol from G02, glowing, slowly dimming to a soft ember as the music resolves. Calm, gentle, ends almost dark. This is the bed for the closing title |

**Not generated (real footage only):** the arrival trip, people, worship, the pastor, candlelight, the five performances,
the award moment, the group photo (hero at **287.2** birit), and gifts.

## Acceptance

Before anything goes into the master, the owner checks each clip on a phone and on a projector. Each must:
- carry no people, text or dust;
- match Fiesta Pop and the team colours;
- loop cleanly where marked;
- sit naturally against the real footage after the Warm Pasko Gold grade.

The render **HOLD** remains until Muse delivers and the director releases it.
