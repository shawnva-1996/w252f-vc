# Lessons learned: Paskong Pinoy SDE (6 Dec 2026) and NDE (6–7 Dec 2026)

Each lesson is written as **what happened → why → the rule now**. The rules are collected in
[`SDE_BASELINE_STANDARD.md`](SDE_BASELINE_STANDARD.md).

## A. Event day (live SDE)

1. **Venue Wi-Fi nearly sank the day.** It ran at 0.2 MB/s, and one download stalled for 30 minutes. → **Bring a 5G
   hotspot.** If the watcher log stops moving for over 5 minutes, check for a stuck `.incoming_*.part` file.
2. **Footage arrived late or never.** The Sony card held the candlelight service and four performances until after
   the screening, and one team's performance (Sisiwit) was found only that evening, as a 1024×576 upload. → **Copy
   cameras early and often**, newest clips first, and ask every phone shooter for their files before the cutoff.
3. **The event ran 45–60 minutes behind the printed order.** → Clock rules must follow content, not the schedule.
4. **Disk was the constant constraint** (16 GB MacBook Air). → Keep the latest 2 masters only, prune superseded
   section renders, and watch the free-space floor.
5. **An invalid timeline blocks every render.** A shot ending exactly on a clip's last frame failed validation. →
   Clamp out-points to `duration − 0.1 s`, and run `sde compile` after every reject (window IDs can change after
   re-analysis).
6. **Gemini clip analysis timed out on long clips** (150 s deadline), so unanalysed windows had no section. → Review
   late footage from contact sheets, and give director picks a `section_override` and `score_override=100`.
7. **Owner rules set during the day, still in force:** no empty-chair shots; no repeats or look-alike neighbours; the
   pastor appears only under solemn music; never show some teams while others are missing; no bokeh or "dirt"
   particles in transitions; never drive the browser that runs the live lyrics screen; no `rm` with wildcards.

## B. Music (NDE)

8. **The song was cut without asking.** To make five equal team blocks, the edit audio removed a chorus, a garbled
   line and a cut-off call, and repeated instrumental bars. The owner asked why: "you could have kept the original
   flow". → **Default to the original song, uncut.** Present any audio edit as an option with its trade-offs, and get
   an explicit OK. Read an ambiguous approval ("the song is approved") as approval of the song, not of an edit.
9. **Overlapping cut-list segments mislabelled lyrics.** Two team segments shared a source beat, so "Dayang Dayang!"
   appeared in Group Faith's colour inside Faith's block. → When mapping lyrics, the segment that **starts latest**
   at or before the line wins. Lines starting a fraction of a second before a block boundary belong to the next
   block.
10. **AI listening is an estimate.** Gemini's section and lyric times were close but not exact, and one model's
    timestamps ran past the file end. → Snap everything to the locally measured beat grid, and keep the
    sung-but-garbled words off screen.

## C. Picture (NDE)

11. **Broken, blocky frames were baked into the working copies.** The event-day camera loop made 6 Mbps HEVC working
    copies with the Mac's hardware encoder (`hevc_videotoolbox`). It breaks frames during camera moves. ffmpeg
    reports no decode error, and the damage passes straight into the render. The owner saw it in the preview at
    0:02. → Run `block_scan.py` on every master (v4 had 5 real glitch spots; v5 has 0). Avoid moving shots, and use
    camera originals (archived on Drive) when movement is needed.
12. **Panning shots look poor and carry the glitches.** → Owner rule: **avoid panning shots.** `nde_shot_qc.py`
    measures camera motion by phase correlation. Above 6 px/frame (about 180 px/s), the shot is replaced by the
    nearest steady window of the same clip, or by a listed same-moment alternative. In v5, 36 shots were replaced.
13. **Measure on one clock.** Decoding from an `-ss` point pads duplicate frames and shifted times by up to 0.4 s,
    so the solver and the checker disagreed. → Measure each clip once from frame 0 and slice from that.
14. **Automatic picks still need eyes.** The solver's first choices included an empty-chair shot, a dark blur and a
    repeated crowd angle. → Look at a contact sheet of every replacement, and keep exclusions in the `BAN` list.
15. **Fairness hides in the hero shot.** The planned hero photo was mostly one team. → The emotional-peak shot is
    the whole-event group photo.
16. **The moving light-wash transitions read as an on-screen artifact.** → Hard cuts only.
17. **No real announcement clip of the winner existed.** → Use an accurate title (M10 with a "WINNER" label), then
    the winners' own footage and an all-performers still. Tell the owner the clip is missing. Never fake it.

## D. QA and delivery

18. **"QA passed" missed what mattered.** Duration, loudness and black-frame checks all passed while broken frames
    shipped. → QA must include the content checks: `block_scan.py`, `nde_shot_qc.py report` and a frame-by-frame
    contact sheet.
19. **Send-size limits.** Files over 30 MB can't be sent in chat. → Send a 720p preview of the relevant stretch, and
    put full masters in the owner's cloud folder.
20. **rclone ignored `--onedrive-root-folder-id` on upload.** The files landed in the drive root even though
    listing with the same flag worked. → Upload by **path** (find the shared folder's path first), then verify size
    and QuickXorHash **in the destination folder**.

## E. Machine and resources

21. **The Mac ran out of application memory** with ChatGPT, VS Code, Firefox, the Claude desktop app, two Chromes and
    Muse open (about 18 GB in total) while a measuring job ran. The owner had those apps closed. → Before heavy work,
    check memory (≥ 40% free) and ask the owner to close heavy apps. Run every heavy job niced, x264 at ≤ 4 threads,
    under `watchdog.sh`.
22. **Paused apps ignore AppleScript quit**, and in zsh an unquoted PID list is not split, so `kill $pids` silently
    failed. → Use `pgrep -f '<exact app bundle path>' | xargs kill -TERM`, then verify.
23. **Disk ran at 2–6 GB free**, below the repo's 10 GB reserve (`AGENTS.md`, 3 Dec 2026). → Before an NDE, plan the
    peak (sources + segments + master + copies about 1.5 GB for 5 minutes) and get the owner's exception or free
    space first. Delete only verified, session-owned temporary files.

## F. Communication

24. Report what was **not** verified (for example "no ear-check of this join") instead of calling the cut done.
25. Give the owner a 30-second test of the hardest section before the full master, and collect notes into one batch
    before re-rendering.
