#!/bin/bash
# Картинки для ссылок 1200x630 → static/share-код.png, по четыре сразу. После этого снова build.py.
cd "$(dirname "$0")"; CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
n=0; for f in share/*.html; do l="$(basename "$f" .html)"; n=$((n+1)); ( P="$(mktemp -d)"; "$CH" --headless=new --user-data-dir="$P" --allow-file-access-from-files --hide-scrollbars --screenshot="$PWD/static/share-$l.png" --window-size=1200,630 "file://$PWD/share/$l.html" 2>/dev/null & C=$!; ( sleep 30; kill $C 2>/dev/null ) & wait $C ) & [ $((n % 4)) -eq 0 ] && wait; done; wait; ls -la static/share-*.png
