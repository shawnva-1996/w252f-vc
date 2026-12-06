# QC Report — Christmas in His Light motion backgrounds

Date: 6 Dec 2026, ~00:30-00:55 SGT. Party: W252F Christmas, Suntec Room 606A&B, 1:30pm today.

## Method

- **Travel:** mean absolute difference (MAD, 0-255) between the frame at t=0 and t=5 s. Lower = less eye movement. First set (v1) measured 37-52.
- **Loop seam:** MAD between the first and last frames. First set measured 40-73.
- **Centre brightness:** mean grey value of the centre half of the frame at t=5 s (0-255).
- **Eye check:** the t=5 s frame of every take was viewed directly.
- **Lyric test:** the real longest two-line slide of each song was composited in white 65 px bold at y=90 (the Suntec theme's size and top margin) and viewed.

## Shipping set (v3 "still")

| File | Travel | Raw seam | Final seam | Centre bright | Eye check | Lyric test |
|------|--------|----------|------------|---------------|-----------|------------|
| P01 Festival of Parols | 11.63 | 0.91 | 9.27 | 13 | PASS — dark centre, parols at edges/bottom | PASS |
| P02 Christmas Wonderland | 32.44 | 17.44 | 3.77 | 21 | Borderline — tree on right third, lights twinkle; slowed to 0.5x in finish | PASS |
| P03 Shout of Glory | 5.90 | 4.74 | 9.12 | 18 | PASS — deep blue sky, gold stars along bottom edge | PASS |
| W01 Heavens Goodness | 11.10 | 12.90 | 6.27 | 43 | PASS with note — crystal stars hang mid-frame, bottom clouds bright; stars are small and sparse | PASS |
| W02 Liwanag ng Kabutihan | 6.27 | 9.63 | 11.33 | 28 | PASS — two parols at the edges, huge dark teal centre, no statue | PASS |
| W03 Bethlehems Silent Night | 6.58 | 4.94 | 2.79 | 6.5 | PASS — star lower-left, candles along bottom, dark top two-thirds | PASS |

Final files: 1920x1080, 30 fps, H.264 yuv420p CRF 17, no audio, baked-in 1.5 s crossfade loop, baked-in top-20% gradient scrim. P02 is 20 s (half speed); the rest are 10 s. All under 10 MB.

## Fixes made during QC

1. **W03 star behind the lyrics (found in the lyric test).** The first v3 take put the Bethlehem star in the upper-left, directly behind the first lyric line — white text on a bright star lost contrast. Regenerated with the star in the lower-left, below the lyric zone; top-20% brightness is now 8.3/255 and the lyric test passes.
2. **Encode bug (found by ffprobe).** The first finish pass trimmed the crossfade source to the offset instead of the full length, so the finals came out 8.5 s instead of 10 s and P02 came out at 15 fps. Re-encoded with the corrected recipe and re-verified: all six are 10 s (P02 20 s) at 30 fps.
3. **P02 twinkle.** The tree lights were the fastest-moving element of the set (travel 32.44, the only v3 take above 12). Slowed to half speed in the finish pass; final seam 3.77.

## Superseded versions (do not use)

- **v1 (00:10-00:24):** six videos, rich but too active — travel 37-52, seams 40-73, bright parols/ornaments filling the top 20% on P01/P02/W02. Four finals were uploaded to Drive and have since been replaced in place by v3.
- **v2 "calm" (00:24-00:26):** six videos, still too active on P02 (49.83) and W02 (53.67); W02 contained a Marian religious statue, which breaks the no-people rule. Never finished or uploaded.

## No-fade re-cut + Spectacle set (v4) — 6 Dec 2026, ~08:47–09:20 SGT

### What changed and why

Shawn watched the v3 set and asked for two things: (1) six more, same scenes, with more lights, decorations and visual spectacle, uploaded as new files without replacing the v3 set; (2) no more fade in/out — the loop was distracting in worship. Measuring the raw clips frame by frame (mean luma at 2 fps over 10 s) showed the fade was in the generated clips themselves, not only in the 1.5 s loop crossfade: the clips open dark and build, then dim at the end. Worst cases: v3 P02 opens on a black frame (range 35.2), v3 P01 rises 25→41 then falls to 26 (range 16.4), v4 P01 brightens continuously 37→54 (range 17.7). The fix was a re-cut, not a new generation (the video cap for the message was spent on the six spectacle takes):

- **Trim to the steady middle + slow to 10 s:** v3 P01 (t2–8.5 s, 0.65x), v3 P03 (t4.5–10 s, 0.55x), v3 W02 (t3–10 s, 0.7x), v4 P03 (t3–10 s, 0.7x), v4 W02 (t2–10 s, 0.8x).
- **Single still frame (10 s, zero motion):** v3 P02 (frame at t5.5 s), v4 P01 (t7 s), v4 P02 (t4 s) — these three clips have no steady window at all, so a frozen frame is the only cut with no fade.
- **Full 10 s, straight loop:** v3 W01, v3 W03, v4 W01, v4 W03 — already steady throughout.
- **Loop join:** 0.5 s crossfade between near-identical frames (was 1.5 s between a faded-out end and a faded-in start). The v3 1.5 s crossfade was removed everywhere.
- **W01 Spectacle scrim:** the crystal curtain fills the top half (top-20% brightness 47/255), so it carries a stronger baked-in scrim — alpha 210 at y=0 fading to 0 at y=500 — on top of the standard top-20% scrim. The lyric test passes with it.

### No-fade verification (finals, 1920x1080, 30 fps, no audio, all exactly 10.000 s)

Brightness range over the full 10 s (was 16–35 in the fading raws) and final loop seam (MAD 0–255):

| File | Brightness range | Final seam | Eye check | Lyric test |
|------|----------|------------|-----------|------------|
| P01 Calm (no-fade) | 4.9 | 2.81 | PASS | PASS (v3 test) |
| P02 Calm (still) | 0.0 | 0.08 | PASS | PASS (v3 test) |
| P03 Calm (no-fade) | 1.5 | 2.00 | PASS | PASS (v3 test) |
| W01 Calm (no-fade) | 2.9 | 4.35 | PASS | PASS (v3 test) |
| W02 Calm (no-fade) | 5.4 | 2.82 | PASS | PASS (v3 test) |
| W03 Calm (no-fade) | 4.7 | 2.26 | PASS | PASS (v3 test) |
| P01 Spectacle (still) | 0.0 | 0.12 | PASS — many more parols, dark centre | PASS |
| P02 Spectacle (still) | 0.0 | 0.15 | PASS — grand tree, lyrics end over dark foliage | PASS |
| P03 Spectacle | 4.1 | 5.49 | PASS — gold stars along all edges, deep blue centre | PASS |
| W01 Spectacle | 2.9 | 3.46 | PASS with strong scrim — crystals dimmed behind the text | PASS |
| W02 Spectacle | 5.0 | 3.64 | PASS — parols + lantern row, dark teal centre | PASS |
| W03 Spectacle | 7.1 → **6.3 (fixed cut)** | 2.27 → **1.37 (fixed cut)** | PASS — star lower-left, candles along bottom | PASS — see "W03 lyrics incident" below; fixed cut re-tested PASS |

What is left is gentle shimmer (lights twinkling), not a fade: no file's brightness trends up or down across its 10 s. Lyric test method as before — real longest two-line slide per song, white 65 px bold (DejaVu Sans Bold) at y=90 with the theme's text shadow, composited and viewed. P01 Spectacle's first words sit over the left-edge parol and P02 Spectacle's line ends run over the tree's dark upper foliage; both stay readable.

### Delivery verification

- **Drive:** the six calm no-fade files replaced the v3 files in place (same file IDs); the six spectacle files are new files in the same folder. Folder listing verified 09:20 SGT — all 12 present, sizes byte-identical to the local finals. Folder: https://drive.google.com/drive/folders/1t_XjOe3OmWBEZZZT7KStpylTX_j630aL
- **VizPresenter:** all 12 uploaded via the MCP (`get_upload_link` → PUT → `add_background`) and verified with `list_backgrounds` — 22 backgrounds in the Media bin, the 12 new ones named "Dec6 … (Calm)" / "Dec6 … (Spectacle)". The MCP has no tool that attaches a background to a song; the operator picks one per song in the playlist app.
- **Note:** P03 Spectacle is 13.1 MB, over the 10 MB frontier cap (dense gold stars compress poorly). It uploaded fine and plays within VizPresenter's limits.

## W03 lyrics incident + fix + More Candles — 6 Dec 2026, ~09:38–10:00 SGT

### What Shawn reported

"The other animations you animated have lyrics. There should be none." He also likes the new W03 and wants even more candles.

### What was actually wrong

A full-timeline text sweep of all 13 finals — frames at t=0.5, 1, 2, 3, 4, 5, 6, 7, 8, 9, 9.5 s, viewed as contact sheets (tesseract is not installed on this machine, so the check was by eye; the hallucinated text is a distinct multi-line block, clearly visible at thumbnail size) — found exactly **one** file with baked-in text: **W03 Spectacle**. The generator had hallucinated gibberish "lyrics" into the scene: seven lines of fake Silent-Night-ish text with the word "Christmas" repeated ("Anth lehame. beth beth releheth Christmas / lo lehame. rave your let les vei dssren / …"), centred upper-middle (x≈620–1410, y≈280–560 in 1920×1080) — exactly where the real lyrics go. The text fades in between t=6.0 s (clean frame) and t=6.5 s (faint text) in the raw and stays visible through the end. **The other 12 finals are clean at all 11 timestamps.** The earlier lyric test used only the t=5 s frame, which is why this was missed — that is the process failure, not a rendering one.

### The fix (W03 Spectacle)

Re-cut from the raw's clean window only: trim t=0–6.0 s, slowed 0.6x to 10 s, standard top-20% scrim, 0.5 s near-identical loop join. Re-verified: 1920×1080, 30 fps, 10.000 s, H.264 yuv420p CRF 17, no audio, brightness range 6.3, loop seam 1.37, **clean at all 11 timestamps**, lyric test PASS with the real W03 slide. The file replaced the bad cut **in place on Drive** (same file ID `16ULEv0JOtyYFsRHkWqtNh1gLABHmMSmt`, 5,992,040 bytes, verified by folder listing) and was added to VizPresenter as **"Dec6 W03 Silent Night (Spectacle, Fixed — No Lyrics)" (m-nczkjdu0)**. The old Media bin entry **"Dec6 W03 Silent Night (Spectacle)" (m-zmmqjmr) still exists** — the MCP has no delete tool — and must NOT be picked by the operator.

### W03 More Candles (new file)

New generation per Shawn's request: the whole bottom filled with dense rows of red and gold pillar candles plus two tall candelabras at the edges; star lower-left, dark calm centre, locked-off camera. The raw came back 1280×720 at 24 fps and was upscaled to 1920×1080 at 30 fps in the finish pass. Verified: 10.000 s, H.264, no audio, brightness range 3.0, loop seam 1.55, **clean at all 11 timestamps**, lyric test PASS. Drive: new file `1CogSWxE4nJMI9pub1rIjMqw0hi5jJqtC` (6,247,972 bytes). VizPresenter: **"Dec6 W03 Silent Night (Spectacle, More Candles)" (m-kdziobk4)**. Media bin now holds 25 backgrounds; the set is 13 files.

### Rule change from this incident

**Text QC must sample the full timeline — 11 timestamps per file (t=0.5, 1, 2, 3, 4, 5, 6, 7, 8, 9, 9.5) — never a single mid-frame.** AI generators can hallucinate text late in a clip that a t=5 check will never see.

## Open items

- Lyric overlay test used DejaVu Sans Bold as a stand-in for the Suntec theme font; the real font rendering is the operator's to confirm in VizPresenter.
- On-screen loop playback in VizPresenter was not tested live (files verified uploaded and listed); the operator confirms loop + brightness on the venue screen before 1:30pm.
- The three stills (P02 Calm, P01/P02 Spectacle) have no motion by design; if Shawn wants motion versions of those three, they need a fresh generation in a new message (the video cap for this message was spent).
