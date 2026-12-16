#!/bin/sh
set -e
R=/home/user/litmus-meter; X=$R/pipeline/tools
python3 mkbase.py $R/pipeline/reference/spec-reference-v1.json
python3 $X/build_spec.py base-spec.json video-dial.json video-readings.json verdict.json spec-b1.json --asked "We at Reuters had an interview with Ukraine President Zelensky today. He said he would be willing to step down and not seek reelection if it would help end the war with Russia. Do you take this seriously?" --key stepdown- --hold-still 12 | tail -n 2
python3 post.py
python3 $X/add_marks.py spec-v1.json words.json spec-v1.json.tmp --picks picks.json > gates/add_marks.log && mv spec-v1.json.tmp spec-v1.json
[ -f fix.py ] && python3 fix.py
python3 $X/spec_diff.py $R/pipeline/reference/spec-reference-v1.json spec-v1.json > spec_diff.txt; echo "spec_diff exit $?"; tail -n 1 spec_diff.txt
