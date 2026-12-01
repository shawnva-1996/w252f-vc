# Muse handoff: Final Teaser v5, new scenes and animations

**From:** Claude (editor), for Kathryn (owner), 2 Dec 2026, 07:15 Manila.
**Project:** W252F "Paskong Pinoy Remix" Final Teaser, a 9:16 vertical cut of about 58 s. The story and reasons are in [V5_STORY_AND_MUSE_BRIEF.md](V5_STORY_AND_MUSE_BRIEF.md).
**Approved by the owner:** use Muse video generation, or Google Flow through Muse's cloud browser, to make the shots below. No paid credits without asking the owner first.

## What already exists (do not remake)
These are in Drive `Final Teaser/Muse Transitions v2/` and all passed:
- M1: Monica bridge
- M2: phone push-in with a green screen
- M4: parol light sweep
- M5: gold bokeh loop
- M6: confetti burst
- M7: parol arch end-card background

M3 (the picture frame) is no longer used.

## Rules for every new shot
1. **9:16 portrait, at least 1080×1920.** If the tool makes 720×1280, upscale with Lanczos. 24 or 30 fps, one continuous take, no cuts, no letterbox or black bars.
2. **Same person, same look.** Follow the **Likeness** section below: references, agent instruction and face check.
   - Make every people shot **image-to-video from the exact start frame named below**. Export that frame from the Drive clip at the given time as a PNG and save it next to the take.
   - Keep the outfit, hair, glasses, jewellery and room.
   - **Face check:** compare the face in the first, middle and last frames with the start frame. Reject a take where the face changes: younger, rounder, or a different nose or eyes. (Last night's P04 retake drifted younger.) Make at most 2 takes per shot. If both fail, report it and skip; the editor has a fallback.
3. **No new dialogue.** Natural room tone, laughs or "whoo!" only. No words, no singing, no music bed.
4. **No on-screen text, captions or watermarks.** Existing outfit logos are fine (the owner said not to worry about logos), but do not add new ones.
5. **No new people** in people shots. Animation shots have no people at all.
6. **Green screens** must be flat #00FF00, evenly lit, with sharp edges and no reflections. **Overlay animations** go on pure #000000 black.
7. **Deliver** to Drive `Final Teaser/Muse Transitions v2/` using the exact file names below. Add a row per take to `MUSE_V2_ASSET_MANIFEST.md`: prompt, tool and model, credits, resolution, which take, and the face-check result.

## Likeness: reference images and the InsightFace pass (owner, 2 Dec 07:13)
The owner wants each animated person to be **the right person** and to **flow with the whole scene**. Every people shot (N1–N3) gets three things.

### 1. Correct reference images, attached to every generation
Use Flow's **"Frames to video"** with the start frame, **plus "Ingredients" (reference images)** for identity. In Muse video, attach the same set as reference images. Take every image from the person's **own approved footage in the 70 s draft**, never from a newer AI take, because takes can drift.

| Person | Start frame (scene + pose) | Identity references (clear, frontal, eyes open) | Scene reference |
|---|---|---|---|
| **Ate Susie** (N1) | Draft **28.50 s**, right after her line, laughing | Draft **26.20 s**, **27.00 s** and **28.80 s** | Draft 27.0 s (tree, lighting) |
| **Monica** (N2) | Draft **1.00 s** | Draft **1.00 s**, **4.62 s** and **41.50 s** | Draft 1.0 s |
| **Monica** (N3) | Draft **52.60 s** | Draft **1.00 s**, **41.50 s** and **52.60 s** | Draft 52.6 s (room) |

- "Draft" means `Paskong_Pinoy_Remix_Final_Teaser_APPROVED_DRAFT_70s_2026-12-01.mp4` (Drive `1a1mdDDcQskUbo2YCV_BmY2phJu3cqHLa`).
- Export each frame as a full-resolution PNG and save it in `Muse Transitions v2/refs/` as `<shot>_<role>_<time>.png`.
- **N1 changed:** it now starts from the *draft's* Ate Susie, not the P04 retake, because that retake drifted younger.

**Agent instruction (paste into every people-shot prompt):**
> Use the attached reference images as the identity source. This is the same real person in all of them. Keep her face exactly: face shape, eyes, eyebrows, nose, lips, skin tone, age, glasses, hair colour and grey streaks, hairline, and jewellery. Do not make her younger, slimmer or more "beautified". Keep the same outfit, room, Christmas-tree bokeh, colour temperature, lens and camera height as the start frame, so the shot cuts seamlessly into the existing scene. Natural, small, believable movement only. No text, no new people, no speech.

### 2. Face check (Muse, before delivery)
- Compare frames at 0 %, 25 %, 50 %, 75 % and 100 % against the identity references, using ArcFace or InsightFace similarity if available, otherwise by eye.
- **Pass:** similarity **≥ 0.60** at every checkpoint, eyes open, and no morphing.
- Log the five scores in the manifest.
- Make at most **2 takes** per shot. If both fail, deliver the better one marked `NEEDS_SWAP`.

### 3. InsightFace pass (editor, after delivery)
**Who does it:** Claude, by default (owner, 2 Dec 07:14). **Muse delivers its takes without a face swap**, as raw generations. Muse may also send its own face-corrected version, as `<file>_muse_swap.mp4` next to the raw take. Claude compares ArcFace scores and looks at both by eye, and uses Muse's version only where it is equal or better.

The editor (Claude) runs the same face pass that was used for the birthday video on every people take, including the P04 "Mga Pangga" retake:
- InsightFace detection, inswapper with the person's own draft face as the source, then GFPGAN restoration blended at about 50 %.
- It only tightens likeness to the same real person: the hair, outfit and movement stay from the take.
- The ArcFace score is checked before and after, and the pass is kept only where it improves the score **and** looks natural by eye.

**Conditions:**
- The owner confirms that the participants consent to the AI likeness.
- The InsightFace inswapper model weights are licensed for **non-commercial use only**. That suits this church event teaser. Re-check before any paid or commercial use.
- Authentic dance footage is **never** face-swapped.

## A. New scenes (Google Flow or Muse video, image-to-video)

### N1 — Ate Susie shows her phone (2 s), `N1_susie_shows_phone_take1.mp4`
- **Start frame:** the 70 s draft at **28.50 s** (the real Ate Susie, right after her line). See the reference table above. The editor matches it to the P04 retake with the InsightFace pass.
- **Action:** she keeps smiling, lifts a smartphone from just below the frame and turns its screen squarely to the camera by **1.2 s**, then holds it steady to 2.0 s. The screen is **flat #00FF00 green**: no UI, no reflections. Her face stays visible above or beside the phone.
- **Camera:** locked, with a very slight push-in. Same tree bokeh and lighting.
- **Prompt starter:** "The same young Filipina woman in the white striped off-shoulder top, denim overalls and crescent choker, smiling warmly, lifts her smartphone and turns the screen toward the camera, screen is solid bright green, warm Christmas tree bokeh behind, locked camera, natural motion, no text."

### N2 — Monica dances along (2.5 s), `N2_monica_dances_along_take1.mp4`
- **Start frame:** `Paskong_Pinoy_Remix_Final_Teaser_APPROVED_DRAFT_70s_2026-12-01.mp4` at **1.00 s** (Monica, before her first line).
- **Action:** watching her phone, she bursts out laughing, bounces her shoulders to an unheard beat and raises one hand in a small cheer.
- **Keep:** her glasses, grey-streaked hair, and red top with white pattern. She is seated, with the same tree bokeh. Locked camera.
- **Prompt starter:** "The same Filipina woman with clear glasses and grey-streaked long hair in a red and white patterned top, seated, looking at her phone, laughs joyfully and dances in her seat, shoulders bouncing, raises one hand in a cheer, warm Christmas lights bokeh, locked camera, no text."

### N3 — Monica tries a dance step (3 s), `N3_monica_practice_step_take1.mp4`
- **Start frame:** the same draft at **52.60 s** (Monica, just before "Walang problema").
- **Action:** she stands, tries a simple Filipino-fiesta step (sway, clap, half turn), stumbles playfully, laughs at herself, then does it right with a big smile.
- **Framing:** medium-wide, with the whole upper body in frame and the same room and top. Slow push-in.
- **Note:** if standing up from the start frame looks unnatural, start from a standing pose that matches her outfit and room, and still run the face check.

### N4 (optional) — The phone in a hand by the tree, second angle (2 s), `N4_phone_pushin_b_take1.mp4`
The same idea as M2, from over Monica's shoulder: her red-and-white sleeve is visible, and she holds the phone. The camera pushes into a **flat green screen** until it fills the frame by 1.6 s. This is used for the program poster, so the dance and poster phone shots don't look identical.

## B. New animations (no people, Muse video or CGI)

### A1 — Border twinkle overlay (10 s loop), `A1_border_twinkle_loop_take1.mp4`
- Small warm-gold twinkles and soft star glints on **pure black**, placed **only** where the branded border's parol stars and lanterns sit. The editor aligns the overlay; the border image is in project files as `BRAND_FRAME_border.jpg`.
- The top band (y 0–200) and the bottom corners need the most glints. **The centre stays fully black.**
- Must loop seamlessly.

### A2 — Border light shine (1.5 s), `A2_border_shine_take1.mp4`
A soft diagonal band of warm light sweeps left to right across the whole frame, on **pure black**, for a "shine across the border" on big beats. Thin and elegant, not a big flare.

### A3 — Flash-frame light leak (0.6 s), `A3_light_leak_take1.mp4`
A warm amber-and-red film light leak blooms and fades in 0.6 s on **pure black**. It is used as a quick flash on the drum hits inside the dance beats.

### A4 — Cold-open parol flare (1.2 s), `A4_coldopen_parol_flare_take1.mp4`
A single glowing parol star rushes toward the camera from the centre and blooms into white-gold light that fills the frame, on **pure black**. It opens the teaser before Monica's first line.

## Priority
N1 → N2 → A1 → A3 → N3 → A4 → A2 → N4.

## When done
Post a one-line note in the manifest, "v5 batch complete", listing any shot that failed the face check. The editor then makes 5-second proofs inside the branded frame for the owner before the full render.
