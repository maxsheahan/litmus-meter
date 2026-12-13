import json,sys
s0=sys.argv[1]; s=json.load(open('spec-v1.json'))
S="template-meter63+ structure (kind A segment for a countdown)"
dev=s['deviations']; dev.pop('card',None)
for k in ("card.columns","card.header","card.pages","card.parts","card.receipts","card.verdict","card.answers_page","card.gap","card.lean","card.moves","card.noUse",
          "lines[].chips","lines[].id","lines[].marks","lines[].short","lines[].who","report.speakers"): dev[k]=S
dev["hold.secs"]="kind C segment: no report card, so no hold (compile_spec sets hold 0)"
dev["lines[].marks"]="add_marks.py from picks.json"
T={"patel":dict(smaller="",bigger="the president's standing",source="video-readings.json inflates_what for agent-1: 'the president's standing and service to law enforcement'",scope="line",from_at=0.04),
   "dolan":dict(smaller="",bigger="the significance of the ring",source="video-readings.json inflates_what for ring-2: 'the significance of the ring given to the president'",scope="line",from_at=11.6),
   "hannity":dict(smaller="",bigger="",source="calls-3run.json: no line made smaller or bigger (both straight)",scope="line",from_at=0.0)}
s['target']=T[s0]
json.dump(s,open('spec-v1.json','w'),indent=1,ensure_ascii=False)
