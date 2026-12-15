#!/bin/bash
# build.sh: bed + four parallel renders + voice laid at the timeline starts -> out/speaks-sample.mp4
set -e; cd ~/byclaude/video/concepts/speaks; rm -f out/part_*.mp4
T=$(python3 -c "from timeline import TOTAL; print(TOTAL)")
python3 sound.py &
Q=$(python3 -c "print($T/4)")
for k in 0 1 2 3; do a=$(python3 -c "print(round($Q*$k,2))"); b=$(python3 -c "print(round($Q*($k+1),2) if $k<3 else $T)"); nice python3 render.py $a $b & done; wait
ls out/part_*.mp4 | sort | sed "s|^|file '$PWD/|; s|$|'|" > out/parts.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/parts.txt -c copy out/video.mp4
IN=""; FX=""; i=1
for s in $(python3 -c "from timeline import START; print(' '.join(str(int(x*1000)) for x in START))"); do
  f=$(printf 'vo/%02d.mp3' $((i-1))); IN="$IN -i $f"; FX="$FX[$((i+1)):a]adelay=$s|$s,volume=1.6[v$i];"; i=$((i+1)); done
n=$((i-1)); MIX=""; for k in $(seq 1 $n); do MIX="$MIX[v$k]"; done
ffmpeg -y -loglevel error -i out/video.mp4 -i out/bed.wav $IN -filter_complex "${FX}${MIX}amix=inputs=$n:normalize=0[vo];[1:a]volume=0.85[bed];[vo][bed]amix=inputs=2:normalize=0,alimiter=limit=0.95[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -movflags +faststart -t $T out/speaks-sample.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 out/speaks-sample.mp4
