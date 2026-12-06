#!/bin/zsh
# Every 5 min: upload ingested ZV-E10 clips (job copies) to Drive VIDEOS/SDE_CAMERA_BACKUP (engine skips that folder).
# h264 = camera original quality -> V1_<name>; hevc = 6 Mbps SDE working copy -> V1_<stem>_6Mbps.MP4. Originals stay on the card.
while true; do
  python3 -c "
import json,os;m=json.load(open(os.path.expanduser('~/SDE/job/manifest.json')));md=m['media']
for k,v in sorted(m['seen_sources'].items()):
  if k.startswith('local:incoming_camera:C') and v.get('media_id') in md:
    e=md[v['media_id']];n=k.split(':',2)[2];stem=n.rsplit('.',1)[0]
    print(os.path.expanduser('~/SDE/job/'+e['file']), 'V1_'+n if e.get('vcodec')=='h264' else 'V1_'+stem+'_6Mbps.MP4')" > ~/SDE/.upload_list.txt
  while read src dst; do
    grep -qxF "$dst" ~/SDE/.uploaded.txt 2>/dev/null && continue
    nice -n 10 rclone copyto "$src" "sde-gdrive:$dst" --drive-root-folder-id 1HgvYv59rZC5oPZmFrgzjx7Tu1-Sobn5O --ignore-existing 2>>~/SDE/upload_errors.log && echo "$dst" >> ~/SDE/.uploaded.txt && echo "$(date +%T) up $dst"
  done < ~/SDE/.upload_list.txt
  sleep 300
done
