#!/usr/bin/env python3
"""Step 9 of the headlines video: the review page Max watches before any upload. No model calls.

Usage: python3 review.py <production.json> <work-dir> <out-dir>
Writes <out-dir>/index.html, cut-1080.mp4 (the file that uploads), cut-720.mp4 (preview), thumb.jpg (the exact
thumbnail that uploads, thumb_card's stamped render), stills/, and the lines with their timings and every check.
Upload from the WORK dir's thumb.jpg, never from <out-dir>: a shared folder can rewrite JPEG bytes and the stamp's
sha256 then fails (12-16).
"""
import html, json, os, shutil, subprocess, sys


def main():
    if len(sys.argv) != 4:
        print(__doc__); sys.exit(2)
    prod = json.load(open(sys.argv[1])); work, out = sys.argv[2], sys.argv[3]
    J = lambda *p: os.path.join(work, *p)
    os.makedirs(os.path.join(out, "stills"), exist_ok=True)
    shutil.copyfile(J("final.mp4"), os.path.join(out, "cut-1080.mp4"))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", J("final.mp4"), "-vf", "scale=720:-2", "-c:v", "libx264", "-crf", "24", "-c:a", "aac", "-b:a", "128k",
                    "-movflags", "+faststart", os.path.join(out, "cut-720.mp4")], check=True)
    shutil.copyfile(J("thumb.jpg"), os.path.join(out, "thumb.jpg"))
    cover = J("thumb-tiktok-cover.jpg")  # thumb_card.mjs writes it next to thumb.jpg (TikTok keeps only the centered 3:4)
    has_cover = os.path.exists(cover)
    if has_cover:
        shutil.copyfile(cover, os.path.join(out, "thumb-tiktok-cover.jpg"))
    stills = sorted(os.listdir(J("stills")))
    for s in stills:
        shutil.copyfile(J("stills", s), os.path.join(out, "stills", s))
    tc = prod.get("tiktok_caption") or {}
    if not str(tc.get("text", "")).strip() or not tc.get("hashtags"):
        print("review: production has no tiktok_caption; every video ships with its TikTok description"); sys.exit(1)
    caption = tc["text"].strip() + "\n\n" + " ".join(tc["hashtags"])
    open(os.path.join(out, "caption.txt"), "w").write(caption + "\n")
    tl = json.load(open(J("timeline.json"))); ck = json.load(open(J("checks.json")))
    voice = json.load(open(J("vo", "voice.json")))
    title = " ".join(prod["title"]["lines"]) if prod["title"].get("lines") else f'One {prod["title"]["noun"]}. {prod["title"]["count"]} headlines.'
    e = html.escape
    rows = "".join(f'<tr><td>{e(s["seg"])}</td><td>{tl["segs"][s["seg"]]["vs"]:.2f} s</td><td>{e(s["text"])}</td></tr>' for s in voice["segs"])
    mix = ck.get("mix", {})
    facts = [f'Length {tl["total"]:.2f} s ({tl["beats_total"]} beats at 91 BPM)', f'Loudness {mix.get("lufs")} LUFS, peak {mix.get("true_peak")} dBTP',
             f'Longest stretch with nothing moving {ck.get("longest_frozen")} s', f'Blank frames {ck.get("blank_count")}',
             f'Opening frame vs thumbnail: {ck.get("thumb_vs_opening")} levels apart (0 = identical)',
             f'Voice: {sum(1 for s in voice["segs"] if s.get("cached"))} of {len(voice["segs"])} lines reused, {voice.get("billed", 0)} characters billed']
    page = f"""<!doctype html><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><title>{e(title)} review</title>
<style>body{{font:16px/1.45 system-ui;margin:16px;background:#f3f1ec;color:#222;max-width:900px}}video{{width:100%;max-width:405px;background:#000}}
img.t{{width:270px;border:1px solid #ccc}}.st img{{width:160px;margin:0 6px 6px 0;border:1px solid #ccc}}td{{vertical-align:top;padding:4px 8px;border-bottom:1px solid #ddd}}</style>
<h1>{e(title)}</h1><p>{e(prod["date"])} · headlines video for review. Nothing is uploaded until Max says so.</p>
<video src="cut-720.mp4" controls playsinline poster="thumb.jpg"></video>
<h2>Thumbnail (this exact file uploads)</h2><img class=t src="thumb.jpg">
{'<h2>TikTok cover</h2><img class=t src="thumb-tiktok-cover.jpg">' if has_cover else ''}
<h2>TikTok description</h2><pre id=cap style="white-space:pre-wrap;background:#fff;border:1px solid #ccc;padding:10px">{e(caption)}</pre>
<button onclick="navigator.clipboard.writeText(document.getElementById('cap').innerText).then(()=>this.textContent='Copied')" style="font:700 16px system-ui;padding:10px 16px">Copy description</button> <a href="caption.txt" download>caption.txt</a>
<h2>Checks</h2><ul>{''.join(f'<li>{e(f)}</li>' for f in facts)}</ul>
<h2>Lines</h2><table>{rows}</table>
<h2>Stills</h2><div class=st>{''.join(f'<img src="stills/{e(s)}" title="{e(s)}">' for s in stills)}</div>
"""
    open(os.path.join(out, "index.html"), "w").write(page)
    print(json.dumps({"review": os.path.join(out, "index.html")}))


if __name__ == "__main__":
    main()
