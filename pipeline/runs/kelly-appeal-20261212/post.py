import json
s=json.load(open('spec-b1.json')); r=s['report']
DEFS={"Us vs. them":"Splits it into his side and an enemy.","Repetition":"The same point hammered again.","Strength display":"Toughness offered as proof.","Raising the stakes":"Makes the matter sound bigger."}
for m in r['moves']: m['def']=DEFS[m['label']]
r['hottest']['short']="…defend the Constitution from the Secretary of Defense and the president."
r['speakers']={"Mark Kelly":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
s['hold']={'secs':24.0}
json.dump(s,open('spec-v1.json','w'),indent=1)
