#!/bin/bash
# clip.sh <n> : composite one clip screen -> /tmp/s3/clips/<n>/clip.mp4
set -e; n=$1; J=/tmp/s3/clips.json
read src ss dur kind < <(python3 -c "import json;c=[c for c in json.load(open('$J')) if c['n']==$n][0];print(c['src'],c['ss'],c['dur'],c['kind'])")
caps=$(python3 -c "import json;c=[c for c in json.load(open('$J')) if c['n']==$n][0];print(len(c['caps']))")
D=/tmp/s3/clips/$n; inputs="-i $D/base.png"; for ((i=0;i<caps;i++)); do inputs="$inputs -i $D/cap$i.png"; done
if [ $kind = wide ]; then
 V="[0:v]fps=30,split[a][b];[a]scale=-2:1920,crop=1080:1920,boxblur=40:2,eq=brightness=-0.22[bg];[b]scale=1080:-2[fg];[bg][fg]overlay=0:600[v0]"
else
 V="[0:v]fps=30,scale=1080:-2,crop=1080:1920:0:0[v0]"
fi
F="$V;[v0][1:v]overlay=0:0[w0]"; last=w0
for ((i=0;i<caps;i++)); do
 read a e < <(python3 -c "import json;c=[c for c in json.load(open('$J')) if c['n']==$n][0];x=c['caps'][$i];print(x[0],x[1])")
 F="$F;[$last][$((i+2)):v]overlay=0:0:enable='between(t,$a,$e)'[w$((i+1))]"; last=w$((i+1))
done
ffmpeg -v error -y -ss $ss -t $dur -i "$src" $inputs -filter_complex "$F;[$last]format=yuv420p[vo];[0:a]aresample=48000,afade=t=in:d=0.08,afade=t=out:st=$(python3 -c "print($dur-0.15)"):d=0.15[ao]" -map "[vo]" -map "[ao]" -c:v libx264 -crf 18 -preset veryfast -c:a pcm_s16le -t $dur $D/clip.mov
