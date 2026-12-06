# Event-day learnings: Sun 6 Dec 2026 (live SDE)

These are live notes from the event Mac, added as they happen. Names, keys, tags and team labels stay in `~/SDE/private` and the job config (this repo is public).

## Status at 13:45

- The job is `w252f-sde-2026-12-06` at `~/SDE/job`, on the internal disk because no writable external drive was available.
  It was initialised at 13:20 with `--exclude-from ~/SDE/ingest_test`.
- **Single writer:** `~/SDE/sde watch --work ~/SDE/job --interval 300` has run continuously since 13:21.
- **Consent:** recorded with `sde consent` for both local edit and Gemini analysis. The organiser name is only in `config.json`.
- **Music:** C2 song map, full version, timing only. There is no authorised export, so the master plays natural sound.
- **Assets and titles:** M01–M06 stage-assets all ok. The 3D titles and team cards were copied from `~/SDE/cache/titles`.
- **Progress:** 26 media ingested, S01 and S06 rendered. Fairness alerts for teams with no footage are expected before 14:45.

## Learnings

1. **Gemini keys.** `gemini.env` holds one comma-separated `GEMINI_API_KEYS` variable, so a key check must split it
   (`gemini_key_check.py`). All 7 keys answered HTTP 200.
   - The primary model `gemini-3.7-flash` returned 503 ("high demand") repeatedly.
   - The engine fell back to `gemini-3-flash-preview` and kept working.
   - Expect 503s at peak and don't treat them as a blocker.
2. **Rehearsal exclusion.** `~/SDE/ingest_test/manifest.json` was empty, so the exclusion set was empty. The first
   Drive files were checked by `creation_time`: they were shot today (11:32 SGT).
3. **Storage.**
   - Ingest **copies** originals into `$J/originals`; it doesn't hardlink them. Anything in `~/SDE/incoming_camera`
     therefore takes space twice.
   - Phone HEVC HDR 1080p30 runs about 4.3 MB/s (a 139 s clip was 593 MB).
   - The ZV-E10 shot about 0.76 GB in 30 min (19 clips).
   - The engine's hard reserve is 10 GB (`doctor`) and 15 GB is preferred. The internal disk started at 17.4 GB, so
     the job has only about 6 GB of real headroom.
4. **ZV-E10 camera.**
   - The card mounts as `/Volumes/Untitled` (plus a small `PMHOME`). Clips are in `PRIVATE/M4ROOT/CLIP/C####.MP4`.
   - The card also holds old, unrelated footage, so **copy only today's clips by mtime**. Today's clips start at
     C0312.
   - `camera_pull_loop.sh` copies today's clips every 2 minutes while the card is mounted. It exits with a "DISK LOW"
     alert when the internal disk drops below 11 GB.
   - Give the camera back fast: copy, verify sizes, then `diskutil eject` both volumes so the photographer can keep
     shooting.
5. **External HDD.** The runbook assumed an exFAT or APFS SSD. The drive on the day was **NTFS (WD My Passport)**,
   which macOS 26 mounts **read-only** (FSKit ntfs). We tried a free route with no restart:
   - `brew install --cask macfuse` (5.5.0), using an osascript `SUDO_ASKPASS` dialog for the password.
   - `brew trust --formula gromgit/fuse/ntfs-3g-mac && brew install gromgit/fuse/ntfs-3g-mac` (GPL).
   - Tapping the System Settings toggle did nothing. `pluginkit -e use -i io.macfuse.app.fsmodule.macfuse` shows `+`,
     but the mount still fails with `MFMount: File system extension not enabled` (fuse error 4), even after
     restarting `fskit_agent`.
   - ntfs-3g has no `-f` flag; use `-o no_detach`. FSKit mounts must sit under `/Volumes`. Test with an image made by
     `mkntfs -F -f -Q` before using the real disk, so no password is needed.
   - **Update (13:46):** once the owner enabled macFUSE in System Settings, an `mkntfs` test image mounted read/write
     at `/Volumes/SDETEST`. The real block device still fails:
     - As the user, ntfs-3g refuses block devices: "Either mount the volume as root, or rebuild NTFS-3G with
       integrated FUSE support".
     - `/dev/rdisk8s1` fails with "Failed to read NTFS $Bitmap: Invalid argument" (raw devices need aligned I/O).
     - Run as root with `backend=fskit`, the mount doesn't appear, probably because FSKit enablement is per user.
     - Not solved yet. Next idea: a setuid ntfs-3g built with integrated FUSE.
   - **Paused at 13:45 at the owner's request.** The job stays on the internal disk.
   - Never reformat a shared drive that holds other people's data.
   - **Preflight fix for next time:** the day before, check the external drive's file system with
     `diskutil info <vol> | grep Personality`. If it isn't exFAT or APFS, swap the drive or reformat it in advance.
6. **Password dialogs** time out or get cancelled easily during a live event. Batch every root step into one script
   (`mount_passport_rw.sh`) so the owner types the password only once.

7. **Camera storage, halved.** `camera_pull_loop.sh` reads `seen_sources` (`local:incoming_camera:<file>`) in the job
   manifest. It deletes local copies the job has already ingested and never re-copies them; the original stays on the
   card. This freed 0.8 GB at 13:48.

## Files

- `camera_pull_loop.sh`: today-only camera copy plus the disk guard.
- `mount_passport_rw.sh`: NTFS read/write remount attempt. It falls back to a read-only mount automatically. It is
  not working yet; see learning 5.
- `gemini_key_check.py`: per-key HTTP check that never prints keys.

## 14:20–14:45 additions

8. **Disk floor:** the owner set it to 5 GB. The engine checks free space only in `doctor`; ingest and render never
   block. The real disk drain was macOS swap (7.6 GB used), not footage. Quit unused apps before the event.
9. **HEIC:** the venv Pillow could not open iPhone HEIC. Fixed with `pip install pillow-heif` plus a
   `zz_heif_opener.pth` in site-packages that registers the opener. Restart the watcher afterwards, because it is a
   long-running Python process.
10. **Compression:** `compress_originals.py` shrinks heavy originals in place (over 150 MB and over 30 Mbps) to about
    20 Mbps HEVC, keeping resolution, frame rate, duration and HDR transfer. It verifies with ffprobe, then does an
    atomic `os.replace`, and never touches the manifest. Phone 4K at 100 Mbps comes out about 5× smaller.
11. **Camera to Drive:** the Drive connector caps uploads at 10 MB, so it can't carry video.
    - Use rclone `sde-gdrive` instead: run `gdrive_auth.sh` (`rclone authorize drive --auth-no-open-browser`) and
      open the link in Safari or Firefox. Never use the Chrome that runs VizPresenter.
    - ZV-E10 clips go to `VIDEOS/V1_ZVE10_2026-12-06`.
    - In zsh, never name a variable `path`: it overwrites PATH.
12. **Review sheet duplicates:** the same `window_id` can appear under two sections, and the last row wins. Give every
    duplicate row the same decision and override.
13. **Engine fixes (this commit):**
    - `_ok_to_use` lets director-approved windows use up to 6 shots per source; other picks keep the cap of 2. This
      allows one continuous travel clip (Suntec LED wall → escalators → room 606) to run across S01 and S02.
    - The section order now uses one clock: video UTC `creation_time` is converted to local time, and photos use
      EXIF DateTimeOriginal. Before this, photos sorted by download time, after every video.
    - Gemini scores shortlisted clips 98–100, so a director pick needs `score_override=100` to win a slot.
