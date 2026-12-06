#!/bin/zsh
# Google Drive sign-in for rclone without opening any browser automatically; token goes straight into rclone config.
rclone authorize drive --auth-no-open-browser > ~/SDE/.rclone_auth.log 2>&1
tok=$(sed -n '/Paste the following/,/End paste/p' ~/SDE/.rclone_auth.log | grep -o '{.*}')
[ -n "$tok" ] && rclone config create sde-gdrive drive scope=drive token="$tok" >/dev/null && echo "SDE GDRIVE CONNECTED" || echo "AUTH FAILED"
sed -i '' '/access_token/d; /refresh_token/d; /{.*}/d' ~/SDE/.rclone_auth.log
