# Listen check: extract each proposed cut, transcribe with large-v3-turbo, print first/last words,
# plus the 1.2 s just outside each edge (what the cut leaves behind), and RMS dB of the 40 ms at each edge.
import subprocess, json, sys, os, wave, struct, math
M=os.path.expanduser("~/litmus-shorts-work/models-extra/ggml-large-v3-turbo.bin")
def cut(wav,a,b,out):
    subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{a:.3f}","-to",f"{b:.3f}","-i",wav,"-ar","16000","-ac","1",out],check=True)
def tx(w):
    subprocess.run(["whisper-cli","-m",M,"-f",w,"-oj","-of",w[:-4],"-np"],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    return " ".join(s["text"].strip() for s in json.load(open(w[:-4]+".json"))["transcription"])
def rms(wav,t):
    out=subprocess.run(["ffmpeg","-v","error","-ss",f"{max(t-0.02,0):.3f}","-t","0.04","-i",wav,"-f","s16le","-ac","1","-ar","48000","-"],capture_output=True).stdout
    n=len(out)//2
    if not n: return None
    v=struct.unpack(f"<{n}h",out); r=math.sqrt(sum(x*x for x in v)/n)
    return round(20*math.log10(max(r,1)/32768),1)
for name,wav,off,a,b in json.load(open(sys.argv[1])):
    la,lb=a-off,b-off
    o=f"verify/{name}.wav"; cut(wav,la,lb,o); t=tx(o)
    cut(wav,max(la-4,0),la,f"verify/{name}-before.wav"); cut(wav,lb,lb+4,f"verify/{name}-after.wav")
    print(f"== {name} {a}-{b} ({b-a:.2f}s) edge dB in/out: {rms(wav,la)} / {rms(wav,lb)}")
    print("  BEFORE IN:", tx(f"verify/{name}-before.wav")[-160:])
    print("  FIRST:", t[:170]); print("  LAST:", t[-170:])
    print("  AFTER OUT:", tx(f"verify/{name}-after.wav")[:160])
