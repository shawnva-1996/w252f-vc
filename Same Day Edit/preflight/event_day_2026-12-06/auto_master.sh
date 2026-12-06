#!/bin/zsh
# Every 4 min: if any section was re-rendered (new footage / edits), assemble a new master (with the approved song, QA)
# and refresh ~/Desktop/SDE_MASTER_LATEST.mp4 atomically. Keeps the newest 3 masters in job/out (exact-file pruning).
last=""
while true; do
  h=$(md5 -q ~/SDE/job/rendered.json 2>/dev/null)
  if [ -n "$h" ] && [ "$h" != "$last" ]; then
    if ~/SDE/sde assemble --work ~/SDE/job > ~/SDE/auto_master.log 2>&1 && grep -q '"qa_pass": true' ~/SDE/auto_master.log; then
      M=$(ls -t ~/SDE/job/out/w252f*.mp4 | head -1)
      cp "$M" ~/Desktop/.SDE_MASTER_LATEST.tmp.mp4 && mv ~/Desktop/.SDE_MASTER_LATEST.tmp.mp4 ~/Desktop/SDE_MASTER_LATEST.mp4
      echo "$(date +%T) new master $(basename $M) QA ok" >> ~/SDE/auto_master_history.log
      python3 -c "
import os,glob;fs=sorted(glob.glob(os.path.expanduser('~/SDE/job/out/w252f-sde-*.mp4')),key=os.path.getmtime)
[os.remove(f) for f in fs[:-3]]"
    else
      echo "$(date +%T) assemble/QA FAILED - see ~/SDE/auto_master.log" >> ~/SDE/auto_master_history.log
    fi
    last=$h
  fi
  sleep 240
done
