#!/usr/bin/env bash
# ./build.sh [作業フォルダ]
set -euo pipefail
cd "$(dirname "$0")"; T=${1:-$(mktemp -d)}
python3 audio.py "$T/audio.wav"
node render.mjs --out "$T/frames" --n 16 --workers 3
ffmpeg -y -loglevel error -framerate 60 -i "$T/frames/f%04d.png" -i "$T/audio.wav" \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset slow -crf 17 -maxrate 24M -bufsize 48M -profile:v high \
  -color_primaries bt709 -color_trc bt709 -colorspace bt709 -c:a aac -b:a 256k -t 15 -movflags +faststart onetake.mp4
