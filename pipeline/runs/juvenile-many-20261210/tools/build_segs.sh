#!/bin/bash
# Rebuild every segment spec from its scored runs: base -> build_spec -> post -> underlines -> caption split -> spec_diff
set -e
source ~/shorts-env/env.sh; X=/home/user/litmus-meter/pipeline/tools; REF=/home/user/litmus-meter/pipeline/reference/spec-reference-v1.json
cd /home/user/run-mj
ASKED="Should the 12-year-old get adult punishment?"
python3 tools/mkbase.py segs.json "$ASKED" > /dev/null
for s in seg-trump seg-fleischer seg-grasso seg-gonzalez seg-mills; do
  g=$(python3 -c "import json;print(json.load(open('$s/video-plan.json'))[0]['group'])")
  (cd $s && python3 $X/build_spec.py base-spec.json video-dial.json video-readings.json verdict.json spec-v1.json --asked "$ASKED" --key $g- --hold-still 3 | tail -1)
  python3 tools/post.py $s
  (cd $s && python3 $X/add_marks.py spec-v1.json words.json spec-v1.json.tmp --picks picks.json | grep -E "underlined|PROBLEM" ; mv spec-v1.json.tmp spec-v1.json)
  python3 tools/split_caps.py $s
  (cd $s && python3 $X/spec_diff.py $REF spec-v1.json > spec_diff.txt || true; echo "$s $(tail -1 spec_diff.txt)")
done
