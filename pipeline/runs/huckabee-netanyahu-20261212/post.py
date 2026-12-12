import json
s=json.load(open('spec-b1.json')); r=s['report']
DEFS={"Us vs. them":"Splits it into his side and an enemy.","Repetition":"The same point hammered again.","Strength display":"Toughness offered as proof.","Raising the stakes":"Makes the matter sound bigger.",
 "Selective answer":"Answers a narrower question.","Unsupported superlative":"A 'most ever' with nothing to check it against.","Whataboutism":"Points at someone else's case instead.",
 "Name-calling":"A label in place of an argument.","Straw man":"Argues against a version nobody holds."}
for m in r['moves']: m['def']=DEFS[m['label']]
r['hottest']['short']="…Trump derangement syndrome, where people can't see anything good…"
r['speakers']={"Mike Huckabee":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
s['hold']={'secs':24.0}
json.dump(s,open('spec-v1.json','w'),indent=1)
