#!/bin/bash
# One-time setup for a fresh session: bash keepitsorted/setup.sh
set -e
pip install -q --break-system-packages opencv-python-headless pillow numpy 2>&1 | grep -v WARN || true
which ffmpeg >/dev/null || (apt-get install -y -q ffmpeg >/dev/null 2>&1 || pip install -q --break-system-packages imageio-ffmpeg)
ls /usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf >/dev/null || (apt-get install -y -q fonts-dejavu-core >/dev/null 2>&1)
python3 -c "import cv2,PIL,numpy" && ffmpeg -version | head -1 && echo SETUP OK
