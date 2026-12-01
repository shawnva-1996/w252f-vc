# Final Teaser V3 — Director Review v1: owner assessment and plan for v2

**Owner verdict (Kathryn, 2 Dec 2026, 00:38 Manila):** v1 does **not** meet the minimum bar (the W2/N4 Nov–Dec birthday video, `video-standard/FRONTIER_STYLE_W2N4_NOVDEC_BDAY.md`). Notes: shot changes feel jarring, especially Monica with her phone; too much dead air between each character's lines; subtitles not in sync with the spoken words. **No render work until the plan below is agreed.**

The measurements below come from the draft's separated vocal stem (Demucs) and frame grabs at every cut.

## 1. Why it feels jarring

**a) Same-person jump cuts.** Monica appears in four separate AI generations: S01, S02, S10 and S13. Each one has a different framing, head position, background bokeh and phone-hand pose.
- The worst is S01 → S02 at 6.93 s. She stays in the same action (looking at her phone), but her face jumps right and closer, and the background changes. That is a textbook jump cut.
- v1 only graded and dissolved the graphics. It left these straight cuts as they were in the draft.

**b) Environment jumps.** S09 Ate Margie stands outdoors at night under lanterns, and S10 Monica sits indoors by a tree. Nothing on screen motivates the change, such as a cutaway, a reaction or a match.

**c) No motivated transitions.**
- Phone → poster is a flash.
- Talking heads are hard cuts.
- Nothing carries movement across the cut: no match-on-action, no whip, no focus pull.
- No sound effect or music hit sits under a cut. The draft's per-clip music beds stop and start at every cut, which makes each edit audible.

**d) The cut into the dance montage (owner note, 2 Dec 00:43).** At 30.93 s Ate Susie's warm, tree-lit close-up hard-cuts to a wide, flat, fluorescent phone recording of the event hall. Scale, colour, light and image quality all change in one frame, and the grey "PAST CHRISTMAS HIGHLIGHTS" bar pops on. The audio drops about 15 dB on the way in (−31 → −46 dB RMS) and jumps about 35 dB on the way out into Ate Margie (−11 dB). Fix: the Muse "memory frame" push-in and push-out (M3 in [MUSE_BRIEF_V2_TRANSITIONS_3D.md](MUSE_BRIEF_V2_TRANSITIONS_3D.md)), plus a whoosh and music hit, the archive raised to dialogue level, and an animated label.

## 2. Dead air (measured)

Speech in the whole 70 s is only **~19 s**. Inside the nine talking shots, the silence before the first word and after the last word adds up to **~29 s**:

| Shot | Length | Speech | Silence before first word | Silence after last word |
|---|---|---|---|---|
| S01 Monica | 6.93 | 2.10–5.45 | 2.1 s | 1.5 s |
| S02 Monica | 8.03 | 9.45–12.10 | 2.5 s | 2.9 s |
| S05 Jessa | 4.57 | 22.35–23.45 | 1.95 s | 1.5 s |
| S06 Susie | 5.97 | 26.40–28.30 (+laugh to 29.8) | 1.4 s | 1.1–2.6 s |
| S09 Margie | 3.33 | 36.10–37.05 | 0.2 s | 2.2 s |
| S10 Monica | 4.13 | 41.30–43.35 | 2.0 s | 0.05 s |
| S13 Monica | 4.07 | 52.70–54.90 | 1.0 s | 0.9 s |
| S14 Tere | 6.10 | 57.10–59.20 | 1.3 s | 2.7 s (**v1 made this worse**: +1.73 s to hide the P14 letterbox) |
| S15 trio | 3.23 | 61.90–64.90 | 0 | 0.2 s |

Add the silent shots on top: the phone POV (2.3 s), P11 Leizel (4.0 s silent), and the three posters (3.1 + 4.3 + 4.9 s).

A professional cut keeps about 6–10 frames before a line and 8–12 after, and overlaps audio across cuts. That recovers **about 18–22 s**. So a tight version of the same story runs **about 50–55 s, not 70 s**. This conflicts with the earlier "keep 70 s" lock, so **the owner must decide**: let it run ~55 s, or keep 70 s and spend the recovered time on the dance montage, the finale and new bridge shots.

## 3. Why the subtitles were out of sync (root cause)

- **Estimated word timings.** v1 timed each phrase from the vocal stem, but it **spread the words across the phrase by syllable count** instead of using real word onsets. Errors reach about 0.3–0.7 s. For example, "naman dito" appeared about 0.5–0.7 s before it was spoken, and "madali lang 'yan" about 0.2–0.3 s early. Other words landed late.
- **Pop-in delay.** Each word grows from 0.6× over 0.3 s, so it only becomes readable about 0.15–0.2 s after its own start time.
- **Unverified first half.** Whisper word timings on the full mix were unusable for 0–30 s, because the music confused it, and this was not caught in QA.

**Fix:**
- Force-align every word on the clean vocal stem: Whisper word timestamps on `vocals.wav`, plus a check against the waveform.
- Show each word **2 frames before** its onset, at full size, using a karaoke highlight of the active word instead of a slow pop.
- QA with a burned-in waveform and timecode proof of every line, which is the birthday video's §1 item 7.

## 4. Suggestions for a professional teaser flow (v2 plan)

### Editor-side (free, can start on "go")
1. **Tighten every line.**
   - Cut 6–10 frames before the first word and 8–12 after the last.
   - Use **J- and L-cuts**: the next speaker's voice starts 4–8 frames before their picture, so lines flow like a conversation (Jessa → Susie → Margie → Monica).
2. **Hide Monica's jump cuts.**
   - Use **cutaways**: put the phone POV between S01 and S02, so the angle change is motivated ("she looks at her phone → we see the phone → she reacts").
   - Where two Monica shots still meet, use a **punch-in**: scale the second shot 1.12–1.18× so the cut reads as an intentional camera move, not a glitch.
3. **Motivated transitions** that fit the warm Christmas look; one idea per joint, not on every cut:
   - **Bokeh rack-focus**: blur A out and B in, which suits every shot since each has tree lights behind the speaker.
   - **Zoom-through the phone screen** into the program poster (S03 → S04).
   - A **whip-pan with motion blur** into the dance archive.
   - A **match-on-gesture**: Tere's open palm → the trio.
   - A **parol light-sweep** into the end card.
4. **Rhythm.**
   - A gentle opening (Monica), a quick call-and-response invitation run (about 1.5–2.5 s per person), then the dance montage cut on the beat as the peak, then the trio and the end card on the final hit.
   - This needs the Suno 1A bed under the whole cut, so the stopping and starting clip music goes away. Score after the storyline locks, per the owner.
5. **Sound design.**
   - A soft whoosh or shimmer under each transition.
   - Room-tone continuity across cuts.
   - Music ducked under speech: already built in `mix.py`.
6. **Process (birthday standard §14).**
   - A **5-second proof** of each new technique before any full render: punch-in, rack-focus, phone zoom-through and the new subtitle timing.
   - One batched `PENDING_UPDATES` list, then render on "go".

### Muse (approved by the owner 2 Dec 00:43: "leverage on Muse as much as possible"; full brief in [MUSE_BRIEF_V2_TRANSITIONS_3D.md](MUSE_BRIEF_V2_TRANSITIONS_3D.md))
- **Bridge clips (1–1.5 s, start/end-frame conditioned).** Generate from the last frame of S01 to the first frame of S02, and likewise for the other Monica joints, so her movement is continuous. Veo/Flow first-and-last-frame mode does this. 9:16, no new people, no text.
- **Phone-screen push-in POV (2 s).** The camera pushes into her phone, and the screen fills the frame. The editor then composites the real program poster onto the screen, so no AI lettering appears.
- **CGI transition loops, no people.** A parol light sweep, gold bokeh drift and confetti burst, to be used as transition overlays and behind the end card. Same brief template as the birthday BG loops (§4 of the frontier standard).
- **P04 "Mga Pangga" retake.** Only if the owner wants the line. The shot request is in [FINAL_TEASER_70S_MEDIA_QA.md](FINAL_TEASER_70S_MEDIA_QA.md).

### Decisions needed from the owner before v2
1. ~~Runtime~~ **Decided 2 Dec 00:46:** duration is flexible, chosen by what makes the better teaser. Editor target: about 55–60 s (tight dialogue, more time for the dance memory and the finale).
2. Muse bridge clips and transition loops: yes or no?
3. Still open from v1: P04 line, rules poster, P14 take, then the Suno 1A score.

## 5. What v1 still contributes
v1 remains a reference, not a candidate:
- The editable pipeline (`v3_70s_project/`).
- The hi-res poster composites.
- The P11 and P14 fixes.
- The loudness and ducking chain.
- The source audit: the hashes, the P04 "Besh" finding, and the logos on clip B.
