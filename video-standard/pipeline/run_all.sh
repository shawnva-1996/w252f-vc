set -e
cd $S/t3d
node drive_full.js $S/t3d $S/k3d 8781 0 800 8 > $S/k3d/d0.log 2>&1 &
node drive_full.js $S/t3d $S/k3d 8782 800 1600 8 > $S/k3d/d1.log 2>&1 &
node drive_full.js $S/t3d $S/k3d 8783 1600 2400 8 > $S/k3d/d2.log 2>&1 &
node drive_full.js $S/t3d $S/k3d 8784 2400 3192 8 > $S/k3d/d3.log 2>&1 &
wait
python3 comp_full.py $S/k3d 0 3192 $S/k3d/comp
ffmpeg -v error -y -framerate 30 -i $S/k3d/comp/%04d.jpg -i $S/audio/biyaya_softend.wav -c:v libx264 -preset medium -crf 17 -pix_fmt yuv420p -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart $S/out/W252F_Birthday_Biyaya_Ka_REVIEW_v5.mp4
echo ALLDONE
