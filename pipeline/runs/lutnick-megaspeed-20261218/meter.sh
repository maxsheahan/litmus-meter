set -e
source ~/shorts-env/env.sh
R=/home/user/litmus-meter; X=$R/pipeline/tools; cd ~/run
rm -f dial-?.json readings-?.json
MODEL=opus PORT=8797 $TSX $X/local-meter.mjs > meter.out 2>&1 &
echo $! > meter.pid
sleep 8
PIDS=""
for n in 1 2 3; do
 node $R/scripts/shorts/score-key-par.mjs video-plan.json dial-$n.json http://127.0.0.1:8797 > gates-score-$n.log 2>&1 & PIDS="$PIDS $!"
 node $R/scripts/shorts/readings-key.mjs video-plan.json readings-$n.json http://127.0.0.1:8797 > gates-readings-$n.log 2>&1 & PIDS="$PIDS $!"
done
wait $PIDS
kill $(cat meter.pid) || true
python3 $X/combine3.py video-plan.json dial-{1,2,3}.json readings-{1,2,3}.json .
python3 $X/verdict3.py video-plan.json video-scored.json .
