#!/bin/bash
UA='Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36'
curl -sL -A "$UA" -o "$2" "$1"
if ! file "$2" | grep -qE 'image|PNG|JPEG'; then
  for i in 1 2 3; do
    ssh -i /home/exedev/.ssh/hetzner_prod -o ConnectTimeout=10 deploy@100.103.211.37 "curl -sL -A 'Mozilla/5.0 (X11; Linux x86_64) Chrome/120' '$1'" > "$2"
    file "$2" | grep -qE 'image|PNG|JPEG' && break; sleep 8
  done
fi
file "$2" | cut -c1-100
