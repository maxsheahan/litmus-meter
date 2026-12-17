import json,re,subprocess,numpy as np
W=json.load(open('v1-audited/words.json'))
hp=json.load(open('host-plan.json'))[0]['lines']; ap=json.load(open('video-plan.json'))[0]['lines']
CAP=list(hp)+list(ap)
nq=len(hp)
CAP[nq+9]=CAP[nq+9].replace("he should have been disclosing","he should have just been disclosing")
def norm(s): return [w for w in re.sub(r"[^a-z0-9' ]+"," ",s.lower().replace("’","'")).split() if w]
# insert "just" (audit v1 item 2: heard at clip 66.16-66.26)
idx=0; first=[]
for t in hp+ap: first.append(idx); idx+=len(norm(t))
assert idx==len(W)
base=first[nq+9]; ws=norm(ap[9]); k=ws.index('been')
W.insert(base+k,["just",66.16,66.26])
first=[];idx=0
for t in CAP: first.append(idx); idx+=len(norm(t))
assert idx==len(W) and [w[0] for w in W]==[x for t in CAP for x in norm(t)]
raw=subprocess.run(["ffmpeg","-v","error","-i","clip.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(float)/32768; w=160
env=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+w]**2))+1e-9) for i in range(0,len(x)-w,w)])
TH=-38
def quiet(t,n=6):
    i=int(t*100); return i+n<len(env) and (env[max(0,i-1):i+n]<TH).all()
def next_onset(t,maxd=0.8):
    i=int(t*100)
    for j in range(i,min(len(env)-2,i+int(maxd*100))):
        if env[j]>=TH and env[j+1]>=TH: return j/100
    return None
# spread "he should not be running the company at all." (whisper stamped five words at once)
b=first[nq+1]  # I mean, he should ...
seg=W[b+2:b+10]; a0,a1=36.74,38.58; L=[len(s[0])+1 for s in seg]; tot=sum(L); c=a0
for s,l in zip(seg,L): s[1]=round(c,3); c+=(a1-a0)*l/tot; s[2]=round(c,3)
moved=[]
for i,wd in enumerate(W):
    if quiet(wd[1]):
        o=next_onset(wd[1])
        if o is not None and o-wd[1]>0.08:
            moved.append((wd[0],wd[1],o)); wd[1]=round(o,3)
# auditor's two late words
def setword(line,word,nth,t):
    b=first[line]; ws=norm(CAP[line]); c=0
    for k,x_ in enumerate(ws):
        if x_==word:
            c+=1
            if c==nth: moved.append((word,W[b+k][1],t)); W[b+k][1]=t; return
    raise SystemExit('nf '+word)
setword(nq+9,'which',1,68.68); setword(nq+19,'not',1,109.16)
# monotonic: push followers, fix ends
for i in range(1,len(W)):
    if W[i][1]<W[i-1][1]+0.04: W[i][1]=round(W[i-1][1]+0.04,3)
for i in range(len(W)):
    nxt=W[i+1][1] if i+1<len(W) else W[i][2]+0.3
    W[i][2]=round(max(W[i][1]+0.05,min(max(W[i][2],W[i][1]+0.05),nxt)),3)
print(len(moved),'moved:',[(a,b_,c_) for a,b_,c_ in moved])
json.dump(W,open('words.json','w'))
q=[];a=[]
for li,t in enumerate(CAP):
    n=len(norm(t)); s=W[first[li]][1]; e=W[first[li]+n-1][2]
    (q if li<nq else a).append([t,round(s,2),round(e,2)] if li<nq else [round(s,2),round(e,2)])
json.dump(q,open('qtimes.json','w')); json.dump(a,open('atimes.json','w'))
segs=[];i=0
for t in CAP:
    for tok in t.split():
        k=len(norm(tok))
        if not k: continue
        segs.append({"offsets":{"from":int(round(W[i][1]*1000)),"to":int(round(W[i+k-1][2]*1000))},"text":" "+tok}); i+=k
json.dump({"transcription":segs,"note":"caption words (Whisper small.en passes read against CNN's own captions; 'just' restored after audit v1) with times from the Whisper word pass of the source window in clip seconds; a word whisper placed inside a silence is moved to the next 10 ms RMS speech onset (rebuild 2, audit v1 item 3)"},open('clip-words.json','w'))
json.dump(CAP[nq:],open('captions-answer.json','w'),ensure_ascii=False)
# self-check: line-start offsets
bad=0
for li in range(len(CAP)):
    t=W[first[li]][1]
    if quiet(max(0,t-0.07),4):
        o=next_onset(max(0,t-0.07)); d=None if o is None else round(t-o,2)
        if d is not None and abs(d)>0.15: bad+=1; print('line',li,t,o,d)
print('line starts off by >0.15 s after a pause:',bad)
