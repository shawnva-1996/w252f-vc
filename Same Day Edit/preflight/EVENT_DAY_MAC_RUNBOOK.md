# Event-day runbook: MacBook Air M4, Sun 6 Dec 2026

**Director selection (5 Dec 2026, 22:31 SGT):** C2 — Birit Cinematic Take 2, Suno ID `6ef1d0e1-b028-4fea-83d2-b6f2c68a8d36`, reported duration 269.56 s, selected for post-awards SDE. Owner reports audio present in `~/Downloads/vizaudio/` on MacBook M4. Exact file, format, hash, local decode, provenance/authorized export and intended screening permission not independently verified; creative approval is not rights clearance. No additional spend. Claude must identify exact matching file, verify by listening/metadata and ffprobe, preserve original, map actual sections and vocal phrase boundaries, align pre-rendered graphics, preserve sustained birit and resolved ending. Do not approve music in engine until rights/export documented; use cleared alternative or natural sound if unresolved.

The owner's latest screening plan:
- Final required footage: the end of the awards, about 16:02.
- Internal production deadline: 16:15.
- Screening: straight after the closing prayer, about 16:20.
- A reviewed fallback must be ready before the awards finish.
- Closing remarks, the closing prayer and the grand raffle are never waited for.

Measured Mac numbers are in [MAC_PREFLIGHT_REPORT_2026-12-05.md](MAC_PREFLIGHT_REPORT_2026-12-05.md). The engine README is
[../engine/README.md](../engine/README.md).

Private files live in `~/SDE/private/` and are never committed:
- `gemini.env` (keys, never printed)
- `teams.json`
- `titles.json`
- `tags.csv`
- `roster.json`

The launcher `~/SDE/sde <command>` loads the keys and runs the engine with its own Python environment.

## 0. Before leaving home (or 11:30 at the venue)

```bash
~/SDE/sde doctor --work ~/SDE            # expect ready:true, encoder h264_videotoolbox, free_gb >= 15
```

1. Plug in mains power. Plug in the external SSD (exFAT or APFS). Quit Safari, Firefox, ChatGPT/Codex, VS Code, WeChat and
   Zoom. Keep Chrome only if it is the playback or AV machine.
2. Keep the Mac awake: `caffeinate -dimsu &` (Ctrl-C at the end).
3. Test the SSD and create its folders: `~/SDE/venv/bin/python "$E/tools/ssd_prepare.py" /Volumes/<SSD>`, where
   `E=~/Desktop/Tools/w252f-vc/repo/"Same Day Edit"/engine`. Expect "OK for the event job", meaning at least 200 MB/s
   write and read and at least 60 GB free. The internal disk measured 1021 MB/s write and 2465 MB/s read on 5 Dec.
   Then `J=/Volumes/<SSD>/SDE/job`. If the SSD fails the test or is missing, use `J=~/SDE/job`, but internal free space
   is only about 13 GiB: watch `free_gb` in `status`, and keep originals on the SSD or camera card.
4. Create the event job. It is separate from every test job, and it excludes the samples uploaded on 5 Dec:

```bash
~/SDE/sde init --work $J --job-id w252f-sde-2026-12-06 \
  --drive-folder 1IsiMbLofDYOiSCPv5ChVlF25DsPzY3kR \
  --camera "/Volumes/<SD card>/DCIM" --camera ~/SDE/incoming_camera \
  --roster ~/SDE/private/roster.json --tags ~/SDE/private/tags.csv \
  --exclude-from ~/SDE/ingest_test \
  --local-edit-authorized-by "<organiser name / role who authorised the SDE>" \
  [--external-analysis-authorized-by "<organiser who authorised sending footage to Gemini>"]
cp ~/SDE/private/teams.json ~/SDE/private/titles.json $J/
~/SDE/sde stage-assets --work $J --from-dir ~/SDE/cache/assets      # M01-M06, hash-checked, no download needed
mkdir -p $J/titles && cp ~/SDE/cache/titles/*.mov $J/titles/        # pre-rendered 3D titles and team cards
# MUSIC (C2, song-led). The picture follows the song map whether or not audio is cleared:
~/SDE/sde music --work $J --map "$E/music_maps/c2_iisang_pasko.json" --version full     # timing only, no audio
# ONLY when an AUTHORISED C2 export exists and screening permission is documented (cue sheet section 1):
# ~/SDE/sde music --work $J --map "$E/music_maps/c2_iisang_pasko.json" --version full \
#   --file ~/SDE/private/<C2 authorised export>.wav --approve --by "<director>" --rights-note "<who exported, licence, screening OK by>"
#   -> prints offset_s / align_corr (expect corr > 0.8); the local screen recording is refused by design
```

**Music-led timeline (C2):** see [../SDE_C2_CUE_SHEET.md](../SDE_C2_CUE_SHEET.md).
- Section lengths come from the song. The full version is 4:29.4. The `standard` version is 4:16.3: the same song with
  8 bars removed from the finale dance break.
- If footage is short, a section loses whole bars and keeps the end of its music, so every cue still lands. Read the
  compile log for `music-led ... shortened by N bar(s)`.
- **Choose the version at about 15:45** (fallback), using whichever has enough S06 footage, by re-running the `music`
  command with `--version standard`.
- Without cleared audio, the master plays natural sound only. It is still cut to the song's timing, so the cleared
  audio can be added later with `assemble` alone (about 1 minute).

**Day-of editorial checks** (Claude, in the review sheets):
- On the 235.6 s biggest hit, place a strong celebration shot so the cut lands on the hit.
- Use a real group photo for the hero frame at 249.17 s: the best landscape `group_photo` that is not in the M06 wall.
- Under the bridge (121–149 s), use only worship and candlelight footage. Bursts never go there.

**Gemini permission:** without `--external-analysis-authorized-by`, or a per-file `external_analysis_permission=yes` tag,
nothing is uploaded. Every clip then goes to manual review windows. The edit still works; Claude ranks from proxies and
contact sheets instead.

## 1. Continuous editing: one writer

Exactly **one** process edits the timeline. Either run the watcher:

```bash
~/SDE/sde watch --work $J --interval 300     # ingest -> analyse -> compile -> render changed sections, every 5 min
```

or run `cycle` by hand after each programme block. Manual `approve`, `lock` and `assemble` wait for a running cycle (job write lock),
so they never race it. Two Macs never write the same job; the second machine is for `resume --takeover` only.

| Time | Programme | Action |
|---|---|---|
| 13:00-14:40 | Registration, P&W, Word, candlelight | Drive pulls run continuously. At the 14:35 break: copy camera selects by cable/SD. `select --contact`, approve, `lock S01,S02` |
| 14:45-15:32 | Talent entries 1-5 + raffles | After each raffle interval: ingest camera, tag teams in `tags.csv` (human-verified), approve S04 per team. Check fairness alerts |
| 15:32-15:37 | Raffle | All five entries ingested. `lock S03`. S04 performance part reviewed |
| 15:37-15:52 | Birthday, group photo, gift | Approve S05/S06 photos and clips. **15:45: start the FALLBACK master** (below) |
| 15:52-16:02 | Awarding | Fallback reviewed and AV-copied by 16:02. Winner shots need `winner_reveal=yes,winner_verified=yes,verified_by=<name>` |
| **16:02** | **Cutoff** (end of awards) | Fast lane (section 2) |
| 16:15 | Internal deadline | Approved master on the playback disk; AV test done |
| 16:20 | Screening | Play the approved local file (not from Drive) |

### Fallback master (start 15:45, reviewed before 16:02)

```bash
~/SDE/sde compile --work $J && ~/SDE/sde render --work $J && ~/SDE/sde assemble --work $J --backup-dir /Volumes/<SSD>/SDE_backup
cp $J/out/<master>.mp4 ~/Desktop/SDE_FALLBACK_APPROVED.mp4    # only after full playback + director OK
```

This cut has no results. Its S04 ends on truthful applause. It is the cut that plays if the post-awards master misses 16:15.

## 2. Fast lane after 16:02 (target: approved, AV-ready master by 16:15)

```bash
~/SDE/sde ingest   --work $J --settle 2                       # T+0-2: last clips and photos (cable first, then Drive)
~/SDE/sde analyze  --work $J --fast --budget-s 90             # T+2-3: or --offline (manual windows)
~/SDE/sde select   --work $J --contact                        # T+3-4: Claude + director pick award shots; approve by CSV
~/SDE/sde approve  --work $J --csv $J/review/review_sheet.csv
~/SDE/sde compile  --work $J                                  # T+4-5: director freezes the EDL
~/SDE/sde render   --work $J                                  # T+5-6: changed sections only (S04 tail / S06)
~/SDE/sde assemble --work $J --backup-dir /Volumes/<SSD>/SDE_backup   # T+6-7: master + automated QA (exit 5 = QA failed)
```

- T+7-12: **full playback** by the director (4 min), with sound, on the screening Mac.
- T+12-13: copy the file to the AV playback device and run an AV test.
- If QA fails, if anything is wrong on playback, or if the time runs out, play `SDE_FALLBACK_APPROVED.mp4` instead.
- Never skip the playback.

## 3. Failures

| Failure | Action |
|---|---|
| Gemini 429/down, or no external permission | `analyze --offline`; manual windows; Claude reviews contact sheets |
| Drive slow or down | Cable/SD/AirDrop into `~/SDE/incoming_camera`; ingest keeps going |
| Disk under 15 GB | Stop. Move `$J/originals` work to the SSD, or delete only `$J/proxies` (regenerable) |
| Mac hangs | Second machine: `resume --takeover` (README section 3) |
| Claude session limit | The engine never needs Claude: run the commands above by hand |
| Team without footage | Director decides: shorten, or show a truthful photo. Never use another team's footage |
| Unconfirmed winner | No result footage goes in. The S04 tail stays applause |

## 4. After screening

Run `checkpoint --with-sections` to the Drive state folder. Back up the camera originals. Do **not** change any Drive sharing.
