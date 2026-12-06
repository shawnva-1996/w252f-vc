#!/bin/zsh
# Upload already-ingested ZV-E10 clips (job originals) to Drive VIDEOS/V1_ZVE10_2026-12-06 under their camera names.
while read name src mb; do
  rclone copyto "$src" "sde-gdrive:V1_$name" --drive-root-folder-id 1HgvYv59rZC5oPZmFrgzjx7Tu1-Sobn5O --ignore-existing && echo "$(date +%T) up V1_$name"
done < ~/SDE/.v1_upload_map.txt
echo "$(date +%T) backlog done"
