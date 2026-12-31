#!/usr/bin/env bash
# engine/drive.sh <mp4> <out.mp4> : version allégée (moins de 7 Mo, 2 passes H.264) pour le Drive :
# le connecteur Google Drive refuse les fichiers au-delà d'environ 7,5 Mo.
set -euo pipefail; IN=$(realpath "$1"); OUT=$(realpath "$2"); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$IN")
VB=$(python3 -c "print(int(6.9*8e6/$D/1000 - 96))"); T=$(mktemp -d)
ffmpeg -y -loglevel error -i "$IN" -c:v libx264 -preset medium -b:v ${VB}k -pass 1 -passlogfile "$T/p" -an -f null /dev/null
ffmpeg -y -loglevel error -i "$IN" -c:v libx264 -preset medium -b:v ${VB}k -pass 2 -passlogfile "$T/p" -pix_fmt yuv420p -c:a aac -b:a 96k -movflags +faststart "$OUT"
rm -rf "$T"; ls -l "$OUT"
