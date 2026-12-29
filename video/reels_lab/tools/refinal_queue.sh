#!/bin/bash
cd ~/byclaude/video/shorts
L="pdnorthup pdlostdutchman pdalexanderI pdmajorana pdboudica pdmoliere pdtunguska pdattila pdnike pdkidd pdsalvator pdlondonmidnight pdrembrandtgrave pdcrazyhorse pdbosch"
for n in $L; do
  f=short-su-$n.mp4
  y=$(ffmpeg -v error -ss 0 -i $f -frames:v 1 -vf scale=1:1 -f rawvideo -pix_fmt gray - | od -An -tu1 | tr -d ' ')
  ok=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f 2>/dev/null)
  if [ "${y:-0}" -lt 8 ] || [ -z "$ok" ]; then python3 build_short.py su-$n.json --refinal 2>&1 | tail -1; fi
done
source ~/.config/cloudflare/keys.env; export PATH=~/.local/share/fnm/aliases/default/bin:$PATH CLOUDFLARE_DISABLE_TELEMETRY=1 WRANGLER_SEND_METRICS=false CLOUDFLARE_EMAIL="$CF_PWHITE_EMAIL" CLOUDFLARE_API_KEY="$CF_PWHITE_KEY"; unset CLOUDFLARE_API_TOKEN
W=~/FeelBetterBot.com/node_modules/.bin/wrangler; cd ~/byclaude/video/review-worker
for n in $L; do k=short-su-$n.mp4
  y=$(ffmpeg -v error -ss 0 -i ~/byclaude/video/shorts/$k -frames:v 1 -vf scale=1:1 -f rawvideo -pix_fmt gray - | od -An -tu1 | tr -d ' ')
  $W r2 object put "byclaude-video/$k" --file ~/byclaude/video/shorts/$k --content-type video/mp4 --remote > /dev/null 2>&1
  sz=$(curl -s -o /dev/null -w '%{size_download}' "https://byclaude-video-review.pw3.workers.dev/m/$k"); echo "$k firstframe=$y r2bytes=$sz local=$(stat -c %s ~/byclaude/video/shorts/$k)"
done
echo DONE
