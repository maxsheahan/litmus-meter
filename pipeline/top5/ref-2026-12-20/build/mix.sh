#!/bin/bash
set -e; cd /tmp/s3
T=$(python3 -c "import json;print(json.load(open('timeline.json'))['T'])"); B=$(python3 -c "import json;print(json.load(open('timeline.json'))['bed_at'])")
BL=$(python3 -c "print($T-$B)"); FO=$(python3 -c "print($T-$B-1.6)")
ffmpeg -v error -y -i /tmp/lf/bed.wav -i dialog.wav -filter_complex "[0:a]atrim=0:$BL,loudnorm=I=-21:TP=-3,aresample=48000,afade=t=out:st=$FO:d=1.6,adelay=$(python3 -c "print(int($B*1000))"):all=1,apad,atrim=duration=$T[bed];[1:a]asplit[k][d];[bed][k]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=350[bd];[bd][d]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]" -map "[o]" -c:a pcm_s16le mix.wav
ffmpeg -v error -y -i video.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest final.mp4
ffmpeg -v error -y -i final.mp4 -vf scale=720:1280 -c:v libx264 -crf 23 -preset veryfast -c:a copy final-720.mp4
ffmpeg -i final.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -A12 Summary | grep -E 'I:|Peak:'
