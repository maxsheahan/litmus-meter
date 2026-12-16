import json
s=json.load(open('spec-b1.json')); r=s['report']
DEFS={"Us vs. them":"Splits it into his side and an enemy.","Repetition":"The same point hammered again.","Strength display":"Toughness offered as proof.","Raising the stakes":"Makes the matter sound bigger.",
 "Selective answer":"Answers a narrower question.","Unsupported superlative":"A 'most ever' with nothing to check it against.","Whataboutism":"Points at someone else's case instead.",
 "Name-calling":"A label in place of an argument.","Straw man":"Argues against a version nobody holds.","Fear appeal":"Leans on fear to make the point.","Vivid imagery":"A graphic picture in place of a number.","Blame shift":"Moves the fault to someone else.","Comfort or credit":"Reassurance or credit in place of an answer."}
for m in r['moves']:
    m['def']=DEFS.get(m['label'],''); 
    if not m['def']: print('NO DEF',m['label'])
for l in s['lines']:
    if l.get('id')=='stepdown-c1' and l.get('tag'):
        l['tag']=None
        for m in r['moves']:
            if m['label']=='Repetition': m['n']-=1
s['deviations']['lines[].tag']="stepdown-c1: the meter's Repetition tag ('he should do it. Let him do it') is dropped from the live tags and the move count (6 to 5) because those words sit under the reporter's voice and cannot be timed from the audio (add_marks.py refused them)"
h=r['hottest']; print('hottest',h)
r['speakers']={"Donald Trump":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
r['hottest']['short']="…if I were president, he'd have the whole country."
s['hold']={'secs':24.0}
json.dump(s,open('spec-v1.json','w'),indent=1)
