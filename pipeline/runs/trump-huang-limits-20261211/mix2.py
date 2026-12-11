# Rebuild 1 (audio only): the report-card music. check_short items 31 and 37 (measured once stems were given) failed on mix-throughout.sh's
# card section: the variant, ducked 10:1 under the narration, swelled 11 to 20 LU between lines and sat 6 to 11 LU under the speech per page.
# This mix keeps mix-throughout.sh's footage section (voice + Straight bed, same filters) and changes the card section only:
# each narration take is set to the same loudness (linear gain), the variant runs at one steady level with no ducking, and it rises
# a few dB after the last line for the end-card tail (Max 2026-12-08), fading over the last 0.8 s.
import subprocess,sys,re,os,json
C=37.55;T=71.513;XF=1.2
starts=[37.95,42.05,47.15,55.65,59.65,67.15]
NAR=float(sys.argv[1]); VAR=float(sys.argv[2]); TAIL=float(sys.argv[3]); GAIN=float(sys.argv[4]); LIM=sys.argv[5]
M=os.environ['MUSIC']
def lufs(path,extra=[]):
    e=subprocess.run(["ffmpeg","-hide_banner","-nostats",*extra,"-i",path,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1])
ins=[];F="";mix="";last_end=0
for i,st in enumerate(starts,1):
    w=f"vo-v1/0{i}.wav"; g=NAR-lufs(w)
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",w])); last_end=st+d
    ins+=["-i",w]; F+=f"[{i+2}:a]aresample=48000,aformat=channel_layouts=mono,volume={g:.2f}dB,adelay={int(st*1000)}:all=1[n{i}];"; mix+=f"[n{i}]"
BED_END=round(C+XF,3);BED_FADE=round(C-0.2,3);VLEN=round(T-C+0.2,3);VDELAY=int((C-0.2)*1000)
up=last_end+0.1-(C-0.2)   # variant-local time the tail rise starts
G=f"""{F}{mix}amix=inputs=6:normalize=0:duration=longest,apad=whole_dur={T},atrim=0:{T},aformat=channel_layouts=stereo[nar];
[0:a]aresample=48000,aformat=channel_layouts=stereo,asplit=2[voice][vkey];
[1:a]atrim=0:{BED_END},asetpts=N/SR/TB,loudnorm=I=-31.0:TP=-9:LRA=7,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.6,afade=t=out:st={BED_FADE}:d={XF},apad=whole_dur={T}[bed0];
[bed0][vkey]sidechaincompress=threshold=0.1:ratio=2:attack=30:release=500:makeup=1[bed];
[2:a]atrim=0:{VLEN},asetpts=N/SR/TB,loudnorm=I=-17:TP=-2:LRA=7,aresample=48000,volume={VAR}dB,asplit=2[va][vb];
[vb]volume={10**(TAIL/20)-1:.4f},afade=t=in:st={up:.3f}:d=0.25[vb2];
[va][vb2]amix=inputs=2:normalize=0:duration=first,afade=t=in:d={XF},afade=t=out:st={T-C-0.6:.3f}:d=0.8,adelay={VDELAY}:all=1,aformat=channel_layouts=stereo,apad=whole_dur={T}[var]"""
base=["ffmpeg","-v","error","-y","-i","v2-card-voice.mp4","-i",M+"/litmus-reading-take3-straight-bd9a4700.mp3","-i",M+"/litmus-reading-downplaying-ff94f64e.mp3",*ins]
os.makedirs("stems",exist_ok=True)
r=subprocess.run(base+["-filter_complex",G+f";[voice][nar]amix=inputs=2:normalize=0:duration=first,volume={GAIN}dB[sp];[bed][var]amix=inputs=2:normalize=0:duration=first,volume={GAIN}dB[bd]","-map","[sp]","-t","71.5","stems/speech.wav","-map","[bd]","-t","71.5","stems/bed.wav"]); assert r.returncode==0
r=subprocess.run(base+["-filter_complex",G+f";[voice][bed][var][nar]amix=inputs=4:normalize=0:duration=first,volume={GAIN}dB,aresample=192000,alimiter=limit={LIM}:level=false,aresample=48000[a]","-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k","-movflags","+faststart","final.mp4"]); assert r.returncode==0
def win(p,a,b): 
    try: return lufs(p,["-ss",str(a),"-to",str(b)])
    except Exception: return None
wins={"take1":(37.97,41.69),"take2":(42.08,45.75),"take3":(47.19,54.96),"take4":(55.69,58.47),"take5":(59.67,65.98),"take6":(67.18,69.93),"gap12":(45.80,47.14),"gap34":(55.01,55.64),"gap45":(58.52,59.62),"gap56":(66.03,67.13),"pg lines":(37.80,46.97),"pg used":(47.13,59.47),"pg how":(59.63,67.13),"pg end":(67.13,71.50)}
for k,(a,b) in wins.items():
    sp=win("stems/speech.wav",a,b); bd=win("stems/bed.wav",a,b); print(f"{k:9s} speech {sp} bed {bd} under {None if sp is None or bd is None else round(sp-bd,1)}")
e=subprocess.run(["ffmpeg","-hide_banner","-nostats","-i","final.mp4","-af","ebur128=peak=true","-f","null","-"],capture_output=True,text=True).stderr
print(re.findall(r"I:\s+(-?[\d.]+) LUFS",e)[-1], re.findall(r"Peak:\s+(-?[\d.]+) dBFS",e)[-1])
