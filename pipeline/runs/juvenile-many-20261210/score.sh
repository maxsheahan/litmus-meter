#!/bin/bash
# score one segment: 3 dial + 3 readings runs, combine, verdict, duck reading
source ~/shorts-env/env.sh; export PATH=$HOME/shim:$PATH; R=/home/user/litmus-meter; X=$R/pipeline/tools
cd /home/user/run-mj/$1 || exit 1
mkdir -p runs gates
for n in 1 2 3; do
  node $R/scripts/shorts/score-key-par.mjs video-plan.json runs/dial-$n.json http://127.0.0.1:8797 > gates/score-$n.log 2>&1
  node $R/scripts/shorts/readings-key.mjs video-plan.json runs/readings-$n.json http://127.0.0.1:8797 > gates/readings-$n.log 2>&1
done
cp runs/dial-*.json runs/readings-*.json . 
python3 $X/combine3.py video-plan.json dial-{1,2,3}.json readings-{1,2,3}.json . > gates/combine.log 2>&1
python3 $X/verdict3.py video-plan.json video-scored.json . > gates/verdict3.log 2>&1
node $X/duck-read.mjs video-plan-ids.json duck-out --model opus > gates/duck.log 2>&1
echo "$1 done: $(ls)"
