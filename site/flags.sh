#!/bin/bash
# Флаги языков одной картинкой: flags/код.svg → static/flags.png, столбик по 24x18 точек с тройным запасом, порядок как в LANGS. После этого снова build.py.
set -e; cd "$(dirname "$0")"; T="$(mktemp -d)"
python3 - > "$T/flags.html" <<'E'
from text import LANGS
import pathlib
print("<body style='margin:0;display:grid;justify-items:center'>" + "".join(f"<img style='display:block;width:72px;height:54px' src='file://{pathlib.Path('flags').resolve()}/{c}.svg'>" for c in LANGS))
E
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --user-data-dir="$T/p" --allow-file-access-from-files --hide-scrollbars --screenshot="$T/flags.png" --window-size=600,1080 "file://$T/flags.html" 2>/dev/null
sips -s format png --cropToHeightWidth 1080 72 "$T/flags.png" --out static/flags.png >/dev/null; sips -g pixelWidth -g pixelHeight static/flags.png; ls -l static/flags.png
