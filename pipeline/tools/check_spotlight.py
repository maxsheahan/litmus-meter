#!/usr/bin/env python3
"""Machine check for the parts of a kind A Short that check_short.py does not model yet: the on-beat intro, the join, and the
spotlight end screen (Max 2026-12-10/11). check_short.py still checks the footage section on body.mp4 (producer.md 10b).

Usage: check_spotlight.py <final.mp4> <run-dir> [--out check-spotlight.json]
The run dir holds what producer.md step 7 wrote: intro.mp4, intro-info.json, intro-data.json, body.mp4, end.mp4, end.json,
end-data.json, render.log (render23's last line gives the body close).

Items (each PASS / FAIL with what was measured):
 S1 file: 1080x1920, 30 fps, under 180 s, length = intro + body close + end (within 2 frames)
 S2 order: the first frames are the intro, then the body, then the end screen (luma against each part's own render)
 S3 question on screen: did-they-answer intro shows a question (ends in "?"), pivot names what was asked and the turn, friendly shows the host's words found verbatim in spec-v1.json; the
    end screen's "Did he answer?" beat carries the question when it plays. Max 2026-12-11: "what's the question?"
 S4 intro on the beat: the bed under the intro is the Straight bed starting at file 0, unshifted (the take B hits, beats at
    0.465 + k*0.661 s, are cut to it), measured by onset cross-correlation
 S5 end on the beat: the end screen's hits (end.json) sit within one frame of a music onset, at least 70 percent of them
 S6 loudness -14 to -15 LUFS, true peak at or under -1.5 dBTP
 S7 music under the end card to the end (end_tail.py none) unless narration was used (then end_tail.py with the vo dir)
 S9 badge onset (Massie 12-19): in a dash2 body with meter marks, no PLAYED UP / PLAYED DOWN badge appears more than 0.1 s before its first mark word (check_marks.badge_problems)
 S10 cold open (Max 12-19 5:31 PM, "It needs a cold open, though."): an interview Short (did-they-answer, friendly, pivot) opens on 3 to 5 s of the
    source footage, the hottest whole line, BEFORE the theme: run dir holds cold-open.json {start, secs, label} and cold.mp4 (spec field cold_open, pipeline/tools/interview_cold_open.py checks
    it); S1 counts it in the length, S2/S4 measure everything after it shifted by its length, and the finished file's first frames are cold.mp4's. FAIL when an interview
    format has none. Other formats: N/A.
 S8 Just the facts (Max 2026-12-17): the intro data carries valid sourced justFacts (pipeline/tools/facts_block.py), the render's hold is the rule's
    (words/5 + 0.7 s after a 0.2 s fade, in whole beats), and in the finished file the card is drawn: paper-coloured frame with ink text, or (Max 2026-12-18, the default) a near-black frame with light text,
    for the whole dwell, matching the intro's own render. N/A only for the pieces made before the rule (facts_block.EXEMPT_SHORT_PATTERNS)
Exit 0 all PASS, 1 any FAIL, 2 usage or missing input."""
import json, os, re, subprocess, sys
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
FPS = 30
G0, HB = 0.465, 0.3305       # take B grid of the Straight bed (shorts-intro v3-onbeat cards)


def sh(*a):
    return subprocess.run(a, capture_output=True, text=True)


def probe(p):
    r = json.loads(sh("ffprobe", "-v", "error", "-show_entries", "stream=codec_type,width,height,r_frame_rate:format=duration", "-of", "json", p).stdout)
    v = next(s for s in r["streams"] if s["codec_type"] == "video")
    n, d = v["r_frame_rate"].split("/")
    return int(v["width"]), int(v["height"]), float(n) / float(d), float(r["format"]["duration"])


def frame_b(p, t, w=108, h=192):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", "%.3f" % max(0, t), "-i", p, "-frames:v", "1", "-vf", "scale=%d:%d,format=gray" % (w, h), "-f", "rawvideo", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).astype(np.float32) if r.stdout else None


def onsets(p, ss, t, sr=22050, hop=256, win=1024):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(ss), "-t", str(t), "-i", p, "-ac", "1", "-ar", str(sr), "-f", "f32le", "-"], capture_output=True)
    x = np.frombuffer(r.stdout, np.float32)
    n = 1 + max(0, (len(x) - win) // hop)
    if n < 3:
        return np.array([]), np.array([])
    fr = np.stack([x[i * hop:i * hop + win] * np.hanning(win) for i in range(n)])
    mag = np.log1p(np.abs(np.fft.rfft(fr, axis=1)))
    flux = np.concatenate([[0], np.maximum(0, np.diff(mag, axis=0)).sum(axis=1)])
    tt = np.arange(n) * hop / sr + win / (2 * sr)
    return tt, flux


def peaks(tt, flux, k=1.5):
    """onset times: local maxima of the flux above its median + k * MAD"""
    if len(flux) < 3:
        return np.array([])
    m = np.median(flux); thr = m + k * np.median(np.abs(flux - m))
    i = np.where((flux[1:-1] > flux[:-2]) & (flux[1:-1] >= flux[2:]) & (flux[1:-1] > thr))[0] + 1
    return tt[i]


def facts_item(final, intro_path, info, idata, names):
    """(ok, note) for S8: the Just the facts card is on screen in the finished file for its whole dwell (Max 2026-12-17)."""
    import facts_block as fb
    if fb.exempt_short(*names):
        return True, "N/A: a piece made before the rule (facts_block.EXEMPT_SHORT_PATTERNS)"
    jf = idata.get("justFacts")
    probs = fb.validate(jf, short=True)
    if probs:
        return False, "; ".join(probs)
    fx = info.get("facts")
    if not fx:
        return False, "intro-info.json has no facts window: the intro was rendered without the Just the facts card (intro_render.mjs with justFacts in the intro data)"
    need, hold = fb.short_dwell(jf), fb.short_hold(jf)
    if abs(fx["need"] - need) > 0.011 or abs(fx["hold"] - hold) > 0.002 or fx["lines"] != fb.card_lines(jf):
        return False, "the render's card (need %s s, hold %s s) is not the rule's for these lines (need %s s, hold %s s)" % (fx["need"], fx["hold"], need, hold)
    t0, t1 = fx["start"] + fb.FADE, fx["end"]
    ts = np.arange(t0, t1 - 0.03, 1.0 / 6)
    ok_t = []
    for t in ts:
        f = frame_b(final, t)
        if f is None:
            continue
        paper = float((f > 225).mean()); ink = float((f < 90).mean())
        night = float((f < 30).mean()); light = float((f > 200).mean())   # the dark card (Max 2026-12-18): near-black frame with light type
        if (paper >= 0.80 and ink >= 0.004) or (night >= 0.80 and light >= 0.004):
            ok_t.append(float(t))
    shown = (max(ok_t) - min(ok_t) + 1.0 / 6) if ok_t else 0.0
    same_ = [frame_b(final, (t0 + t1) / 2), frame_b(intro_path, (t0 + t1) / 2)]
    diff = float(np.abs(same_[0] - same_[1]).mean()) if all(x is not None for x in same_) else 99.0
    ok = len(ok_t) == len(ts) and shown + 0.001 >= need and diff < 12
    return ok, "card drawn %.2f s of the %.2f s dwell (%d of %d frames paper-with-ink or dark-with-light, window %.2f-%.2f s); mid-window luma diff vs the intro's own render %.1f; hold %.3f s = whole beats" % (shown, need, len(ok_t), len(ts), t0, t1, diff, hold)



def intro_question(fmt, idata, run):
    """S3, the intro half: (ok, message). did-they-answer shows a question ending in "?"; pivot names what was asked and the turn;
    friendly shows the host's own words verbatim. `no_question` (Max 12-17, Kennedy/Lutnick: the senator made statements and asked
    nothing, and the analysis read the turn that way): the intro shows the asker's own words under its own label, and they must sit
    word for word in the spec's host lines, so no "?" is ever put in a speaker's mouth."""
    nm = lambda x: re.sub(r"\s+", " ", re.sub(r"[^a-z0-9%' ]", " ", (x or "").lower().replace("\u2019", "'"))).strip()
    def host_text():
        sp = json.load(open(os.path.join(run, "spec-v1.json"))) if os.path.exists(os.path.join(run, "spec-v1.json")) else {}
        return " ".join(l["text"] for l in sp.get("lines", []) if not l.get("id"))
    if fmt == "pivot":
        okq = bool((idata.get("about") or "").strip()) and bool((idata.get("turn") or "").strip())
        return okq, "pivot intro: asked about %r, talked about %r" % (idata.get("about"), idata.get("turn"))
    if fmt == "friendly" or (fmt == "did-they-answer" and idata.get("no_question")):
        q = (idata.get("asked") or "").strip(); host = host_text()
        okq = len(q.split()) >= 4 and bool(host) and nm(q) in nm(host)
        if fmt == "did-they-answer":
            okq = okq and bool((idata.get("said") or "").strip())
            return okq, "statement intro (no question was asked): %r %s in the spec's host lines, label %r" % (q, "found" if nm(q) in nm(host) else "NOT found", idata.get("said"))
        return okq, "friendly intro: host's words %r %s in the spec's host lines" % (q, "found" if okq else "NOT found")
    q = (idata.get("asked") or "").strip()
    return q.endswith("?") and len(q.split()) >= 4, "intro question: %r" % q

def main(argv):
    if len(argv) < 2:
        print(__doc__); return 2
    final, run = argv[0], argv[1]
    out = argv[argv.index("--out") + 1] if "--out" in argv else os.path.join(run, "check-spotlight.json")
    need = ["intro.mp4", "intro-info.json", "intro-data.json", "body.mp4", "end.mp4", "end.json", "end-data.json", "render.log"]
    miss = [f for f in need if not os.path.exists(os.path.join(run, f))]
    if miss or not os.path.exists(final):
        print("check_spotlight: missing %s" % (miss or [final]), file=sys.stderr); return 2
    J = lambda f: json.load(open(os.path.join(run, f)))
    info, idata, end, edata = J("intro-info.json"), J("intro-data.json"), J("end.json"), J("end-data.json")
    close_line = [l for l in open(os.path.join(run, "render.log")) if '"close"' in l]
    body_close = json.loads(close_line[-1])["close"] if close_line else None
    R = []
    add = lambda k, ok, msg: R.append({"item": k, "verdict": "PASS" if ok else "FAIL", "note": msg})

    W, H, fps, T = probe(final)
    IL = info["secs"]; EL = probe(os.path.join(run, "end.mp4"))[3]
    fmt0 = info.get("format", "")
    cold = None
    cf = os.path.join(run, "cold-open.json")
    if os.path.exists(cf):
        cold = json.load(open(cf))
    CO = float(cold["secs"]) if cold else 0.0
    want = CO + IL + (body_close or 0) + EL
    add("S1", W == 1080 and H == 1920 and abs(fps - FPS) < 0.01 and T < 180 and body_close is not None and abs(T - want) <= 2.5 / FPS + 0.02,
        "%dx%d %.2f fps, %.3f s; cold open %.3f + intro %.3f + body close %s + end %.3f = %.3f" % (W, H, fps, T, CO, IL, body_close, EL, want))
    C = T - EL   # the close in the final file

    def same(a, ta, b, tb):
        fa, fb = frame_b(a, ta), frame_b(b, tb)
        return None if fa is None or fb is None or fa.shape != fb.shape else float(np.abs(fa - fb).mean())
    d = [("intro", same(final, CO + IL * 0.6, os.path.join(run, "intro.mp4"), IL * 0.6)), ("intro end", same(final, CO + IL - 0.1, os.path.join(run, "intro.mp4"), IL - 0.1)),
         ("body", same(final, CO + IL + 2.0, os.path.join(run, "body.mp4"), 2.0)), ("body mid", same(final, CO + IL + (C - CO - IL) / 2, os.path.join(run, "body.mp4"), (C - CO - IL) / 2)),
         ("end", same(final, C + EL / 2, os.path.join(run, "end.mp4"), EL / 2)), ("end last", same(final, T - 0.2, os.path.join(run, "end.mp4"), EL - 0.2))]
    add("S2", all(v is not None and v < 12 for _, v in d), "mean luma diff vs each part's render: " + ", ".join("%s %s" % (k, "n/a" if v is None else "%.1f" % v) for k, v in d))

    fmt = info.get("format", "")
    okq, qmsg = intro_question(fmt, idata, run)
    plays_b = "B" in end.get("order", [])
    eq = (edata.get("asked") or "").strip()
    if plays_b:
        okq = okq and "?" in eq and len(eq.split()) >= 4
        qmsg += "; end 'Did he answer?' beat question: %r" % eq
    add("S3", okq, qmsg)

    # the intro's hits were cut to the Straight bed's own grid with the bed starting at file 0, so the check is that the bed
    # under the intro is that bed, unshifted: cross-correlate onset envelopes of the final and the bed file (lag within a frame)
    M = os.environ.get("MUSIC", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "music"))
    bed = os.path.join(M, "litmus-reading-take3-straight-bd9a4700.mp3")
    ta, fa = onsets(final, CO, IL); tb, fb = onsets(bed, 0, IL)   # the bed starts where the intro starts, after any cold open
    n = min(len(fa), len(fb))
    if n > 20:
        a, b = fa[:n] - fa[:n].mean(), fb[:n] - fb[:n].mean()
        c = np.correlate(a, b, "full"); k = int(np.argmax(c)) - (n - 1); dt = ta[1] - ta[0]
        lag = k * dt; r = float(c.max() / (np.linalg.norm(a) * np.linalg.norm(b) + 1e-9))
        add("S4", abs(lag) <= 1.0 / FPS and r >= 0.3, "bed under the intro vs the Straight bed file: lag %+.0f ms, correlation %.2f (the take B hits are cut to this bed starting at 0)" % (lag * 1000, r))
    else:
        add("S4", False, "intro too short to measure the bed")

    tt, fl = onsets(final, C, EL)
    on = peaks(tt, fl)
    hits = np.array(end.get("hits", []), float)
    if len(hits) and len(on):
        near = np.array([np.min(np.abs(on - h)) for h in hits])
        share = float((near <= 1.0 / FPS + 0.005).mean())
        add("S5", share >= 0.7, "%d of %d end-screen hits within one frame of a music onset (median %.0f ms)" % (int((near <= 1.0 / FPS + 0.005).sum()), len(hits), np.median(near) * 1000))
    else:
        add("S5", False, "no hits in end.json or no music onsets under the end screen")

    e = sh("ffmpeg", "-hide_banner", "-nostats", "-i", final, "-af", "ebur128=peak=true", "-f", "null", "-").stderr
    I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1]); P = float(re.findall(r"Peak:\s+(-?[\d.]+) dBFS", e)[-1])
    add("S6", -15.05 <= I <= -13.95 and P <= -1.5, "%.1f LUFS, true peak %.1f dBTP" % (I, P))

    vo = os.path.join(run, "vo-end")
    starts_f = os.path.join(run, "starts.txt")
    if os.path.isdir(vo) and os.path.exists(starts_f):
        r = sh(sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "end_tail.py"), final, vo, open(starts_f).read().strip())
    else:
        r = sh(sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "end_tail.py"), final, "none", "")
    add("S7", r.returncode == 0, r.stdout.strip())
    try:
        sp = json.load(open(os.path.join(run, "spec-v1.json")))
    except Exception:
        sp = {}
    ok8, note8 = facts_item(final, os.path.join(run, "intro.mp4"), info, idata, (os.path.basename(os.path.abspath(run)), idata.get("last", ""), idata.get("asked", "")))
    if ok8 and sp.get("justFacts") and sp["justFacts"] != idata.get("justFacts"):
        ok8, note8 = False, "the intro's justFacts is not the spec's (spec-v1.json): the card on screen must be the block the spec carries"
    add("S8", ok8, note8)

    # S9 (Massie lesson 18): no PLAYED UP / DOWN badge more than 0.1 s before its mark word (dash2 bodies; N/A without meter marks)
    ds = os.path.join(run, "dash-spec.json")
    if not os.path.exists(ds) and os.path.exists(os.path.join(run, "out", "dash-spec.json")):
        ds = os.path.join(run, "out", "dash-spec.json")
    if os.path.exists(ds):
        import check_marks
        dash = json.load(open(ds))
        if dash.get("meter_marks") is not None:
            bad9 = check_marks.badge_problems(dash)
            add("S9", not bad9, "; ".join(bad9[:3]) if bad9 else "every call badge starts within 0.1 s of its first mark word")
    import interview_cold_open as cold_open
    ok10, note10 = cold_open.item(fmt0, run, final, cold, T, same)
    if ok10 is not None:
        add("S10", ok10, note10)

    fails = [x for x in R if x["verdict"] == "FAIL"]
    res = {"verdict": "FAIL" if fails else "PASS", "close": round(C, 3), "items": R}
    json.dump(res, open(out, "w"), indent=1)
    for x in R:
        print("%s %s  %s" % (x["item"], x["verdict"], x["note"]))
    print("check_spotlight: %s" % res["verdict"])
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
