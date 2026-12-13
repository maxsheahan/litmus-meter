import json,re,difflib
L=json.load(open('lines.json')); tape=json.load(open('seg/tape.json'))
src={'pirro':'p5','hannity':'p4','dolan':'p3','mullin':'p2','patel':'p1'}
norm=lambda s:re.sub(r"[^a-z0-9']","",s.lower())
out={}
for seg,lines in L.items():
    W=[w for w in json.load(open(f'/home/user/lf/tape/{src[seg]}-words.json'))['transcription'] if norm(w['text'])]
    wt=[norm(w['text']) for w in W]
    off=[p for p in tape['pieces'] if p['kind']=='part' and p['seg']==seg][0]['at']
    pos=0; res=[]
    for sp,role,text in lines:
        toks=[norm(x) for x in text.split() if norm(x)]
        best=None
        for s in range(pos,min(len(wt),pos+60)):
            r=difflib.SequenceMatcher(None,toks,wt[s:s+len(toks)+3]).ratio()
            if best is None or r>best[0]: best=(r,s)
        r,s=best
        sm=difflib.SequenceMatcher(None,toks,wt[s:s+len(toks)+3]); mb=[m for m in sm.get_matching_blocks() if m.size]
        e=s+mb[-1].b+mb[-1].size-1 if mb else s+len(toks)-1
        a=W[s]['offsets']['from']/1000; u=W[e]['offsets']['to']/1000
        res.append(dict(speaker=sp,role=role,text=text,at=round(off+a,3),until=round(off+u,3),local=[a,u],match=round(r,2)))
        pos=e+1
    out[seg]=res
    for x in res: print(seg,x['match'],x['local'],x['speaker'][:8],x['text'][:50])
json.dump(out,open('aligned.json','w'),indent=1)
