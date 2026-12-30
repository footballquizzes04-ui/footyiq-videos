#!/bin/bash
# Put a finished video online for Windsor/TikTok to fetch. Usage: bash upload.sh path/to/video.mp4
# Uses its OWN branch (keepitsorted-uploads) so it never touches the history channel's 'uploads' branch.
# The branch holds one file, latest.mp4, and is overwritten each time.
set -e
F=$(realpath "$1"); D=$(mktemp -d); cd $D
git init -q && git checkout -q -b keepitsorted-uploads && cp "$F" latest.mp4 && git add latest.mp4
git -c user.name="KeepItSortedGB bot" -c user.email="footballquizzes04@gmail.com" commit -qm "Next KeepItSortedGB upload"
git push -q -f https://github.com/footballquizzes04-ui/footyiq-videos HEAD:keepitsorted-uploads
U=https://raw.githubusercontent.com/footballquizzes04-ui/footyiq-videos/keepitsorted-uploads/latest.mp4
for i in 1 2 3 4 5 6 7 8 9; do S=$(curl -sIL "$U" | grep -i content-length | tail -1 | tr -dc 0-9); [ "$S" = "$(stat -c%s "$F")" ] && break; sleep 10; done
[ "$S" = "$(stat -c%s "$F")" ] || { echo "UPLOAD NOT LIVE YET"; exit 1; }
echo "URL: $U  size: $S"
