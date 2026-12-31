"""The two clips stop dead when they are cut. Put back each recording's own next moments (no words in them) so they ring out."""
import subprocess,numpy as np,wave,os,sys
C=os.path.dirname(os.path.abspath(__file__));SR=48000
def src(f,a,d): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(d),'-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,'f4').copy()
pad=np.zeros(int(29.22*SR))
def put(x,at,db,fi,fo):
    n=len(x);w=np.ones(n);a=int(fi*SR);b=int(fo*SR);w[:a]=np.linspace(0,1,a);w[-b:]=np.linspace(1,0,b);k=int(at*SR);pad[k:k+n]+=x*w*10**(db/20)
for a in eval(sys.argv[1]): put(src(*a[:3]),*a[3:])
o=wave.open(C+'/work/pad.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((np.clip(pad,-1,1)*32767).astype('<i2').tobytes());o.close()
