#!/bin/zsh
# Every 2 min (also uploads today's clips to Drive VIDEOS/V1_ZVE10_2026-12-06 via rclone sde-gdrive): copy TODAY's ZV-E10 clips not yet ingested into ~/SDE/incoming_camera; delete local copies the job
# has already ingested (job/originals holds them, camera card keeps the source). Exit if disk < 11 GB.
C=/Volumes/Untitled/PRIVATE/M4ROOT/CLIP; IN=~/SDE/incoming_camera; MAN=~/SDE/job/manifest.json
ingested() { python3 -c "
import json,os,sys;m=json.load(open('$MAN'));s=m.get('seen_sources',{});md=m.get('media',{})
for k,v in s.items():
  if k.startswith('local:incoming_camera:') and v.get('media_id') in md and os.path.exists(os.path.expanduser('~/SDE/job/'+md[v['media_id']]['file'])): print(k.split(':',2)[2])" 2>/dev/null; }
while true; do
  ingested > ~/SDE/.ingested.txt
  if [ -d "$C" ]; then
    (cd "$C" && find . -maxdepth 1 -iname "*.MP4" -newermt "2026-12-06 00:00" | sed 's|^\./||' | grep -vxF -f ~/SDE/.ingested.txt > ~/SDE/.today.txt; rsync -a --files-from=$HOME/SDE/.today.txt . $IN/) 2>/dev/null
    (cd "$C" && find . -maxdepth 1 -iname "*.MP4" -newermt "2026-12-06 00:00" | sed 's|^\./||' > ~/SDE/.today_all.txt; rclone copy . sde-gdrive: --drive-root-folder-id 1HgvYv59rZC5oPZmFrgzjx7Tu1-Sobn5O --files-from ~/SDE/.today_all.txt --ignore-existing --transfers 2 2>>~/SDE/upload_errors.log; cd ~/SDE)
  fi
  while read f; do [ -n "$f" ] && [ -f "$IN/$f" ] && rm -f "$IN/$f"; done < ~/SDE/.ingested.txt
  free=$(df -g / | awk 'NR==2{print $4}')
  if [ "$free" -lt 5 ]; then echo "$(date +%T) DISK LOW (floor 5): ${free} GB free"; exit 3; fi
  sleep 120
done
