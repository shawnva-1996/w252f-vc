#!/bin/zsh
# Run as root. Mount NTFS "My Passport" read/write via ntfs-3g + macFUSE FSKit (no restart). Falls back to Apple read-only mount.
DEV=/dev/disk8s1; MP="/Volumes/My Passport"
diskutil unmount "$MP" >/dev/null 2>&1
/opt/homebrew/bin/ntfs-3g "$DEV" "$MP" -o backend=fskit,allow_other,uid=501,gid=20,volname="My Passport" > /tmp/ntfs3g_mount.log 2>&1
sleep 8
if mount | grep -q "on $MP (macfuse"; then echo "MOUNTED RW"; else cat /tmp/ntfs3g_mount.log | tail -5; diskutil mount "$DEV"; echo "FALLBACK: read-only"; fi
