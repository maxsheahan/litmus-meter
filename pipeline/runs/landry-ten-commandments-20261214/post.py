import json
s=json.load(open('spec-v1.json')); r=s['report']
DEFS={"Repetition":"Says it again for effect."}
for m in r['moves']: m['def']=DEFS.get(m['label'],m.get('def',''))
r['hottest']['short']="…read the Ten Commandments or… the criminal code"
r['speakers']={"Jeff Landry":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
s['hold']={'secs':24.0}
s['deviations']['hold.secs']="24 s hold as the friendly sample run (post.py)"
json.dump(s,open('spec-v1.json','w'),indent=1,ensure_ascii=False)
