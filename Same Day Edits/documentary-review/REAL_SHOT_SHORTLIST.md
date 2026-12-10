# Verified real creative-shot shortlist (W252F-VC documentary)

**Source inventory:** `~/workspace/w252f-vc/staging/creative-shot-index/2026-12-06_drive_review_queue.csv` — 181 Drive entries (69 SONY_ORIGINALS, 34 KATH_CAM, 24 RONN, 15 JOHN, 13 BTS, 10 PRAYER_WORSHIP, 10 AWARDS, 2 TALENT_5, 2 VIDEO_ROOT, 1 TALENT_1_2, 1 TALENT_3_4). C0386 is confirmed MISSING from the inventory.
**Source windows:** `2026-12-06_v5_source_windows.csv` — 66 documented v5 windows.

## Verification status — read this first

**Every window below is V5-EDL-DOCUMENTED, not motion-verified.** Each row of the windows CSV carries the note "Review original moving frames; focus/zoom classification unverified". The subjects and technique labels are the v5 EDL's documentation, not a fresh visual verification by this worker. The windows were QC-checked for the v5 (pan/blockiness values are recorded per window), but their creative classification (rack focus, reveal, etc.) has not been re-verified by watching the originals.

**The Sony-first creative-shot register LANDED 10 Dec 2026** (69 of 69 Sony originals reviewed, 23 ranked shots, all dense-verified) — see §5 below and `sony-review/creative-shot-register.md` + `.csv`. Its findings are folded into the production script v2.2 (G16 replaced by real C0363 at D01; G17 replaced by real C0319/C0364; media cd0fc81e resolved to C0328.MP4). No Sony original remains unreviewed; C0386 is missing.

**Media-ID locator:** windows cite the NDE engine media ID (e.g. `979763f9`) + source in/out. The Drive original filename must be resolved from the engine's clip manifest at conform time. No media-ID → filename manifest was found in the workspace or the repo; do not guess filenames from IDs. **Resolved 10 Dec 2026 via the Sony register:** media `cd0fc81e` = `C0328.MP4` (window match, source_in 8.2 s). **Possible, unconfirmed:** media `e94f2fc8` = `C0364.MP4` (may be that source or a second take). All other IDs remain unresolved.

## Shortlist by script section

### A — Anticipation (title/arrival)

| Media ID | Src in | Subject (documented) | Technique (documented) | Script shot | QC note from v5 |
|---|---|---|---|---|---|
| cd0fc81e | 8.2 s | Backdrop reveal (after the ceiling-light pan) | REVEAL_AFTER_PAN | A03, B03 | Pan 3.9 → use post-pan frames only |
| c1b6980b | 0.5 s | LED wall at the Suntec entrance | HYPERLAPSE | B01 | — |
| c1b6980b | 8.7 s | Escalators up to the 606 door | HYPERLAPSE | B02 | — |
| 9b6793fe | — | (N01 open) | UNCLASSIFIED | B01 fallback | — |

### B — Fellowship (greetings)

| Media ID | Src in | Subject (documented) | Technique (documented) | Script shot | QC note from v5 |
|---|---|---|---|---|---|
| 979763f9 | 10.2 s | Greetings and hugs | REACTION_INTERACTION | B06 | — |
| 9f96f27d | 157.6 s | — | UNCLASSIFIED | B07 | Pan 19.3 → 1.4, blk 1.24 |
| 9f96f27d | 0.5 s | — | UNCLASSIFIED | B07 | — |
| 281002e4 | 9.0 s | — | UNCLASSIFIED | B08 | — |
| 712174a7 | 0.2 s | — | UNCLASSIFIED | B08 | — |
| b9962044 | 3.0 s | — | UNCLASSIFIED | B04 | — |
| f5c05328 | 1.0 s | — | UNCLASSIFIED | B04 | — |
| 10c87d86 | 0.1 s | — | UNCLASSIFIED | B04 | — |

### C — Worship

| Media ID | Src in | Subject (documented) | Technique (documented) | Script shot | QC note from v5 |
|---|---|---|---|---|---|
| b3280237 | 0.5 s | "Sa tunog ng gitara" | INSTRUMENT_CUTAWAY | C01 | — |
| 92f8b222 | 262.4 s | "Mga kamay ay sabay na itinaas" | WORSHIP_CUTAWAY | C02 | Pan 22.8 / blocky 1.38 → re-cut pan 2.4 / blk 1.28 in v5 |
| 92f8b222 | 113.5 s | — | WORSHIP_CUTAWAY | C03 | — |
| c4171089 | 7.5 s | Belt: worship leader arm raised | UNCLASSIFIED | C03 fallback | — |
| 2028df5d | 40.8 s | — | UNCLASSIFIED | C04 | Pan 8.7 / blocky 1.33 → 0.6 / 1.15 |
| 07544250 | 11.1 s | — | UNCLASSIFIED | C04 | Pan 21.1 / blocky 1.31 → 3.3 / 1.22 |

### D — Faith / reflection (pastor, candles)

| Media ID | Src in | Subject (documented) | Technique (documented) | Script shot | QC note from v5 |
|---|---|---|---|---|---|
| d91972cf | 13.5 s | The Word (pastor A-roll) | PASTORAL_A_ROLL | A02, D03 | — |
| 087633f8 | 19.0 s | Pastor praying (solemn) | PRAYER_CUTAWAY | D02 | Pan 8.6 → 3.4, blk 1.22 |
| 3585cb5c | 7.4 s | Candle close-up | DETAIL_CLOSEUP | D03, D04 | Pan 13.0 / blocky 1.85 → 2.6 / 1.19 |
| e94f2fc8 | 26.4 s | Keyboard by candlelight | DETAIL_INSTRUMENT | E01, C01 fallback | Pan 9.0 / blocky 2.01 → 1.1 / 1.09 |
| 2f8de86b | 5.9 s | — | UNCLASSIFIED | E01 | Pan 23.4 / blocky 1.84 → 4.7 / 1.15 |

### F — Cultural celebration (dance pool; team mapping PROVISIONAL)

Team mapping inferred from the vocal-song team-call times (NDE cue sheet: W252F 135.0 s, Hope 155.2 s, Faith 163.5 s, Love 169.5 s, N420F 180.5 s) matched to the v5 windows' output positions. **Confirm each window's team identity by viewing before locking any team card.**

| Media ID | Src in | V5 output | Provisional team | Script shot |
|---|---|---|---|---|
| f98fc617 | 5.2 / 14.2 / 23.2 / 32.2 s | 133.5–151.7 s | W252F — Sisiwit | F01 |
| 2293701f | 5.2 / 27.7 s | 153.7–159.9 s | Group Hope — Kuratsa Pantomina | F02 |
| 5ffdccd1 | 26.9 s | 161.987 s | Group Faith — Itik-Itik | F03 |
| 90d05404 | 8.1 / 22.0 / 27.1 s | 167.7–178.5 s | Group Love — Dayang Dayang | F04 |
| 29f40328 | 106.6 / 220.5 s | 196.6–203.4 s | N420F — Singkil | F05 |
| 03b83111 | 8.0 s | 190.432 s | Crowd cheering (N420F block) | F05 |

**Large-file session 10 Dec 2026:** the full-length takes of three dance teams are now reviewed — C0369 is the full Itik-Itik (F03), C0370 is the Dayang-Dayang (F04), C0371 is the complete Singkil (F05). All three are pan/static coverage with no creative arc: C0369/C0370 are pan candidates (owner approval if used for the 2:12–3:35 dance block), C0371 is not creative. The team identities above are still provisional — confirm by viewing before locking any team card.

### G — Joy / gratitude

| Media ID | Src in | Subject (documented) | Technique (documented) | Script shot | QC note from v5 |
|---|---|---|---|---|---|
| 90d05404 | 214.8 s | The winners, real footage ("Kayo ang panalo!") | DANCE_PERFORMANCE | G01 | Pan → 1.2, blk 1.20 |
| ea498f51 | — | "Pero bawat grupo, may husay": all performers (still; the video pans) | GROUP_STILL | G02 | **Pan exception — owner to approve** |
| d05ac4e8 | 14.1 s | Applause lift (live sound) | LIVE_APPLAUSE | G03 | Pan → 3.3, blk 1.14 |
| 38454958 | 10.7 s | Dance circle | CELEBRATION_ACTION | G04 | Pan → 3.4, blk 1.16 |
| ea961aec | 7.0 s | "Regalo at ngiti ng nagwagi" | UNCLASSIFIED | G05 | Pan 16.9 / blocky 1.56 → 4.0 / 1.17 |
| 60915db1 | 10.2 s | "Sa birthday": candles lit | DETAIL_CANDLES | G06 | Pan 14.9 → 0.9, blk 1.08 |
| 60915db1 | 50.8 s | — | DETAIL_CANDLES | G06 | Pan 10.7 → 1.1, blk 1.13 |
| 03b83111 | 47.3 s | Prayer over the celebrants | UNCLASSIFIED | G06 fallback | Pan 18.9 → 0.8, blk 1.17 |

### H/I — Final reflection and hero photo

| Media ID | Src in | Subject (documented) | Technique (documented) | Script shot | QC note from v5 |
|---|---|---|---|---|---|
| 0f1ebacf | 0.5 s | — | UNCLASSIFIED | H01 | — |
| a2795a1f | 11.8 s | — | UNCLASSIFIED | H01 | Pan 10.6 → 5.3, blk 1.12 |
| 872b34cf | 19.9 s | "Sama-sama sa isang malaking larawan" | UNCLASSIFIED | H03 | Pan 6.1 → 3.2, blk 1.11 |
| a8752e93 | 0.2 s | **HERO: whole-event group photo (all teams)** on the 287.2 file-time birit | HERO_GROUP_SHOT | I01 | — |

## 5. Sony-first verified shots — FINAL register (10 Dec 2026)

**Register:** `sony-review/creative-shot-register.md` + `creative-shot-register.csv` (70 rows). Method: smallest-first downloads (61 files, 3.65 GB, 4 GB cap) plus a large-file session 10 Dec 2026 (8 files, ≈9.0 GB, one at a time outside the cap), contact sheet per clip (1 fps ≤14 s, 0.5 fps above; 0.2 fps for the 18–20-min sermons C0349/C0348), dense native-rate strips (3–5 fps) for every ranked shot, one Gemini video cross-check (C0335). Clips are 1080p25 H.264, measured bitrate ~18.4 Mbps (not ~35 Mbps as noted early in the session). **Coverage: 69 of 69 reviewed; 0 unreviewed** (C0348 took 6 download attempts); **C0386 confirmed MISSING** (no Drive ID). **used-in-v5 is UNKNOWN for all rows** — v5 media IDs match no hash of filename, Drive ID or file bytes; match by viewing, not by ID.

### Ranked shortlist — 23 unique shots (all dense-verified)

| Rank | File | Arc (source-relative) | Technique (verified) | Script pairing |
|---|---|---|---|---|
| 1 | C0335.MP4 (12.48 s) | 0.0–6.5 s | Defocus → rack focus → tilt-down + pull-back → full "Paskong Pinoy REMIX" backdrop reveal; hold stable to 12.5 s | Opening / N02 backdrop reveal; G2 quiet start or pre-Q1; G13 bridge alternative (real light, not smoke) |
| 2 | C0333.MP4 (10.56 s) | 0.0–7.0 s | Defocus → rack focus onto glass fairy-light bulb → pull-back + tilt-down → backdrop with parol stars; hold 7–10.6 s | Same as C0335 (second take, arguably cleaner rack); G18 complement (real parol stars) |
| 3 | C0363.MP4 (11.52 s) | 0.0–4.0 s | Macro LED candle flame → optical zoom-out, singer + mic enters ~2.6 s; stable two-shot 4–11.5 s | **D01 (script v2.2): replaces G16** — the real-candle bridge before Q2 |
| 4 | C0357.MP4 (9.6 s) | 0.0–7.5 s | Only true two-way rack focus in the set: flame ↔ singer + projected "Silent Night" lyrics; round trip to 9.6 s | D01 alternate; candlelight carol moment; near-silence ~1:40–2:03 |
| 5 | C0364.MP4 (18.24 s) | 0.0–8.0 s (+ hands macro 13–16 s) | Defocused keys → rack → keyboard player reveal; fast push-in 11–13 s blurred — use settled 13–16 s macro | **G17 replacement** (real keyboard detail ~2:03–2:09); may be the source of v5 e94f2fc8@26.4s (unconfirmed) |
| 6 | C0361.MP4 (14.88 s) | 0.0–10.0 s | Macro flame → pull-back through near-dark (2.5–5 s, honest unit, do not cut mid-arc) → candlelit congregation; pan tail 10–14.9 s (owner approval) | D04 silence window or final reflection 4:22–4:35 |
| 7 | C0359.MP4 (23.52 s) | 0.0–6.0 s | Macro flame → dark passage, bokeh dots → wide candlelit congregation; brief focus-breathing 4.5–6 s; pan tail (owner approval) | **D04 fallback** — best wide candle shot |
| 8 | C0360.MP4 (29.28 s) | 0.0–7.0 s | Longest flame hold (0–4 s, near-abstract warm blur) → dark/bokeh → congregation racks sharp; pan tail (owner approval) | D04 alternate; 0–4 s blur as abstract light texture (G13-adjacent, not smoke) |
| 9 | C0362.MP4 (42.24 s) | 0.0–7.0 s | Flame blur → sharpens → pull-back, flame shrinks to a dot → two women with candles resolve; cleanest pull-back of the four takes | **D04 fallback** — alternate to C0359 |
| 10 | C0328.MP4 (9.12 s) | 0.0–7.0 s | Ceiling light → smooth tilt-down → garland → full backdrop; hold 7–9.1 s | **A03/B03 source (media cd0fc81e, resolved)**; v5 mislabels this as a pan — it is a tilt |
| 11 | C0329.MP4 (7.68 s) | 0.0–5.5 s | Same tilt-down reveal, quicker; woman's head in bottom of hold from 4.5 s | B03 alternate (C0328 is cleaner) |
| 12 | C0316.MP4 (6.72 s) | 0.0–5.0 s | Two hosts (red + blue Filipiniana) pull-back to wide with 606J sign + QR stand | Opening / arrival establishing |
| 13 | C0322.MP4 (6.24 s) | 0.0–6.2 s | Push-in through the waving registration line; woman in green passes foreground left; ends on trio waving | G14 real bridge (greetings/hugs ~0:42–0:45); B06 Sony coverage of the same beat |
| 14 | C0321.MP4 (12.0 s) | 0.0–10.0 s | Slow push-in (physical camera move) to a small child's face; strongest human close-up in the set | Fellowship / family beat; quiet passage or photo-swell lead-in |
| 15 | C0378.MP4 (9.6 s) | 0.0–6.0 s | Woman in gold Filipiniana (back) walks away as camera pulls back, dancers forming up; pan tail 6–9.6 s (owner approval) | Pre-dance formation beat (~2:09–2:12, G15 bridge position); **E02 real complement** |
| 16 | C0319.MP4 (19.2 s) | 0.0–7.0 s | Two guitarists, slow zoom-in tightening to the capped guitarist; 8–19 s is pan coverage (not part of the arc) | **G17 replacement** (real guitar detail ~2:03–2:09); C01 fallback |
| 17 | C0383.MP4 (7.68 s) | 0.0–7.7 s | Whole-group photo, very slow subtle zoom-out (~10–15%); verify on a big screen before using as closing pull-back | **I01 fallback** — alternate to hero a8752e93 (a different group shot) |
| 18 | C0315.MP4 (12.96 s) | 3.0–13.0 s | Hosts: zoom-out to wide (5–8 s) then zoom-in back to medium (8–13 s); pan lead-in 0–3 s excluded | Opening / arrival; sub-arcs usable separately |
| 19 | C0317.MP4 (34.08 s) | 5.0–12.0 s | Slow zoom-in on two hosts; mirror opening 0–4.5 s (videographer visible — owner call) | Opening / arrival |
| 20 | C0345.MP4 (372.00 s) | 42.5–50.5 s | Guitar push-in → sharp macro hold on hands/strumming (44.5–48.5 s) → pull-back; complete round trip, settled hold | **G17 replacement** — best real guitar macro in the set; worship/musicians build |
| 21 | C0347.MP4 (246.24 s) | 127.0–131.5 s | Slow zoom-in on the woman singer (Filipiniana bolero, parol stars), medium → medium-close; ends in a whip-pan — cut by 131.5 s | Worship/singer beat; pairs C0345 (same worship set) |
| 22 | C0384.MP4 (8.16 s) | 0.0–8.2 s | Lateral track/pan along the birthday-cake line, ends on a smiling close-up | **Pan — owner approval required**; birthday-cake beat |
| 23 | C0358.MP4 (0.96 s) | 0.0–0.96 s | Single flame fragment; too short to judge motion | Lead-in flash before C0363 only; never standalone |

### G13–G18 verdicts (from the register)

- **G16 crystal prism → REPLACE with real candle footage** (strongest replacement case): C0363 (rank 3) is now D01 in script v2.2; C0357/C0359/C0360/C0361/C0362 cover the silence/reflection windows. G16 stays in the package as the D01 fallback only.
- **G17 guitar/gong → REPLACE**: C0319 + C0364 + C0346 static guitar close-ups + **C0345 (rank 20, guitar push-in → macro hold → pull-back — best real guitar macro in the set)**. G17 was never generated; it stays ungenerated.
- **G15 woven fibres → complement, not replace**: real banig/fan/palay texture in C0335/C0333; C0378 dancers forming up; C0321/C0337 woven Filipiniana fabrics. The five-colour woven-fibre metaphor itself is not in the footage.
- **G18 capiz parol → complement, not replace**: real parol stars on the backdrop (C0335/C0333/C0328/C0329, wide not macro). G18 stays optional — reuse G02/G12 if a parol macro is wanted.
- **G13 smoke in glass → NOT replaceable**: no smoke anywhere in the 69 reviewed clips. Closest texture is C0360's 0–4 s near-abstract warm flame blur — a light texture, not smoke.
- **G14 five rings → NOT replaceable**: no rings in any footage. C0322 is the real greetings bridge; it complements the metaphor, it does not replace it.

### Pan-only candidates (33; owner approval required, not default exceptions)

Strongest content: **C0352** (raised hands in prayer 8–14 s, laying-on-of-hands 16–21 s), **C0350/C0353** (pastor praying/laying hands), **C0368** (folk dancers, purple/yellow/blue skirts), **C0369** (the full Itik-Itik dance, same team as C0368), **C0370** (Dayang-Dayang folk dance, orange/pink striped skirts), **C0344** (richest congregation-worship coverage in the set), **C0354** (slow pan across the clapping congregation, close faces 16–24 s), **C0387** (birthday cake sharing), **C0385/C0388** (cake line / fellowship). Full list in the register CSV (status `CANDIDATE - PAN`): C0330, C0337, C0367, C0375, C0376, C0377, C0379, C0380, C0381, C0382, C0385, C0388, C0318, C0323, C0326, C0339, C0352, C0366, C0372, C0373, C0354, C0387, C0314, C0338, C0368, C0313, C0350, C0353, C0355, C0384, C0370, C0369, C0344.

**Correction from the final pass:** C0355 was demoted — the interim contact-sheet read ("guitarist close-up 8–11 s") was wrong; dense checks show a walkthrough/pan to a static keyboard player. This is why every ranked shot got a dense check.

### Not creative / reject (14)

Not creative (13): C0312 (static stage wide), C0331 (static waving), C0340, C0343 (static solo dancers), C0320 (mostly static keyboard/singer), C0342 (static dance + whip-pan repositioning at 8 s), C0374 (static stage, gift presentation), C0341 (static stage, band + dancer), C0346 (band rehearsal; static guitar close-ups 6–12 s usable as G17 detail), C0351 (long static prayer coverage), C0371 (complete Singkil, mostly static wide — only full-length Singkil coverage), C0349 (18-min sermon recording; stepped reframes — Q1–Q3 quotation source, straight coverage), C0348 (20-min sermon recording, the opening; stepped reframes — Q1–Q3 quotation source, straight coverage). Rejected — artifact (1): C0336 (camera blocked/covered, floor + feet).

### What this changed in the script (v2.2, 10 Dec 2026)

- **D01:** G16 → C0363.MP4 0.0–3.0 s (real candle macro → singer); G16 is now the fallback. AI symbolic drops 14.0 s → 11.0 s; real footage ≈ 270 s → ≈ 273 s.
- **C01/G17:** G17 confirmed replaced — fallbacks now C0319 (guitarists) and C0364 (keyboard); G17 stays ungenerated.
- **A03/B03:** media cd0fc81e resolved to C0328.MP4 (rank 10); the v5 "pan" label was wrong — the move is a tilt-down. C0329 is the alternate take; C0335/C0333 are the stronger rack-focus reveals.
- **B05/B06:** C0322.MP4 (rank 13) is the verified Sony coverage of the greetings beat — not a confirmed ID match for 979763f9.
- **D04:** fallbacks now C0359 (widest candle reveal) and C0362 (cleanest pull-back); C0361 only as a whole arc.
- **E02:** C0378.MP4 (rank 15) is the real complement to the G15 weave.
- **I01:** C0383.MP4 (rank 17) is the fallback hero photo — a different group shot, verify before substituting.
- **30-second proof** is now D01–D04: candle → Q2 → silence (not crystal).
- **Large-file session (10 Dec 2026):** two new ranked arcs — C0345 guitar macro (rank 20) strengthens the G17 replacement; C0347 singer zoom-in (rank 21) is a new worship/singer beat. No script changes made by this session — register update only, no render, no push.

### Still open

- Owner decisions on the 33 pan candidates and on G13/G14 (keep generated or cut).
- The remaining 112 non-Sony inventory entries (JOHN / KATH CAM / RONN / BTS / PRAYER_WORSHIP / AWARDS) are still unreviewed beyond the v5 windows.

## What this shortlist is NOT

- The v5-window tables above (§§A–H/I) are not a verified creative-shot register: no window there has been re-watched at native frame rate by this worker for focus/zoom classification. The Sony-first register (§5) IS the verification step for the 69 Sony originals it covers.
- It does not claim team identity for F01–F05 beyond the provisional inference noted above.
- It does not include JOHN / KATH CAM / RONN / BTS / PRAYER_WORSHIP / AWARDS folders beyond the v5 windows — those folders hold 112 of the 181 inventory entries and have not been reviewed for this cut. The Sony register covers Sony originals; the remaining folders are a known unreviewed gap (see the limitations report).
