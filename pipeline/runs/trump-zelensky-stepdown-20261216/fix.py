import json
s=json.load(open('spec-v1.json'))
s['endcard']['url']='litmusreport.com'
s['endcard']['note']="Max 2026-12-15 4:09 PM PT: videos point people to litmusreport.com (pipeline/rulings/global.json bans the old address; producer.md step 5 names litmusreport.com)"
s['deviations']['endcard.url']="litmusreport.com, as producer.md step 5 and pipeline/rulings/global.json rule; the reference file still carries the old address"
s['deviations']['endcard.note']="the note names the ruling behind the new address"
json.dump(s,open('spec-v1.json','w'),indent=1)
# rebuild 1, after the stills check (items 5, 9, 25): timing only; no word, call or score changes.
s=json.load(open('spec-v1.json'))
for l in s['lines']:
    if not l.get('id'): continue
    if l.get('call') and not l.get('marks'): l['call_at']=l['until']
    if l['id']=='stepdown-c1': l['call_at']=19.52
    if l['id']=='stepdown-c20': l['call_at']=110.45; l['call_at_words']="That's"
d=s['deviations']
d['lines[].call_at']="template call_at (v27): claims with no underlined words land their call at their last word (the default), stated so check_short item 9 counts the needle from them; the last claim's call lands at clip 110.45, after \"That's\", so the count reads 20 of 20 about a second before the close (check_short item 25)"
d['lines[].call_at']+="; the first claim's call ('Well, then he should do it', spoken over the reporter) lands at clip 19.52, as the first underlined words end, so the needle stays centred until then (check_short item 9)"
d['lines[].call_at_words']="the words the last claim's early call lands on (check_short item 5)"
json.dump(s,open('spec-v1.json','w'),indent=1)
