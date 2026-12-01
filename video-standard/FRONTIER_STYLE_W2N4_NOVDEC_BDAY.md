# Frontier video style: "W2 and N4 Nov Dec bday video" (v5, 1 Dec 2026)

**Status:** baseline for all future video edits, set by Kathryn on 1 Dec 2026, 9 pm (Manila). **Management has not approved it yet**, so treat it as the working baseline until they do. When they approve it, change this line and add the date.

**How to call it:** if someone says *"make it to the W2 and N4 Nov Dec bday video standard"*, *"frontier style"* or *"same standard as the Nov Dec bday video"*, follow this file.

**Reference render:** review cut v5, `W252F_Birthday_Biyaya_Ka_REVIEW_v5.mp4`:
- 1:46, 1920×1080, 30 fps.
- It is in the project files under `w252f/birthday-mv-review-v5/`, together with the code that made it.
- Media is not kept in git, because this repo is public.

**Code:** [`pipeline/`](pipeline/), and how to run it is described in "The pipeline" below.

**Where other repos must defer:** another repo's own owner-locked rules still win over this file. Examples:
- the LTSG centred hook text and CTA rules
- the shawnlemuel.ai three approvals before render
- the TheMoneyDrama locked looks
- the VizCut hard-cut rule for direct-response ads

This file raises the quality bar. It does not overrule a locked brand rule.

---

## 1. The bar, as a checklist (a draft is not ready until every line passes)

### People
1. **Every face looks like the real person.**
   - The ArcFace similarity to their real photo must be ≥ 0.50. v5 scored 0.86–0.94.
   - AI image-to-video clips drift away from the photo within 1–3 s. When that happens, face-swap the clip back to the real photo (`face_swap.py`, InsightFace inswapper).
2. **No closed eyes, ever, anywhere.**
   - That covers moving shots, thumbnails, stickers and freeze frames.
   - Scan eye openness on every frame (`eye_scan.py`, 106-point landmarks).
   - Pick open-eye windows, and hold over a blink with a 4-frame dissolve.
   - Do not trust a single frame chosen by hand.
3. **Fix exposure per person.** If someone is darker than the rest, lift them everywhere they appear. In v5, Kuya John got +28% brightness.
4. **Photos of people are die-cut stickers, never circles.**
   - Cut each person from their **original photo** (eyes open) with a thick white outline, a slight tilt (±5°) and a soft drop shadow (`make_stickers.py`).
   - Keep only the cut-out piece under the face, which drops stray people and background.
   - Check every sticker by eye. When `u2net_human_seg` leaves background behind, use `isnet-general-use`, or limit the mask to a head-and-shoulders ellipse.

### Words (lyrics, captions, titles)
5. **Real 3D kinetic type** (Three.js):
   - **Letters:** extruded, bevelled letters with real materials.
     - Names and hero words are **gold foil** (Anton).
     - Supporting words are **glossy candy** (ivory, teal, pink, red) or **neon glass** (cyan, pink, yellow), in Poppins ExtraBold.
     - The lighting is a studio environment, so the letters glint.
   - **Entrance:** each word flies in from deep in the scene (z ≈ −2,400 to −3,600) along a curved path. True motion blur comes from averaging 8–10 subframes over a ¾-frame shutter. The word lands with an overshoot pop (scale 0.6 → 1.15 → 1) and a small rotation settle, over 0.42 s.
   - **Hold:** a gentle idle sway (±6 px, ±0.1 rad) keeps the glints alive.
   - **Exit:** a 0.28 s whip toward the camera with blur, **never a plain fade**.
6. **Words never cover a face.**
   - The layout reserves the face box, which is detected per frame.
   - The hero word (usually the person's name) may sit **behind** the person by compositing it under the person cut-out (`rembg u2net_human_seg` masks). It must stay at least 92% visible.
7. **Every word is timed to the sung or spoken word**, and the text reads left to right, top to bottom. Each word comes in on its own beat, and each line leaves before the next one lands.
8. **Gold on gold is a known weak spot:** gold names over bright gold lanterns blend in. Check for it, and add a darker edge or move the word.

### Backgrounds
9. **Graphic scenes use AI-generated CGI scene loops, never hand-drawn shapes.**
   - Muse makes these from a brief (template in section 4).
   - Each loop is 10 s and ping-pong looped.
   - Darken it to about 55–75% and calm the centre so the text reads.
   - Overlays stay deterministic and drawn by the editor: names, dates, calendar grids and logos. AI cannot spell names or get dates right.
10. **People keep their own clip backgrounds.** No background swap behind people.

### Rhythm and finish
11. **Soft transitions.** Use 4–10 frame dissolves between scenes, with no dip-to-black flashes, which "blink" on a projector.
12. **Never end abruptly.**
    - The music fades over about 3.4 s and a reverb tail rings out (from about 1:40 in v5).
    - The final card holds 2 s longer and fades to black over 1.9 s together with the music.
    - The audio is silent by the last frame.
13. **Deliver at the source loudness.** Mean volume must be within 0.5 dB of the song, with no clipping.
    - Projector master: 1920×1080 at 30 fps, H.264 CRF 17, AAC 256k, 48 kHz.
    - Socials: 1080×1920 with the same rules and that channel's safe areas.

### Process
14. **Review cut, then a batched update list, then render on "go".**
    - Collect every note into one list (`PENDING_UPDATES.md`) and do not render between notes.
    - A short proof (about 5 s) of any new technique comes before converting the whole video.
15. **QC before anyone sees it:**
    - `ffprobe` for duration and streams
    - `volumedetect` compared with the source
    - a contact sheet every 3 s, looked at frame by frame for faces, eyes, clipped words and names or dates
16. **The final render needs the owner's approval.** For church videos, Shawn approves before the final render.

## 2. What v5 contains, scene by scene (Biyaya Ka!, 106.4 s)
| Time | Scene | Background | Words |
|---|---|---|---|
| 0:00–0:11.6 | Title: "November & December / HAPPY BIRTHDAY!" | BG1 Marina Bay fireworks and parols | 3D neon-glass lyric line along the bottom |
| 0:11.6–0:23.3 | Sticker grid of all 13, popping in one by one | BG2 parol street | 3D candy words above and beside the grid |
| 0:23.3–0:27.5 | HAPPY BIRTHDAY burst | BG4 CGI light burst and confetti | Title |
| 0:27.5–0:56.7 | 13 name cards, one per celebrant, using their face-swapped clip | Their own clip | 3D gold name behind or beside them, plus a date and group tag |
| 0:56.7–1:00.5 | Family: stickers grouped by N4, W2, Sunday Hope and Sunday Love | BG2 | 3D line |
| 1:00.5–1:19.9 | Verse montage of all 13 | Their own clips | 3D lines |
| 1:19.9–1:28 | Nov–Dec calendar with sticker birthdays | BG5 cream Christmas still life | 3D candy words |
| 1:28–1:35.5 | Constellation ring of 13 stickers | BG3 parol star tunnel | 3D neon line |
| 1:35.5–1:46.4 | Final card: ring and "HAPPY BIRTHDAY, NOVEMBER & DECEMBER CELEBRANTS!" | BG1 | 3D line, then a soft ending |

## 3. The pipeline (all CPU, no paid credits; runs in a 4-core cloud box)
Inputs, which are never committed:
- celebrant clips (`seq2/Bxx/001–150.jpg`)
- original photos
- the song
- `cast.json` (names, dates, groups)
- Muse loops in Drive `backgrounds/`

1. **Likeness and eyes:**
   - `face_swap.py --photo real.jpg --src clip.mp4` for any clip under 0.50.
   - `eye_scan.py` to get the open-eye frames, then set `BLINK` and `START` in `render_kinetic.py`.
2. **Person masks:** rembg `u2net_human_seg` on every frame (960×540 PNG), plus face boxes per frame.
3. **Stickers:** `make_stickers.py <work>` writes `Bxx.png`, 512 px with a white outline.
4. **Backgrounds:**
   - Extract each Muse loop to 1080p JPEG frames: `ffmpeg -i BGx.mp4 -vf scale=1920:1080 BGx/%03d.jpg`.
   - Then run with `MUSE_BG_DIR=… --bg muse`.
5. **Base frames and lyric layout:** `K3D=<out> STK_DIR=… MUSE_BG_DIR=… python3 render_kinetic.py seq audio out.mp4 --masks … --faces … --bg muse --workers 4`. This writes:
   - `base/NNNN.jpg`, every frame without words
   - `pers/NNNN.png`, the person cut-out where a word sits behind them
   - `spec_*.json`, the word layout and timing
6. **3D words:** `drive_full.js` drives `full.html` in headless Chromium.
   - Launch flags: `--use-angle=swiftshader --enable-unsafe-swiftshader`.
   - Run 4 copies over frame ranges, which gives about 1.3–1.9 s per frame each. The full song took about 35 minutes.
7. **Composite:** `comp_full.py` stacks base, back words (with shadow), person, then front words (with shadow).
8. **Audio:** `apad`, then the dry track fades out from 101.2 s over 3.4 s. A wet copy of the last 6 s gets a long `aecho` (150/400/750/1200/1800 ms), a low-pass and a fade. Mix the two, then `alimiter`.
9. **Encode:** `ffmpeg -framerate 30 -i comp/%04d.jpg -i song_softend.wav -c:v libx264 -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k`. `run_all.sh` chains steps 6–9.

Gotchas:
- The Drive connector cannot download files over 10 MB. Ask for files under 10 MB, or have them link-shared and fetch them with `drive.usercontent.google.com/download?id=…&confirm=t`.
- WebGL `readPixels` returns premultiplied alpha, so average it premultiplied and un-premultiply once.
- Never `rm -rf` with a variable path; the safety check blocks it. Overwrite files instead.

## 4. Muse brief template for CGI background loops
> Make [N] AI scene loops for a [video]. Each one: 16:9, 10 s, at least 1280×720, smooth camera, no cuts, **no people, no faces, no readable text, no logos**. Keep the **centre calm and darker** (or plain and light for a calendar or paper scene), because titles and photos sit on top. Busy detail goes to the edges and the upper third. Deliver to Drive `…/backgrounds/` as `BGx_take1.mp4`, **each under 10 MB**. Make one take per scene, and a second only if one fails. Log prompt, tool, model, credits and resolution in the asset manifest.

The v5 loops were:
- BG1: Marina Bay fireworks with parols
- BG2: a parol street with banderitas
- BG3: a parol star tunnel
- BG4: a golden light burst with confetti
- BG5: a cream Christmas still life with an empty centre

The full brief is in `November December birthday teaser/MUSE_BACKGROUND_BRIEF.md`.

## 5. Adapting to other formats
- **Vertical Shorts or Reels (9:16):** keep items 1–7 and 11–15. Captions sit in the channel's safe area. The 3D hero word goes behind the speaker only when it stays at least 92% visible. The brand palette replaces gold and candy where a brand is locked, for example LTSG black and lime, or TheMoneyDrama neon #D4FF2E.
- **Talking-head, direct response:** the channel's cut rules win (hard cuts, no decorative transitions). The 3D type is for hook and payoff words, not every word.
- **Church or projector videos:** follow this file as written.
