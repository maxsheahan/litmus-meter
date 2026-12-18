import json
s=json.load(open('spec-b1.json')); r=s['report']
DEFS={"Selective answer":"Answers a narrower question.","Self-praise":"Credit for his own side's record."}
for m in r['moves']: m['def']=DEFS[m['label']]
r['hottest']['short']="…Historic levels of productivity, huge things for the American people…"
r['speakers']={"Mike Johnson":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
s['hold']={'secs':24.0}
json.dump(s,open('spec-v1.json','w'),indent=1)
