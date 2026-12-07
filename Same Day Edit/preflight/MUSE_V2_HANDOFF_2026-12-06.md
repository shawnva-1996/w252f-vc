# Muse: SDE v2 creative asset handoff (6 Dec 2026, post-event)

> **Latest selection: NDE D2 Rock Festival** — [Claude execution handoff](../NDE_D2_CLAUDE_HANDOFF_2026-12-06.md). Replaces NDE C2. Every cue below from the old song is historical/provisional; wait for measured D2 cue sheet for timing-specific versions. No extra spending. Retain M07–M12 and director HOLD.

**Read first:**
- `event_day_2026-12-06/POST_EVENT_V2_HANDOFF.md` (the v2 plan and owner decisions);
- `../SDE_C2_CUE_SHEET.md` (song timing);
- `../SDE_ASSET_MANIFEST.md` (M01–M06 specs);
- the owner's brief "Taking the SDE to v2".

**Muse's role:** Muse owns the creative assets; Claude owns the edit, the grade, the lyrics and the final assembly.

> **Update 22:30:** the NDE will use a NEW Suno song (see `../NDE_SUNO_CHATGPT_HANDOFF_2026-12-06.md`). Style and design work can proceed, but **all cue times in this file are provisional** until the new song is locked and measured. Render timing-specific versions only after that.

> **NDE lock (22:45):**
> - Visual direction **B. Fiesta Pop**.
> - **Per-team colours:** W252F red `#C8312B`, Group Hope blue `#2F5FB3`, Group Faith yellow `#F2C230`, Group Love orange `#E8762C`, N420F green `#2E8B57` with gold `#E7B75A`.
> - M11 cards are sticker-style in each team's colour. M10 winner is in Group Love orange plus gold.
> - Lyrics are a Stacked Type Wall in the team colour during each dance block. The chorus and final chorus cycle words through all five team colours. The bridge uses soft white and gold only.
> - All cue times come from the D2 map (in progress); no C2 times.

## Global rules (all assets)

1. **Format:** 1920×1080, 30 fps, delivered at the length stated. Overlays use either a pure black plate (the engine
   lumakeys them, like M02/M03) or ProRes 4444 with alpha (like the 3D titles). Also deliver a PNG proof of the peak
   frame.
2. **Look:** the owner chose **Warm Pasko Gold**: golden highlights, warm but natural, deep blacks that are not
   crushed. Keep renders neutral enough to sit under Claude's final grade. Filipino Christmas palette: capiz, parol,
   gold and bamboo accents.
3. **Generate no people, faces, hands or crowds.** This is a record of a real event. Generated content is limited to
   symbols, light, type and graphics.
4. **No bokeh discs, dust or particles that read as dirt on the screen.** The owner rejected this on 6 Dec. Light
   must be clean: washes, streaks, glows.
5. **Free route first:** three.js (the pipeline in `event_day_2026-12-06/transition3d/` and `engine/titles3d/`). For
   any paid model (fal or other), quote the cost beside the free option in `ACCOUNT_CREDIT_LEDGER` before running.
6. **Delivery:**
   - the Drive asset folder used for M01–M06;
   - an `SDE_ASSET_MANIFEST.md` row per asset with sha256, frames, plate/alpha and the cue it is timed to;
   - generation prompts and seeds in `GENERATION_LOG.md`.

## Assets to produce

| ID | Asset | Spec | Cue / use |
|---|---|---|---|
| **M07** | **Parol ignition opener** | A single 3D capiz parol in darkness lights from the centre out, with a slow push-in. The glow flares into the existing 3D opening title. 4–6 s, flare peak on the last frame. Black plate. | Ends at **0:12.57** ("Sama-sama!"), where the opening title lands |
| **M08** | **Clean light-wash transition (hero version)** | An upgrade of the three.js light wash (`transition3d/light_sweep.html`): anamorphic gold streak plus a soft warm wash, no particles. Deliver 24- and 36-frame versions, left-to-right and right-to-left. Black plate. | Section seams; every 3rd cut |
| **M09** | **Lyric lower-third style** | A design frame plus a 5 s animated sample. Max 2 lines, the 3D title's font, gold karaoke fill per word, soft shadow, 10% safe area. Bridge variant: soft fade with no fill. Claude renders the full lyric track from word timing. | All sung lines except the final birit |
| **M10** | **Winner reveal** | A 3D spotlight variant of M04 with the text **"Dayang Dayang · Group Love"** (winner verified by the owner, 6 Dec). Alpha. 4–5 s, reveal on a downbeat. | Awarding moment in S04/S06 |
| **M11** | **Team cards, refreshed** | Re-render the 5 cards with the confirmed labels and the dance name as a subtitle: W252F · Sisiwit, Group Hope · Kuratsa Pantomina, Group Faith · Itik-Itik, Group Love · Dayang Dayang, N420F · Singkil. **Card text CONFIRMED by the owner (21:55).** Same 3D style and timing as `team_T0x.mov`. | Head of each performance block. Card 2 lands on the Budots drop at **1:19.90**. Used only if all 5 performances have footage |
| **M12** | **Closing title (no credits)** | "Iisang Pasko, Iisang Pamilya" plus "6 December 2026". The owner dropped the credits card (6 Dec). Joint event: no single-group branding. Alpha or black plate. Refresh the existing closing.mov only if it improves on it. | Resolution at **4:19.10**, holding to the last frame |

## AI processing of real footage (not generation; Claude runs it as a cloud job unless Muse has a GPU environment)

- **Slow-motion:** RIFE frame interpolation at 2–4× on the strongest real celebration shot at the **3:55.59 biggest
  hit**. No generated content.
- **Sisiwit upscale:** the only Sisiwit footage is 1024×576 (owner: no better source). Upscale it to 1080p (cloud AI upscale such as Real-ESRGAN, or lanczos plus light sharpen). Never invent faces. Grade-match it to the other performances.
- **Denoise:** selective denoise, then upscale only if needed, on the few noisiest low-light Sony ZV-E10 clips.
  Never alter faces or invent detail. Run before the grade.

## Dropped

- **Candle B-roll:** the real candlelight service was filmed (Sony C0350–C0364, 14:48–15:02).
- **Anything with generated people.**

## Acceptance

Before an asset goes into the master, the owner reviews it on a phone and on a projector. Each must:
- land exactly on its cue;
- show no visible plate edges after the lumakey;
- read clearly over both iPhone and Sony footage after the Warm Pasko Gold grade.
