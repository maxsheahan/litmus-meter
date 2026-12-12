#!/bin/sh
set -e
R=/home/user/litmus-meter; X=/home/user/litmus-meter/pipeline/tools
python3 mkbase.py $R/pipeline/reference/spec-reference-v1.json
python3 $X/build_spec.py base-spec.json video-dial.json video-readings.json verdict.json spec-b1.json --asked "The outgoing prime minister has promised to do all he can to bring down Mr. Eisenkot. Said yesterday, in terms, sooner than you think. If you had a message for him, what would it be?" --key message- --hold-still 12 | tail -2
python3 post.py
python3 $X/add_marks.py spec-v1.json words.json spec-v1.json.tmp --picks picks.json > gates/add_marks.log && mv spec-v1.json.tmp spec-v1.json
[ -f fix.py ] && python3 fix.py
python3 $X/spec_diff.py $R/pipeline/reference/spec-reference-v1.json spec-v1.json > spec_diff.txt; echo "spec_diff exit $?"; tail -1 spec_diff.txt
