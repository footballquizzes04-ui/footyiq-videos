#!/bin/bash
# One-time setup for a fresh session. Run from the history/ folder: bash setup.sh
set -e
cd "$(dirname "$0")"
pip install -q --break-system-packages kokoro-onnx soundfile cairocffi opencv-python-headless fonttools brotli contourpy scipy 2>&1 | grep -v WARN || true
mkdir -p ~/kokoro ~/.fonts job
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
[ -s ~/kokoro/kokoro-v1.0.onnx ] || curl -sSL -o ~/kokoro/kokoro-v1.0.onnx $B/kokoro-v1.0.onnx
[ -s ~/kokoro/voices-v1.0.bin ] || curl -sSL -o ~/kokoro/voices-v1.0.bin $B/voices-v1.0.bin
if [ ! -s tools/c.json ] || ! fc-list | grep -qi "special elite"; then
  T=$(mktemp -d); (cd $T && npm init -y >/dev/null && npm i -s world-atlas topojson-client @fontsource/special-elite @fontsource/barlow-condensed @fontsource/homemade-apple >/dev/null 2>&1)
  node -e "const t=require('$T/node_modules/topojson-client'),w=require('$T/node_modules/world-atlas/countries-10m.json');require('fs').writeFileSync('tools/c.json',JSON.stringify(t.feature(w,w.objects.countries).features.map(x=>({n:x.properties.name,g:x.geometry}))))"
  python3 - "$T" <<'P'
import sys;from fontTools.ttLib import TTFont
T=sys.argv[1]
for a,b in(('special-elite/files/special-elite-latin-400-normal','se'),('barlow-condensed/files/barlow-condensed-latin-600-normal','bc'),('homemade-apple/files/homemade-apple-latin-400-normal','ha')):
    f=TTFont(f'{T}/node_modules/@fontsource/{a}.woff2');f.flavor=None;f.save(f'/root/.fonts/{b}.ttf')
P
  fc-cache -f >/dev/null
fi
python3 -c "import kokoro_onnx,cairocffi,cv2,contourpy" && fc-list | grep -ciE "special elite|barlow|homemade" && ls -la ~/kokoro tools/c.json && echo SETUP OK
