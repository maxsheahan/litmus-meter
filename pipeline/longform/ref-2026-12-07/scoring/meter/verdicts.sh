#!/bin/bash
# Weekly long-form 2026-12-07 (copy of funniest-week meter-run/verdicts.sh; only the group list changes).
# Whole-answer verdicts per group per run ($0 local meter, 127.0.0.1:8798), from dial-N.json; scored file shape as blanche-mccaul/meter-run.
cd "$(dirname "$0")"; B=http://127.0.0.1:8798; S=~/litmus-meter-shorts/scripts/shorts
for n in 1 2 3; do for g in best zandi johnson banks lawn; do
  python3 - "$n" "$g" <<'PY'
import json,sys
n,g=sys.argv[1:3]; d=json.load(open(f"dial-{n}.json"))["lines"]; plan={p["group"]:p for p in json.load(open("video-plan.json"))}
L=[]
for i,t in enumerate(plan[g]["lines"]):
    x=d[f"{g}-{i+1}"]; L.append(dict(seq=i,text=x["text"],score=x["score"],reason=x["reason"],status=x["status"],devices=x.get("devices",[]),appeal=x.get("appeal")))
json.dump({"lines":L},open(f"{g}-scored-{n}.json","w"),indent=1)
PY
  BRIEF="$(python3 -c "import json,sys;print({p['group']:p for p in json.load(open('video-plan.json'))}['$g']['brief'])")" node $S/verdict-clip.mjs $g-scored-$n.json 0 $B > $g-verdict-$n.json 2> $g-verdict-$n.err &
done; done; wait; echo verdicts done
