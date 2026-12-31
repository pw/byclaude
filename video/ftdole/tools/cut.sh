#!/bin/bash
# NOTE: needs src/sec380.mkv = ffmpeg -i src/dole1927.ogv -ss 380 -t 140 -an -c:v ffv1 src/sec380.mkv (deleted after use; regenerable)
# cut.sh NAME START END MODE [X0]   MODE=crop|blur ; source 400x300
set -e
cd ~/byclaude/video/ftdole
SRC=src/sec380.mkv; N=$1; A0=$2; B=$3; M=$4; X=$5; A=$(python3 -c "print(round($A0-380,3))"); B=$(python3 -c "print(round($B-380,3))")
LEN=$(python3 -c "print(round($B-$A,3))")
if [ "$M" = crop ]; then
  VF="crop=168:300:$X:0,scale=1080:1920:flags=lanczos,setsar=1,fps=30,format=yuv420p"
else
  VF="split[a][b];[a]scale=2560:1920:flags=bicubic,crop=1080:1920,boxblur=24:2,lutyuv=y=val*0.45[bg];[b]scale=1080:810:flags=lanczos[fg];[bg][fg]overlay=0:230,setsar=1,fps=30,format=yuv420p"
fi
ffmpeg -v error -ss $A -t $LEN -i $SRC -an -filter_complex "$VF" -c:v libx264 -preset slow -crf 18 -movflags +faststart -y motion/$N.mp4
MID=$(python3 -c "print(round($LEN/2,3))")
ffmpeg -v error -ss $MID -i motion/$N.mp4 -frames:v 1 -y images916/$N.png
ffmpeg -v error -ss $(python3 -c "print($A+$LEN/2)") -i $SRC -frames:v 1 -vf "scale=1600:1200:flags=lanczos" -y images/$N.png
for f in 0.05 $MID $(python3 -c "print(round($LEN-0.1,3))"); do ffmpeg -v error -ss $f -i motion/$N.mp4 -frames:v 1 -vf scale=270:-1 -y /tmp/dole_chk/w_${N}_$f.png; done
ffmpeg -v error -i /tmp/dole_chk/w_${N}_0.05.png -i /tmp/dole_chk/w_${N}_$MID.png -i /tmp/dole_chk/w_${N}_$(python3 -c "print(round($LEN-0.1,3))").png -filter_complex hstack=3 -y /tmp/dole_chk/W_$N.png
echo "$N $(ffprobe -v error -show_entries format=duration -of csv=p=0 motion/$N.mp4)"
