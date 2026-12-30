#!/bin/bash
for i in 1 2 3 4 5 6; do
 r=$(ssh -i ~/.ssh/hetzner_prod -o ConnectTimeout=10 deploy@100.103.211.37 "curl -sL -A 'ArchiveImageLookup/1.0 (low-volume licence checks)' 'https://commons.wikimedia.org/w/api.php?$1&format=json'")
 if [[ "$r" == \{* ]] && ! echo "$r" | grep -q 'too-busy'; then echo "$r"; exit 0; fi
 sleep 20
done
echo "$r" >&2; exit 2
