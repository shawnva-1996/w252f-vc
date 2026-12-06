#!/bin/zsh
# Wakes Claude (by exiting) ONLY on: watcher dead, disk < 6 GB, timeline invalid twice in a row, or 15:44 (fallback master).
bad=0
while true; do
  pgrep -f "sde_run.py watch" >/dev/null || { echo "$(date +%T) WAKE: watcher not running"; exit 1; }
  free=$(df -g / | awk 'NR==2{print $4}'); [ "$free" -lt 6 ] && { echo "$(date +%T) WAKE: disk ${free} GB"; exit 2; }
  v=$(~/SDE/sde status --work ~/SDE/job 2>/dev/null | tail -1 | python3 -c "import json,sys;print(json.loads(sys.stdin.read()).get('valid'))" 2>/dev/null)
  [ "$v" = "False" ] && bad=$((bad+1)) || bad=0
  [ $bad -ge 2 ] && { echo "$(date +%T) WAKE: timeline invalid (renders blocked)"; exit 3; }
  [ "$(date +%H%M)" -ge 1544 ] && { echo "$(date +%T) WAKE: 15:44 fallback master time"; exit 0; }
  sleep 300
done
