#!/bin/sh
R=/home/user/litmus-meter; X=/home/user/litmus-meter/pipeline/tools
python3 mkbase.py $R/pipeline/reference/spec-reference-v1.json || exit 1
python3 $X/build_spec.py base-spec.json video-dial.json video-readings.json verdict.json spec-b1.json --asked "You have been quite busy lately. We learned this week about the largest meth precursor bust in United States history. How did you do it?" --key bust- --hold-still 12 | tail -3 || exit 1
python3 post.py || exit 1
python3 $X/add_marks.py spec-v1.json words.json spec-v1.json.tmp --picks picks.json > gates/add_marks.log; e=$?; echo "add_marks exit $e"; tail -12 gates/add_marks.log; [ $e = 0 ] && mv spec-v1.json.tmp spec-v1.json
[ -f fix.py ] && python3 fix.py
python3 $X/spec_diff.py $R/pipeline/reference/spec-reference-v1.json spec-v1.json > spec_diff.txt; echo "spec_diff exit $?"; tail -2 spec_diff.txt
