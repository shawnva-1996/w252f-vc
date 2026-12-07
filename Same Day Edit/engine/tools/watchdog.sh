#!/bin/zsh
# Memory watchdog for one NDE job (owner rule: one heavy job, kill below 25% free). Usage: watchdog.sh <pid> [floor%]
pid=$1; floor=${2:-25}; log=~/SDE/nde_job/qa/watchdog.log
echo "$(date '+%H:%M:%S') watching $pid floor ${floor}%" >> $log
while kill -0 $pid 2>/dev/null; do
  free=$(memory_pressure | awk -F': ' '/free percentage/ {gsub("%","",$2); print $2}')
  if [ -n "$free" ] && [ "$free" -lt "$floor" ]; then
    echo "$(date '+%H:%M:%S') free ${free}% < ${floor}%: stopping $pid and its children" >> $log
    pkill -TERM -P $pid; kill -TERM $pid; sleep 3; pkill -KILL -P $pid; kill -KILL $pid 2>/dev/null
    exit 1
  fi
  sleep 5
done
echo "$(date '+%H:%M:%S') $pid ended" >> $log
