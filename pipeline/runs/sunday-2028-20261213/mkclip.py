#!/usr/bin/env python3
"""clip.mp4 for each segment from src.mp4 pieces (source-clip seconds); cuts sit in measured silence (rms.py, 5 ms)."""
import subprocess,sys,json
P={"sherrill":[(14.85,34.85)],
   "emanuel":[(12.64,36.25)],
   "raskin":[(9.62,26.69),(46.45,57.70)],
   "raimondo":[(7.25,25.03),(30.85,53.33)]}
for s,parts in P.items():
    if len(sys.argv)>1 and s not in sys.argv[1:]: continue
    fc=[];ins=[]
    for i,(a,b) in enumerate(parts):
        fc.append(f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS,fps=30,format=yuv420p[v{i}];[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000,afade=t=in:d=0.02,afade=t=out:st={b-a-0.03:.3f}:d=0.03[a{i}]")
    n=len(parts); fc.append("".join(f"[v{i}][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[v][a]")
    subprocess.run(["ffmpeg","-v","error","-y","-i",f"{s}/src.mp4","-filter_complex",";".join(fc),"-map","[v]","-map","[a]","-c:v","libx264","-preset","medium","-crf","16","-c:a","aac","-b:a","192k","-ar","48000",f"{s}/clip.mp4"],check=True)
    cum=0;m=[]
    for a,b in parts: m.append({"clip_from":round(cum,3),"src_from":a,"src_to":b}); cum+=b-a
    json.dump({"parts":m,"duration":round(cum,3)},open(f"{s}/cuts.json","w"),indent=1)
    print(s,round(cum,2))
