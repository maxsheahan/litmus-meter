import sys,glob,os,subprocess,json
from rapidocr_onnxruntime import RapidOCR
eng=RapidOCR()
out={}
for f in sorted(glob.glob('/tmp/tt/*.mp4')):
    n=os.path.basename(f)[:-4]; d=f'/tmp/tt/fr_{n}'; os.makedirs(d,exist_ok=True)
    subprocess.run(['ffmpeg','-loglevel','error','-y','-i',f,'-vf','fps=1/2,scale=720:-2','-q:v','3',f'{d}/%04d.jpg'],check=True)
    seen=[]
    for j in sorted(glob.glob(d+'/*.jpg')):
        t=(int(os.path.basename(j)[:4])-1)*2
        r,_=eng(j)
        for box,txt,sc in (r or []):
            if float(sc)<0.6 or len(txt)<3: continue
            if txt not in [s[1] for s in seen]: seen.append((t,txt))
    out[n]=seen
    print(n,len(seen),flush=True)
json.dump(out,open('/tmp/tt/ocr.json','w'),indent=0)
