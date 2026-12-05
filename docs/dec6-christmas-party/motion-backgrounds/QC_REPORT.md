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

## Open items

- Lyric overlay test used DejaVu Sans Bold as a stand-in for the Suntec theme font; the real font rendering is the operator's to confirm in VizPresenter.
- VizPresenter loop behaviour was not tested live; the baked-in crossfade makes the file loop cleanly even in a plain player, so this is a low risk.
