#!/bin/zsh
# Every 2 min: copy TODAY's ZV-E10 clips (card mounted) into ~/SDE/incoming_camera; exit if disk < 11 GB.
C=/Volumes/Untitled/PRIVATE/M4ROOT/CLIP
while true; do
  if [ -d "$C" ]; then
    (cd "$C" && find . -maxdepth 1 -iname "*.MP4" -newermt "2026-12-06 00:00" | sed 's|^\./||' > ~/SDE/.today.txt && rsync -a --files-from=$HOME/SDE/.today.txt . ~/SDE/incoming_camera/) 2>/dev/null
  fi
  free=$(df -g / | awk 'NR==2{print $4}')
  if [ "$free" -lt 11 ]; then echo "$(date +%T) DISK LOW: ${free} GB free"; exit 3; fi
  sleep 120
done
