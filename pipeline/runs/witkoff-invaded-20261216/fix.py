import json
s=json.load(open('spec-v1.json'))
s['endcard']['url']='litmusreport.com'
s['endcard']['note']="Max 2026-12-15 4:09 PM PT: videos point people to litmusreport.com (pipeline/rulings/global.json bans the old address; producer.md step 5 names litmusreport.com)"
s['deviations']['endcard.url']="litmusreport.com, as producer.md step 5 and pipeline/rulings/global.json rule; the reference file still carries the old address"
s['deviations']['endcard.note']="the note names the ruling behind the new address"
for l in s['lines']:
    if l.get('id') and l.get('call') and not l.get('marks'): l['call_at']=l['until']
s['deviations']['lines[].call_at']="template call_at (v27): claims with no underlined words land their call at their last word (the default), stated so check_short item 9 counts the needle from them"
json.dump(s,open('spec-v1.json','w'),indent=1)
s=json.load(open('spec-v1.json'))
for l in s['lines']:
    if l.get('id')=='invade-c1': l['marks']=[{'words':'they each have views','at0':15.40,'at1':16.10}]; l.pop('call_at',None)
    if l.get('id')=='invade-c3': l['marks']=[{'words':'they each have views','at0':26.95,'at1':28.68}]; l.pop('call_at',None)
    if l.get('id')=='invade-c6': l['marks']=[{'words':'Our job','at0':37.54,'at1':38.20}]; l.pop('call_at',None)
    if l.get('id') and l.get('call')=='straight' and l.get('grew'): l['grew']=None
s['deviations']['lines[].marks']+="; v2 (audit v1 item 3): underline times set from 20 ms RMS speech onsets in clip.wav, since whisper's word times were rounded to its segment starts"
s['deviations']['lines[].grew']="invade-c7: the readings' 'made bigger' text is cleared because the strict three-run call on that line is straight (calls-3run.json), so no bigger text may show"
json.dump(s,open('spec-v1.json','w'),indent=1)
