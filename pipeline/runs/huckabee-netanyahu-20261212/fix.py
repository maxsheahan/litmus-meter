import json
# rebuild 1, after the stills check on the first spec-v1 (items 5, 9, 19) and the body's close. Timing and header only; no word, call or score changes.
s=json.load(open('spec-v1.json'))
AT0={("message-c7","dismissed out of hand as ridiculous"):55.79,("message-c9","Trump derangement syndrome"):64.64,("message-c10","President Trump can't swim"):80.13,("message-c11","just the way it is"):85.20}
for l in s['lines']:
    i=l.get('id')
    if not i: continue
    for m in l.get('marks') or []:
        k=(i,m['words'])
        if k in AT0: m['at0']=AT0[k]
    if l.get('call') and not l.get('marks'): l['call_at']=l['until']
    if i=='message-c13': l['call_at']=104.2; l['call_at_words']='as a nation'
d=s['deviations']
d['lines[].marks']+="; rebuild 1: four underlines' at0 (the fourth after the full check on the body) moved to the onsets check_short measured on the audio (whisper word times ran 0.37 to 0.87 s early there)"
d['lines[].call_at']="template call_at (v27): claims with no underlined words land their call at their last word (the default), stated so check_short item 9 counts the needle from them"
d['lines[].call_at']+="; rebuild 3: the last claim's call lands at clip 104.2, as 'as a nation' ends, so the count reaches 13 of 13 claims about a second before the close (at its last word it landed 0.08 s before the join and the count read 5 of 12)"
d['lines[].call_at_words']="the words the last claim's early call lands on (check_short item 5)"
d['focus']="spec.focus written by pick_focus.py --write (producer.md step 7c): the reading the spotlight end screen leads with; the reference predates it"
s['reference_note']+=" Rebuild 1: timing fixes after the stills check; header shortened to the question's last sentence, with [Netanyahu] added in brackets for 'him', to clear the footage (check_short item 19); voice.end moved so the close falls after his last word."
json.dump(s,open('spec-v1.json','w'),indent=1)
