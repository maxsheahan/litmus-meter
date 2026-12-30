"""Quiet room tone from the same NBC interview across the join at 4.0 s, so the opener does not stop dead."""
import subprocess,numpy as np,wave,os
C=os.path.dirname(os.path.abspath(__file__)); SR=48000
s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss','396.9','-t','2.0','-i',C+'/src/nbca.mp4','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4')
n=int(.9*SR); e=[(np.sqrt((s[i:i+n]**2).mean()),i) for i in range(0,len(s)-n,2400)]; e=[x for x in e if x[0]>1e-5]
r,i=min(e); print('tone',round(20*np.log10(r),1),'dB at',396.9+i/SR)
f=int(.4*SR); g=int(.2*SR); w=np.ones(n); w[:f]=10**(np.linspace(-26,0,f)/20); w[-g:]=np.linspace(1,0,g); tone=s[i:i+n]/r*w
pad=np.zeros(int(29.78*SR)); k=int(3.55*SR); pad[k:k+n]+=tone*10**(-31/20)
o=wave.open(C+'/work/pad.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((pad*32767).astype('<i2').tobytes());o.close()
