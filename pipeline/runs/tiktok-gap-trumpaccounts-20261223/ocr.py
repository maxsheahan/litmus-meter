import sys,subprocess,glob,os,re
f=sys.argv[1];n=os.path.basename(f)[:-4]
d=f'fr/{n}';os.makedirs(d,exist_ok=True)
subprocess.run(['ffmpeg','-v','error','-y','-i',f,'-vf','fps=1/2,scale=540:-2',f'{d}/%03d.jpg'])
from rapidocr_onnxruntime import RapidOCR
o=RapidOCR(intra_op_num_threads=1);seen=[]
for j in sorted(glob.glob(d+'/*.jpg')):
    r,_=o(j)
    for x in r or []:
        t=x[1].strip()
        if len(t)>3 and float(x[2])>.6 and t not in seen: seen.append(t)
open(f'{d}.txt','w').write(' | '.join(seen))
