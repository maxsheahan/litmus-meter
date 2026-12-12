#!/bin/sh
set -e
R=/home/user/litmus-meter; X=/home/user/litmus-meter/pipeline/tools
python3 mkbase.py $R/pipeline/reference/spec-reference-v1.json
python3 $X/build_spec.py base-spec.json video-dial.json video-readings.json verdict.json spec-b1.json --asked "Secretary Hegseth just announced that they are going to appeal it. “See you in the Supreme Court,” he said." --key appeal- --hold-still 12 | tail -2
python3 post.py
python3 $X/add_marks.py spec-v1.json words.json spec-v1.json.tmp --picks picks.json > gates/add_marks.log && mv spec-v1.json.tmp spec-v1.json
[ -f fix.py ] && python3 fix.py
python3 $X/spec_diff.py $R/pipeline/reference/spec-reference-v1.json spec-v1.json > spec_diff.txt; echo "spec_diff exit $?"; tail -1 spec_diff.txt
