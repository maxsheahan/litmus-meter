#!/bin/bash
# Run ONLY on Max's word. Uploads the approved v4 cut UNLISTED with the approved thumbnail, then reads the thumbnail back.
set -e
cd ~/run/k
A=/mnt/project-files/kiss-the-ring/thumb-v3.jpg
[ "$(sha256sum < out/thumb.jpg)" = "$(sha256sum < $A)" ] || { echo "thumbnail differs from the approved page copy"; exit 1; }
X=/home/user/litmus-meter/pipeline/tools
LITMUS_UPLOAD_PRIVACY=unlisted python3 $X/upload_youtube.py out/final.mp4 package.json out/thumb.jpg | tee stage/upload.json
VID=$(python3 -c "import json;print(json.load(open('stage/upload.json'))['video_id'])")
sleep 30
python3 $X/set_thumbnail.py $VID out/thumb.jpg | tee stage/thumb-set.json
python3 stage/readback.py $VID $A | tee stage/readback.json
