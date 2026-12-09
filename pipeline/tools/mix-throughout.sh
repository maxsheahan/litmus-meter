#!/bin/sh
# Warren Short mix (Max 2026-12-03 via lead: "and music throughout"): huang/mix-music-voice.sh, except the Straight bed runs under the
# WHOLE Short, from the opening card through the hearing to the card, sidechain-ducked by the hearing audio the way ad/mix.py ducks
# music under voice (threshold 0.015, ratio 10, attack 30, release 500). The variant still takes over at the card, ducked under the
# narration as before. Bed ducking under the HEARING is light (threshold 0.1, ratio 2; measured 2026-12-04 on the Huang/Scott
# full run: 0.015/10 pulled a -32.3 LUFS bed to -42.9, ~28 LU under the voice and inaudible; 0.1/2 leaves -34.6, ~20 under).
# Max: "shorts need music for their entirety". End tail (Max 2026-12-08): "a beat or two of music after the litmustimes.com on that
# end card": the variant fades out over the LAST 0.8 s only, so it is heard after the last narration line; gate: end_tail.py. A final limiter keeps true peak under -1 dBTP (the plain v1 mix measured -0.8).
# usage: mix-throughout.sh <in.mp4> <out.mp4> <close_s> <total_s> <straight.mp3> <variant.mp3> <vo-dir> "<starts>" <bed_lufs> [stems-dir]
set -e
IN=$1 OUT=$2 C=$3 T=$4 S=$5 V=$6 VO=$7 STARTS=$8 BED=$9 STEMS=${10}
calc() { python3 -c "print(round($1,3))"; }
XF=1.2
BED_END=$(calc "$C+$XF"); BED_FADE=$(calc "$C-0.2"); VLEN=$(calc "$T-$C+0.2"); VFADE=$(calc "$T-$C-0.6"); VDELAY=$(python3 -c "print(int(($C-0.2)*1000))")
INS=""; F=""; MIXIN=""; i=0
for st in $STARTS; do i=$((i+1)); INS="$INS -i $VO/0$i.wav"; n=$((i+2)); F="$F[$n:a]aresample=48000,aformat=channel_layouts=mono,adelay=$(python3 -c "print(int($st*1000))"):all=1[n$i];"; MIXIN="$MIXIN[n$i]"; done
GRAPH="
$F
${MIXIN}amix=inputs=$i:normalize=0:duration=longest,apad=whole_dur=$T,atrim=0:$T,loudnorm=I=-15:TP=-1.5:LRA=9,aresample=48000,aformat=channel_layouts=stereo,asplit=2[nar][key];
[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[voice][vkey];
[1:a]atrim=0:$BED_END,asetpts=N/SR/TB,loudnorm=I=$BED:TP=-9:LRA=7,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.6,afade=t=out:st=$BED_FADE:d=$XF,apad=whole_dur=$T[bed0];
[bed0][vkey]sidechaincompress=threshold=0.1:ratio=2:attack=30:release=500:makeup=1[bed];
[2:a]atrim=0:$VLEN,asetpts=N/SR/TB,loudnorm=I=-17:TP=-2:LRA=7,aresample=48000,afade=t=in:d=$XF,afade=t=out:st=$VFADE:d=0.8,adelay=$VDELAY:all=1,aformat=channel_layouts=stereo,apad=whole_dur=$T[var0];
[var0][key]sidechaincompress=threshold=0.015:ratio=10:attack=30:release=500:makeup=1[var]"
if [ -n "$STEMS" ]; then
  ffmpeg -v error -y -i "$IN" -i "$S" -i "$V" $INS -filter_complex "$GRAPH;[voice]anull[vo];[bed]anull[bd];[var]anullsink;[nar]anullsink" -map "[vo]" "$STEMS/voice.wav" -map "[bd]" "$STEMS/bed.wav"
  exit 0
fi
ffmpeg -v error -y -i "$IN" -i "$S" -i "$V" $INS -filter_complex "$GRAPH;
[voice][bed][var][nar]amix=inputs=4:normalize=0:duration=first,volume=${GAIN:-0}dB,alimiter=limit=0.83:level=0[a]" -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 160k -movflags +faststart "$OUT"
