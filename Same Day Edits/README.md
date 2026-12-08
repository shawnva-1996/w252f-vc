# Same Day Edits: start here

This folder is the **source of truth for every future same-day edit (SDE) and next-day edit (NDE)** made from this
repo. The owner approved the Paskong Pinoy NDE v5 on 7 Dec 2026 and set it as **the baseline that future work must
reach**.

## Active workstream — 8 Dec 2026

**Muse exclusively until further owner advice; Claude usage exhausted.** Start with [Muse master handoff](MUSE_MASTER_HANDOFF_2026-12-08.md) for Facebook reference REF-SDE-001, creative-shot indexing and pastoral transcription. [Style reference library](style-references/README.md) tracks reference studies. Preserve v5; no additional spending or render without review.

Read in this order:

1. [`SDE_BASELINE_STANDARD.md`](SDE_BASELINE_STANDARD.md): the bar. A cut is not ready until every line passes.
2. [`LESSONS_LEARNED.md`](LESSONS_LEARNED.md): what went wrong on 6–7 Dec 2026, why, and the rule each mistake
   became.
3. [`PIPELINE_RUNBOOK.md`](PIPELINE_RUNBOOK.md): how to run the tools, in order, with measured time, storage and cost.
4. [`APPROVED_NDE_2026-12-06_RECORD.md`](APPROVED_NDE_2026-12-06_RECORD.md): the approved v5 itself (structure,
   decisions, files, hashes). Use it as the reference cut to compare new work against.

Related files (older, kept as history):

- [`../Same Day Edit/`](../Same%20Day%20Edit/): the event-day engine (`engine/`), the NDE tools
  (`engine/tools/nde_d2.py`, `nde_shot_qc.py`, `block_scan.py`, `watchdog.sh`), music maps, cut lists, shot
  overrides and the session handoffs.
- [`../Same Day Edit/preflight/event_day_2026-12-06/`](../Same%20Day%20Edit/preflight/event_day_2026-12-06/): the live
  event runbook, post-event decisions and materials index.
- Repo-wide rules still apply: [`../AGENTS.md`](../AGENTS.md) (Gemini model rotation; continuous improvement; 10 GB
  disk reserve) and the frontier video style in [`../video-standard/`](../video-standard/).

## The approved baseline in one paragraph

A 4:58, 1920×1080, 30 fps, H.264/AAC master at −16 LUFS, cut to the **original, uncut song** (no audio edits). It
follows the event in order (arrival, welcome, worship, Word and candlelight, five team performances, winner, gifts and
birthdays, celebration, whole-event group photo, closing). Every footage shot is **steady (no pans) and free of
broken frames**, checked by machine and by eye. Scene changes are **hard cuts** (no light-wash transitions). Each
team gets a gold card over its own colour weave on its sung call; lyrics are a stacked type wall in each team's
colour, with the chorus cycling all five colours and the prayer bridge in calm soft white and gold. The winner reveal
is accurate (verified by the owner). It was delivered to the owner's OneDrive as a 1080p master plus a 720p phone
copy, both hash-verified.
