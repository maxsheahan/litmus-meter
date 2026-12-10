#!/usr/bin/env bash
# One exchange on the NEW dashboard (template-meter64), from a Producer spec to a checked voice render.
# usage: dash_build.sh <spec-vN.json> <people.json> <words.json> "<venue>" "<date>" <outdir> [--notes notes.json] [--page2-at s]
# Needs (setup.sh + env.sh): node + Playwright on NODE_PATH, $F fonts, whisper-cli on PATH, $WHISPER_MODEL, ffmpeg.
# Steps, each timed into <outdir>/STEPS.tsv: convert, stills check, then up to 3 rounds of fix marks + stills check (GATE), render, full check.
# The spec's voice.file must sit beside the spec (spec dir). Nothing here is scored or uploaded.
set -euo pipefail
X="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"; R="$(cd "$X/../.." && pwd)"
SPEC="$1"; PEOPLE="$2"; WORDS="$3"; VENUE="$4"; DATE="$5"; OUT="$6"; shift 6
SD="$(cd "$(dirname "$SPEC")" && pwd)"
mkdir -p "$OUT"; rm -rf "$OUT"/stills-* "$OUT"/full-check; LOG="$OUT/STEPS.tsv"; : > "$LOG"
TEMPLATE="${TEMPLATE:-template-meter65.html}"   # 65 = 64 + mixed-call needle rest + one-row card lines over 7 rows (2026-12-08)
CHECK=(python3 "$X/short_check/check_short.py" "$SD" --template "$R/scripts/shorts/$TEMPLATE" --fonts "${F:?source env.sh}" --whisper-model "${WHISPER_MODEL:?}" --node-path "${NODE_PATH:?}")
step() { local name="$1"; shift; local t0; t0=$(python3 -c 'import time;print(time.time())'); set +e; "$@"; local rc=$?; set -e
  local t1; t1=$(python3 -c 'import time;print(time.time())')
  printf '%s\t%s\t%.1f\n' "$name" "$rc" "$(python3 -c "print($t1-$t0)")" | tee -a "$LOG"; return $rc; }
VOICE="$SD/$(python3 -c "import json,sys;print(json.load(open(sys.argv[1]))['voice']['file'])" "$SPEC")"
B="$SD/$(basename "$SPEC" .json)-dash"
step convert python3 "$X/dash_spec.py" "$SPEC" "$PEOPLE" "$B-0.json" --words "$WORDS" --venue "$VENUE" --date "$DATE" --template "$TEMPLATE" "$@"
step stills-1 "${CHECK[@]}" --stills --spec "$B-0.json" --source-audio "$VOICE" --out "$OUT/stills-1" > "$OUT/stills-1.log" 2>&1 || true
# Up to FIX_PASSES rounds of measure-then-move (the countdown's gate_d loop), stopping once items 5 and 6 are clean.
FIX_PASSES=${FIX_PASSES:-3}; k=1
# fails <check dir> <mode: only|except> <items...>: the FAIL item numbers, only these or all but these
fails() { python3 -c "import json,glob,sys;d=json.load(open(glob.glob(sys.argv[1]+'/*.json')[0]));ks=set(map(int,sys.argv[3:]));print(' '.join(str(r['item']) for r in d['rows'] if r['status']=='FAIL' and ((r['item'] in ks)==(sys.argv[2]=='only'))))" "$@"; }
while :; do
  step "fix-marks-$k" python3 "$X/fix_marks.py" "$B-$((k-1)).json" "$(ls "$OUT"/stills-$k/*.json | head -1)" "$B-$k.json"
  # GATE: the stills pass. Item 11 (live heat vs card heat) is reported, not a stop, until Max rules (producer.md).
  step "stills-$((k+1))" "${CHECK[@]}" --stills --spec "$B-$k.json" --source-audio "$VOICE" --out "$OUT/stills-$((k+1))" > "$OUT/stills-$((k+1)).log" 2>&1 || true
  T56=$(fails "$OUT/stills-$((k+1))" only 5 6)
  if [ -z "$T56" ] || [ "$k" -ge "$FIX_PASSES" ]; then break; fi
  k=$((k+1))
done
cp "$B-$k.json" "$B-final.json"
# GATE_ACCEPT="9 17": a REHEARSAL-only list of items let through, written into STEPS.tsv; a real run never sets it.
FAILS=$(fails "$OUT/stills-$((k+1))" except 11 ${GATE_ACCEPT:-})
[ -n "${GATE_ACCEPT:-}" ] && printf 'GATE_ACCEPT\t%s\t(rehearsal: these FAIL items were let through)\n' "$GATE_ACCEPT" | tee -a "$LOG"
if [ -n "$FAILS" ]; then echo "STILLS GATE FAIL on items: $FAILS (see $OUT/stills-$((k+1))); fix inside the content, never the template" >&2; exit 1; fi
step render env NODE_PATH="$NODE_PATH" node "$R/scripts/shorts/render23.mjs" "$B-final.json" "$OUT/dash-voice.mp4" "$F" > "$OUT/render.log" 2>&1
step full-check "${CHECK[@]}" --spec "$B-final.json" --video "$OUT/dash-voice.mp4" --out "$OUT/full-check" > "$OUT/full-check.log" 2>&1 || true
tail -1 "$OUT/full-check.log"
echo "spec: $B-final.json  render: $OUT/dash-voice.mp4  steps: $LOG"
