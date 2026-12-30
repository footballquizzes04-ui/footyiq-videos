#!/bin/bash
# Render a club video from a spec. Usage (from keepitsorted/): bash make.sh specs/X.json "out/Football Clubs N - A B C.mp4" [stills t1 t2 ...]
set -e; cd "$(dirname "$0")"
export SPEC="$1"; OUT="$2"; shift 2
python3 -c "import clubspec as c; [print(g['name'],len(g['data']),g['tiern'][0],'|',g['tiern'][-1]) for g in c.GAMES]"
if [ "$1" = stills ]; then shift; rm -f f_*.jpg; python3 render_clubs.py "$@" >/dev/null
  python3 -c "
import sys; from PIL import Image
ts=sys.argv[1:]; ims=[Image.open(f'f_{float(t):.1f}.jpg').resize((360,640)) for t in ts]
S=Image.new('RGB',(1080,640*((len(ims)+2)//3)))
for i,im in enumerate(ims): S.paste(im,((i%3)*360,(i//3)*640))
S.save('sheet.jpg',quality=85)" "$@"; echo "stills -> keepitsorted/sheet.jpg"; exit 0; fi
rm -f f_*.jpg; python3 render_clubs.py >/dev/null; python3 audio_climb.py >/dev/null
python3 - <<'P'
import wave,numpy as np
w=wave.open('a.wav'); n=w.getnframes(); sr=w.getframerate(); ch=w.getnchannels()
x=np.frombuffer(w.readframes(n),np.int16).reshape(-1,ch).astype(np.float32); w.close()
f=int(0.4*sr); x[-f:]*=np.linspace(1,0,f)[:,None]
o=wave.open('a.wav','wb'); o.setnchannels(ch); o.setsampwidth(2); o.setframerate(sr); o.writeframes(x.astype(np.int16).tobytes()); o.close()
P
mkdir -p "$(dirname "$OUT")"; ffmpeg -v error -y -i v.tmp.mp4 -i a.wav -c:v copy -c:a aac -b:a 192k -shortest "$OUT"
ffprobe -v error -show_entries stream=codec_type -show_entries format=duration -of csv=p=0 "$OUT"; rm -f v.tmp.mp4 a.wav timeline.json
