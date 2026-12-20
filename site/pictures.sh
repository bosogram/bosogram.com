#!/bin/bash
# Картинки для ссылок 1200x630 → static/share-en.png, share-ru.png. После этого снова build.py.
cd "$(dirname "$0")"; CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
for l in en ru; do ( P="$(mktemp -d)"; "$CH" --headless=new --user-data-dir="$P" --allow-file-access-from-files --hide-scrollbars --screenshot="$PWD/static/share-$l.png" --window-size=1200,630 "file://$PWD/share/$l.html" 2>/dev/null & C=$!; ( sleep 30; kill $C 2>/dev/null ) & wait $C ) & done; wait; ls -la static/share-*.png
