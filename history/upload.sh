#!/bin/bash
# Put a finished video online for Windsor to fetch. Usage (from history/): bash upload.sh job/out.mp4
# It replaces the single file on the 'uploads' branch (history is overwritten, so old videos don't pile up).
set -e
F=$(realpath "$1"); D=$(mktemp -d); cd $D
git init -q && git checkout -q -b uploads && cp "$F" video.mp4
git -c user.name="You Back Then bot" -c user.email="footballquizzes04@gmail.com" commit -q --allow-empty -m tmp && git add video.mp4 && git -c user.name="You Back Then bot" -c user.email="footballquizzes04@gmail.com" commit -qm "Next upload"
git push -q -f https://github.com/footballquizzes04-ui/footyiq-videos HEAD:uploads
U=https://raw.githubusercontent.com/footballquizzes04-ui/footyiq-videos/uploads/video.mp4
for i in 1 2 3 4 5 6; do S=$(curl -sIL "$U" | grep -i content-length | tail -1 | tr -dc 0-9); [ "$S" = "$(stat -c%s "$F")" ] && break; sleep 10; done
echo "URL: $U  size: $S"
