"""Write production.json for a weekly top 5 Short from its build folder, so top5_check.py can gate it.

Usage: python3 make_production.py <build_dir> <snapshot.json> <out/production.json> [--date YYYY-MM-DD]

<build_dir> holds what the 2026-12-20 build wrote (copies under pipeline/top5/ref-2026-12-20/build/):
  timeline.json  {T, vids[[src, ss, dur, tpad]], dlg[[file, at, "vo"|"clip"]]}  (assemble.py)
  cards.json     {slots[{n, title, outlets, cards[{outlet, title, heat, lean, marks[{p, k}]}], pd, left}], ...}
  clips.json     [{n, src, ss, dur, caps[[a, b, text]], who, last_word?}]
  vo/lines.json  [{seg, text}]   segs: open, p5..p1 (name lines), c5..c1 (card lines), close
read_quotes come from the snapshot: every double-quoted phrase in the member's howItWasTold plus overplay.how
quotes, so a hot mark can be checked against the page's own read, never ours.
last_word (seconds into the clip where the last spoken word ends) comes from clips.json when present,
else from faster-whisper word times on the rendered clip.
"""
import json, os, re, subprocess, sys


def dur(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                         capture_output=True, text=True).stdout.strip()
    return float(out)


def last_word_end(path):
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"],
                         capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    segs, _ = WhisperModel("small.en", device="cpu", compute_type="int8").transcribe(x, word_timestamps=True)
    ends = [w.end for s in segs for w in s.words]
    return round(max(ends), 2) if ends else 0.0


def read_quotes(snapshot, outlet, title):
    for st in snapshot.get("stories", []):
        for m in st.get("members", []):
            # the page names feeds ("Breitbart — Politics"); the card names the outlet ("Breitbart")
            if m.get("outletName", "").split(" — ")[0] == outlet and m.get("title", "").strip() == title.strip():
                q = re.findall(r'"([^"]+)"', m.get("howItWasTold") or "")
                for h in ((m.get("overplay") or {}).get("how") or []):
                    q += [h["quote"]] if isinstance(h, dict) and h.get("quote") else re.findall(r'"([^"]+)"', str(h))
                return q
    return []


def build(bd, snapshot, date):
    tl = json.load(open(os.path.join(bd, "timeline.json")))
    cards = json.load(open(os.path.join(bd, "cards.json")))
    clips = {c["n"]: c for c in json.load(open(os.path.join(bd, "clips.json")))}
    lines = {l["seg"]: l["text"] for l in json.load(open(os.path.join(bd, "vo", "lines.json")))}
    at = {}
    for f, t, kind in tl["dlg"]:
        key = os.path.basename(f).rsplit(".", 1)[0] if kind == "vo" else ("clip" + f.split("/clips/")[1].split("/")[0] if "/clips/" in f else "cold")
        at[key] = (t, t + dur(f), f)
    seg = lambda k: {"text": lines[k], "at": round(at[k][0], 2), "end": round(at[k][1], 2)}
    slots = []
    for s in cards["slots"]:
        n = s["n"]
        c = clips[n]
        t0, t1, f = at[f"clip{n}"]
        lw = c.get("last_word")
        if lw is None:
            lw = last_word_end(f)
        slots.append({
            "n": n, "name": seg(f"p{n}"),
            "clip": {"at": round(t0, 2), "dur": round(t1 - t0, 3), "last_word": lw, "captions": c["caps"],
                     "source": os.path.basename(c["src"]), "ss": c.get("ss", 0), "who": c.get("who", "")},
            "voice": seg(f"c{n}"),
            "cards_list": [{"outlet": k["outlet"], "lean": k["lean"], "heat": k["heat"], "title": k["title"],
                            "read_quotes": read_quotes(snapshot, k["outlet"], k["title"]),
                            "marks": [{"p": m["p"], "k": m["k"]} for m in k.get("marks", [])]} for k in s["cards"]],
            "outlets": s.get("outlets"), "played_down": s.get("pd"), "left_out": s.get("left"),
        })
    return {"date": date, "total_s": round(tl["T"], 3), "cold_open": {"end": round(at["cold"][1], 2)},
            "open": seg("open"), "close": seg("close"), "slots": slots}


if __name__ == "__main__":
    a = sys.argv[1:]
    date = a[a.index("--date") + 1] if "--date" in a else ""
    p = build(a[0], json.load(open(a[1])), date)
    json.dump(p, open(a[2], "w"), indent=1, ensure_ascii=False)
    print("wrote", a[2], f"{p['total_s']:.1f} s")
