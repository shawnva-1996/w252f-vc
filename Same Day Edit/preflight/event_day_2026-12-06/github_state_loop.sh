#!/bin/zsh
# Every 10 min: write LIVE_STATE.md (no names/keys) and push to planning/sde-2026-12-06 so a new Claude session can resume.
R=~/Desktop/Tools/w252f-vc/repo; F="Same Day Edit/preflight/event_day_2026-12-06/LIVE_STATE.md"
while true; do
  {
    echo "# LIVE STATE (auto, $(date '+%a %d %b %Y %H:%M:%S'))"; echo; echo "Read CLAUDE_RESUME_HERE.md first. This file is regenerated every 10 min."; echo
    echo '## sde status'; echo '```json'; ~/SDE/sde status --work ~/SDE/job 2>/dev/null | tail -1; echo '```'
    echo '## Sections (EDL)'; echo '```'
    python3 -c "
import json,os;e=json.load(open(os.path.expanduser('~/SDE/job/edl.json')))
print('status',e.get('status'),'total_s',e.get('total_s'))
for s in e.get('sections',[]): print(s['id'],s.get('actual_s'),'s',len(s.get('items',[])),'items')" 2>/dev/null; echo '```'
    echo '## Processes'; for p in "sde_run.py watch" camera_pull_loop compress_originals claude_wake caffeinate; do pgrep -f "$p" >/dev/null && echo "- $p: running" || echo "- $p: NOT running"; done
    echo; echo "## Storage"; echo "- free: $(df -g / | awk 'NR==2{print $4}') GB"; echo "- compressed clips: $(python3 -c "import json,os;print(len(json.load(open(os.path.expanduser('~/SDE/.compressed.json')))))" 2>/dev/null)"
    echo "- V1 backlog uploads: $(grep -c ' up V1_' ~/SDE/upload_backlog.log 2>/dev/null)/19"
    echo; echo '## Last watcher lines'; echo '```'; tail -8 ~/SDE/job/watch.log | cut -c1-200; echo '```'
  } > "$R/$F"
  (cd $R && git add "$F" && git commit -q -m "SDE live state $(date +%H:%M)" && git push -q origin planning/sde-2026-12-06) >/dev/null 2>&1
  sleep 600
done
