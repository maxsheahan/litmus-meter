import json
s=json.load(open('spec-b1.json')); r=s['report']
DEFS={"Citing the record":"Points to numbers or a record.","Self-praise":"Credit to her own side.","Raising the stakes":"Makes the matter sound bigger.",
 "Us vs. them":"Splits it into her side and an enemy.","Repetition":"The same point hammered again.","Unsupported superlative":"A 'most ever' with nothing to check it against.","Appeal to fear":"Moves you with a threat instead of evidence.","Threat to the listener":"Warns that the danger reaches you and your family."}
for m in r['moves']: m['def']=DEFS[m['label']]
r['hottest']['short']="…the poison into our neighborhoods, our families, our schools."
r['speakers']={"Jeanine Pirro":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
s['hold']={'secs':24.0}
st=json.load(open('standing.json')); st=st[0] if isinstance(st,list) else st
s['standing']={'source':'standing.json (F1, 3 runs, majority)','claims':st['claims'],'left_standing':st['left_standing']}
json.dump(s,open('spec-v1.json','w'),indent=1,ensure_ascii=False)
