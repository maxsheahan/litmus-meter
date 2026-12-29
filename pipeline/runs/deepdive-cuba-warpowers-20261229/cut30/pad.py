import subprocess,numpy as np,wave,sys
rd=lambda p,sr,ch,*o:np.frombuffer(subprocess.run(['ffmpeg','-v','error',*o,'-i',p,'-ac',str(ch),'-ar',str(sr),'-f','f32le','-'],capture_output=True).stdout,'f4')
s=rd('/tmp/ft/cbs-way.mp4',48000,1); n=int(.45*48000)
e=[(np.sqrt((s[i:i+n]**2).mean()),i) for i in range(0,len(s)-n,2400)]
e=[x for x in e if x[0]>1e-4]; r,i=min(e); print('tone from',round(i/48000,2),'at',round(20*np.log10(r),1),'dB')
tone=s[i:i+n]/r; f=2400; w=np.ones(n); w[:f]=np.linspace(0,1,f); w[-f:]=np.linspace(1,0,f); tone=tone*w
L=int(29.2*48000); pad=np.zeros(L)
for t,db in ((4.54,-34),(9.0,-31)):
    k=int(t*48000); pad[k:k+n]+=tone*10**(db/20)
o=wave.open('/tmp/l/pad.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(48000);o.writeframes((pad*32767).astype('<i2').tobytes());o.close()
