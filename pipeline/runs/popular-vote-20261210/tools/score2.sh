#!/bin/bash
export PATH=/root/fakebin:$PATH
R=/home/user/litmus-meter
d=$1
cd /root/run/$d
for n in 1 2 3; do
  node $R/scripts/shorts/score-key-par.mjs video-plan.json dial-$n.json http://127.0.0.1:8797 >> score.log 2>&1 &
  node $R/scripts/shorts/readings-key.mjs video-plan.json readings-$n.json http://127.0.0.1:8797 >> score.log 2>&1 &
done
node $R/pipeline/tools/duck-read.mjs video-plan-ids.json duck-out --model opus > duck.log 2>&1 &
wait
echo SCOREDONE >> score.log
