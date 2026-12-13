#!/bin/bash
# Mullin bonus (BRIEF-v4b Addendum 2): the five's run-meter.sh without the carried-line seed (nothing is carried; both lines are NEW).
# Three $0 local-meter runs (claude -p opus via local-meter.mjs on 127.0.0.1:8798, never the paid 8796). Captions are clean verbatim
# (plugin judgment item 27: only fillers drop), so "um" and "uh" are not in the scored text.
cd "$(dirname "$0")"; B=http://127.0.0.1:8798; S=~/litmus-meter-shorts/scripts/shorts
for n in 1 2 3; do
  PARALLEL=6 node $S/score-key-par.mjs video-plan.json dial-$n.json $B > dial-$n.log 2>&1 &
  PARALLEL=6 node $S/readings-key.mjs video-plan.json readings-$n.json $B > readings-$n.log 2>&1 &
done; wait; echo dial+readings done $(date)
