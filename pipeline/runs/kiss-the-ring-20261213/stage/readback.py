#!/usr/bin/env python3
"""Wait for a video's processing, then read back its custom thumbnail and compare it to the approved file.
Usage: readback.py <video_id> <approved_thumb.jpg>. Prints JSON; exit 1 if the live thumbnail does not match."""
import json, sys, time, io, urllib.request, os
sys.path.insert(0, '/home/user/litmus-meter/pipeline/tools')
from upload_youtube import access_token
from PIL import Image, ImageChops, ImageStat
vid, appr = sys.argv[1], sys.argv[2]
tok = access_token()
def get(url):
    r = urllib.request.Request(url, headers={"Authorization": "Bearer " + tok}); return urllib.request.urlopen(r, timeout=30).read()
for i in range(60):
    d = json.loads(get(f"https://www.googleapis.com/youtube/v3/videos?part=status,processingDetails,snippet&id={vid}"))
    it = d["items"][0]; st = it.get("processingDetails", {}).get("processingStatus") or it["status"].get("uploadStatus")
    if st in ("succeeded", "processed"): break
    time.sleep(10)
th = it["snippet"]["thumbnails"]; best = (th.get("maxres") or th.get("standard") or th.get("high"))["url"]
live = Image.open(io.BytesIO(urllib.request.urlopen(best + "?t=%d" % time.time(), timeout=30).read())).convert("L")
ref = Image.open(appr).convert("L")
w, h = live.size
# YouTube serves a vertical custom thumbnail as maxres 1280x720: the image at full height, centered, over a blurred copy
cw = round(h * ref.width / ref.height); x = (w - cw) // 2
live = live.crop((x, 0, x + cw, h)); ref = ref.resize((cw, h))
diff = ImageStat.Stat(ImageChops.difference(live, ref)).mean[0]
ok = diff < 12
print(json.dumps({"video_id": vid, "processing": st, "thumb_url": best, "mean_luma_diff": round(diff, 2), "match": ok}))
sys.exit(0 if ok else 1)
