#!/bin/bash
# rebuild one segment spec end to end: base spec, build_spec, deviations, underlines, caption chunks, spec_diff gate
set -e; s=$1; X=/home/user/litmus-meter/pipeline/tools; R=/home/user/litmus-meter
declare -A A=([sherrill]="Will you run for president in the future?" [emanuel]="If you run, how do you overcome 1% odds?" [raskin]="Did Pelosi urge you to run in 2028?" [raimondo]="Are you running for president?")
declare -A K=([sherrill]=run [emanuel]=odds [raskin]=pelosi [raimondo]=raise)
python3 mkseg.py $s
(cd $s && python3 $X/build_spec.py base-spec.json video-dial.json video-readings.json verdict.json spec-v1.json --asked "${A[$s]}" --key ${K[$s]}- --hold-still 12 | tail -n 1)
python3 devfix.py $s
(cd $s && python3 $X/add_marks.py spec-v1.json words.json spec-v1.json.tmp --picks picks.json | tail -n 2 && mv spec-v1.json.tmp spec-v1.json)
[ $s = raimondo ] && python3 splitcap.py $s >/dev/null
(cd $s && python3 $X/spec_diff.py $R/pipeline/reference/spec-reference-v1.json spec-v1.json > spec_diff.txt && tail -n 1 spec_diff.txt)
