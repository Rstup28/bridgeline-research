#!/bin/bash
D=/tmp/claude-0/s/290584658222/scratchpad/td0005
name=$1; url=$2
if [ "$3" != "noget" ]; then
code=$(curl --http1.1 -sSL -A "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 Chrome/120 Safari/537.36" --max-time 60 -o "$D/raw/$name.html" -w '%{http_code}' "$url")
else code=200; fi
sz=$(wc -c < "$D/raw/$name.html")
echo "$name $code $sz"
if [ "$code" = "200" ]; then
  { echo "URL: $url"; echo "RETRIEVED: 2026-12-13"; echo; python3 -I $D/bin/h2t.py "$D/raw/$name.html"; } > "$D/primary/$name.txt"
  wc -w "$D/primary/$name.txt"
else rm -f "$D/primary/$name.txt"; fi
