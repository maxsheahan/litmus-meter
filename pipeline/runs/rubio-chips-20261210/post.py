import json,sys
s=json.load(open('spec-b1.json')); hold=float(sys.argv[1]); pages=[float(x) for x in sys.argv[2].split(',')]; out=sys.argv[3]
r=s['report']
for m in r['moves']:
    if m['label']=='Selective answer': m['def']="Answers a narrower question."
r['hottest']['short']="Because just as we work hard to block things…"
r['speakers']={"Marco Rubio":{k:r[k] for k in ('style','heat','band','dims','fallacies','moves','appeals','hottest','use')}}
s['hold']={'secs':hold}; s['endcard']['secs']=4.53
for p,a in zip(s['card']['pages'],pages): p['at']=a
s['deviations']['hold.secs']=f"24 -> {hold}: the six narration lines with each card page held after its line; producer.md: hold the card longer rather than cut"
s['deviations']['endcard.secs']="3.2 -> 4.5: end-card music tail (Max 2026-12-08)"
if len(sys.argv)>4:
    st=[float(x) for x in sys.argv[4].split(',')]
    s['narration']={"files":[f"vo-v1/0{i}.wav" for i in range(1,7)],"starts_after_close":st,"note":"vo-v1 takes; starts measured from the close"}
    s['deviations']['narration']="narration takes and their starts, for check_short items 13/14"
json.dump(s,open(out,'w'),indent=1)
