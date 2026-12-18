#!/bin/bash
# build.sh: render in four parallel parts, make the bed, join -> out/evidence-cooper.mp4
set -e; cd ~/byclaude/video/concepts/evidence-cooper; rm -f out/part_*.mp4
python3 sound.py &
E=$(python3 -c "from timing import END; print(END)")
for k in 0 1 2 3; do a=$(python3 -c "print(round($E*$k/4,2))"); b=$(python3 -c "print(round($E*($k+1)/4,2))"); nice python3 render.py $a $b & done; wait
ls out/part_*.mp4 | sort | sed "s|^|file '$PWD/|; s|$|'|" > out/parts.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/parts.txt -i out/bed.wav -c:v copy -c:a aac -b:a 160k -movflags +faststart -shortest out/evidence-cooper.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 out/evidence-cooper.mp4
