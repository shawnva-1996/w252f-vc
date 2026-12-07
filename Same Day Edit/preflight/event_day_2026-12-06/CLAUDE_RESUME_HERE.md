# Resume the live SDE: read this first (6 Dec 2026)

Any Claude Code session taking over the live W252F SDE starts here. `LIVE_STATE.md` in this folder is regenerated
every 10 minutes by `~/SDE/github_state_loop.sh` with the job status, the running loops and the latest log lines.

**Do not rebuild anything. Do not start a second watcher. Keep replies short: the owner is conserving Claude usage.**

## The job

| Item | Value |
|---|---|
| Machine | Owner's MacBook Air M4 |
| Job | `~/SDE/job`, job id `w252f-sde-2026-12-06` (internal disk) |
| Launcher | `~/SDE/sde <cmd> --work ~/SDE/job` |
| Single writer | `sde watch --interval 300` |
| Consent | Local edit and Gemini analysis are recorded in `config.json` (names stay private) |
| Music | C2 song map, **full** version, timing only. No authorised export, so natural sound. Choose full or standard at 15:45. |
| Disk floor | 5 GB (owner decision) |

## Background processes (check with `pgrep -fl <name>`)

| Process | Purpose | Restart command |
|---|---|---|
| `sde_run.py watch` | Ingest, analyse, compile and render, every 5 min | `~/SDE/sde watch --work ~/SDE/job --interval 300 >> ~/SDE/job/watch.log 2>&1` |
| `camera_pull_loop.sh` | When the ZV-E10 card is mounted (`/Volumes/Untitled/PRIVATE/M4ROOT/CLIP`): copy today's clips into `~/SDE/incoming_camera`, rclone-upload them to Drive `VIDEOS/V1_ZVE10_2026-12-06`, and delete local copies once ingested | `~/SDE/camera_pull_loop.sh` |
| `compress_originals.py --loop 300` | Shrinks **local Mac copies only**: 4K becomes 1080p 16 Mbps, other heavy clips 20 Mbps; HDR kept; camera media and Drive never touched | `python3 -u ~/SDE/compress_originals.py --loop 300 >> ~/SDE/compress.log 2>&1` |
| `claude_wake.sh` | Exits (to wake Claude) on a dead watcher, disk under 6 GB, an invalid timeline, or 15:44 | `~/SDE/claude_wake.sh` |
| `github_state_loop.sh` | Writes `LIVE_STATE.md` and pushes it every 10 min | `~/SDE/github_state_loop.sh` |
| `caffeinate -dimsu` | Keeps the Mac awake | `caffeinate -dimsu` |

## Hard rules learned today

- **Never drive the Playwright/Chrome browser.** It runs the live VizPresenter lyrics screen.
- **The My Passport HDD is NTFS, read-only, and paused.** Don't retry.
- Engine changes (commit bc5f817) need a watcher restart. Stop it only between cycles: the last `watch.log` line must
  be a `checkpoint`.
- **Review sheet:** a `window_id` can appear under two sections, and the last row wins. Keep duplicate rows identical.
  Director picks need `score_override=100`, because Gemini scores clips 98–100.
- An invalid EDL blocks **all** renders. Run `sde compile`, read `errors`, and reject the offending window with
  `sde approve --window <id> --decision reject`.
- Use absolute paths with `sde approve --csv`, because the launcher changes folder.
- iPhone HDR renders correctly through `hdrlut`; it was checked at 14:48. Never bypass it.

## Editorial decisions so far

- **S01 (18.9 s):** the owner asked for a fast-forward travel shot. The 139 s Suntec LED wall → escalators → room 606
  walk (`20261206_113030.mp4`) was rendered at 10.3× (`c1b6980bd87769eb`), then M01 gold, then the 3D title.
- **S02:** arrivals and registration in time order. The six separate journey windows of `507d0aee` were rejected
  (the fast-forward replaces them).
- **S06:** wait for real finale footage. Arrival shots there were rejected.
- Rejected: `a6e8ff3a5909c05a@0.00-4.50` (S06 duplicate) and `66a5a2f8d8fde079@0.00-2.88` (too short).
- S01 and S02 were sent to the owner for review at 14:47. **Not locked yet.**

## Open items (check LIVE_STATE and the conversation)

1. **Team order and card names for S04.** The owner's list is not yet confirmed. Labels go in
   `~/SDE/private/teams.json` and team tags in `~/SDE/private/tags.csv`. Never put team names in this public repo.
2. Worship and candlelight footage for S05 had not arrived by 14:50.
3. The winner must be verified by the owner before any result footage goes in.
4. Timeline: at 15:44 build the fallback master (runbook, Fallback master); 16:02 is the cutoff and fast lane;
   16:15 the approved master; 16:20 the screening. Full human playback is mandatory.
5. Backups: no writable drive. Keep masters in `~/SDE/onedrive_out/`; the owner drags them to OneDrive after the AV
   hand-off.

## Gemini hardening (14:55)

`sde/gemini.py` changes:

- The model list is fetched with the first **working** key, not just key 1.
- Test calls move to the next key when one key has hit its daily limit (429).
- Busy models (5xx or timeout, such as gemini-4-hydrogen returning 503 today) stay at the end of the list instead of being dropped for an hour.
- An empty discovery run never replaces the last good model list.

Tested: 7 keys and 16 models, including gemini-4-hydrogen, gemini-4-neon and 3.8 flash. The pool files in web_assets hold the same 7 keys. If every model and key is exhausted, clips go to manual review windows (`analyze --offline`) and the edit continues.

## Owner direction 15:50: performances (S04)

- Performance footage may be incomplete. Be flexible, and **never show some teams while others are missing**.
- Prepare two versions:
  - (A) all 5 teams have usable footage: equal team blocks with cards.
  - (B) any team missing: no team cards and no identifiable single-team block. Use a short neutral "talent night" montage of audience, hosts, wide stage and applause, or drop the performance part.
- The owner will give further advice. The 14:51–14:54 phone clips are a prayer moment, not performances.

## Solemn rule (15:55, owner)

Whenever the pastor is on screen, the music must be solemn and soft.

- `job/solemn.json` lists media-id prefixes (the pastor praying: 2da4cd29, a98e2eb5, e94f2fc8).
- Solemn media may appear only in S05, and they are ordered first, under the bridge (121–149 s).
- Worship and candlelight come next; food, gifts and greetings come last.
- Code is in `compiler.py` (pool filter and S05 sort) and `cli._cands`.
- Add any new pastor clip to `solemn.json`.

## STATUS at 16:02 (cutoff). Read this before acting.

- **Masters** (all natural sound, standard C2 timing, QA passed). In `~/SDE/job/out/`, with copies in `~/SDE/onedrive_out/`:
  - `..._154610.mp4`: OBSOLETE (pastor in the wrong place). The Desktop copy `SDE_FALLBACK_CANDIDATE_1546.mp4` is
    also obsolete.
  - `..._160037.mp4`: pastor fix included, no entrance photo.
  - The next master (build started 16:02) adds the Suntec entrance photo. **Use the newest file in `out/`.**
  - **Nothing has been approved by the owner yet.** Copy a master to `~/Desktop/SDE_FALLBACK_APPROVED.mp4` only
    after the owner watches it in full with sound.
- **S01 (owner instruction, must stay):**
  - Suntec City entrance photo `9b6793fe` (1.9 s) first.
  - Then the fast-forward `c1b6980b`: window `@0.50-4.50` (LED wall at the entrance) and window `@9.50-13.17`
    (escalators to the 606 door). The middle window `@5.00-9.00` is rejected to make room.
  - Then photo `90b67a99`, M01 and the title.
- **S04 performances: no performance footage in the job.**
  - ZV-E10 clips C0348–C0364 (14:29–15:02, about 6.6 GB) are still on Almond's camera card.
  - When the camera is plugged in, `camera_pull_loop.sh` makes 6 Mbps HEVC working copies (about 4–5 min), ejects
    the card only when every clip is present, and the watcher ingests them.
  - Owner rule: **never show some teams while others are missing.** Wait for the owner's S04 decision (version A or B
    above) and the team order. The winner must be verified by the owner.
- **Network:** venue Wi-Fi was 0.2 MB/s (a watcher download stalled for 30 minutes); 5.7 MB/s at 16:02. If the
  watcher log stops moving for over 5 minutes, check `lsof` for a `.incoming_*.part` file. If it isn't growing, kill
  and restart the watcher, then delete the `.part` file.
- **Drive backup of camera clips:** starts automatically at 16:25 (`camera_drive_upload.sh` to
  `VIDEOS/SDE_CAMERA_BACKUP`, which the engine skips via SKIP_DIRS). Files named `_6Mbps` are working copies;
  originals stay on the card.
- **Camera loop gotchas fixed:** BSD xargs `-I` fails on long commands, so the loop uses zsh background jobs. Never
  eject before verifying every file. Don't run `sde ingest` inside the loop (it blocks for 900 s on the job lock).
- **Screening:** 16:20, straight after the closing prayer. If the final master isn't approved by 16:15, play the
  approved fallback.

## Owner review of the 16:05 master (16:10). All of this is applied (engine plus job).

1. **Empty-chairs photo `90b67a99` is a negative example.** Never use shots of mostly empty chairs or empty rooms.
2. **Transitions:** the Muse parol star wipe (vector) looked cheap. It is replaced by a **three.js** golden bokeh and
   anamorphic light sweep (`transition3d/light_sweep.html` and `render.cjs`, rendered with the k3d node_modules and
   Chrome headless). The job assets are `M02_parol_transition.mp4` (left to right) and `M02b_light_R.mp4` (right to
   left); the original is kept as `M02_parol_transition.ORIGINAL.mp4`. The light sweeps sit at section starts and on
   every 3rd cut, never on solemn shots or calm worship.
3. **No repeats:** at most 1 shot per clip per section (director-approved windows are exempt). `_declump` keeps
   alike shots apart (same clip, or the same category shot less than 60 s apart).
4. **Pastor:** a tall Chinese man in a blazer. Solemn: the S05 bridge comes first, followed by **calm** worship
   (audio not singing, music or cheering). Louder praise comes later. Never put a "party or trance" looking shot right
   after the pastor.
5. **No team performance footage means no S04 at all.** Never fill S04 with hosts or audience shots under the Budots
   drop.
6. Duplicate `92f8b222@208-215` was rejected. Masters are built after each rules change. The watcher was restarted
   on the new code.

- 16:30: S01 is fixed as the Suntec entrance photo, the fast-forward windows @0.50-4.50 and @9.50-13.17, then M01. Photo `90b67a99` (empty chairs) is rejected under BOTH window ids (@0.00-0.00 and @0.00-3.00): **window ids can change after re-analysis, so check `sde compile` output after every reject.** `avail()` now uses the same per-media cap as `_ok_to_use`.

- 16:35 owner: the bokeh transition "looks like dirt on the screen". It is replaced by a CLEAN three.js light wash and streak with no particles (`transition3d/light_sweep.html`). Overlays carry `look: wash2` so sections re-render when the asset changes. **Never use bokeh or dust particles in transitions.** Owner also said: no `rm` with wildcards; overwrite or use new filenames.

- 16:43: **The C2 song is approved by the owner-director for screening.** The source is the VizAudio recording (the map timing reference), registered with the new `--owner-approves-reference` flag (cli.py). The approval and rights note are in `job/music.json`. No on-screen copyright disclaimer (owner). Version is standard, alignment correlation 1.0. The master with song is `out/..._164247.mp4`, copied to `~/Desktop/SDE_MASTER_WITH_SONG.mp4`. The natural-sound master `..._163701` is kept as a fallback.
- 16:40: the Sony stays connected until the SDE is done. The camera loop takes the newest clips first, 4 per pass, with no eject.

- 16:50: **Be flexible, more footage may still arrive** (Drive and the Sony, which stays connected). `auto_master.sh` re-assembles the master, with the approved song and QA, whenever `rendered.json` changes. It refreshes `~/Desktop/SDE_MASTER_LATEST.mp4` atomically and keeps the newest 3 masters in `job/out`. History is in `~/SDE/auto_master_history.log`. Restart command: `~/SDE/auto_master.sh`. S04 still appears only when ALL confirmed teams have verified, team-tagged footage (owner fairness rule).

- 16:55 owner: **no team names available; edit performances without them.** S04 is now a neutral montage (`_neutral_perf_pool`): performance-category VIDEO shot after 15:00 only (the worship band is mislabelled "performance" by Gemini), performances clustered by a capture gap over 4 min, round-robin so each gets equal time, no cards, chronological. If none is analysed yet, S04 stays out and the song bar-shortens.
- Bounds bug fixed at the source: candidate `out_s` is clamped to `duration - 0.1` (a shot ending on the last frame failed validation and blocked ALL renders).
- The camera loop no longer exits on low disk; it pauses copying and keeps deleting ingested copies.
- Long Sony clips often hit the Gemini 150 s deadline and fall back to manual windows (never auto-selected). If S04 or S06 stay thin, review contact sheets.
- At 16:58 the timeline was valid at 3:04 (S06 41 s).

## EVENT OUTCOME (17:10). The live SDE is complete.

- **Final master:** `~/SDE/job/out/w252f-sde-2026-12-06_post_awards_recap_170804.mp4`, also at
  `~/Desktop/SDE_FINAL_MASTER.mp4`.
  - 4:14.7 (C2 standard version 4:16 is effectively full); QA passed; −15.1 LUFS; owner-approved C2 recording.
- **Alternative:** `~/Desktop/SDE_MASTER_LATEST.mp4`, 2:38, song, no performances.
- **Late footage (after 15:05) was reviewed by Claude from contact sheets**, not Gemini (the owner said to stop
  Gemini when it takes over 1 min).
  - Approvals are in `job/review/claude_late_review.csv`.
  - S04 has 3 shots each from 4 performances:
    - A: blue and white dresses, 15:35
    - B: Itik-Itik, yellow and purple, 15:49–15:50
    - C: Dayang Dayang, orange malong, 15:58
    - D: Singkil, gold fans, 16:13
  - S06 has winners, gifts, flowers, crowd and celebration.
  - **The 5th performance was not found.** It is probably on the Sony clips C0348–C0371 (14:29–16:00), which were
    never copied.
- **The event ran ~45–60 min behind the order of service.** Clock rules must use content, not the printed schedule.
- **Manual (unanalysed) windows have no category, so they get no section.** They need a director `section_override`
  to be used at all.
- **ffmpeg here has no fontconfig**, so `drawtext` fails silently. Label contact sheets with PIL, or by grid
  position.
- **Lessons:**
  - The venue Wi-Fi (0.2 MB/s) nearly sank the day. Bring a 5G hotspot.
  - Copy cameras early and often.
  - Disk (16 GB Mac) was the constant constraint: keep masters to the latest 2, and prune superseded section
    versions.
  - One watcher restart is needed per engine change.

## NEXT: post-event improvement (owner, 17:12)

Target: the same technical level as the Birthday "Biyaya Ka" teaser. The owner asked for:

- Lyrics on screen.
- Design suggestions.
- Using the unused pre-rendered 3D assets: team cards `team_T01..T05.mov`, the closing title, M04 spotlight.
- Team names are visible on the stage screen during each performance (the dance name). The name mapping is PRIVATE: it lives in ~/SDE/private/teams.json, never in this public repo.

- 17:15 owner: Gemini allowed again (not urgent). Deadline restored to 150 s. The watcher was restarted to analyse the 45 clips that had been reviewed by eye. The final 17:08 master is unchanged.
