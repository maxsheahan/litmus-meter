#!/bin/sh
# Mix for a kind C compilation (compile_spec.py): no narrator (Max 2026-12-07, "No narrator for countdowns"), so this is
# mix-throughout.sh without the narration and without the variant: ONE bed under the whole video, from the opening card
# through every segment and verdict card to the end card ("shorts need music for their entirety"), ducked lightly under the
# tape (threshold 0.1, ratio 2, as mix-throughout.sh measured on 2026-12-04), and fading out only over the LAST 0.8 s so a
# beat or two of music plays on the end card (Max 2026-12-08). A final limiter keeps true peak under -1 dBTP.
# Gate, printed as one JSON line: the music on the end card (end card start + 0.2 s to file end - 0.9 s) is above -40 dBFS.
# usage: mix-compilation.sh <in.mp4> <out.mp4> <endcard_s> <total_s> <bed.mp3> <bed_lufs>     exit 0 PASS, 1 FAIL
set -e
IN=$1 OUT=$2 EC=$3 T=$4 BEDF=$5 BED=$6
[ -n "$BED" ] || { echo "usage: mix-compilation.sh <in.mp4> <out.mp4> <endcard_s> <total_s> <bed.mp3> <bed_lufs>" >&2; exit 2; }
FADE=$(python3 -c "print(round($T-0.8,3))")
ffmpeg -v error -y -i "$IN" -stream_loop -1 -i "$BEDF" -filter_complex "
[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[voice][vkey];
[1:a]atrim=0:$T,asetpts=N/SR/TB,loudnorm=I=$BED:TP=-9:LRA=7,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.6,afade=t=out:st=$FADE:d=0.8,apad=whole_dur=$T[bed0];
[bed0][vkey]sidechaincompress=threshold=0.1:ratio=2:attack=30:release=500:makeup=1[bed];
[voice][bed]amix=inputs=2:normalize=0:duration=first,volume=${GAIN:-0}dB,alimiter=limit=0.83:level=0[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -movflags +faststart "$OUT"
A=$(python3 -c "print(round($EC+0.2,3))"); B=$(python3 -c "print(round($T-0.9,3))")
RMS=$(ffmpeg -v info -ss "$A" -to "$B" -i "$OUT" -vn -af astats=measure_overall=RMS_level:measure_perchannel=none -f null - 2>&1 | grep -o 'RMS level dB: [-0-9.inf]*' | tail -1 | awk '{print $4}')
python3 - "$RMS" "$A" "$B" <<'PY'
import json, sys
rms, a, b = sys.argv[1:4]
v = float("-inf") if rms in ("", "-inf") else float(rms)
ok = v > -40.0
print(json.dumps({"end_card_music": "PASS" if ok else "FAIL", "rms_dbfs": None if v == float("-inf") else v, "window": [float(a), float(b)], "min_rms_dbfs": -40.0}))
sys.exit(0 if ok else 1)
PY
