#!/bin/bash
set -e; X=/home/user/litmus-meter/pipeline/tools; R=/home/user/litmus-meter; source ~/shorts-env/env.sh
rm -f out/compile-report.json out/tape.mp4 out/spec-c-v1.json
python3 $X/compile_spec.py manifest.json out | tail -n 1
python3 -c "
import json
p='out/spec-c-v1.json'; d=json.load(open(p)); d['template']='template-meter66k.html'; json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)"
export PATH=$(dirname $WHISPER):$PATH
python3 $X/check_short.py out --spec out/spec-c-v1.json --stills --template $R/scripts/shorts/template-meter66k.html --fonts $F --node-path $NODE_PATH --whisper-model $WHISPER_MODEL --out out/stills-check > out/stills.log 2>&1 || true
grep -E "\*\*FAIL\*\*" out/stills-check/check-spec-c-v1-stills.md | cut -c1-300 || echo "no FAIL"
