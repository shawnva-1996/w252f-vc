# Christmas in His Light — Motion Backgrounds

Six animated backgrounds for the W252F Christmas party, Sun 6 Dec 2026, Suntec Room 606A&B (first song ~1:35pm). Praise and worship set, playlist `pl-nnf2vog9` ("6 Dec Christmas Party · Order of Service").

**Drive folder:** https://drive.google.com/drive/folders/1t_XjOe3OmWBEZZZT7KStpylTX_j630aL

## Song assignments

| Code | Song | VizPresenter song ID | File | Duration | Size | Drive link |
|------|------|----------------------|------|----------|------|------------|
| P01 | Ang Pasko Ay Sumapit (Am) | mine-s4zztrofwjg | P01_Festival_of_Parols.mp4 | 10 s | 7.8 MB | https://drive.google.com/file/d/1hdxAb_9Q0SyBDQoQoYD6IPiNg1CfgxkT/view |
| P02 | Pasko Na Naman (G) | mine-aa166nfh9td | P02_Christmas_Wonderland.mp4 | 20 s | 8.1 MB | https://drive.google.com/file/d/1AMLh4qVS2QxYIIZeJ3XuG4NBbk1ua6cC/view |
| P03 | Sumigaw Sa Galak (E) | ch-sumigaw-sa-galak | P03_Shout_of_Glory.mp4 | 10 s | 6.7 MB | https://drive.google.com/file/d/1DH5sDBjUdQcZvNOvi6ymjpTYqcXLiu_B/view |
| W01 | Goodness of God | sot-035 | W01_Heavens_Goodness.mp4 | 10 s | 6.9 MB | https://drive.google.com/file/d/1M24ozuV4_E1QytSEellM1QvbB4IpU0-C/view |
| W02 | Kabutihan ng Diyos (G) | mine-zhbazloi34h | W02_Liwanag_ng_Kabutihan.mp4 | 10 s | 9.6 MB | https://drive.google.com/file/d/11W-rhaesVadUsXjwCyJh367a9emUSuJ0/view |
| W03 | Silent Night (C) | mine-wmilk0s3l8n | W03_Bethlehems_Silent_Night.mp4 | 10 s | 6.3 MB | https://drive.google.com/file/d/1tHZCUlb4qQQ13Gkpp_f7YX_Ar7S5CkCx/view |

The 7th set song (Jesus Is The Answer, altar call) gets no background.

## Specs

- 1920x1080, 30 fps, MP4 H.264 yuv420p CRF 17, faststart, **no audio**
- Seamless loop: 1.5 s crossfade from the end back to the start is baked in, so the file loops cleanly in any player
- Top 20% lyric zone: a black gradient scrim is baked into the top of each video (alpha 150 at y=0 fading to 0 at y=280), so white lyrics stay readable even on the brighter frames
- Lyrics are **never** baked into the video; they come from VizPresenter
- No text, watermarks, people, faces or statues in any frame
- All six files are under the 10 MB frontier cap

## Design rules applied

Per the W252F frontier standard (`video-standard/FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md`, v5) and the StoryLoop Soft/Blurred + Medium Energy references:

- **Centre calm and darker** — the middle of the frame is mostly empty dark space; busy detail lives at the edges and the bottom only
- **Slow and predictable movement** — locked-off static camera, soft bokeh, dust motes drifting; nothing pulls the eye around the frame
- **No global darkening applied in post** — the compositions are already dark-centred, so the 55-75% dimming comes from VizPresenter's default 72% background brightness filter instead

P02 is 20 s, not 10 s: its tree lights twinkled the fastest of the set, so it was slowed to half speed in the finish pass. Everything else is 10 s.

## How to use (VizPresenter)

1. Download the six MP4s from the Drive folder above.
2. In the playlist `pl-nnf2vog9`, set each song's media background to its file from the table.
3. Leave the background brightness filter at its 72% default; raise it only if the room is very bright.
4. Loop mode on for each background; the crossfade is baked in, so no ping-pong setting is needed.
5. If a lyric slide runs long (3+ lines), the baked-in top scrim plus the 72% filter keep the text readable; do not shrink the font.

## QC

Full verification record: [QC_REPORT.md](QC_REPORT.md). In short: all six frames were checked by eye, lyric readability was tested with the real longest two-line slides at 65 px bold, and the loop seams measure 2.8-11.3/255 (first set measured 40-73). Two earlier versions were superseded: v1 (too active) and v2 (a religious statue slipped into W02; P02 was still a full-frame busy tree).
