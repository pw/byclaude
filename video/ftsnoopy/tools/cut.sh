#!/bin/bash
# src files: ksc_mission_report.webm + apollo10.webm = the Commons originals (file_url in script.json images_source); Apollo_10_Lunar_Module_Rendezvous.jpg = B08 source.
# B08 still made by hand: crop=2160:2160:0:200 -> images/B08.png 1800x1800; 9:16 = square scaled 1080 at y=180 over blurred 45% copy.
# cut.sh NAME SRCFILE START END MODE X0 Y0 W H [FGY]
#   MODE=crop : region X0,Y0,W,H (9:16) scaled to 1080x1920
#   MODE=blur : region X0,Y0,W,H scaled to 1080 wide, placed at y=FGY (default centred) over a blurred, 45%-brightness copy
# Plain crop + Lanczos scale only. No audio. 30 fps H.264.
set -e
cd ~/byclaude/video/ftsnoopy
N=$1; SRC=src/$2; A=$3; B=$4; M=$5; X=$6; Y=$7; W=$8; H=$9; FGY=${10}
LEN=$(python3 -c "print(round($B-$A,3))")
if [ "$M" = crop ]; then
  VF="crop=$W:$H:$X:$Y,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"
else
  FH=$(python3 -c "h=round(1080*$H/$W);print(h-h%2)")
  [ -z "$FGY" ] && FGY=$(python3 -c "print((1920-$FH)//2)")
  VF="crop=$W:$H:$X:$Y,split[a][b];[a]scale=-2:1920:flags=bicubic,crop=1080:1920,boxblur=24:2,lutyuv=y=val*0.45[bg];[b]scale=1080:$FH:flags=lanczos[fg];[bg][fg]overlay=0:$FGY,setsar=1,fps=30,format=yuv420p"
fi
ffmpeg -v error -ss $A -t $LEN -i "$SRC" -an -filter_complex "$VF" -c:v libx264 -preset slow -crf 18 -movflags +faststart -y motion/$N.mp4
MID=$(python3 -c "print(round($LEN/2,3))")
ffmpeg -v error -ss $MID -i motion/$N.mp4 -frames:v 1 -y images916/$N.png
ffmpeg -v error -ss $(python3 -c "print($A+$LEN/2)") -i "$SRC" -frames:v 1 -vf "crop=$W:$H:$X:$Y,scale=1600:-2:flags=lanczos" -y images/$N.png
mkdir -p /tmp/snoopy_chk/w
E=$(python3 -c "print(round($LEN-0.1,3))")
for f in 0.05 $MID $E; do ffmpeg -v error -ss $f -i motion/$N.mp4 -frames:v 1 -vf scale=270:-1 -y /tmp/snoopy_chk/w/${N}_$f.png; done
ffmpeg -v error -i /tmp/snoopy_chk/w/${N}_0.05.png -i /tmp/snoopy_chk/w/${N}_$MID.png -i /tmp/snoopy_chk/w/${N}_$E.png -filter_complex hstack=3 -y /tmp/snoopy_chk/w/W_$N.png
echo "$N $(ffprobe -v error -show_entries format=duration -of csv=p=0 motion/$N.mp4)"
