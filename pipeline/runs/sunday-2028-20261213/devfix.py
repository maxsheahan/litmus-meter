import json,sys
s0=sys.argv[1]; s=json.load(open(f'{s0}/spec-v1.json'))
S="template-meter63+ structure (kind C same-question segment; its card is never shown, compile_spec.py draws the slate)"
dev=s['deviations']; dev.pop('card',None)
for k in ("card.columns","card.header","card.pages","card.parts","card.receipts","card.verdict","card.answers_page","card.lean","card.moves",
          "lines[].id","lines[].short","lines[].who"): dev[k]=S
dev["lines[].marks"]="add_marks.py from picks.json"
T={"emanuel":dict(smaller="his 1% poll standing",bigger="",source="calls-3run.json shrinks_what for odds-3 (3 of 3 runs): 'his 1% poll standing'",scope="line",from_at=19.64)}
s['target']=T.get(s0,dict(smaller="",bigger="",source="calls-3run.json: no line made smaller or bigger (all straight)",scope="line",from_at=0.0))
json.dump(s,open(f'{s0}/spec-v1.json','w'),indent=1,ensure_ascii=False)
