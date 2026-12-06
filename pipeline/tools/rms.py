import sys, subprocess, numpy as np
src, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3])
raw = subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-to",str(b),"-i",src,"-ac","1","-ar","48000","-f","s16le","-"],capture_output=True).stdout
x = np.frombuffer(raw, np.int16).astype(float)/32768
w = 240  # 5 ms
for i in range(0, len(x)-w, w):
    r = np.sqrt(np.mean(x[i:i+w]**2)); db = 20*np.log10(r+1e-9)
    print(f"{a+i/48000:.3f} {db:6.1f} " + "#"*max(0,int((db+70)/2)))
