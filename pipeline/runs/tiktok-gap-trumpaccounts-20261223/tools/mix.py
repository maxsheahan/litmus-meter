import json,subprocess
tl=json.load(open('tl.json'));T=tl['total'];V=[l for l in tl['lines'] if 'i' in l]
ins=' -i /home/user/litmus-meter/pipeline/music/litmus-reading-take3-straight-bd9a4700.mp3 -i clip.wav'+''.join(f" -i vo/{l['i']:02d}.wav" for l in V)
def g(o):
    f=f'[{o+1}:a]highpass=f=70,volume=14.5dB,acompressor=threshold=0.125:ratio=2.5:attack=10:release=150,afade=t=in:d=0.02,afade=t=out:st=3.5:d=0.1,atrim=0:3.6[tr];'
    f+=''.join(f"[{k+o+2}:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.03,areverse,afade=t=in:d=0.06,areverse,adelay={int(l['start']*1000)}:all=1[v{k}];" for k,l in enumerate(V))
    return f+'[tr]'+''.join(f'[v{k}]' for k in range(len(V)))+(f"amix=inputs={len(V)+1}:normalize=0,acompressor=threshold=0.125:ratio=2:attack=15:release=200,apad=whole_dur={T}[vo];[vo]asplit[a1][a2];[{o}:a]aresample=48000,atrim=0:{T},volume=0.28[bed];"
     f"[bed][a1]sidechaincompress=threshold=0.05:ratio=4:attack=80:release=600[d];[d][a2]amix=inputs=2:normalize=0,afade=t=out:st={T-1.2}:d=1.2,alimiter=limit=0.28:attack=5:release=80:level=false")
o=subprocess.run(f'ffmpeg -hide_banner{ins} -filter_complex "{g(0)},loudnorm=I=-14.5:TP=-1.5:LRA=11:print_format=json[a]" -map [a] -f null -',shell=True,capture_output=True,text=True).stderr
m=json.loads(o[o.rindex('{'):o.rindex('}')+1])
ln=f"loudnorm=I=-14.5:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true:print_format=json"
r=subprocess.run(f'ffmpeg -hide_banner -y{ins} -filter_complex "{g(0)},{ln}[a]" -map [a] -ar 48000 -t {T} mix.wav',shell=True,capture_output=True,text=True).stderr
m=json.loads(r[r.rindex('{'):r.rindex('}')+1]);print(m['output_i'],m['output_tp'],m['normalization_type'])
