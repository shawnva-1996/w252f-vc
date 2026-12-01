# Muse brief: AI background loops for the birthday music video (1 Dec 2026)

Kathryn approved this mix for the Nov/Dec birthday music video ("Biyaya Ka!", 104 s, 1920x1080, 30 fps):
1. Motion graphics, drawn by Claude in the edit.
2. **AI scene loops made by Muse** for the graphic scenes (BG1–BG3).

The celebrants keep their own clip backgrounds. On 1 Dec at 4:15 pm Kathryn decided against new backgrounds behind the people, so no backdrops are needed for them.

## What to make (image-to-video or text-to-video, no people, no text, no logos)

| ID | Scene | Used for | Length |
|---|---|---|---|
| BG1 | Singapore Marina Bay skyline at night. Fireworks bursting over the water. Rows of glowing Filipino parols (5-point star lanterns, red/gold/white capiz) hang in the foreground on a string. Slow push-in. | Opener (0–11.6 s) and final card (95.5–104 s) | 10 s |
| BG2 | Night street or plaza in the Philippine style, decorated for Christmas. Many parols, banderitas (colourful triangle bunting), and string lights. Warm bokeh, shallow depth of field, slow sideways drift. No people. | Face-grid chorus (11.6–23.3 s) and family mosaic (56.7–60.5 s) | 10 s |
| BG3 | Abstract tunnel of glowing gold and red parol star shapes flying toward the camera. Dark background, sparkles. | Parol constellation (88–95.5 s) | 10 s |

## Technical needs
- 16:9 landscape, at least 1280x720 (1920x1080 if the tool allows), 24 or 30 fps, 10 s, no audio needed.
- Keep the **centre of the frame calm and darker**. Titles and a ring of 13 face circles sit on top, so the busy detail should be around the edges and in the upper third.
- No people, faces, readable signs or brand logos. The Singapore skyline is fine as long as there are no readable logos on buildings.
- Smooth camera only, with no hard cuts inside a clip. A loop-friendly ending is a bonus.
- Spend credits sparingly. 1 take per scene first, and a second only if the first fails the checks above.

## Delivery
- Put the clips in Drive: "W252F Birthday Teaser — Muse outputs" / `backgrounds/` as `BG1_take1.mp4`, `BG2_take1.mp4`, `BG3_take1.mp4`.
- Priority if credits are short: BG1 first, then BG2, then BG3.
- Add a row per file to `MUSE_ASSET_MANIFEST.md` with: prompt, tool and model, credits used, and resolution.
- Claude layers the motion graphics (fiesta sunburst, parol tunnel, fireworks) and the kinetic lyrics on top. No other edits are needed from Muse.

## Context
- All 13 celebrant clips are now face-swapped and approved for the review cut. This brief is only about backgrounds.
- Shawn approves before any final render.

---

# Round 2: BG4 and BG5 (Kathryn, 1 Dec 2026 5:30 pm)

BG1–BG3 arrived and are in review cut v4. They passed the checks: 10 s, 720p, no people, no text, and the edit reads well over them.

Kathryn now wants the last **hand-drawn** backgrounds replaced with AI-generated CGI. Make two more loops, with the same rules as above: no people, no text, no logos, calm darker centre, 16:9, 10 s, smooth camera.

| ID | Scene | Replaces | Used for | Length |
|---|---|---|---|---|
| BG4 | Cinematic CGI celebration burst. Golden light rays explode outward from the centre. A shower of colourful confetti and streamers falls through the frame, with gold sparkles and warm bokeh. Rich red, gold, magenta and teal, Filipino fiesta palette. The centre must stay slightly darker, because a big "HAPPY BIRTHDAY!" title sits on top. | Claude's drawn rotating sunburst | "HAPPY BIRTHDAY" burst (23.3–27.5 s) | 10 s (only about 4 s is used) |
| BG5 | Warm, cosy CGI Christmas still life with a slow push-in. Seen from slightly above, a soft cream or kraft-paper surface (like a table or a big planner page) is softly lit. Around the edges only: pine sprigs, a small capiz parol, gold ribbon, fairy lights and a few gift boxes. The **centre 70% must be plain, light and empty**, because a November–December calendar grid with the celebrants' photos sits on top of it. The overall tone stays light, cream to warm beige, not dark. | Claude's flat cream page | Calendar scene (79.9–88 s) | 10 s |

## Delivery for round 2
- Drive "W252F Birthday Teaser — Muse outputs" / `backgrounds/` as `BG4_take1.mp4` and `BG5_take1.mp4`.
- **Keep each file under 10 MB**, for example 1280x720 at a moderate bitrate. Claude's Drive connector can't download anything bigger. If a file has to be bigger, set it to "Anyone with the link can view".
- Priority: BG5 first, because the cream page is the most obviously hand-drawn scene. BG4 second.
- One take each, and a second only if one fails the checks. Log each file in `MUSE_ASSET_MANIFEST.md` with: prompt, tool and model, credits used, and resolution.
