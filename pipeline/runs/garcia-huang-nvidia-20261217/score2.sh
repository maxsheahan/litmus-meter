#!/bin/bash
source ~/shorts-env/env.sh
R=/home/user/litmus-meter; X=$R/pipeline/tools; cd ~/run
B=http://127.0.0.1:8797
chain(){ n=$1
  node $R/scripts/shorts/score-key-par.mjs video-plan.json dial-$n.json $B > gates/score-$n.log 2>&1; echo "score $n exit $?"
  node $R/scripts/shorts/readings-key.mjs video-plan.json readings-$n.json $B > gates/readings-$n.log 2>&1; echo "readings $n exit $?"
  node $R/scripts/shorts/score-key-par.mjs host-plan.json host-dial-$n.json $B > gates/host-score-$n.log 2>&1; echo "host score $n exit $?"
  node $R/scripts/shorts/readings-key.mjs host-plan.json host-readings-$n.json $B > gates/host-readings-$n.log 2>&1; echo "host readings $n exit $?"
}
chain 1 & chain 2 & chain 3 &
( node $X/duck-read.mjs duck-plan.json duck-out --model opus > gates/duck.log 2>&1; echo "duck exit $?" ) &
( node $X/standing-read.mjs standing-plan.json standing-out --model opus > gates/standing-read.log 2>&1; echo "standing-read exit $?"
  python3 $X/standing.py standing-plan.json standing.json standing-out/standing-{1,2,3}.json > gates/standing.log 2>&1; echo "standing exit $?" ) &
wait
python3 $X/combine3.py video-plan.json dial-{1,2,3}.json readings-{1,2,3}.json . > gates/combine.log 2>&1; echo "combine exit $?"
python3 $X/verdict3.py video-plan.json video-scored.json . > gates/verdict3.log 2>&1; echo "verdict exit $?"
kill $(cat meter.pid)
echo SCORE_DONE
