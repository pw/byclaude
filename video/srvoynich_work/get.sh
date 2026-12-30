#!/bin/bash
for i in 1 2 3 4 5; do
ssh -i ~/.ssh/hetzner_prod deploy@100.103.211.37 "curl -sL -A 'ArchiveImageLookup/1.0 (low-volume licence checks)' '$1'" > "$2"
if file "$2" | grep -qE 'image|PDF'; then file "$2"; exit 0; fi; sleep 20; done; file "$2"; exit 2
