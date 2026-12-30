#!/bin/bash
for c in "$@"; do echo "### $c"; ./capi.sh "action=query&list=categorymembers&cmtitle=Category:$(python3 -c "import urllib.parse,sys;print(urllib.parse.quote(sys.argv[1]))" "$c")&cmlimit=500&cmtype=file|subcat" | python3 -c "import json,sys;d=json.load(sys.stdin);ms=d['query']['categorymembers'];print(len(ms));[print(' ',m['title']) for m in ms]"; done
