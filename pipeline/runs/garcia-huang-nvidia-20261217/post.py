import json
s=json.load(open('spec-b1.json')); r=s['report']
DEFS={"Raising the stakes":"Makes the matter sound bigger."}
for m in r['moves']: m['def']=DEFS[m['label']]
r['speakers']={"Robert Garcia":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
st=json.load(open('standing.json')); st=st[0] if isinstance(st,list) else st
s['standing']={'source':'standing.json (F1, 3 runs, majority)','claims':st['claims'],'left_standing':st['left_standing']}
json.dump(s,open('spec-v1.json','w'),indent=1,ensure_ascii=False)
