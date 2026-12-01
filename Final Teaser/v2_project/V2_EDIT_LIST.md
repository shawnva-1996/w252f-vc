# Final Teaser v2: edit list (plan, not rendered)

**Status:** plan only. No renders until the owner says go and the Muse shots (see [MUSE_BRIEF_V2_TRANSITIONS_3D.md](../MUSE_BRIEF_V2_TRANSITIONS_3D.md)) are in Drive.
**Runtime:** flexible, set by what makes the better teaser (owner, 2 Dec 00:46). Target about 55–60 s.

## Caption timing (done)
Every word is now timed on the clean Demucs vocal stem, in [`caption_words_aligned.json`](caption_words_aligned.json):
- Whisper word timestamps are used, run per line with the verbatim line as the prompt.
- Each line's first word is corrected to the measured voice onset, because Whisper pins the first word to the start of its window.
- Words below 0.6 confidence carry `check: true`. Only "Ang saya" in S02 is uncertain, so confirm it by ear on the proof.

The new display rule:
- Each word appears **2 frames before** its onset, at full size, with a karaoke highlight on the active word. There is no 0.3 s pop-in.
- A line clears 8 frames after its last word, or at the cut.

| Line | Voice onset → offset (draft time) |
|---|---|
| Monica "Merry Christmas sa inyo, miss na miss ko na kayo." | 2.12 → 5.43 |
| Monica "Ang saya naman dito!" | 9.46 → 12.03 |
| Jessa "Gusto mo bang sumali?" | 22.33 → 23.43 |
| Susie "Besh, sumali na kayo!" | 26.46 → 28.34 (laugh to 28.8) |
| Margie "Sama ka sa amin?" | 36.14 → 37.05 |
| Monica "Of course, siyempre!" | 41.34 → 43.01 |
| Monica "Walang problema, madali lang 'yan!" | 52.78 → 54.88 |
| Tere "Tara na sa Paskong Pinoy Remix!" | 57.12 → 59.18 |
| Trio "See you there! See you there!" | 62.07 → 64.32 |

## Shot order and trims (8 frames before the first word, 10 after the last)
| # | Shot | Source in → out (draft time) | Length | Joint into next |
|---|---|---|---|---|
| 1 | Monica S01 | 1.85 → 5.76 | 3.9 s | M1 bridge, or a cutaway to the phone POV |
| 2 | Phone POV S03 (cutaway) | 14.97 → 16.5 | 1.5 s | Hard cut, which the look motivates |
| 3 | Monica S02 | 9.19 → 12.36 | 3.2 s | M2 phone push-in |
| 4 | Program poster | still | 2.5 s | M4 light sweep, with Jessa's voice starting under it (J-cut) |
| 5 | Jessa S05 | 22.06 → 23.76 | 1.7 s | J-cut into Susie |
| 6 | Susie S06 | 26.19 → 29.13 | 2.9 s | **M3 memory frame in** |
| 7 | Dance archive | 30.93 → 35.93 | 5.0 s, cut on the beat | **M3 memory frame out** |
| 8 | Margie S09 | 35.93 → 37.6 | 1.7 s | L-cut into Monica |
| 9 | Monica S10 | 41.07 → 43.40 | 2.3 s | Punch-in 1.15×, then Leizel |
| 10 | Leizel S11 (phone) | 43.4 → 45.2 | 1.8 s | Push into the rules poster |
| 11 | Rules poster | still | 2.5 s | M4 light sweep |
| 12 | Monica S13 | 52.51 → 55.23 | 2.7 s | J-cut into Tere |
| 13 | Tere S14 | 56.85 → 59.79 | 2.9 s | Match on her open palm into the trio |
| 14 | Trio S15 | 61.9 → 65.13 | 3.2 s | M6 confetti on the last "See you there!" |
| 15 | End card on the M7 background | still | 3.5–4 s | Fade on the final chord |

**Total: about 52–55 s** with the full archive (see below). The talking shots are now tight, so the remaining length depends on the dance archive and the end card.

## Dance archive: full source found (2 Dec 01:05)
The owner re-shared the archive through OneDrive. `Messenger_creation_1077076772037790.mp4` (368×656, 30 fps, 149.8 s, SHA-256 `0be2baf20b3ca7bd…`) is `sa_dance_past_vids.mp4`: the draft's two archive takes match it frame for frame at **43.4 s** and **60.0 s**.
- The file is kept off this public repo.
- The share also holds three landscape clips from another Christmas party and one clip with burned-in text. They are not used.
- From 2:15 on, the file contains photos with "CHAMPION" signs. They are not used.

**v2 dance memory, about 10 s, cut on the beat.** Footage is unaltered apart from the vertical reframe and the frame composite.

| Beat | Source window | Content | Motion |
|---|---|---|---|
| A1 | 0.5–3.0 | The whole group in red-and-white Santa outfits on stage | High (camera settling) |
| A2 | 43.4–45.9 | Stage dance, as in the draft | Medium |
| A3 | 60.0–62.5 | Red-outfit dancers, as in the draft | Medium |
| A4 | 79.0–81.5 | The audience on its feet with arms up, the peak | High |

**New runtime estimate: about 52–55 s.**
- The tight dialogue takes about 40 s.
- The dance memory takes about 10 s.
- The Muse in and out transitions take about 2 s.
- The end card on the M7 background takes about 3.5 s.

## Audio
- Per the V3 script, the archive's own audio is muted unless it is cleared; the Suno 1A bed carries the dance.
- Until the score arrives, the proof uses the draft's music, and the archive audio is levelled to −20 dB under it instead of jumping 15 dB.
- A whoosh and a hit go under M3 in and out.
- Room tone carries across the joints.

## 5 s proofs before any full render
Proofs are made on "go", one per technique:
1. Captions on Monica S01.
2. M3 memory frame in and out.
3. M2 phone push-in.
4. Punch-in on S10.
5. J-cut from Jessa into Susie.
