#!/bin/bash
# Все размеры: icon/Bosogram.icns, icon/png/*.png, AppIcon.appiconset для Xcode. Прозрачный фон рисует Chrome, уменьшает sips.
cd "$(dirname "$0")/icon" || exit 1; mkdir -p png Bosogram.iconset AppIcon.appiconset
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
one() { P="$(mktemp -d)"; echo "<style>*{margin:0}</style><img src=$1.svg width=1024 style=display:block>" > "$1.html"; "$CH" --headless=new --user-data-dir="$P" --default-background-color=00000000 --hide-scrollbars --screenshot="$1.png" --window-size=1024,1024 "file://$PWD/$1.html" 2>/dev/null & C=$!; ( sleep 30; kill $C 2>/dev/null ) & wait $C; rm -f "$1.html"; }
one cat & A=$!; one small & B=$!; wait $A $B
for s in 16 32 64 128 256 512 1024; do src=cat; [ $s -le 32 ] && src=small; sips -s format png -z $s $s $src.png --out png/$s.png > /dev/null; done
i=Bosogram.iconset; cp png/16.png $i/icon_16x16.png; cp png/32.png $i/icon_16x16@2x.png; cp png/32.png $i/icon_32x32.png; cp png/64.png $i/icon_32x32@2x.png
for s in 128 256 512; do cp png/$s.png $i/icon_${s}x$s.png; cp png/$((s*2)).png $i/icon_${s}x$s@2x.png; done
iconutil -c icns $i -o Bosogram.icns; cp $i/*.png AppIcon.appiconset/
python3 - <<'P'
import json
im=[{"idiom":"mac","size":f"{s}x{s}","scale":f"{k}x","filename":f"icon_{s}x{s}{'@2x' if k==2 else ''}.png"} for s in (16,32,128,256,512) for k in (1,2)]
json.dump({"images":im,"info":{"version":1,"author":"xcode"}},open("AppIcon.appiconset/Contents.json","w"),indent=1)
P
sips -g pixelWidth -g hasAlpha png/1024.png png/16.png | grep -v png; ls -la Bosogram.icns
