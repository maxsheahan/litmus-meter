import json,re,subprocess,numpy as np
W=json.load(open('v2-audited/words.json'))
hp=json.load(open('host-plan.json'))[0]['lines']; CAP=list(hp)+json.load(open('captions-answer.json')); nq=len(hp)
def norm(s): return [w for w in re.sub(r"[^a-z0-9' ]+"," ",s.lower().replace("’","'")).split() if w]
first=[];idx=0
for t in CAP: first.append(idx); idx+=len(norm(t))
assert idx==len(W)
raw=subprocess.run(["ffmpeg","-v","error","-i","clip.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(float)/32768; w=160
env=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+w]**2))+1e-9) for i in range(0,len(x)-w,w)])
TH=-38
def onsets(a,b,minq=0.10):
    out=[]; i=int(a*100); run=0
    for j in range(max(0,i-30),min(len(env)-2,int(b*100)+1)):
        if env[j]<TH: run+=1
        else:
            if run>=int(minq*100) and env[j+1]>=TH and j/100>=a: out.append(j/100)
            run=0
    return out
moved=[]
for li in range(len(CAP)):
    if li in (0,nq): continue
    i=first[li]; t0=W[i][1]; nxt=W[i+1][1]
    o=onsets(t0-0.05,nxt+0.06)
    if o and o[-1]>t0+0.10:
        moved.append((li,W[i][0],t0,o[-1])); W[i][1]=round(o[-1],3)
for i in range(1,len(W)):
    if W[i][1]<W[i-1][1]+0.10 and W[i-1][1]-W[i][1]>-0.10: W[i][1]=round(max(W[i][1],W[i-1][1]+0.10),3)
for i in range(1,len(W)):
    if W[i][1]<W[i-1][1]+0.04: W[i][1]=round(W[i-1][1]+0.04,3)
for i in range(len(W)):
    nxt=W[i+1][1] if i+1<len(W) else W[i][2]+0.3
    W[i][2]=round(max(W[i][1]+0.05,min(max(W[i][2],W[i][1]+0.05),nxt)),3)
print(moved)
json.dump(W,open('words.json','w'))
q=[];a=[]
for li,t in enumerate(CAP):
    n=len(norm(t)); s=W[first[li]][1]; e=W[first[li]+n-1][2]
    (q.append([t,round(s,2),round(e,2)]) if li<nq else a.append([round(s,2),round(e,2)]))
json.dump(q,open('qtimes.json','w')); json.dump(a,open('atimes.json','w'))
segs=[];i=0
for t in CAP:
    for tok in t.split():
        k=len(norm(tok))
        if not k: continue
        segs.append({"offsets":{"from":int(round(W[i][1]*1000)),"to":int(round(W[i+k-1][2]*1000))},"text":" "+tok}); i+=k
note=json.load(open('v2-audited/clip-words.json'))['note']+"; rebuild 3: a line's first word is moved to the last speech onset that follows a silence of 0.1 s or more before its second word"
json.dump({"transcription":segs,"note":note},open('clip-words.json','w'))
# report every line start vs nearest onset-after-pause
for li in range(len(CAP)):
    t=W[first[li]][1]; o=onsets(t-0.6,t+0.6)
    d=min((abs(t-v),v) for v in o) if o else None
    print(li,t,None if d is None else (d[1],round(t-d[1],2)),CAP[li][:28])
