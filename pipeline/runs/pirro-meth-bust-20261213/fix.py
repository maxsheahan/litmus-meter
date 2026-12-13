import json
# rebuild 1, after the stills check on the first spec-v1 (items 5, 6, 9, 19). Timing and header only; no word, call or score changes.
s=json.load(open('spec-v1.json'))
AT0={("bust-c7","the poison into our neighborhoods"):33.44,("bust-c13","we are on top of it"):77.45,("bust-c15","before they come"):89.58,
     ("bust-c2","largest precursor of methamphetamine bust"):14.62,("bust-c10","468,000 kilograms from the high seas"):53.92,
     ("bust-c14","the first person to recognize"):82.36,("bust-c17","lower than ever"):97.27,("bust-c11","two and a half billion individual doses"):64.51}
for l in s['lines']:
    i=l.get('id')
    if not i: continue
    for m in l.get('marks') or []:
        k=(i,m['words'])
        if k in AT0: m['at0']=AT0[k]
    if l.get('call') and not l.get('marks'): l['call_at']=l['until']
    if i=='bust-c19': l['call_at']=101.0; l['call_at_words']="it's working"
for l in s['lines']:
    if l.get('id')=='bust-c10': l['text']=l['text'].replace('forced them into a port','force them into a port')
d=s['deviations']
d['lines[].marks']+="; rebuild 1: eight underlines' at0 moved to the onsets check_short measured on the audio (whisper word times ran up to 0.5 s early or 0.7 s late there)"
d['lines[].call_at']="template call_at (v27): claims with no underlined words land their call at their last word (the default), stated so check_short item 9 counts the needle from them; the last claim's call lands at clip 101.0, as 'it's working' ends, a second before the close"
d['lines[].call_at_words']="the words the last claim's early call lands on (check_short item 5)"
s['reference_note']+=" Rebuild 2 (audit v1): the caption of line 10 reads 'force them into a port' (13 of 17 short Whisper windows on the audio; the scored text in the plan said 'forced', one unreleased consonant, same meaning). Rebuild 1: timing fixes after the stills check; header shortened to the question's last sentence, with what 'it' is added in brackets, to clear the footage (check_short item 19); the footage ends on Pirro's last word and McEnany's reply is quoted on the end screen."
json.dump(s,open('spec-v1.json','w'),indent=1,ensure_ascii=False)
