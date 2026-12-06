#!/bin/zsh
# Run as root (sudo). Remount NTFS "My Passport" read/write via ntfs-3g + macFUSE FSKit backend (no restart).
# Tries: A) FSKit creates the mount point; B) pre-created mount point. Falls back to read-only Apple mount.
DEV=$(diskutil info "/Volumes/My Passport" 2>/dev/null | awk '/Device Node/{print $3}'); DEV=${DEV:-/dev/disk8s1}
MP="/Volumes/My Passport"; LOG=/tmp/ntfs3g_mount.log; : > $LOG
OPTS="backend=fskit,local,allow_other,uid=501,gid=20,volname=My Passport"
try() {
  echo "== try $1" >> $LOG
  nohup /opt/homebrew/bin/ntfs-3g "$DEV" "$MP" -f -o "$OPTS" >> $LOG 2>&1 &
  sleep 8
  mount | grep -q "My Passport" && { echo "MOUNTED via $1"; return 0; }
  pkill -f "ntfs-3g $DEV"; sleep 1; return 1
}
diskutil unmount "$MP" >/dev/null 2>&1; rmdir "$MP" 2>/dev/null
try A_fskit_creates || { mkdir -p "$MP"; try B_premade; } || { rmdir "$MP" 2>/dev/null; diskutil mount "$DEV"; echo "FALLBACK: read-only remount"; }
mount | grep -i passport; echo "--- log"; tail -15 $LOG
