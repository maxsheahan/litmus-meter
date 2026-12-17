import json,re,difflib,subprocess,numpy as np
OFF=4.95
hp=json.load(open('host-plan.json'))[0]['lines']; ap=json.load(open('video-plan.json'))[0]['lines']
def norm(s): return [w for w in re.sub(r"[^a-z0-9' ]+"," ",s.lower().replace("’","'")).split() if w]
tok=[]
for s in json.load(open('src-words.json'))['transcription']:
    for w in norm(s['text']):
        a=s['offsets']['from']/1000-OFF; b=s['offsets']['to']/1000-OFF
        if a>=-0.2: tok.append([w,a,b])
# patches: whisper crammed these
canon=[]; lineidx=[]
for li,t in enumerate(hp+ap):
    for w in norm(t): canon.append(w); lineidx.append(li)
tw=[t[0] for t in tok]
sm=difflib.SequenceMatcher(None,canon,tw,autojunk=False)
times=[None]*len(canon)
for tag,i1,i2,j1,j2 in sm.get_opcodes():
    if tag=='equal':
        for k in range(i2-i1): times[i1+k]=[tok[j1+k][1],tok[j1+k][2]]
    elif tag=='replace' and i2-i1==j2-j1:
        for k in range(i2-i1): times[i1+k]=[tok[j1+k][1],tok[j1+k][2]]
    elif tag in('replace',) :
        a=tok[j1][1]; b=tok[j2-1][2]; n=i2-i1
        for k in range(n): times[i1+k]=[a+(b-a)*k/n,a+(b-a)*(k+1)/n]
    print(tag,canon[i1:i2],tw[j1:j2]) if tag!='equal' else None
# fill None by interpolation between neighbours
for i,t in enumerate(times):
    if t is None:
        p=next(times[k][1] for k in range(i-1,-1,-1) if times[k]); n=next((times[k][0] for k in range(i+1,len(times)) if times[k]),p+0.3)
        times[i]=[p,max(p+0.05,n)]
# RMS envelope 10 ms
raw=subprocess.run(["ffmpeg","-v","error","-i","clip.wav","-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(float)/32768; w=160
env=np.array([20*np.log10(np.sqrt(np.mean(x[i:i+w]**2))+1e-9) for i in range(0,len(x)-w,w)])
def onset(t,back=0.35,fwd=0.30,th=-36):
    i0=max(0,int((t-back)*100)); i1=min(len(env)-1,int((t+fwd)*100)); best=None
    for i in range(i0+6,i1):
        if env[i]>=th and env[i+1]>=th and (env[i-6:i]<th).all():
            if best is None or abs(i/100-t)<abs(best-t): best=i/100
    return best
# manual: answer start
fix={}
nq=len(hp)
first=[lineidx.index(li) for li in range(len(hp)+len(ap))]
last=[len(lineidx)-1-lineidx[::-1].index(li) for li in range(len(hp)+len(ap))]
# hand patch Absolutely not / I mean he
i=first[nq]; times[i]=[35.20,35.70]; times[i+1]=[35.72,36.26]; times[i+2]=[36.34,36.50]; times[i+3]=[36.50,36.72]; times[i+4]=[36.74,36.96]
lt=[]
for li in range(len(hp)+len(ap)):
    a=times[first[li]][0]; b=times[last[li]][1]
    o=onset(a)
    if o is not None and li!=nq: 
        times[first[li]][0]=o; a2=o
    else: a2=a
    lt.append([round(a2,2),round(b,2)])
    print(li, 'Q' if li<nq else 'A', lt[-1], 'whisper %.2f'%a, (hp+ap)[li][:50])
# monotonic clean
for i in range(1,len(times)):
    if times[i][0]<times[i-1][0]: times[i][0]=times[i-1][0]+0.01
    if times[i][1]<=times[i][0]: times[i][1]=times[i][0]+0.08
for i in range(len(lt)-1):
    if lt[i][1]>lt[i+1][0]-0.02: lt[i][1]=round(lt[i+1][0]-0.02,2)
json.dump([[canon[i],round(times[i][0],3),round(times[i][1],3)] for i in range(len(canon))],open('words.json','w'))
json.dump([[hp[i]]+lt[i] for i in range(nq)],open('qtimes.json','w'))
json.dump(lt[nq:],open('atimes.json','w'))
