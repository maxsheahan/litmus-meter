import json,subprocess as sp
P=json.load(open('/tmp/s3/cards-plan.json'))['plan']
vids=[];t=0;dlg=[]
def dur(f): return float(sp.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f],capture_output=True,text=True).stdout)
def add(f,ss,d,pad=0):
    global t; vids.append((f,ss,d,pad)); t0=t; t+=d+pad; return t0
a=add('/tmp/t5/coldopen.mp4',0,9.95); dlg.append(('/tmp/t5/coldopen.mp4',a,'clip'))
a=add('/tmp/t5/intro.mp4',0,4.4,0.35); dlg.append(('/tmp/s3/vo/open.wav',a+0.15,'vo')); bed_at=a
for p in P:
    d=round(p['end']-p['start'],3); a=add('/tmp/s3/cards.mp4',p['start'],d)
    if p['id']=='sname': dlg.append((f"/tmp/s3/vo/p{p['n']}.wav",a+0.15,'vo'))
    if p['id']=='sslot': dlg.append((f"/tmp/s3/vo/c{p['n']}.wav",a+0.2,'vo'))
    if p['id']=='sclose': dlg.append(('/tmp/s3/vo/close.wav',a+0.2,'vo'))
    if p['id']=='sname':
        f=f"/tmp/s3/clips/{p['n']}/clip.mov"; a=add(f,0,round(dur(f),3)); dlg.append((f,a,'clip'))
# fix order: clip must come after sname, already appended right after sname
T=round(t,3); json.dump({'T':T,'vids':vids,'dlg':dlg,'bed_at':bed_at},open('/tmp/s3/timeline.json','w'),indent=1)
args=['ffmpeg','-v','error','-y'];fc=[]
for i,(f,ss,d,pad) in enumerate(vids):
    args+=['-ss',str(ss),'-t',str(d),'-i',f]
    tp=f',tpad=stop_mode=clone:stop_duration={pad}' if pad else ''
    fc.append(f'[{i}:v]fps=30,setpts=PTS-STARTPTS,format=yuv420p,setsar=1,trim=duration={d}{tp}[v{i}]')
fc.append(''.join(f'[v{i}]' for i in range(len(vids)))+f'concat=n={len(vids)}:v=1:a=0[vo]')
sp.run(args+['-filter_complex',';'.join(fc),'-map','[vo]','-c:v','libx264','-crf','18','-preset','veryfast','/tmp/s3/video.mp4'],check=True)
args=['ffmpeg','-v','error','-y'];fc=[]
for i,(f,at,k) in enumerate(dlg):
    args+=['-i',f]; ln='loudnorm=I=-16:TP=-2:LRA=11' if k=='clip' else 'loudnorm=I=-15:TP=-2:LRA=11'
    fc.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,{ln},aresample=48000,adelay={int(at*1000)}:all=1[d{i}]')
fc.append(''.join(f'[d{i}]' for i in range(len(dlg)))+f'amix=inputs={len(dlg)}:normalize=0,apad,atrim=duration={T}[dl]')
sp.run(args+['-filter_complex',';'.join(fc),'-map','[dl]','-c:a','pcm_s16le','/tmp/s3/dialog.wav'],check=True)
print(T)
