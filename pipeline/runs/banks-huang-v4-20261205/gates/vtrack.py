import subprocess, json, sys, numpy as np
start=0.99; FO=0.04; LN="loudnorm=I=-14:TP=-1.5:LRA=11"
for end in map(float, sys.argv[1:]):
    cut=["-ss",str(start),"-to",str(end),"-i","clip.mp4"]
    m=subprocess.run(["ffmpeg","-hide_banner","-nostats",*cut,"-af",LN+":print_format=json","-f","null","-"],capture_output=True,text=True).stderr
    j=json.loads(m[m.rindex("{"):m.rindex("}")+1]); fade=f"{end-start-FO:.3f}"
    af=f"{LN}:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,afade=t=in:d=0.08,afade=t=out:st={fade}:d={FO}"
    raw=subprocess.run(["ffmpeg","-v","error",*cut,"-af",af,"-ar","48000","-ac","1","-f","s16le","-"],capture_output=True).stdout
    x=np.frombuffer(raw,np.int16).astype(float)/32768; w=240
    db=[20*np.log10(np.sqrt(np.mean(x[i:i+w]**2))+1e-9) for i in range(0,len(x)-w,w)]
    last=max(i for i,d in enumerate(db) if d>-70)*0.005+start
    print(f"end {end}: last audible at clip {last:.3f}; output length -> clip {start+len(x)/48000:.3f}")
