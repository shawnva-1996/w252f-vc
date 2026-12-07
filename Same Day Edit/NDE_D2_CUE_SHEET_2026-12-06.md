# NDE D2: measured cue sheet, fairness audit and edit plan (6 Dec 2026, 23:00)

**Song:** "Iba-ibang Landas, Iisang Pamilya", Rock Festival Version, Take 2.

**Audio used:** Muse's Drive extract of the owner's screen recording, saved as
`~/SDE/private/nde/D2_screenrec_audio.m4a`.
- sha256 `5fe9077c…342693` (matches the D2 handoff).
- AAC 44.1 kHz stereo, about 63 kbps, 302.07 s.
- **Times below are FILE times.** The song starts about **3.6 s** into the file (screen-recording lead-in; the song
  itself is 297.52 s). Subtract about 3.6 s for song time, and confirm the exact offset when the edit audio is cut.
- The owner said to use this file. It is not an authorised Suno export, so it is a **quality limit** (low bitrate) for
  the final mix.

**Measurement:**
- Local: `engine/tools/music_analyze.py` gives **116.2 BPM**, 581 beats, so **1 bar = 2.065 s and 8 bars = 16.52 s**.
- Gemini listen with 2 models: **gemini-4-hydrogen** was used (all times inside the file, confidence 0.89–0.96).
  gemini-3.8-flash was rejected because its timestamps ran past the file end (up to 502 s).
- **Every value is an estimate until the owner checks it by ear.**

## 1. Measured structure (hydrogen sections + local accents)

| File time | Part | Notes and edit use |
|---|---|---|
| 0.0–27.5 | Intro: chimes, bamboo flute, piano, kulintang | Arrival fast-forward. **Title hit at 21.0** for M07 parol flare and the opening title |
| 27.5–59.0 | Verse 1: Pinoy chill rap | Setup, registration, greetings. Cut on rap phrases |
| 59.0–110.5 | Chorus 1 and worship lift: OPM rock band plus gospel choir | Drop at 59.2. Belt at 104.8–110.2. Praise and worship footage |
| 110.5–135.0 | **Bridge**: soft vocals, piano, strings; "Salamat, Hesus" at 126.9 | Stop at 110.8. Pastor and candlelight. **NOT drumless:** onset density 0.13, the same as the rap (see §4) |
| 135.0–206.8 | Dance showcase (uneven; see §2) | Budots, gangsa, rondalla, kulintang |
| 206.8–233.5 | Rap build, riser and **winner** | Riser peak at 215.5. "Dayang Dayang! … Kayo ang panalo!" at 215.5–222.8 |
| 233.5–277.0 | Final chorus: rock band plus choir | Drop at 233.5. Gifts, birthdays, celebration |
| 277.0–290.2 | **Birit climax** | Hit at 277.0. Female belt at **287.2–290.2** (strongest). Hero group photo here |
| 290.2–302.1 | Outro: piano, flute, chimes, gongs | Stop at 290.2, **gong at 300.2**, natural decay. Closing title |

## 2. Team calls as sung (hydrogen) and verdict

| Team | Sung (file time) | Verdict |
|---|---|---|
| W252F · Sisiwit | 135.0 "Double-you! Two! Five! Two! Eff! Si-si-wit!", then 139.0 and 142.8 "Pula't itim, sa indak ay buhay!" | ✅ correct |
| Group Hope · Kuratsa Pantomina | 155.2 "Group Hope! Kuratsa Pantomina!", then 159.0 "Bughaw at puti, bulaklak at luntiang guwantes!" | ✅ correct |
| Group Faith · Itik-Itik | 163.5 "Group Faith! Itik-Itik!", then 166.0 "Dilaw at lila…" | ✅ correct, but very short |
| Group Love · Dayang Dayang | 169.5 "Dayang Dayang!", then 173.2 "Kahel na malong, perlas na kumikinang!" | ⚠️ team name "Group Love" not sung |
| N420F · Singkil | 180.5 "En! En!" (cut off by a chorus at 182.0); then 198.0 "Iba-ibang **lando, zero eff** ang Singkil!" (confidence 0.75); then 202.3 "Gintong pamaypay, kawayan at luntiang malong!" | ❌ name garbled and split |
| **Winner** | 215.5 "Dayang Dayang! Da-dayang-dayang!", 220.0 "**Kayo ang panalo!**", 222.8 "Pero bawat grupo, may husay na taglay!" | ✅ names the winner, with grace to all. Needs an ear check |

### Fairness audit: the song as generated

| Block | Length (file time) |
|---|---|
| W252F | 135.0–146.8 = 11.8 s |
| Hope | 155.2–163.5 = 8.3 s |
| Faith | 163.5–169.5 = 6.0 s |
| Love | 169.5–180.5 = 11.0 s |
| N420F | ~1.5 s + 198.0–206.8 = ~10.3 s |
| Chorus interruption | 182.0–198.0 |

The blocks are **unequal**, so the song cannot be used as is.

## 3. Edit plan: five equal 8-bar blocks (16.52 s each, 82.6 s total)

Built only from the song's own bars: phrase-aware cuts on downbeats with short equal-power crossfades. **No generated
vocals.**

1. **Fill material:** the clean Budots instrumental break at **146.8–155.0** (4 bars, same tempo and key). The
   kulintang bars around 198–206.8 are an extra source for Singkil.
2. **Each block** = the team's sung call plus colour line, then instrumental fill bars up to exactly 8 bars, snapped to
   measured downbeats:

   | Block | Sung material | Fill |
   |---|---|---|
   | W252F | 135.0–146.8 (about 6 bars) | 2 bars |
   | Hope | 155.2–163.5 (4 bars) | 4 bars |
   | Faith | 163.5–169.5 (3 bars) | 5 bars |
   | Love | 169.5–180.5 (about 5 bars) | 3 bars |
   | N420F | corrected call (2 bars, see below) plus 202.3–206.8 (2 bars) | 4 bars |
3. **Remove the chorus interruption (182.0–198.0)** from the showcase. The same lines return in the final chorus, so
   nothing is lost.
4. **N420F call fix**, in order of preference:
   - (a) authentic host audio of the Singkil/N420F introduction from the event footage;
   - (b) an owner or volunteer chant recorded clearly, "En, four, two, zero, eff — Singkil!";
   - (c) minimum: an instrumental bar, with the M11 card and the stacked lyric carrying the name.

   The garbled 198.0–202.3 line is **removed**.
5. **Group Love:** "Dayang Dayang!" is accurate but omits the team name. The M11 card and the orange stacked lyric
   show "Group Love · Dayang Dayang". An optional host-audio "Group Love!" can be added if found.
6. **Cards and fairness:** every block opens with its M11 card on the block's first downbeat. Visual coverage is equal
   (cards included), with no winner bonus inside the showcase. The winner is celebrated later, at 215.5.
7. **Runtime:** song 297.5 s, plus about 24 s of fill, minus 16 s (chorus removed), minus about 4 s (garbled line) ≈
   **301 s ≈ 5:01**. That is inside the 4:45–5:15 target. Exact numbers come after the downbeat-snapped cut list.

## 4. Sacred bridge (110.5–135.0)

- It is **not drumless**: onset density matches the rap sections.
- A clean percussion removal needs **source separation**, such as Demucs. Demucs is open source and free, but it is
  **not installed**. It would need about 1.5 GB of disk (the Mac has about 3 GB free) and roughly 5 minutes of CPU
  time.
- **Owner decision:**
  - (a) install Demucs locally and test whether the bridge comes out clean;
  - (b) keep the bridge as generated, but with no festive graphics and calm lyrics;
  - (c) use the quietest bars only.

## 5. Finale

- Final chorus from 233.5.
- Biggest hit at 277.0, for the strongest celebration shot.
- **Hero group photo at the 287.2–290.2 female birit** (the strongest sustained belt; it is short, about 3 s).
- Natural resolution: stop at 290.2, gong at 300.2. No fade.

## 6. Muse retiming (D2 file time; final = file time minus the trim offset)

| Asset | Lands at | Note |
|---|---|---|
| M07 parol opener | flare peaks at **21.0** | title hit |
| M08 light wash | section changes 27.5, 59.2, 135.0, 233.5 | **none at 110.8** (into the bridge) |
| M09 lyrics | stacked type in team colours per the lyric colour rules | timing per hydrogen lines, ear-checked |
| M10 winner reveal | **215.5** "Dayang Dayang!" | orange plus gold |
| M11 team cards | first downbeat of each rebuilt 8-bar block | block times come from the cut list |
| M06 wall | ≈ 277.0 | |
| Hero group photo | 287.2 | |
| M12 closing title | 290.2 stop, holds through the 300.2 gong | |

The cut list moves every time after 135.0. **Muse waits for the final cut list before rendering timing-specific
versions.**

## 6b. Owner decisions (23:10)

- **N420F: music only.**
  - The garbled 198.0–202.3 line is removed.
  - The block is the "En! En!" call (if clean) or instrumental bars, plus 202.3–206.8 "Gintong pamaypay…", plus fill.
  - The M11 card and the green stacked lyric carry "N420F · Singkil".
- **Bridge: keep the drums as generated.** Visuals stay calm (no festive graphics; calm fade lyrics), and no Demucs.
- **AI supplementary video:** see `preflight/MUSE_NDE_AI_VIDEO_HANDOFF_2026-12-06.md` (G01–G12; no people; no spend
  without OK).

## 7. Blockers and owner decisions

1. **N420F call:** pick fix (a), (b) or (c).
2. **Bridge percussion:** pick (a) install Demucs, (b) keep, or (c) quietest bars.
3. **Ear check** of the winner line, the team calls and the bridge timing.
4. **Audio quality:** the final mix uses the 63 kbps screen-recording extract unless an authorised download appears.
5. **Render HOLD** stays until Muse delivers M07–M12 and the director releases it.
