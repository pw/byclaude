#!/bin/bash
# ro_build.sh name... : build su films (no image gen), log to reels_lab/build-su-<name>.log, then upload to R2
export PATH=~/.local/share/fnm/aliases/default/bin:$PATH; source ~/.config/api-keys/keys.env
cd ~/byclaude/video/shorts
for n in "$@"; do python3 build_short.py su-$n.json > ../reels_lab/build-su-$n.log 2>&1; echo "$n rc=$? $(tail -1 ../reels_lab/build-su-$n.log)"; done
source ~/.config/cloudflare/keys.env; export CLOUDFLARE_DISABLE_TELEMETRY=1 WRANGLER_SEND_METRICS=false CLOUDFLARE_EMAIL="$CF_PWHITE_EMAIL" CLOUDFLARE_API_KEY="$CF_PWHITE_KEY"; unset CLOUDFLARE_API_TOKEN
W=~/FeelBetterBot.com/node_modules/.bin/wrangler; cd ~/byclaude/video/review-worker
for n in "$@"; do k=short-su-$n.mp4; [ -f ~/byclaude/video/shorts/$k ] || continue
  $W r2 object put "byclaude-video/$k" --file ~/byclaude/video/shorts/$k --content-type video/mp4 --remote > /dev/null 2>&1
  echo "$k r2=$(curl -s -o /dev/null -w '%{size_download}' https://byclaude-video-review.pw3.workers.dev/m/$k) local=$(stat -c %s ~/byclaude/video/shorts/$k)"; done
echo DONE
