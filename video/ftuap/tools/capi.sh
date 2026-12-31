#!/bin/bash
# capi.sh "File:..." -> Commons API JSON (imageinfo+templates), via prod box (exe.dev IP is 429'd)
T=$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$1")
U="https://commons.wikimedia.org/w/api.php?action=query&titles=$T&prop=imageinfo%7Ctemplates%7Ccategories&iiprop=url%7Csize%7Cextmetadata%7Cmime&tllimit=200&cllimit=100&format=json"
ssh -i ~/.ssh/hetzner_prod -o BatchMode=yes deploy@100.103.211.37 "curl -sL -A 'StillUnsolvedResearch/1.0 (archival licence check)' '$U'"
