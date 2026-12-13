# Kiss the Ring long form tape: number card gap, part, verdict gap per segment, then the ledger gap. Each part leveled to -23.5 LUFS.
import json, subprocess, os, re
T="/home/user/lf/tape"; O="/home/user/lf/build/seg"
def ff(*a): subprocess.run(["ffmpeg","-nostdin","-v","error","-y",*a],check=True)
def pr(f,*a): return subprocess.run(["ffprobe","-v","error",*a,f],capture_output=True,text=True).stdout.strip()
CARD,VERD,LEDG=4.0,5.0,14.0
segs=[("5","pirro","p5"),("4","hannity","p4"),("3","dolan","p3"),("2","mullin","p2"),("1","patel","p1")]
ENC=["-c:v","libx264","-crf","12","-preset","fast","-profile:v","high","-r","30","-video_track_timescale","15360","-c:a","pcm_s16le","-ar","48000","-ac","2"]
def lufs(f):
    e=subprocess.run(["ffmpeg","-nostdin","-i",f,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
def gap(name,d):
    f=os.path.join(O,name+".mov")
    if not os.path.exists(f):
        ff("-f","lavfi","-i","color=c=0xF1EFF0:s=1920x1080:r=30:d=%.4f"%d,"-f","lavfi","-i","anullsrc=r=48000:cl=stereo","-t","%.4f"%d,"-frames:v",str(round(d*30)),*ENC,f)
    return f
pieces=[];t=0.0
def add(kind,f,n,seg,num):
    global t
    pieces.append(dict(kind=kind,file=f,frames=n,at=round(t,4),secs=n/30,seg=seg,num=num)); t+=n/30
for num,name,src in segs:
    add("card",gap(f"{num}-card",CARD),round(CARD*30),name,num)
    s=os.path.join(T,src+".mov"); n=int(pr(s,"-count_packets","-select_streams","v","-show_entries","stream=nb_read_packets","-of","csv=p=0"))
    f=os.path.join(O,f"{num}-{name}.mov")
    if not os.path.exists(f):
        g=-23.5-lufs(s)
        ff("-i",s,"-vf","trim=start_frame=0:end_frame=%d,setpts=PTS-STARTPTS,format=yuv420p"%n,"-af","volume=%.2fdB,atrim=0:%.6f,asetpts=PTS-STARTPTS,apad=whole_dur=%.6f"%(g,n/30,n/30),"-frames:v",str(n),"-t","%.6f"%(n/30),*ENC,f)
        print(name,"gain %.2f dB"%g)
    add("part",f,n,name,num)
    add("verdict",gap(f"{num}-verdict",VERD),round(VERD*30),name,num)
add("ledger",gap("ledger",LEDG),round(LEDG*30),"ledger","")
lst=os.path.join(O,"concat.txt"); open(lst,"w").write("".join("file '%s'\n"%p["file"] for p in pieces))
J=os.path.join(O,"joined.mov")
if os.path.exists(J): os.remove(J)
ff("-f","concat","-safe","0","-i",lst,"-c","copy","-video_track_timescale","15360",J)
nf=int(pr(J,"-count_packets","-select_streams","v","-show_entries","stream=nb_read_packets","-of","csv=p=0"))
want=sum(p["frames"] for p in pieces)
vd=float(pr(J,"-select_streams","v","-show_entries","stream=duration","-of","csv=p=0")); ad=float(pr(J,"-select_streams","a","-show_entries","stream=duration","-of","csv=p=0"))
print("joined",nf,"want",want,"v %.4f a %.4f"%(vd,ad)); assert nf==want and abs(vd-ad)<1/30
json.dump(dict(pieces=pieces,end=want/30),open(os.path.join(O,"tape.json"),"w"),indent=1)
