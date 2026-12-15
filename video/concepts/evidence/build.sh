#!/bin/bash
# build.sh: render in four parallel parts, make the bed, join -> out/evidence-sample.mp4
set -e; cd ~/byclaude/video/concepts/evidence; rm -f out/part_*.mp4
python3 sound.py &
nice python3 render.py 0 7.1 & nice python3 render.py 7.1 14.2 & nice python3 render.py 14.2 21.3 & nice python3 render.py 21.3 28.4 & wait
ls out/part_*.mp4 | sort | sed "s|^|file '$PWD/|; s|$|'|" > out/parts.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i out/parts.txt -i out/bed.wav -c:v copy -c:a aac -b:a 160k -movflags +faststart -shortest out/evidence-sample.mp4
ffprobe -v error -show_entries format=duration,size -of default=nw=1 out/evidence-sample.mp4
