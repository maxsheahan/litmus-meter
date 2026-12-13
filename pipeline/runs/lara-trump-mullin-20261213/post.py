import json
s=json.load(open('spec-b1.json')); r=s['report']
DEFS={"Self-praise":"Credit to his own side.","Citing the record":"Points to numbers or a record."}
for m in r['moves']: m['def']=DEFS[m['label']]
r['hottest']['short']="…because of President Trump's leadership…"
r['speakers']={"Markwayne Mullin":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
s['hold']={'secs':24.0}
json.dump(s,open('spec-v1.json','w'),indent=1,ensure_ascii=False)
