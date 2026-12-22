import json,subprocess
tl=json.load(open('/tmp/rcv/tl.json'));T=tl['total'];L=tl['lines']
def graph(o):
    fil=';'.join(f'[{k+o+1}:a]aresample=48000,afade=t=in:d=0.03,areverse,afade=t=in:d=0.06,areverse,adelay={int(l["start"]*1000)}:all=1[v{k}]' for k,l in enumerate(L))
    mix=''.join(f'[v{k}]' for k in range(len(L)))
    return (f'{fil};{mix}amix=inputs={len(L)}:normalize=0,acompressor=threshold=0.125:ratio=2.5:attack=15:release=200:makeup=1[vo];[vo]asplit[vo1][vo2];'
            f'[{o}:a]aresample=48000,atrim=0:{T},volume=0.30[bed];[bed][vo1]sidechaincompress=threshold=0.05:ratio=4:attack=80:release=600[duck];'
            f'[duck][vo2]amix=inputs=2:normalize=0,afade=t=out:st={T-1.4}:d=1.4,alimiter=limit=0.28:attack=5:release=80:level=false')
ins=' -i /home/user/litmus-meter/pipeline/music/litmus-reading-take3-straight-bd9a4700.mp3'+''.join(f' -i vo/{l["i"]:02d}.mp3' for l in L)
o=subprocess.run(f'ffmpeg -hide_banner{ins} -filter_complex "{graph(0)},loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json[a]" -map [a] -f null -',shell=True,capture_output=True,text=True,cwd='/tmp/rcv').stderr
m=json.loads(o[o.rindex('{'):o.rindex('}')+1]);print('pass1',m['input_i'],m['input_tp'])
ln=f"loudnorm=I=-14.5:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=json"
r=subprocess.run(f'ffmpeg -hide_banner -y -framerate 30 -i frames/%05d.jpg{ins} -filter_complex "{graph(1)},{ln}[a]" -map 0:v -map [a] -c:v libx264 -pix_fmt yuv420p -crf 18 -r 30 -c:a aac -b:a 192k -ar 48000 -t {T} final2.mp4',shell=True,capture_output=True,text=True,cwd='/tmp/rcv').stderr
m2=json.loads(r[r.rindex('{'):r.rindex('}')+1]);print('pass2',m2['output_i'],m2['output_tp'],m2['normalization_type'])
