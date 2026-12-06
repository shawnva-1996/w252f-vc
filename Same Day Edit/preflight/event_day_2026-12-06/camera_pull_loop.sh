#!/bin/zsh
# Every 2 min while the ZV-E10 card is mounted: make 6 Mbps HEVC WORKING COPIES (Mac only) of today's clips not yet in the
# job (2 at a time), eject the card when all are read, ingest, then delete local copies the job has. Originals stay on the card.
# No Drive upload here: venue Wi-Fi ~0.5 MB/s. Upload originals after the event: rclone copy <card>/CLIP sde-gdrive:...
C=/Volumes/Untitled/PRIVATE/M4ROOT/CLIP; IN=~/SDE/incoming_camera; T=~/SDE/.cam_tmp; MAN=~/SDE/job/manifest.json; mkdir -p $T
ingested() { python3 -c "
import json,os;m=json.load(open('$MAN'));s=m.get('seen_sources',{});md=m.get('media',{})
for k,v in s.items():
  if k.startswith('local:incoming_camera:') and v.get('media_id') in md: print(k.split(':',2)[2])" 2>/dev/null; }
while true; do
  ingested > ~/SDE/.ingested.txt
  if [ -d "$C" ]; then
    (cd "$C" && find . -maxdepth 1 -iname "*.MP4" -newermt "2026-12-06 00:00" | sed 's|^\./||' | sort | grep -vxF -f ~/SDE/.ingested.txt) > ~/SDE/.todo.txt
    todo=(); while read f; do [ -n "$f" ] && [ ! -f "$IN/$f" ] && todo+=$f; done < ~/SDE/.todo.txt
    if [ ${#todo} -gt 0 ]; then
      t0=$(date +%s); echo "$(date +%T) transcoding ${#todo} clips"
      tc() { nice -n 5 ffmpeg -v error -y -hwaccel videotoolbox -i "$C/$1" -map 0:v:0 -map "0:a?" -c:v hevc_videotoolbox -b:v 6M -tag:v hvc1 -c:a aac -b:a 192k -map_metadata 0 -movflags +faststart "$T/$1" && mv "$T/$1" "$IN/$1" && echo "$(date +%T) $1 ok"; }
      i=0; for f in $todo; do tc "$f" & i=$((i+1)); [ $((i % 2)) -eq 0 ] && wait; done; wait
      miss=0; for f in $todo; do [ -f "$IN/$f" ] || miss=$((miss+1)); done
      echo "$(date +%T) read ${#todo} clips in $(( $(date +%s) - t0 ))s, missing $miss"
      if [ $miss -eq 0 ]; then diskutil eject /Volumes/Untitled >/dev/null 2>&1; diskutil eject /Volumes/PMHOME >/dev/null 2>&1; echo "$(date +%T) CAMERA EJECTED - safe to unplug"; else echo "$(date +%T) NOT ejected: $miss clips failed, retry next pass"; fi
      ingested > ~/SDE/.ingested.txt
    fi
  fi
  while read f; do [ -n "$f" ] && [ -f "$IN/$f" ] && rm -f "$IN/$f"; done < ~/SDE/.ingested.txt
  free=$(df -g / | awk 'NR==2{print $4}'); [ "$free" -lt 5 ] && { echo "$(date +%T) DISK LOW (floor 5): ${free} GB"; exit 3; }
  sleep 120
done
