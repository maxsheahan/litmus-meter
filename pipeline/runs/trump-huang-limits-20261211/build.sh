#!/bin/sh
# usage: build.sh <hold> <pages> <endcard secs> [starts]
set -e
R=/home/user/litmus-meter; X=$R/pipeline/tools
python3 mkbase.py $R/pipeline/reference/spec-reference-v1.json
python3 $X/build_spec.py base-spec.json video-dial.json video-readings.json verdict.json spec-b1.json --asked "Are there limits to your support of Jensen Huang? Will you be speaking with lawmakers on that?" --key limits- --hold-still 12 | tail -2
python3 post.py "$@"
python3 $X/add_marks.py spec-v1.json words.json spec-v1.json.tmp --picks picks.json > gates/add_marks.log && mv spec-v1.json.tmp spec-v1.json
python3 fixmarks.py
python3 $X/spec_diff.py $R/pipeline/reference/spec-reference-v1.json spec-v1.json > spec_diff.txt; echo "spec_diff exit $?"; tail -1 spec_diff.txt
