import json
# v2 (rebuild 1, after the stills check on spec-v1: items 5, 6, 9, 25). Timing only; no word, call or score changes.
s=json.load(open('spec-v1.json'))
AT0={("appeal-c7","They don't like people speaking out"):33.47,("appeal-c10","they were able to go out after me"):45.17,
     ("appeal-c13","I'm not backing down"):53.26,("appeal-c14","2 million people"):59.16,("appeal-c20","Scares people"):84.72,
     ("appeal-c21","I'm not going anywhere"):87.73,("appeal-c24","defend it from"):114.05}
for l in s['lines']:
    i=l.get('id')
    if not i: continue
    for m in l.get('marks') or []:
        k=(i,m['words'])
        if k in AT0: m['at0']=AT0[k]
        if k==("appeal-c24","defend it from"): m['at1']=115.0
    if l.get('call') and not l.get('marks'): l['call_at']=l['until']          # item 9: the needle is counted from these calls
    if i=="appeal-c24":
        l['at']=113.50; l['call_at']=114.65; l['call_at_words']="defend it"   # items 25/33: the last call is readable before the close
d=s['deviations']
d['lines[].marks']+="; v2: seven underlines' at0 moved to the onsets check_short measured on the audio (whisper word times ran 0.18 to 0.69 s early there), and the last one's at1 to the end of 'from'"
d['lines[].call_at']="template call_at (v27): claims with no underlined words land their call at their last word (the default), stated so check_short item 9 counts the needle from them; the last claim lands at 114.65, as 'defend it' ends, so its call can be read before CNN's clip ends 0.15 s after his last word (check_short items 25 and 33)"
d['lines[].call_at_words']="the words the last claim's early call lands on (check_short item 5)"
s['reference_note']+=" v2 = rebuild 1: timing fixes after the stills check."
d['focus']="spec.focus written by pick_focus.py --write (producer.md step 7c): the reading the spotlight end screen leads with; the reference predates it"
json.dump(s,open('spec-v2.json','w'),indent=1)
