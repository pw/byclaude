#!/bin/bash
# filmsheet.sh <name> [outdir]: 7 frames of short-su-<name>.mp4 side by side (for looking before upload)
n=$1; out=${2:-/tmp}; f=~/byclaude/video/shorts/short-su-$n.mp4
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
fr=$(python3 -c "d=$d;print(' '.join(str(round(d*k/7+d/14,2)) for k in range(7)))")
i=0; for t in $fr; do ffmpeg -v error -y -ss $t -i "$f" -frames:v 1 -vf scale=270:-1 /tmp/fs_${n}_${i}.png; i=$((i+1)); done
ffmpeg -v error -y $(for k in 0 1 2 3 4 5 6; do echo -i /tmp/fs_${n}_${k}.png; done) -filter_complex hstack=inputs=7 "$out/sheet-$n.png"
echo "$out/sheet-$n.png"
