import sys, subprocess, numpy as np
src,off=sys.argv[1],float(sys.argv[2])
raw=subprocess.run(["ffmpeg","-v","error","-i",src,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(float)/32768; sr=16000
def f0(a,b,step=0.04):
    res=[]
    for t in np.arange(a,b,step):
        i=int((t-off)*sr); fr=x[i:i+640]
        if len(fr)<640: break
        e=20*np.log10(np.sqrt(np.mean(fr**2))+1e-9)
        if e<-40: res.append((t,e,None)); continue
        fr=fr-fr.mean(); ac=np.correlate(fr,fr,'full')[639:]
        lo,hi=int(sr/300),int(sr/70); k=lo+np.argmax(ac[lo:hi])
        res.append((t,e,sr/k if ac[k]>0.4*ac[0] else None))
    return res
mode=sys.argv[3]
if mode=="med":
    for a,b,lab in [(9705.3,9726.5,"Banks Q1"),(9758.9,9766.5,"Banks follow-up"),(9728.5,9758.5,"Huang A1"),(9790,9815,"later mixed")]:
        v=[p for _,_,p in f0(a,b) if p]; print(lab, "median F0", round(np.median(v)), "IQR", np.percentile(v,[25,75]).round(), "n",len(v))
else:
    a,b=float(sys.argv[4]),float(sys.argv[5])
    for t,e,p in f0(a,b,0.04): print(f"{t:.2f} {e:6.1f} {'' if p is None else round(p)}")
