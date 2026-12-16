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
    if l.get('id')=='invade-c6': l['marks']=[{'words':'Our job','at0':37.54,'at1':38.20}]
    if l.get('id')=='invade-c1': l['marks'][0]['at1']=15.90
s['deviations']['lines[].marks']+="; rebuild 1 after the stills check (items 5, 25): 'Our job' starts at clip 37.54 (the checker's RMS onset; whisper's word time was half a second early) and the first 'they each have views' ends at clip 15.90 so its call badge stays up 0.8 s"
json.dump(s,open('spec-v1.json','w'),indent=1)
