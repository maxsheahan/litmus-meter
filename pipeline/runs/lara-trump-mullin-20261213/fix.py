import json
# rebuild 1: the played-up call on the last claim landed at its last word (49.70), after the close (49.04 body), so the
# footage never showed it. It now lands as "leadership" ends (Huckabee rebuild 3 did the same).
s=json.load(open('spec-v1.json'))
for l in s['lines']:
    if l.get('id')=='overdoses-c4': l['call_at']=43.6; l['call_at_words']="because of President Trump's leadership"
d=s['deviations']
d['lines[].call_at']="template call_at (v27): the last claim's played-up call lands at clip 43.6, as 'leadership' ends, so it shows before the close"
d['lines[].call_at_words']="the words the last claim's call lands on"
json.dump(s,open('spec-v1.json','w'),indent=1,ensure_ascii=False)
