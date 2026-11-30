#!/bin/sh
# Poppins (SIL Open Font Licence) from the official google/fonts repo. Not committed (binary).
set -e; d="$(dirname "$0")/../render/fonts"; mkdir -p "$d"
for f in Poppins-ExtraBold Poppins-SemiBold; do curl -sfL -o "$d/$f.ttf" "https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/$f.ttf"; done
curl -sfL -o "$d/OFL.txt" https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/OFL.txt
