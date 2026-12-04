import sys, subprocess, numpy as np
src,a,b,off=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); thr=float(sys.argv[5]) if len(sys.argv)>5 else -40
raw=subprocess.run(["ffmpeg","-v","error","-ss",str(a-off),"-to",str(b-off),"-i",src,"-ac","1","-ar","48000","-f","s16le","-"],capture_output=True).stdout
x=np.frombuffer(raw,np.int16).astype(float)/32768; w=240
db=[20*np.log10(np.sqrt(np.mean(x[i:i+w]**2))+1e-9) for i in range(0,len(x)-w,w)]
run=None
for i,d in enumerate(db+[0]):
    t=a+i*0.005
    if d<thr and run is None: run=t
    if d>=thr and run is not None:
        if t-run>=0.06: print(f"silence {run:.3f}-{t:.3f} ({t-run:.2f}s) min {min(db[int((run-a)/0.005):i]):.1f}")
        run=None
