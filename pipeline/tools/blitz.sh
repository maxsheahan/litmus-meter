#!/usr/bin/env bash
# Blitz mode: several Shorts from ONE long video (a press briefing), each shipped the moment it is ready.
# Max's rule (2026-12-03): "A batch ships item by item": no piece waits for another; one download and one transcription
# are shared by every piece. Scoring, narration and the private upload stay the Producer's steps (producer.md, "Blitz mode").
#
#   blitz.sh prep   <official-url | local-file> <dir>       one download (or a link to a file), one 16 kHz wav, ONE whisper pass
#   blitz.sh cut    <dir> <slug> <start_s> <end_s>          clip.mp4 + clip.wav + clip-words.json sliced from the shared pass
#   blitz.sh piece  <dir> <slug> <spec.json> <people.json> "<venue>" "<date>" [dash_spec args]
#                                                           dash_build.sh (stills gate, render, full check) + 2.5 s opening card
#   blitz.sh eta    <pieces> <lanes> [source_min]           the critical path from measured step times; the 1.5x restructure rule
#   blitz.sh status <dir>                                   one line per piece: its last step, exit code and seconds
#
# Every step appends "time<TAB>slug<TAB>step<TAB>rc<TAB>seconds" to <dir>/STATUS.tsv: the per-piece status line the lead relays.
# Needs env.sh (setup.sh): ffmpeg, whisper-cli on PATH, $WHISPER_MODEL, $F, $NODE_PATH; yt-dlp only for a URL.
set -euo pipefail
X="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
now() { python3 -c 'import time;print(time.time())'; }
log() { printf '%s\t%s\t%s\t%s\t%.1f\n' "$(date +%H:%M:%S)" "$2" "$3" "$4" "$5" | tee -a "$1/STATUS.tsv"; }
timed() { local dir="$1" slug="$2" step="$3"; shift 3; local t0 rc; t0=$(now); set +e; "$@"; rc=$?; set -e
  log "$dir" "$slug" "$step" "$rc" "$(python3 -c "print($(now)-$t0)")"; return $rc; }

# Step seconds, each MEASURED (none estimated). Cloud: Producer full run 1 times.log (huang-scott-full1-20261204).
# Mac: blitz dry run 2026-12-08, two pieces in parallel (STATUS.tsv in the scratchpad REPORT). Re-measure after a real blitz.
STEP_S_SCORE=42       # cloud full run 1: score_start -> score_end (local meter through claude -p, 3 runs)
STEP_S_BUILD=225      # Mac dry run, slower of two parallel pieces: stills x4 69 s + render23 124 s + full check 30 s (the other: 150 s)
STEP_S_VO=54          # cloud full run 1: ElevenLabs lines 7 s + mix 47 s
PREP_S_PER_SOURCE_MIN=0.8   # Mac dry run: one whisper pass over 207.4 min of hearing took 164.7 s (+6.8 s wav); cloud CPU not measured
STEP_S_PACKAGE=18     # cloud full run 1: verify 13 s + private upload 5 s (writing the package text is the agent's own time, not measured)

cmd="${1:-}"; shift || true
case "$cmd" in
prep)
  SRC="$1"; D="$2"; mkdir -p "$D"
  if [ -f "$SRC" ]; then timed "$D" source fetch ln -sf "$(cd "$(dirname "$SRC")" && pwd)/$(basename "$SRC")" "$D/source.mp4"
  else timed "$D" source fetch yt-dlp -q -f "bv*[height<=720]+ba/b[height<=720]" --merge-output-format mp4 -o "$D/source.mp4" "$SRC"; fi
  timed "$D" source wav ffmpeg -v error -y -i "$D/source.mp4" -vn -ac 1 -ar 16000 "$D/source.wav"
  timed "$D" source transcribe sh -c 'whisper-cli -m "$1" -f "$2/source.wav" -ml 1 -sow -np -oj -of "$2/source-words" >/dev/null 2>"$2/whisper.log"' _ "${WHISPER_MODEL:?source env.sh}" "$D"
  python3 - "$D" <<'PY'
import json, sys
d = json.load(open(sys.argv[1] + "/source-words.json"))
segs = [s for s in d["transcription"] if s.get("text", "").strip()]
print(f"shared transcript: {len(segs)} words, last at {segs[-1]['offsets']['to']/1000:.1f} s" if segs else "shared transcript: EMPTY")
PY
  ;;
cut)
  D="$1"; S="$2"; A="$3"; B="$4"; P="$D/$S"; mkdir -p "$P"
  LEN=$(python3 -c "print(round($B-$A,3))")
  timed "$D" "$S" cut ffmpeg -v error -y -ss "$A" -i "$D/source.mp4" -t "$LEN" -c:v libx264 -preset veryfast -crf 16 -c:a aac -b:a 192k "$P/clip.mp4"
  timed "$D" "$S" clipwav ffmpeg -v error -y -i "$P/clip.mp4" -ac 1 -ar 16000 "$P/clip.wav"
  timed "$D" "$S" words python3 - "$D/source-words.json" "$P/clip-words.json" "$A" "$B" <<'PY'
import json, sys
src, out, a, b = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
d = json.load(open(src)); keep = []
for s in d["transcription"]:
    f, t = s["offsets"]["from"] / 1000, s["offsets"]["to"] / 1000
    if f >= a - 0.05 and t <= b + 0.05 and s.get("text", "").strip():
        s = dict(s, offsets={"from": round((f - a) * 1000), "to": round((t - a) * 1000)})
        keep.append(s)
d["transcription"] = keep; d.setdefault("params", {})["sliced_from"] = f"{src} {a}-{b} s (blitz: one shared whisper pass)"
json.dump(d, open(out, "w"), indent=1)
print(f"{out}: {len(keep)} words")
PY
  echo "$A $B" > "$P/window.txt"
  ;;
piece)
  D="$1"; S="$2"; SPEC="$3"; PEOPLE="$4"; VENUE="$5"; DATE="$6"; shift 6; P="$D/$S"
  timed "$D" "$S" dash sh -c 'log=$1; shift; bash "$@" > "$log" 2>&1' _ "$P/dash.log" "$X/dash_build.sh" "$SPEC" "$PEOPLE" "$P/clip-words.json" "$VENUE" "$DATE" "$P/dash" "$@"
  if [ -f "$P/open.png" ]; then
    timed "$D" "$S" card ffmpeg -v error -y -loop 1 -framerate 30 -t 2.5 -i "$P/open.png" -f lavfi -t 2.5 -i anullsrc=r=48000:cl=stereo -i "$P/dash/dash-voice.mp4" \
      -filter_complex "[0:v]scale=1080:1920,format=yuv420p,setsar=1[c];[2:v]setsar=1[m];[c][1:a][m][2:a]concat=n=2:v=1:a=1[v][a]" \
      -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 18 -pix_fmt yuv420p -r 30 -c:a aac -b:a 160k "$P/card-voice.mp4"
  else log "$D" "$S" card 1 0; echo "$S: no open.png (open_card.mjs first)" >&2; fi
  ;;
eta)
  N="$1"; L="$2"; M="${3:-0}"
  python3 - "$N" "$L" "$STEP_S_SCORE" "$STEP_S_BUILD" "$STEP_S_VO" "$STEP_S_PACKAGE" "$M" "$PREP_S_PER_SOURCE_MIN" <<'PY'
import math, sys
n, lanes, score, build, vo, pkg = map(int, sys.argv[1:7]); mins, per = float(sys.argv[7]), float(sys.argv[8])
prep = round(mins * per)
one = score + build + vo + pkg
waves = math.ceil(n / lanes)
total = waves * one
if prep:
    print(f"shared prep (once, before any piece): transcribe {mins:.0f} min of source at {per} s/min = {prep} s")
print(f"one piece: score {score} + build {build} + narration/mix {vo} + package/upload {pkg} = {one} s ({one/60:.1f} min)")
print(f"{n} pieces on {lanes} lanes: {waves} wave(s), first piece ready at {(prep+one)/60:.1f} min, last at {(prep+total)/60:.1f} min")
if total > 1.5 * one:
    print(f"RESTRUCTURE: {total/one:.1f}x one piece (> 1.5x). Add lanes (each lane = one subagent; the render is the CPU-bound step) "
          f"or ship the first {lanes} and start the rest as they free up, and say so before starting.")
else:
    print(f"OK: {total/one:.1f}x one piece (<= 1.5x)")
PY
  ;;
status)
  D="$1"; [ -f "$D/STATUS.tsv" ] || { echo "no STATUS.tsv in $D"; exit 1; }
  awk -F'\t' '{last[$2]=$0} END {for (s in last) print last[s]}' "$D/STATUS.tsv" | sort
  ;;
*) sed -n '2,15p' "$0"; exit 2 ;;
esac
