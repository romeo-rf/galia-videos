#!/usr/bin/env bash
# engine/run.sh episodes/<id> [check|full]
#   check : build + 8 key stills (fast, to review before the full render)
#   full  : build + every frame in 2 parallel jobs + final mp4
set -euo pipefail
EP=${1%/}; MODE=${2:-full}; ROOT=$(cd "$(dirname "$0")/.." && pwd); cd "$ROOT"
export PLAYWRIGHT=${PLAYWRIGHT:-/opt/npm-tools/node_modules/playwright}
export CHROME=${CHROME:-/usr/bin/google-chrome}
python3 engine/build.py "$EP"
pgrep -f "http.server 8123" >/dev/null || (cd engine/web && nohup python3 -m http.server 8123 >/tmp/galia-http.log 2>&1 &); sleep 1
N=$(python3 -c "import json;print(json.load(open('$EP/out/timeline.json'))['frames'])")
if [ "$MODE" = check ]; then
  python3 - "$EP" <<'PY'
import json,sys;ep=sys.argv[1];F=json.load(open(f'{ep}/out/frames.json'));n=len(F)
idx=sorted({int(n*k/9) for k in range(1,9)});json.dump([F[i] for i in idx],open(f'{ep}/out/keys.json','w'));print(idx)
PY
  node engine/render.js "$EP/out/keys.json" "$EP/out/keys" 0 99
  ffmpeg -y -loglevel error -pattern_type glob -i "$EP/out/keys/f*.jpg" -vf "scale=270:-1,tile=8x1" "$EP/out/keys_sheet.jpg"
  echo "sheet: $EP/out/keys_sheet.jpg"; exit 0
fi
rm -rf "$EP/out/frames"; H=$((N/2))
node engine/render.js "$EP/out/frames.json" "$EP/out/frames" 0 $H & node engine/render.js "$EP/out/frames.json" "$EP/out/frames" $H $N & wait
NAME=$(basename "$EP")
ffmpeg -y -loglevel error -framerate 30 -i "$EP/out/frames/f%05d.jpg" -i "$EP/out/mix.wav" -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p \
  -af "loudnorm=I=-15:TP=-1.5" -c:a aac -b:a 160k -shortest -movflags +faststart "$EP/out/tmp.mp4"
mv "$EP/out/tmp.mp4" "$EP/out/$NAME.mp4"; echo "video: $EP/out/$NAME.mp4"
