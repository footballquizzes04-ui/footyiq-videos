#!/bin/bash
# Put a finished file online for Windsor to fetch. Usage (from history/): bash upload.sh job/out.mp4
# or for a thumbnail: bash upload.sh job/thumb.jpg thumb.jpg  (only after the video upload has finished: this replaces it)
# It replaces the single file on the 'uploads' branch (history is overwritten, so old videos don't pile up).
set -e
F=$(realpath "$1"); D=$(mktemp -d); cd $D
git init -q && git checkout -q -b uploads && N=${2:-video.mp4}; cp "$F" "$N"
git -c user.name="You Back Then bot" -c user.email="footballquizzes04@gmail.com" commit -q --allow-empty -m tmp && git add "$N" && git -c user.name="You Back Then bot" -c user.email="footballquizzes04@gmail.com" commit -qm "Next upload"
git push -q -f https://github.com/footballquizzes04-ui/footyiq-videos HEAD:uploads
U=https://raw.githubusercontent.com/footballquizzes04-ui/footyiq-videos/uploads/$N
for i in 1 2 3 4 5 6; do S=$(curl -sIL "$U" | grep -i content-length | tail -1 | tr -dc 0-9); [ "$S" = "$(stat -c%s "$F")" ] && break; sleep 10; done
echo "URL: $U  size: $S"
