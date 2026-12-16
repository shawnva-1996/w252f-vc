# Muse handoff: likeness remake of the 13 birthday clips

Date: 1 Dec 2026, about 09:40 Manila. From: Claude. Owner request (Shawn, 09:28): "give me a muse handoff now". The goal is for each animated clip to look like the real person.
Status: **READY FOR MUSE.** Owner approval rule: do not use paid credits without Shawn's OK. Consent for photos and animation is on record (confirmed 1 Dec 2026).

## Why this is needed

Claude scored each approved clip against the person's real photo with ArcFace face recognition (InsightFace buffalo_l, cosine similarity, 10 frames per clip). Below about **0.50** a viewer will not recognise the person. Only Ally passes clearly.

| ID | Name | Mean | Best frame | Priority |
|----|------|------|-----------|----------|
| B10 | Doc Bing | 0.22 | 0.29 | 1, remake |
| B12 | Kuya John | 0.24 | 0.28 | 1, remake |
| B09 | Catherine | 0.28 | 0.30 | 1, remake |
| B11 | Susie | 0.33 | 0.57 | 1, remake |
| B13 | Hanny | 0.40 | 0.47 | 2, remake (sunglasses, see note) |
| B01 | Naung | 0.41 | 0.44 | 2, remake |
| B05 | Ate Joy | 0.42 | 0.46 | 2, remake |
| B02 | Sabel | 0.43 | 0.45 | 2, remake |
| B06 | Rea | 0.44 | 0.51 | 2, remake |
| B08 | Juvelyn | 0.44 | 0.47 | 2, remake |
| B03 | Charie | 0.48 | 0.52 | 3, remake if quota allows |
| B04 | Sheinna May | 0.52 | 0.54 | 3, optional |
| B07 | Ally | 0.70 | 0.78 | keep |

Claude now runs a free face swap (InsightFace inswapper + GFPGAN, the Bigasan v5 route) on top of whatever clip is approved. The swap fixes only the eyes, nose and mouth. **Hair, age, face shape and build come from your clip**, so those must be right in the generation.

## The method (do all six)

1. **Use start-frame (first-frame) image-to-video.** Do not use "reference", "ingredients" or "character" modes, which redraw the person.
2. **Prepare the start frame before animating.** Extend the real photo to 16:9 (1280×720 or larger) with a festive Filipino Christmas background: parols, warm string lights, soft bokeh. Use outpainting or image editing, and **never redraw the face, hair or clothes**. Crop so the face is large, roughly a third of the frame height, and centred or a little to one side, with headroom. If your editor changed the face, discard it and redo. The animation should start already in the festive scene. Do **not** open on the original photo background and morph, as v1 did for B03 and B13, because the morph is where identity is lost.
3. **Describe the real person literally** (the traits table below). Leave out beautifying words: "cinematic portrait", "beautiful", "glamorous", "flawless skin", "young".
4. **Add the identity lock to every prompt:**
   `Keep the face, age, skin tone, hair colour and hairstyle exactly as in the first frame. Same person throughout. No makeup, beauty or age changes.`
5. **Keep the motion small:** gentle natural smile, slight head movement, eyes to camera, no head turns over about 15°, no hands near the face. Static camera or a very slow push-in. No talking, singing or lip sync. No text, logos, phones or other people.
6. **Use the first 4–5 s and make 2–3 takes per person.** Upload every take. Claude scores each one, and the take with the highest mean wins if it is at or above 0.50. Under 0.50, try again or keep the current clip with the swap.

### Prompt template

```
Landscape 16:9 single continuous shot, animated from the supplied first frame.
[TRAITS from the table].
Warm Filipino Christmas celebration: glowing parol star lanterns, string lights, soft golden bokeh, a few drifting confetti in the background only.
Gentle natural smile, subtle head movement, eyes to camera, static camera with a very slow push-in.
Keep the face, age, skin tone, hair colour and hairstyle exactly as in the first frame. Same person throughout. No makeup, beauty or age changes.
No talking, no singing, no lip sync, no text, no logos, no phone, no other people, face never covered.
```

## Traits per person (literal, from the real photo; ages are approximate)

| ID | Name | Photo (Drive ID) | Traits to put in the prompt | Notes |
|----|------|------------------|-----------------------------|-------|
| B01 | Naung | 11WjQXMQbPhMl5Hm1poWD67YK05fEFpyC | Filipino man about 30, short black hair with volume on top and short sides, round clean-shaven face, black short-sleeve button shirt | Photo is full-body, so crop to chest-up for the start frame. |
| B02 | Sabel | 1U4OZ6wN6EqN5HTYHukv8uNCHfNKX8TQA | Filipino woman about 50, straight black shoulder-length hair with side-swept bangs, fair skin, red lipstick, red spaghetti-strap dress, white flower choker | |
| B03 | Charie | 1cyOnF9YfcuaEK0xyCTOajdGVAfnBpPVp | Filipino woman about 30, wavy shoulder-length light-brown hair with wispy bangs, black spaghetti-strap dress, thin gold necklace | Photo is full-body, so crop. |
| B04 | Sheinna May | 1cTTj6o6w7iLyJzn-lxByEo7R2y25Ymoq | Filipino woman about 30, long straight black hair with a cream bow headband, wide toothy smile, caramel-brown collared top, gold stud earrings | Source is only 402×540, so upscale it cleanly first. |
| B05 | Ate Joy | 1_dNOb91bqaeC-DadZsZqO3tB2_eojcbu | Filipino woman about 40, straight dark-brown shoulder-length hair, soft closed smile, dark purple t-shirt | |
| B06 | Rea | 1jKPg3t6QO0MWBdYMVyXLdyKn-ffHFvcB | Filipino woman about 55, long straight black hair past the shoulders, red lipstick, broad smile, navy t-shirt, gold pendant necklace | Use this ID. The old ID in cast.json had a typo. |
| B07 | Ally | 1ns7u2Seby0_dDeaEXGuH2rJfnTKeXh0q | (current clip passes, keep it) | |
| B08 | Juvelyn | 1z_MCJDaQk8jcFcFkocpNVqbsJjGnYql- | Filipino woman about 30, black hair pulled back, round face, big smile, black jacket over a white top | Photo is full-body with the face small, so crop tight. |
| B09 | Catherine | 1csDyv-dllwQ5vGxxdvfWg0rZoZHMiVrx | Filipino woman about 35, long black hair with side bangs, full cheeks, red lipstick, white blouse with small black heart print | Selfie is tilted, so level it. Birthday is **Dec 18**. |
| B10 | Doc Bing | 1Uz7skMmOAGdBpNwd9WTXBg0133n6Hbq- | Filipino woman about 55, shoulder-length dark auburn-brown hair, slim face, soft closed smile, black dress with sheer sleeves, drop earrings | Photo is full-body with a very small face. Crop and upscale before outpainting. |
| B11 | Susie | 1l8XSxOcS8d5XAOujtuj-1oF2_eLe2N7- | Filipino woman about 35, long straight black hair with a centre part, calm closed-mouth expression, pink lipstick, striped white top, denim overalls, black choker | Calm face. Don't force a big smile. |
| B12 | Kuya John | 1C1dszRWZrxA23BUI6-cZ09kQkKXqiavU (+ 15cq2ZxWDRaOYPu1Gwhpo6AH9-xwAqYfF) | Filipino man about 55–60, **short grey salt-and-pepper hair**, slim lined face, closed-mouth smile, white pilot uniform shirt with gold epaulettes and a black tie | v1 made him younger with black hair. The second photo is a check only (he wears a cap there). Use this ID. The old ID had a typo. |
| B13 | Hanny | 136gHiWW8OO17tbqiGaFWb6Gn_7jXXJp6 | Filipino woman about 40, chin-length brown bob with lighter highlights, black short-sleeve top | Her only photo has **sunglasses**, so the eyes can't match. Ask Shawn for a photo without sunglasses. If none, keep the sunglasses on consistently. |

## What to return

- Upload takes to `W252F Birthday Teaser — Muse outputs` (1ObEw3TghCJnBox5UQSsnxBMmDgIWun1c) in a new subfolder `likeness_v3/`. Name them `B10_Doc_Bing_v3_take1.mp4` and so on. Upload the start frame too, as `B10_start.png`.
- Add a table to `MUSE_ASSET_MANIFEST.md` with: ID, take, Drive file ID, tool and model used, credits used, and your own QC note.
- Claude then scores every take, picks the winners at 0.50 or above, swaps and sharpens the faces, and compiles. Shawn approves before any final render.

## Do not

- Swap or paste faces yourself. Claude does that step, so there's one consistent method.
- Generate group shots of several celebrants. The finale is a collage of real portraits.
- Spend paid credits without Shawn's OK.
- Commit any photos or clips to git.
