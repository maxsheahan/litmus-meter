#!/bin/bash
# Weekly long-form 2026-12-07 (copy of funniest-week meter-run-banks/run-meter.sh; adds the carried-line seed step first).
# Three $0 local-meter runs (claude -p opus via local-meter.mjs on 127.0.0.1:8798, never the paid 8796), as Blanche vs McCaul meter-run.
# Carried lines (carried.json) are seeded from the Short's runs and skipped by the resumable scorers; only NEW lines are asked.
cd "$(dirname "$0")"; B=http://127.0.0.1:8798; S=~/litmus-meter-shorts/scripts/shorts
python3 seed-carried.py || exit 1
for n in 1 2 3; do
  PARALLEL=6 node $S/score-key-par.mjs video-plan.json dial-$n.json $B > dial-$n.log 2>&1 &
  PARALLEL=6 node $S/readings-key.mjs video-plan.json readings-$n.json $B > readings-$n.log 2>&1 &
done; wait; echo dial+readings done $(date)
