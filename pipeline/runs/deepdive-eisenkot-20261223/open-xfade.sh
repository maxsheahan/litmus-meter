#!/bin/bash
# Sound only: Trump's room tone runs 0.3 s past the cut and fades while the theme comes up, so the bed never jumps in. xfade <in> <out>
R=$(cd "$(dirname "$0")" && pwd)
ffmpeg -v error -y -i "$1" -ss 11.36 -t 3.45 -i "$R/cut30/src/wh-aid-720.mp4" -filter_complex \
"[1:a]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-16:TP=-2,aresample=48000,afade=t=out:st=3.1:d=0.35[c];[0:a]aresample=48000,volume='if(lt(t,3.1),0,if(lt(t,3.4),(t-3.1)/0.3,1))':eval=frame[b];[b][c]amix=inputs=2:duration=first:normalize=0[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$2"
