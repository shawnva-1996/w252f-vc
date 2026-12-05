# C2 soundtrack: cue sheet and adaptive musical section map

**Song:** Iisang Pasko, Iisang Pamilya, Birit Cinematic Take 2 (C2). Suno ID `6ef1d0e1-b028-4fea-83d2-b6f2c68a8d36`.
The director selected it on 5 Dec 2026 at 22:31 SGT. Analysis was done 5 Dec, 22:40–23:10, on the event MacBook.

The machine-readable source of truth is [engine/music_maps/c2_iisang_pasko.json](engine/music_maps/c2_iisang_pasko.json).
The engine reads that file, and the tables below are generated from it.

## 1. File verification and rights (read first)

| Check | Result |
|---|---|
| Local file | The only C2 candidate in the reported folder: one `.m4a`, AAC 48 kHz stereo, 254 kb/s, 270.08 s long with 269.37 s of sound. The tail is silent and there is no lead-in |
| sha256 | `5da2aa4d806fc39b…` (full hash in the map) |
| Matches C2? | Consistent: 269.4 s of sound against the reported 269.56 s, the lyrics match the creative lock, and it has the birit arrangement. **C1 is 269.60 s and uses the same lyrics, so the owner must confirm by ear that this is C2** |
| Provenance | **System-audio recording of the Suno playback**, made with the owner's local recorder. **It is not a Suno download or export** |
| Rights | **NOT CLEARED.** The repo's own notes record that the Suno account is on the Free plan (personal, non-commercial use, zero downloads) and that Suno's terms prohibit recording or stream-ripping to obtain copies. A screening at a church event is not confirmed as permitted |
| Engine status | **Not approved.** The map records this recording as a timing reference only. `sde music --approve` refuses this exact file (by sha256), refuses any file without a rights note, and refuses a different song (onset correlation below 0.6) |

**To clear it:** export C2 through a lawful Suno route. That needs a plan or download entitlement that covers this track, which is a paid decision for the owner. Then record who authorised the screening. The export is aligned to this map automatically, so none of the work below has to be redone.

## 2. How the map was made

- **Local analysis** (numpy only, `engine/tools/music_analyze.py`):
  - spectral-flux onsets;
  - tempo and phase per 20 s window, then downbeats taken from the kick (30–150 Hz);
  - section novelty;
  - loudness, bass share and vocal-band share per second.
- **Gemini listening** (`engine/tools/music_listen_gemini.py`; only the song itself was sent, never attendee media):
  - `gemini-4-hydrogen` gave a full-song structural listen, then a second targeted listen on the finale excerpts. The two agree to within 0.5 s.
  - `gemini-3.8-flash` was **rejected**: it gave timestamps up to 309 s in a 270 s file, and on the outro it invented repeated lyrics.
  - Claude reconciled every boundary against the local onsets and downbeats. The original proposed timestamps were **not** assumed; several differ by up to 60 s.

**Tempo**
- Rubato intro from 0 to about 40 s.
- After that, a four-on-the-floor Budots groove that drifts slowly: about 143.5 BPM at 20 s, 146.2 at 100 s, 147.3 at 200 s, then 145.6.
- The half-time sections feel like about 73 BPM.
- Integrated loudness is −13.6 LUFS; true peak −0.8 dBFS.
- Because the tempo is not constant, the engine uses the **measured beat list** (613 beats in the map), not a fixed BPM.

## 3. Musical structure (actual)

| From | To | Part | What is heard |
|---|---|---|---|
| 0:00.00 | 0:43.43 | intro | gong, bamboo flute, chimes, acoustic guitar; female call "Halina, halina / Sama-sama!" then sung lines, rubato |
| 0:43.43 | 1:11.67 | refrain | pop-dance groove enters; "Paskong Pinoy, sama-sama ... Pag-ibig ni Kristo, ating pag-asa" (belt "pag-asa" ~67-71) |
| 1:11.67 | 1:33.30 | budots_drop | "Hataw! Indak! Sama-sama!" shout 71.7; main Budots drop 79.9 (bass +, accent +4.8 dB) |
| 1:33.30 | 2:00.97 | rap | male Tagalog rap over Budots beat, 8 lines 93.3-120.5 |
| 2:00.97 | 2:29.28 | bridge | beat out, piano/pads; "Sa bawat kandila ... Salamat, Hesus ... Pasko'y makulay" (belt "makulay" 144.5-148.5, beat stops 145-148.5 riser) |
| 2:29.28 | 3:13.87 | birit_finale_lyrics | choir + female lead "Ito ang Pasko ... iisang pamilya ... Merry Christmas (181.2, beat stops) sa ating lahat" belts "buhay" 166.2-168.3, "lahat" 187.5-192 |
| 3:13.87 | 3:40.00 | dance_break | Budots dance break, choir chants "oh oh" 194.5-207, synth 207-219 |
| 3:40.00 | 3:49.00 | breakdown | drums out; strings then gongs + flute (gong accent 223.28) |
| 3:49.00 | 4:09.17 | final_build | drums return 229, accent 232.1, BIGGEST HIT 235.59 (+9.8 dB), choir lift 242 |
| 4:09.17 | 4:19.10 | final_birit | wordless female belt over full band - strongest birit moment |
| 4:19.10 | 4:29.40 | resolution | beat stops; piano, chimes, gongs decay naturally to silence 269.37 |

## 4. Cue sheet (times in the reference file; the onset is the measured attack)

| Cue | Time | Measured onset (strength) | Nearest beat | Editing use |
|---|---|---|---|---|
| gong | 0:01.07 | 1.068 (0.012) | – | first sound |
| call | 0:07.17 | 7.175 (0.249) | – | "Halina, halina" call |
| sama | 0:12.56 | 12.562 (0.094) | 12.538 | **opening title text lands (12.57)** |
| liwanag | 0:19.20 | 19.203 (0.061) | 18.808 | S02 arrivals begin (seam 18.90) |
| refrain | 0:43.45 | 43.445 (0.278) | 43.456 | **S03 seam 43.43**: groove enters |
| acc1 | 0:47.39 | 47.392 (0.589) | 47.199 | **M03a burst 47.40** |
| acc2 | 0:58.00 | 58.003 (0.621) | 58.004 | **M03c burst 58.00** |
| hataw | 1:11.68 | 71.680 (0.195) | 71.686 | **S04 seam 71.67 + team card 1** |
| drop | 1:19.92 | 79.923 (0.691) | 79.914 | **main Budots drop: team card 2 at 79.90** |
| rap | 1:33.30 | 93.298 (0.199) | 93.278 | rap begins (performances) |
| regalo | 1:53.59 | 113.592 (0.624) | 113.593 | awarding tail 112.83: "not the gifts but the people" |
| bridge | 2:00.98 | 120.976 (0.126) | 120.981 | **S05 seam 120.97**: candle lines, worship |
| salamat | 2:13.10 | 133.097 (0.414) | 132.881 | "Salamat, Hesus" |
| makulay | 2:24.57 | 144.567 (0.254) | 144.366 | belt + riser (beat stops) |
| finale | 2:29.28 | 149.281 (0.222) | 149.281 | "Ito ang Pasko": birthday/gifts |
| buhay | 2:46.28 | 166.278 (0.354) | 166.068 | belt "buhay" |
| merry | 3:01.19 | 181.185 (0.389) | 181.193 | "Merry Christmas" (beat stops) |
| lahat | 3:05.85 | 185.853 (0.07) | 186.101 | belt "lahat"; M05 gallery 190.10-193.87 |
| dance | 3:14.10 | 194.096 (0.213) | 193.873 | **S06 seam 193.87**: dance break |
| cutA | 3:27.12 | 207.122 (0.363) | 206.913 | standard-version edit OUT (206.098) |
| breakdown | 3:39.15 | 219.150 (0.399) | 219.166 | breakdown / standard-version edit IN (219.165) |
| gongacc | 3:43.28 | 223.283 (0.687) | 223.234 | gong accent |
| drums | 3:48.83 | 228.833 (0.037) | 229.002 | drums return |
| acc232 | 3:52.08 | 232.083 (0.518) | 231.89 | build accent |
| hit | 3:55.59 | 235.590 (0.573) | 235.591 | **BIGGEST HIT** (+9.8 dB): cut here on the day |
| choir | 4:01.97 | 241.975 (0.442) | 242.166 | choir lift |
| belt | 4:08.75 | 248.755 (0.335) | 249.173 | **final birit: hero group photo 249.17** |
| resolution | 4:19.13 | 259.135 (0.28) | 259.106 | **closing 3D title 259.10** (text 259.77) |
| end | 4:29.24 | 269.235 (0.025) | – | last sound decays to silence 269.37 |

**Sustained high notes:** "makulay" 144.5–148.5 s; "buhay" 166.2–168.3 s; "lahat" 187.5–192.0 s; a wordless final belt 249.17–259.10 s. These are the strongest birit moments: the final belt is the loudest, "lahat" carries the lyrical climax.

## 5. Lyric timestamps (Gemini-4-hydrogen; confirm by ear)

| Start | End | Part | Line |
|---|---|---|---|
| 7.2 | 12.5 | intro | Halina, halina |
| 12.5 | 18.0 | intro | Sama-sama! |
| 19.0 | 26.5 | intro | Liwanag ng Pasko, sa ating mga tahanan. |
| 26.8 | 33.5 | intro | Kahit malayo, puso'y nagkakaisa, |
| 33.8 | 42.5 | intro | Sa biyaya ng Diyos, tayo'y isang pamilya. |
| 43.5 | 48.8 | refrain | Paskong Pinoy, sama-sama, |
| 49.5 | 56.2 | refrain | Tawanan at awitan, puno ng saya. |
| 56.8 | 62.8 | refrain | Paskong Pinoy, ang ating biyaya, |
| 63.2 | 70.8 | refrain | Pag-ibig ni Kristo, ating pag-asa. |
| 71.5 | 74.8 | budots_drop | Hataw! Indak! Sama-sama! Hey! Hey! |
| 79.5 | 82.0 | budots_drop | Paskong Pinoy, kay saya! |
| 93.2 | 96.8 | rap | Ma-ma-malayo man sa bayan, ha, ito may tahanan, |
| 96.9 | 100.1 | rap | Ha-ha-iba-ibang kuwento, iisang samahan. |
| 100.2 | 103.4 | rap | Sa pagod ng trabaho, may ngiting naghihintay, |
| 103.5 | 106.8 | rap | Sa bawat pagsubok, may Diyos na gumagabay. |
| 106.9 | 110.1 | rap | Kahit iba-iba ang hakbang at pinanggalingan, |
| 110.2 | 113.5 | rap | Sa iisang mesa, walang maiiwan. |
| 113.6 | 116.8 | rap | Hindi sa dami ng regalo nasusukat ang saya, |
| 116.9 | 120.5 | rap | Kundi sa mga taong kasama sa tuwina. |
| 121.5 | 126.0 | bridge | Sa bawat kandila, may liwanag na dala, |
| 126.2 | 132.5 | bridge | Sa bawat yakap, may pag-asang nadarama. |
| 133.0 | 139.5 | bridge | Salamat, Hesus, sa pag-ibig Mong tunay, |
| 139.8 | 148.8 | bridge | Sa piling ng isa't isa, Pasko'y makulay. |
| 149.0 | 155.5 | birit_climax | Ito ang Pasko, ito ang ating saya! |
| 155.8 | 161.8 | birit_climax | Kahit malayo, iisang pamilya! |
| 162.2 | 168.5 | birit_climax | Sa bawat puso, pag-ibig ay buhay, |
| 168.8 | 175.0 | birit_climax | Sa biyaya Mo, Hesus, kami'y nagkakaisa! |
| 175.3 | 181.0 | birit_climax | Paskong Pinoy, sama-sama! |
| 181.8 | 193.2 | birit_climax | Merry Christmas sa ating lahat! |

## 6. Adaptive musical section map (what the engine does)

The music decides the length of each section, and the picture follows. Every seam falls on a musical arrival.

| Section | Programme content | Music | Full (4:29.4) | Standard (4:16.3) |
|---|---|---|---|---|
| S01 | Opening: venue, 3D title | intro call; title on "Sama-sama!" | 0:00.00 + 18.90 s | 18.90 s |
| S02 | Arrivals and fellowship | intro sung lines "sa ating mga tahanan … isang pamilya" | 0:18.90 + 24.53 s | 24.53 s |
| S03 | Raffle fun | refrain "tawanan at awitan" + 2 bursts on accents | 0:43.43 + 28.23 s | 28.23 s |
| S04 | 5 talent entries (8.23 s each, card on the bar) + awarding | Budots drop + rap; awarding under "Hindi sa dami ng regalo… kundi sa mga taong kasama" | 1:11.67 + 49.30 s | 49.30 s |
| S05 | Worship, candlelight, birthday, gifts, M05 gallery | bridge "Sa bawat kandila … Salamat, Hesus" → finale lyrics | 2:00.97 + 72.90 s | 72.90 s |
| S06 | Finale: celebration, M06 wall, hero group photo, closing | dance break → gongs → biggest hit → final belt → resolution | 3:13.87 + 75.53 s | 62.47 s |

**Versions**
- **full:** the whole song, 8082 frames.
- **standard:** 8 bars removed from the S06 dance break, cutting from downbeat 206.098 to downbeat 219.165 with a 20 ms crossfade; 7690 frames.
- The ending is never truncated. Both versions end on the song's own resolution.

**When footage is short** (adaptive, automatic):
- A section with too little footage is shortened by **whole bars** and keeps the **end** of its music span.
- A 0.8 s equal-power crossfade joins it to the previous section at the picture cut.
- Every later section still lands on its own cue, and the finale still lands on the resolution.
- Each shortened section is logged for the director to check by listening.
- If a section has no usable material at all, it is merged or omitted, as before.

**Graphics synchronised in the preview** (verified in the EDL):
- Opening title text at 12.57 s, on "Sama-sama!".
- M02 parol wipes on every seam.
- M03a and M03c bursts at 47.40 s and 58.00 s, only on festive shots.
- Team cards at 71.67, **79.90**, 88.13, 96.37 and 104.60 s. Five equal blocks of 247 frames; card 2 lands on the main Budots drop.
- Awarding from 112.83 s.
- M05 gallery at 190.10 s, on the "lahat" belt.
- M06 photo wall at 243.97 s.
- **Hero group photo at 249.17 s**, on the final-birit downbeat.
- **Closing 3D title at 259.10 s** on the resolution. It holds on a seamless ping-pong background, and the title's own exit lands just before the last frame.

**Programme order is kept**, so the rap sits under the five performances rather than under fellowship. Its lines fit: "iba-ibang kuwento, iisang samahan … kahit iba-iba ang hakbang at pinanggalingan, sa iisang mesa walang maiiwan". The warm fellowship material sits under the intro lines (S02) and under the bridge and finale lyrics (S05). Reordering sections would be a director decision.
