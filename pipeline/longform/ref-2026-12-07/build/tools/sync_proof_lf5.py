# sync_proof_lf5.py <render.mp4> <tape.mov> <open_frames> <body_frame>...: for each body frame b, the offset o in -3..3 at which
# 60 render frames (output frame open+b+i) best match tape frames b+i+o, by sequential decode (no seeking), 160x90 gray, mean |diff|.
# The page's band (bottom 26%) and the top 18% (tags) are left out. Exact sync = best offset 0 with a clear margin.
import sys, subprocess, numpy as np
R, T, OPENF = sys.argv[1], sys.argv[2], int(sys.argv[3]); bs = [int(x) for x in sys.argv[4:]]
def rd(p, n):
    o = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-vf", "scale=160:90:flags=area,format=gray", "-frames:v", str(n), "-f", "rawvideo", "-"], capture_output=True).stdout
    return np.frombuffer(o, np.uint8).reshape(-1, 90, 160).astype(np.float32)
A = rd(R, OPENF + max(bs) + 70); B = rd(T, max(bs) + 70)
for b in bs:
    r = A[OPENF + b:OPENF + b + 60, 16:66, :]
    d = {o: float(np.abs(r - B[b + o:b + o + 60, 16:66, :]).mean()) for o in range(-3, 4)}
    best = min(d, key=d.get); motion = float(np.abs(np.diff(B[b:b + 60, 16:66], axis=0)).mean())
    print("body frame %d (output %.3f s): best offset %+d; mean |diff| %s; tape motion %.2f" % (b, (OPENF + b) / 30, best, " ".join("%+d:%.2f" % (o, v) for o, v in d.items()), motion))
