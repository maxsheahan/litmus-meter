# ledger_thumbs_lf2.py (2026-12-07, BRIEF-v4b 5'): one clean thumbnail per segment for the ledger end card, from the TAPE
# (seg-lf1/joined-lf1L.mov: the source footage only, no page, no overlays), cropped 16:9 around the speaker, 392x220 (drawn 196x110 at 2x).
import subprocess, os, json, base64
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(B, "ledger-thumbs"); os.makedirs(OUT, exist_ok=True)
# num: (tape seconds, crop x, crop y) - crop 1152x648 of the 1920x1080 frame, chosen from a contact strip of candidate frames
PICK = {5: (35.0, 424, 0), 4: (153.0, 344, 0), 3: (255.0, 344, 76), 2: (381.0, 464, 0), 1: (452.0, 0, 0)}
res = {}
for n, (t, x, y) in PICK.items():
    f = os.path.join(OUT, "thumb-%d-v1.jpg" % n)
    subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", "%.3f" % t, "-i", os.path.join(B, "seg-lf1/joined-lf1L.mov"), "-frames:v", "1",
                    "-vf", "crop=1152:648:%d:%d,scale=392:220:flags=lanczos" % (x, y), "-q:v", "3", f], check=True)
    res[str(n)] = dict(file=os.path.relpath(f, B), tape_s=t, crop=[x, y, 1152, 648], data="data:image/jpeg;base64," + base64.b64encode(open(f, "rb").read()).decode())
json.dump(res, open(os.path.join(OUT, "thumbs-v1.json"), "w"))
print({k: (v["file"], len(v["data"])) for k, v in res.items()})
