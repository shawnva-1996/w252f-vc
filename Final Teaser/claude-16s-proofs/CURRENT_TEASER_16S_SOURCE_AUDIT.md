# Current 16.53 s teaser: source audit (Claude, 3 Dec 2026)

Everything below was measured from the files themselves. Where something depends on hearing rather than measuring, it says so. Claude cannot listen; speech was checked with two independent Whisper passes (small + medium) on two different files, and they agree.

## 1. Files checked

| File | Drive ID | SHA-256 | Specs |
|---|---|---|---|
| Current teaser `Paskong_Pinoy_Remix_CURRENT_16s_TEASER_OWNER_UPLOAD_2026-12-03.mp4` | `1Pmjxdeob_oGnlelcF82Ce2Y2BV7yVEp2` | `bc0ad448…acceb0b` (matches the handoff) | 16.533 s, 496 frames, 512×910, 30 fps CFR, H.264 High, BT.709; AAC LC stereo 44.1 kHz 62 kbps, audio 16.46 s |
| Unedited duo footage `Paskong_Pinoy_Remix_UNEDITED_ORIGINAL_OWNER_SOURCE_2026-12-03.mp4` (owner upload 3 Dec, 13:52 SGT) | `1g1b14z-4IrQeMrDxADA4NXVsx9K_X-fK` | `79e81a2a…c5ea7a610` | 12.80 s, 384 frames, 512×910, 30 fps; AAC stereo 44.1 kHz; **speech only, no music** |
| Original event poster `paskong_pinoy_remix_program.jpeg` | `1E4eXfRAQXBx1AaqWUx0LQU1s3hrgkeF5` | n/a | 941×1671 JPEG; same artwork and wording as the poster at the end of the teaser, at 1.8× the teaser's resolution |

**Resolution note:** the unedited footage is also 512×910, so there is no higher-resolution source for the duo. All 1080×1920 renders are **upscaled** (Lanczos + light unsharp 0.35), not native 1080p.

**Alignment:** unedited footage time 0 = teaser 4.041 s (audio cross-correlation, normalised r = 0.74). Picture offset = 121 frames.

## 2. What is in the teaser, frame by frame

Frame numbers are 0-based at 30 fps. Full table: [`CURRENT_TEASER_16S_ACTUAL_EDL.csv`](CURRENT_TEASER_16S_ACTUAL_EDL.csv).

| Teaser time | Frames | What is on screen | Notes |
|---|---|---|---|
| 0.000–1.000 | 0–29 | Red velvet envelope, gold wax seal, Christmas tree bokeh | Calm, about 1 s |
| 1.000–3.067 | 30–91 | Flap opens, red smoke billows | The slow part: about 2 s with little change (frame difference 0.1–1.8) |
| 3.067–3.700 | 92–110 | Gold firework burst grows to a **white-out** | Mean luma climbs from 60 to 198 (frames 100–106); about 0.3 s near-white |
| 3.700–4.500 | 111–134 | The duo appear through sparks and bokeh, inside the parol/poinsettia/fan border | First person visible about **3.7 s** in (22% of the cut) |
| 4.500–13.467 | 135–403 | Two women in front of the CITY HARVEST CHURCH step-and-repeat, framed by the border | The real footage; slow camera push-in towards the end |
| 13.467–13.500 | 404 | Split-screen double image (the duo shown twice side by side) | 1-frame slide-transition artefact |
| 13.500–13.567 | 405–406 | **Stray template frames**: polaroids on string lights, one empty black polaroid | 2 frames, unrelated to the event: looks like a leftover from an editing-app template |
| 13.567–14.033 | 407–420 | **Near-black** (luma 2.9–23) with a thin gold streak starting | About 0.47 s, reads as a dip-to-black / blink on a projector |
| 14.033–15.500 | 421–464 | Gold light swirl builds the poster from the bottom up | Poster text is not readable yet |
| 15.500–16.533 | 465–495 | Poster complete and static | **About 1.0 s of readable poster**; only one poster layout appears (the earlier "two layouts" note was the build-up animation) |

## 3. What the two women say

Heard by two Whisper passes on the teaser mix and again on the clean unedited footage. Times are teaser time, ±0.2 s. **Not yet checked by a human ear; Adrian should confirm.**

| Teaser time | Words |
|---|---|
| 4.4–5.8 | "Mga kapatid!" |
| 6.0–6.9 | "**2 days to go na lang!**" |
| 7.2–7.9 | "Christmas party na!" |
| 8.2–9.4 | "Ready na ba kayo?" |
| 9.6–10.0 | "Kami?" |
| 10.6–11.6 | "Ready na ready na!" |
| 11.9–13.2 | "See you there!" |

**Date warning:** "2 days to go" is spoken in the original recording, not added text. It is only true if the video goes out on **Friday 4 December** for Sunday 6 December. On Thursday 3 Dec it is 3 days; from Saturday it is wrong. Claude did not change or cut any words. If it has to post on another day, the director needs to decide whether to trim that phrase (a J-cut can hide it) or re-record it.

## 4. Audio measurements (current teaser)

| Measure | Value | How |
|---|---|---|
| Integrated loudness | **−8.0 LUFS** | ffmpeg ebur128 |
| True peak | **+1.6 dBTP** | ebur128 / astats |
| Loudness range | 5.0 LU | ebur128 |
| Decoded samples ≥ 0 dBFS | 1,425 (all between 4.0 and 13.2 s) | numpy on the decoded PCM |
| Flat-topped (hard-clipped) runs | none found (astats flat factor 0) | astats |
| Music bed under speech | yes, continuous: mid level stays about −9 dB in the gaps between phrases | 100 ms mid/side RMS |
| **Audio drop-out** | 13.30–13.50 s falls to −45 / −68 dB | 100 ms RMS |
| Audio ends | 16.46 s (picture 16.53 s): last 70 ms silent | ffprobe |

**Reading:** the mix is limited very hard and the AAC encoder overshoots above full scale. There are no flat-topped clipped runs in the decode, so lowering the gain alone would remove the overs, but it would not bring back the speech the limiter pushed into the music. The real fix was to use the clean unedited voices (section 5). Whether the current teaser *sounds* distorted still needs a listen on a phone.

**Unedited footage:** −17.6 LUFS, true peak −1.1 dBTP, speech only, no clipping.

## 5. Music and rights

- The music under the duo has **not been identified**. It is not separable from the current teaser except with AI stem separation (MDX-Net Kim_Vocal_2, used only as a ducked bed in the proof). Shawn confirmed on 3 Dec 2026 that the teaser is **personal use only, not commercially distributed**, so the unidentified music is not a release blocker.
- The envelope opening and the poster sparkle sounds come from the current teaser's own mix and keep whatever licence they already have.
- Per the handoff, the old Suno score (Free plan, non-commercial) was **not** brought in.

## 6. Picture checks

- **Faces:** OpenCV face boxes on frames 130–400 sit at y 550–820 (of 1920) in the upscaled frame. Graphics are placed below y 1220 (hero words) or over the poster only.
- **Identity:** the two women are not named anywhere. Their names are not verified from the footage, and no face recognition was run.
- **Face integrity:** no face swap, no generation, no retouching. Only the whole frame is scaled (a 7% landing push, then back to 100%).
- **Detail:** this is native 512 px phone footage, so it is soft at 1080×1920. Sharpening was kept light (unsharp 0.35) to avoid plastic-looking faces.
