#!/usr/bin/env python3
"""Compile N built single-exchange (kind A) specs into ONE kind C "compilation" spec and its tape.

Usage: compile_spec.py <manifest.json> <out-dir> [--spec-only]

Max, 2026-12-10: "let's build the compilation producer." The ruled rotation (2026-12-08) names four formats the
single-exchange Producer cannot build: same question many answers, talking-point echo, then vs now, the weekly countdown.
template-meter48+ already draws them (spec.clips[].seg, spec.slates, lines[].key, spec.count_segs, spec.env); this tool
writes that spec from segments the kind A steps already built and gated.

It never scores anything. Every call, count and word on screen comes from a segment's own spec (its three runs and its
duck reading). A call the manifest names is checked against those numbers and refused when they do not carry it.

manifest.json:
  { "format": "same-question" | "echo" | "then-vs-now" | "countdown",
    "question": "...",            same-question, then-vs-now: the shared question in plain words (the header)
    "phrase": "...",              echo: the phrase; it must be heard in every segment's captions
    "numbering": "up" | "down" | "none",   default: down for a countdown, none for then-vs-now (Max 2026-12-10:
                                  "We don't need to number the Trump then and now"; the dates label them), up otherwise
    "slate_secs": 3.0,            the verdict card after each segment
    "scored_on": "December 10",   for the source line
    "segments": [ { "spec": "seg1/spec-v1.json",      a built kind A spec; its voice.file is the segment's clip
                    "credit": "NBC News, Meet the Press",   the source's own name (required, one per segment)
                    "window": [12.4, 31.9],           optional: clip seconds to keep; both ends measured in silence
                    "call": "ducked" | "answered" | "played down" | "played up" | "straight",   optional
                    "why": "one plain line under the call",                                      optional
                    "when": "2019",                   then-vs-now only: the year or date label
                    "name": "...", "role": "...",      optional: the slate's name and role lines
                    "key_line": "kirk-c3" } ] }       optional: the line id that carries the segment's call (default: the first that fits)

Writes <out-dir>/tape.mp4 (every segment at one size and loudness, a gap in page paper after each for its verdict card),
<out-dir>/spec-c-v1.json and <out-dir>/compile-report.json. Exit 0, or 1 with every problem listed and nothing written."""
import argparse, copy, json, os, re, subprocess, sys

FPS = 30
TAPE_W, TAPE_H = 1280, 720
GAP_COLOR = "0xF1EFF0"            # template --gap: the slate takes the color of the tape's gap frames (v50 (14))
SEG_LUFS = -16.0                  # every segment brought to one loudness before render23's single loudnorm pass
MAX_TOTAL_S = 180.0               # YouTube Shorts cap
OPEN_S, ENDCARD_S = 2.5, 3.2      # the opening card the Producer prepends; the template's default end card
FORMATS = {"same-question": (3, 6), "echo": (3, 8), "then-vs-now": (2, 2), "countdown": (3, 6)}
# call -> (slate stamp class, stamp words). "" is the solid ink stamp the 2026-12-07 countdown used for a duck.
CALLS = {"ducked": ("", "Ducked"), "answered": ("o", "Answered"), "played down": ("d", "Played it down"),
         "played up": ("u", "Played it up"), "straight": ("s", "Straight")}
TIME_FIELDS = ("at", "until", "call_at")


def q(t):
    """a time on the 30 fps grid, so segment offsets and the tape agree to the frame"""
    return round(round(t * FPS) / FPS, 4)


def norm(s):
    return re.sub(r"[^a-z0-9 ]", "", re.sub(r"\s+", " ", (s or "").lower())).strip()


def is_duck(chip):
    return chip.get("kind") in ("duck", "half")


def segment(seg, spec, k, problems):
    """one segment's kept lines and clips on its own clip clock, its answerer, its numbers and its call"""
    tag = "segment %d (%s)" % (k + 1, seg.get("spec"))
    if str(spec.get("kind", "")).strip().upper().startswith("C"):
        problems.append("%s: is itself a compilation spec" % tag); return None
    clips, lines, v = spec.get("clips") or [], spec.get("lines") or [], spec.get("voice") or {}
    if not clips or not lines or "start" not in v or "end" not in v:
        problems.append("%s: needs voice.start, voice.end, clips and lines" % tag); return None
    a, b = (seg.get("window") or [v["start"], v["end"]])
    if not (v["start"] - 1e-6 <= a < b <= v["end"] + 1e-6):
        problems.append("%s: window %s is outside the clip's footage %.2f-%.2f" % (tag, [a, b], v["start"], v["end"])); return None
    answerers = []
    for c in clips:
        if not c.get("question") and c["speaker"] not in answerers: answerers.append(c["speaker"])
    if len(answerers) != 1:
        problems.append("%s: one answerer per segment, found %s" % (tag, answerers or "none")); return None
    spk = answerers[0]
    keep = []
    for l in lines:
        if l["until"] <= a + 1e-6 or l["at"] >= b - 1e-6: continue
        if l["at"] < a - 1e-6 or l["until"] > b + 1e-6:
            problems.append("%s: the window cuts through the caption \"%s\" (%.2f-%.2f)" % (tag, l["text"][:50], l["at"], l["until"])); continue
        keep.append(copy.deepcopy(l))
    kc = [copy.deepcopy(c) for c in clips if c["at"] < b - 1e-6]
    before = [c for c in kc if c["at"] <= a + 1e-6]
    kc = ([before[-1]] if before else []) + [c for c in kc if c["at"] > a + 1e-6]
    if not kc or not any(not c.get("question") for c in kc):
        problems.append("%s: no answer footage inside the window" % tag); return None
    kc[0]["at"] = max(kc[0]["at"], a)
    heads = [l for l in keep if l.get("call") and not l.get("cont") and l["speaker"] == spk]
    if not heads:
        problems.append("%s: no scored line by %s inside the window, so the meter has no call to show" % (tag, spk)); return None
    for h in heads: h.setdefault("chips", [])
    down = sum(h["call"] == "downplaying" for h in heads); up = sum(h["call"] == "overplaying" for h in heads)
    ducked = sum(any(is_duck(c) for c in h["chips"]) for h in heads); n = len(heads)
    call = seg.get("call")
    if call is None:   # no new scoring: the larger side of the segment's own count, a duck only when no line went up or down
        call = "played up" if up > down else "played down" if down else "ducked" if ducked else "straight"
    ok = {"ducked": ducked >= 1, "answered": ducked == 0, "played down": down >= 1 and down >= up,
          "played up": up >= 1 and up >= down, "straight": down == 0 and up == 0 and ducked == 0}
    if call not in CALLS:
        problems.append("%s: call %r is not one of %s" % (tag, call, sorted(CALLS))); return None
    if not ok[call]:
        problems.append("%s: call %r is not carried by the segment's own readings (%d claims: %d down, %d up, %d ducked)" % (tag, call, n, down, up, ducked)); return None
    pick = {"ducked": lambda h: any(is_duck(c) for c in h["chips"]), "played down": lambda h: h["call"] == "downplaying",
            "played up": lambda h: h["call"] == "overplaying"}.get(call, lambda h: True)
    key = next(h for h in heads if pick(h))
    if seg.get("key_line"):   # 2026-12-10 (popular-vote audit v1, item 1): "answered" lands on the first head by default, which can be an
        # aside the meter scored ("I liked what he said."); the manifest may name the head that carries the call, checked against the call
        kh = next((h for h in heads if h.get("id") == seg["key_line"]), None)
        if kh is None or not pick(kh):
            problems.append("%s: key_line %r is not a head that carries the call %r" % (tag, seg["key_line"], call)); return None
        key = kh
    dropped = 0
    for h in heads:   # one call per segment (Max 2026-12-07): the key head carries it, every other head keeps heat, appeal and its bar
        if h is key:
            h["key"] = True
            if call == "ducked":
                dropped += sum(not is_duck(c) for c in h["chips"]); h["chips"] = [c for c in h["chips"] if is_duck(c)][:1]; h["badge"] = False
            elif call == "answered":
                dropped += len(h["chips"]); h["chips"] = [{"kind": "answered", "label": "Answered the question", "source": "D1 duck reading: no duck in the segment"}]; h["badge"] = False
            else:
                dropped += sum(is_duck(c) for c in h["chips"]); h["chips"] = [c for c in h["chips"] if not is_duck(c)]; h.pop("badge", None)
        else:
            dropped += len(h["chips"]); h["chips"] = []; h["badge"] = False; h.pop("key", None)
    col = next((c for c in ((spec.get("card") or {}).get("columns") or []) if c.get("speaker") == spk), {})
    who = next((c.get("who") for c in kc if not c.get("question") and c.get("who")), "")
    role = seg.get("role") or col.get("role") or re.sub(r"<[^>]+>", "", who.split("</b>")[-1]).strip()
    count = "%d of %d claims" % (down if call == "played down" else up, n) if call in ("played down", "played up") else ""
    return dict(spec=spec, seg=seg, a=a, b=b, dur=q(b - a), speaker=spk, lines=keep, clips=kc, call=call, key=key,
                n=n, down=down, up=up, ducked=ducked, dropped=dropped, name=seg.get("name") or col.get("name") or spk, role=role, count=count)


def compile_spec(manifest, specs):
    """(spec, report, problems) from a manifest and its segments' loaded specs. Pure: no files, no ffmpeg."""
    problems = []
    fmt = manifest.get("format")
    segs_in = manifest.get("segments") or []
    if fmt not in FORMATS:
        return None, None, ["format %r is not one of %s" % (fmt, sorted(FORMATS))]
    lo, hi = FORMATS[fmt]
    if not (lo <= len(segs_in) <= hi):
        problems.append("%s takes %d to %d segments, the manifest has %d" % (fmt, lo, hi, len(segs_in)))
    if len(specs) != len(segs_in):
        return None, None, problems + ["%d specs loaded for %d segments" % (len(specs), len(segs_in))]
    if fmt in ("same-question", "then-vs-now") and not (manifest.get("question") or "").strip():
        problems.append("%s needs manifest.question, the shared question in plain words" % fmt)
    if fmt == "echo" and not (manifest.get("phrase") or "").strip():
        problems.append("echo needs manifest.phrase")
    for k, s in enumerate(segs_in):
        if not (s.get("credit") or "").strip(): problems.append("segment %d: no credit (the source's own name)" % (k + 1))
    built = [segment(s, sp, k, problems) for k, (s, sp) in enumerate(zip(segs_in, specs))]
    if problems or any(x is None for x in built):
        return None, None, problems
    tpls = {x["spec"].get("template") for x in built}
    if len(tpls) != 1:
        problems.append("segments were built on different templates: %s" % sorted(map(str, tpls)))
    speakers = [x["speaker"] for x in built]
    if fmt == "same-question" and len(set(speakers)) != len(speakers):
        problems.append("same-question needs a different person in every segment, found %s" % speakers)
    if fmt == "then-vs-now":
        if len(set(speakers)) != 1: problems.append("then-vs-now is one person twice, found %s" % speakers)
        whens = [(s.get("when") or "").strip() for s in segs_in]
        if not all(whens) or len(set(whens)) != len(whens): problems.append("then-vs-now needs a different `when` on each segment, found %s" % whens)
    if fmt == "echo":
        ph = norm(manifest["phrase"])
        for k, x in enumerate(built):
            said = " ".join(norm(l.get("full_text") or l["text"]) for l in x["lines"] if l["speaker"] == x["speaker"])
            if ph not in said: problems.append("segment %d: the phrase \"%s\" is not in %s's captions" % (k + 1, manifest["phrase"], x["speaker"]))
    slate_secs = float(manifest.get("slate_secs", 3.0))
    numbering = manifest.get("numbering") or ("down" if fmt == "countdown" else "none" if fmt == "then-vs-now" else "up")
    if numbering not in ("up", "down", "none"): problems.append("numbering %r is not up, down or none" % numbering)
    N = len(built)
    lines, clips, slates, count_segs, answered, plan, rep = [], [], [], [], [], [], []
    o = 0.0
    for k, x in enumerate(built):
        sg = k + 1; num = None if numbering == "none" else str(N - k if numbering == "down" else sg)
        sh = lambda t, x=x, o=o: round(o + (t - x["a"]), 3)
        for l in x["lines"]:
            for f in TIME_FIELDS:
                if l.get(f) is not None: l[f] = sh(l[f])
            if l.get("id") is not None: l["id"] = "s%d-%s" % (sg, l["id"])
            for m in (l.get("marks") or []) + ([l["mark"]] if l.get("mark") else []):
                for f in ("at0", "at1"):
                    if m.get(f) is not None: m[f] = sh(m[f])
            for c in l.get("chips") or []:
                if c.get("at") is not None: c["at"] = sh(c["at"])
            lines.append(l)
        src = os.path.basename((x["spec"].get("voice") or {}).get("video") or (x["spec"].get("voice") or {}).get("file") or "")
        for c in x["clips"]:
            c["at"] = sh(c["at"]); c["seg"] = sg; c["src"] = "%d:%s" % (sg, src)
            if num is not None: c["num"] = num
            if fmt in ("same-question", "then-vs-now"): c["asked"] = manifest["question"]
            if fmt == "then-vs-now": c["label"] = segs_in[k]["when"]
            if fmt == "echo": c["label"] = "Talking point"; c["asked"] = "“%s”" % manifest["phrase"]
            clips.append(c)
        cls, stamp = CALLS[x["call"]]
        row = {"stamp": stamp, "c": cls}
        if x["count"]: row["k"] = x["count"]
        sl = {"at": round(o + x["dur"], 3), "secs": slate_secs, "num": num or "", "name": x["name"], "role": x["role"], "rows": [row]}
        if (x["seg"].get("why") or "").strip(): sl["line"] = x["seg"]["why"].strip()
        slates.append(sl)
        if x["call"] in ("played down", "played up"): count_segs.append(sg)
        if x["call"] == "answered": answered.append(sg)
        plan.append(dict(seg=sg, a=x["a"], dur=x["dur"], offset=round(o, 4), gap=slate_secs))
        rep.append(dict(seg=sg, num=num, speaker=x["speaker"], call=x["call"], claims=x["n"], down=x["down"], up=x["up"], ducked=x["ducked"],
                        key_line=x["key"]["text"], chips_not_shown=x["dropped"], credit=x["seg"]["credit"].strip(), window=[x["a"], x["b"]], offset=round(o, 4)))
        o = q(o + x["dur"] + slate_secs)
    total = OPEN_S + o + ENDCARD_S
    if total > MAX_TOTAL_S:
        problems.append("%.1f s with the opening and end card: over the %d s Shorts cap; drop a segment or tighten the windows" % (total, MAX_TOTAL_S))
    if problems:
        return None, None, problems
    first = built[0]["spec"]
    credits = []
    for s in segs_in:
        if s["credit"].strip() not in credits: credits.append(s["credit"].strip())
    spec = {
        "kind": "C", "format": fmt, "template": first["template"], "speaker": built[0]["speaker"],
        "occasion": manifest.get("occasion") or "",
        "voice": {"file": "tape.mp4", "video": "tape.mp4", "start": 0.0, "end": round(o, 4), "fade_out": 0.04,
                  "cut_note": "tape.mp4 built by compile_spec.py: " + "; ".join("seg %d = %s %.2f-%.2f at tape %.2f" % (p["seg"], r["credit"], p["a"], p["a"] + p["dur"], p["offset"]) for p, r in zip(plan, rep))},
        "source_line": "Video: " + "; ".join(credits) + "." + (" Scored by the LITMUS meter on %s." % manifest["scored_on"] if manifest.get("scored_on") else ""),
        "tagDelay": first.get("tagDelay", 0.1),
        "lines": lines, "clips": clips, "slates": slates, "count_segs": count_segs,
        "answer_row": {"ducked": sum(r["ducked"] for r in rep), "answered": answered},
        "hold": {"secs": 0},
        "endcard": copy.deepcopy(first.get("endcard") or {"lead": "Read the full story", "url": "litmustimes.com"}),
        "narration_mode": "none",
        "compiled_from": [dict(spec=s["spec"], credit=s["credit"]) for s in segs_in],
    }
    for f in ("question", "phrase"):
        if manifest.get(f): spec[f] = manifest[f]
    report = dict(format=fmt, segments=rep, tape_seconds=round(o, 3), total_seconds=round(total, 2), numbering=numbering, plan=plan,
                  note="calls, counts and words come from each segment's own spec; nothing was scored here")
    return spec, report, []


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0: sys.exit("command failed: %s\n%s" % (" ".join(cmd[:6]), r.stderr[-1500:]))
    return r


def build_tape(plan, sources, out, work):
    """each segment cut to its window at 1280x720, 30 fps, one loudness (two-pass loudnorm), then a silent gap in page paper"""
    parts = []
    for p, src in zip(plan, sources):
        cut = ["-ss", "%.4f" % p["a"], "-t", "%.4f" % p["dur"], "-i", src]
        m = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", *cut, "-af", "loudnorm=I=%s:TP=-2:LRA=11:print_format=json" % SEG_LUFS, "-f", "null", "-"], capture_output=True, text=True)
        j = json.loads(m.stderr[m.stderr.rindex("{"):m.stderr.rindex("}") + 1])
        ln = "loudnorm=I=%s:TP=-2:LRA=11:measured_I=%s:measured_TP=%s:measured_LRA=%s:measured_thresh=%s:offset=%s:linear=true" % (
            SEG_LUFS, j["input_i"], j["input_tp"], j["input_lra"], j["input_thresh"], j["target_offset"])
        part = os.path.join(work, "seg%d.mp4" % p["seg"])
        vf = "fps=%d,scale=%d:%d:force_original_aspect_ratio=decrease,pad=%d:%d:(ow-iw)/2:(oh-ih)/2,setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=1,trim=duration=%.4f,setpts=PTS-STARTPTS" % (FPS, TAPE_W, TAPE_H, TAPE_W, TAPE_H, p["dur"])
        af = "%s,aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.04,afade=t=out:st=%.4f:d=0.04,apad,atrim=duration=%.4f,asetpts=N/SR/TB" % (ln, max(0, p["dur"] - 0.04), p["dur"])
        run(["ffmpeg", "-v", "error", "-y", *cut, "-vf", vf, "-af", af, "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-r", str(FPS), "-c:a", "pcm_s16le", "-f", "matroska", part])
        gap = os.path.join(work, "gap%d.mkv" % p["seg"])
        run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "color=c=%s:s=%dx%d:r=%d:d=%.4f" % (GAP_COLOR, TAPE_W, TAPE_H, FPS, p["gap"]),
             "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "%.4f" % p["gap"], "-vf", "format=yuv420p,setsar=1",
             "-c:v", "libx264", "-preset", "medium", "-crf", "14", "-r", str(FPS), "-c:a", "pcm_s16le", "-f", "matroska", gap])
        parts += [part, gap]
    ins = [x for f in parts for x in ("-i", f)]
    graph = "".join("[%d:v][%d:a]" % (i, i) for i in range(len(parts))) + "concat=n=%d:v=1:a=1[v][a]" % len(parts)
    run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", graph, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "14",
         "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out])


def envelope(tape, fps=15):
    """the tape's speech envelope for the needle's talk bounce (template v48 (10)): one digit 0-9 per 1/15 s from the RMS"""
    import array, math
    sr = 8000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", tape, "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"], capture_output=True)
    if raw.returncode != 0: sys.exit("envelope: ffmpeg failed")
    pcm = array.array("h"); pcm.frombytes(raw.stdout[:len(raw.stdout) // 2 * 2])
    step = sr // fps
    db = []
    for i in range(0, len(pcm) - step + 1, step):
        w = pcm[i:i + step]; db.append(20 * math.log10(math.sqrt(sum(x * x for x in w) / step) / 32768 + 1e-9))
    if not db: return {"fps": fps, "v": ""}
    top = sorted(db)[int(len(db) * 0.95)]   # 9 = the loud speech of this tape, 0 = 30 dB under it
    return {"fps": fps, "v": "".join(str(max(0, min(9, round(9 * (d - (top - 30)) / 30)))) for d in db)}


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("manifest"); ap.add_argument("out"); ap.add_argument("--spec-only", action="store_true", help="write the spec and report, build no tape (no speech envelope)")
    a = ap.parse_args()
    manifest = json.load(open(a.manifest)); base = os.path.dirname(os.path.abspath(a.manifest))
    paths = [os.path.join(base, s.get("spec", "")) for s in manifest.get("segments") or []]
    missing = [p for p in paths if not os.path.isfile(p)]
    if missing: print("PROBLEMS:", *["spec not found: " + p for p in missing], sep="\n  "); sys.exit(1)
    specs = [json.load(open(p)) for p in paths]
    spec, report, problems = compile_spec(manifest, specs)
    sources = []
    if not problems and not a.spec_only:
        for p, s in zip(paths, specs):
            f = os.path.join(os.path.dirname(p), s["voice"].get("video") or s["voice"]["file"])
            if not os.path.isfile(f): problems.append("footage not found: " + f)
            sources.append(f)
    out_spec, out_rep, tape = (os.path.join(a.out, n) for n in ("spec-c-v1.json", "compile-report.json", "tape.mp4"))
    for f in (out_spec, out_rep, tape):
        if os.path.exists(f): problems.append("refusing to overwrite " + f)
    if problems: print("PROBLEMS:", *problems, sep="\n  "); sys.exit(1)
    os.makedirs(a.out, exist_ok=True)
    if not a.spec_only:
        work = os.path.join(a.out, "tape-work"); os.makedirs(work, exist_ok=True)
        build_tape(report["plan"], sources, tape, work)
        spec["env"] = envelope(tape)
    json.dump(spec, open(out_spec, "w"), indent=1, ensure_ascii=False); json.dump(report, open(out_rep, "w"), indent=1, ensure_ascii=False)
    for r in report["segments"]:
        print("seg %s No. %s  %-22s %-12s %d claims (%d down, %d up, %d ducked)  %s" % (r["seg"], r["num"], r["speaker"][:22], r["call"], r["claims"], r["down"], r["up"], r["ducked"], r["credit"]))
    print("tape %.2f s, video about %.1f s; no problems" % (report["tape_seconds"], report["total_seconds"]))


if __name__ == "__main__":
    main()
