#!/bin/bash
# Build the video in job/: needs job/script.txt, job/short.py (pictures) and job/sound.py (music + effects).
# Usage (from history/):  bash render.sh [width height]   default 1080 1920 (Short). Long video: bash render.sh 1920 1080
set -e
cd "$(dirname "$0")"
export PYTHONPATH=tools:job:examples TIMING=job/t.json
python3 tools/voice.py
F=$(python3 -c "import json;print(round(json.load(open('job/t.json'))['T']*30))"); M=$((F/2))
python3 job/short.py job/a.mp4 0 $M & P1=$!
python3 job/short.py job/b.mp4 $M $F & P2=$!
python3 job/sound.py
wait $P1; wait $P2
printf "file a.mp4\nfile b.mp4\n" > job/l
ffmpeg -y -loglevel error -f concat -i job/l -i job/final.wav -map 0:v -map 1:a -c:v libx264 -crf 23 -maxrate 6M -bufsize 12M -preset veryfast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart job/out.mp4
ffprobe -v error -show_entries format=duration,size -of csv job/out.mp4
ffmpeg -hide_banner -i job/out.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "I:|Peak:" | tail -2
ffmpeg -y -loglevel error -i job/out.mp4 -vf "fps=1/3,scale=240:-1,tile=8x3" -frames:v 1 job/check.jpg
echo RENDER OK
