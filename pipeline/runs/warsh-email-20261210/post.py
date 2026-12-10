import json,sys
s=json.load(open('spec-b2.json')); hold=float(sys.argv[1]); pages=[float(x) for x in sys.argv[2].split(',')]
r=s['report']
for m in r['moves']:
    if m['label']=='Selective answer': m['def']="Answers a narrower question."
r['hottest']['short']="None of them took it as that consequential…"
r['speakers']={"Kevin Warsh":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
s['hold']={'secs':hold}; s['endcard']['secs']=4.53
for p,a in zip(s['card']['pages'],pages): p['at']=a
s['deviations']['hold.secs']=f"24 -> {hold}: the six narration lines with each card page held after its line; producer.md: hold the card longer rather than cut"
s['deviations']['endcard.secs']="3.2 -> 4.5: end-card music tail (Max 2026-12-08)"
if len(sys.argv)>3:
    st=[float(x) for x in sys.argv[3].split(',')]
    s['narration']={"files":[f"vo-v1/0{i}.wav" for i in range(1,7)],"starts_after_close":st,"note":"vo-v1 takes; starts measured from the close"}
    s['deviations']['narration']="narration takes and their starts, for check_short items 13/14"
import os
L=s['lines']
for i,l in enumerate(L):
    if l.get('id')=='rugaber-c2' and os.environ.get('C2_BADGE_FALSE','1')=='1': l['badge']=False
    if l.get('id')=='rugaber-c7':
        full=l['text']; a=dict(l); a['text']="And I'm quite secure speaking for myself, communicating with the president,"; a['until']=59.18; a['full_text']=full
        l['text']="communicating with the Treasury secretary, as I do frequently, and communicating with oversight committees in the Congress."; l['at']=59.54; l['cont']=True
        L.insert(i,a); break
s['deviations']['lines[].full_text']='the whole scored sentence, kept on the head line of the split caption'
s['deviations']['lines[].text']='rugaber-9 caption carries the spoken "I will say" that the scored plan line left out (audit v1, item 2); the reading is of the sentence without those three words'
s['deviations']['lines[].cont']="caption layout only: the scored sentence rugaber-8 ('And I'm quite secure ... in the Congress.') is shown as two caption lines because 31 words overran the chip row (check item 17); the second half is a continuation line (cont: true, same id; the template's own v26 chunk mechanism) so it is one claim with one call, landing at its last word. The count is unchanged (11 claims)."
json.dump(s,open('spec-v2.json','w'),indent=1)
