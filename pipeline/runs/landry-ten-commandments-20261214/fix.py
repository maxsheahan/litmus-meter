import json
s=json.load(open('spec-v1.json'))
for l in s['lines']:
    if l.get('id')=='reaction-2': l['call_at']=25.3; l['call_at_words']="either read the Ten Commandments or"
    if l.get('id')=='rabbi-4': l['call_at']=62.3; l['call_at_words']="a rabbi of all people"
d=s['deviations']
d['lines[].call_at']="template call_at (v27): the played-up calls land on their underlined words (25.3, 62.3) so each is readable before its clip cuts"
d['lines[].call_at_words']="the words each call lands on"
json.dump(s,open('spec-v1.json','w'),indent=1,ensure_ascii=False)
