"""Analysis -> render spec for the two-state vertical dashboard (scripts/shorts/template-dash2.html).

The renderer does no analysis. This module turns the canonical analysis into a list of timed states, in CLIP
seconds, using only what is knowable at each moment of playback:
  * the clock is SOURCE time: clip time t maps to source time s through the excerpt edits. Everything said in the
    source before s is known (including passages the edit cut: they are in the past), nothing after s is.
  * a finding appears at its display_at (the end of the words it rests on; for a fallacy, the end of the whole
    argument; for a follow-up judgment, the end of the interviewer's next turn). tests/test_temporal.py enforces this.
Turn-transition policy (docs/methodology/rendering-sync.md): the dashboard switches to the interviewer only for a
substantive interviewer utterance; acknowledgments ("Interesting.") and soundbites never switch it; a mode is held at
least MIN_DWELL seconds; the switch crossfades in 0.25 s and the footage never moves.
"""
from __future__ import annotations
import copy

from . import ph
from .conversation import clip_to_src, src_to_clip

MIN_DWELL = 1.2
HOLD_MIN, HOLD_MAX = 1.5, 3.0  # host pane kept up after a question lands (seconds of clip)
END_CARD = 7.0

RESP_LABEL = {"answered": "ANSWERED", "partially_answered": "PARTIAL", "indirectly_answered": "INDIRECT",
              "pivoted": "PIVOTED", "deflected": "DEFLECTED", "evaded": "EVADED", "refused": "REFUSED",
              "challenged_premise": "REJECTED THE PREMISE", "requested_clarification": "ASKED TO CLARIFY",
              "pending": "PENDING", "insufficient_context": "INSUFFICIENT CONTEXT", "not_applicable": "N/A"}
EVID_LABEL = {"documented": "DOCUMENTED", "identifiable_source": "SOURCE NAMED", "data_supplied": "DATA GIVEN",
              "attributed": "ATTRIBUTED", "anecdotal": "ANECDOTE", "reasoned_inference": "INFERENCE ONLY",
              "unsupported_assertion": "NONE OFFERED", "speculation": "SPECULATION", "opinion": "OPINION",
              "not_applicable": "NO CHECKABLE CLAIM", "insufficient_context": "INSUFFICIENT CONTEXT"}
APPEAL_LABEL = {"reasoning": "REASONING", "emotion": "EMOTION", "trust": "TRUST", "mixed": "MIXED",
                "none": "NONE IDENTIFIED", "insufficient_context": "INSUFFICIENT CONTEXT"}
FUNC_LABEL = {"introduction": "INTRODUCTION", "context": "SETTING CONTEXT", "attributed_criticism": "ATTRIBUTED CRITICISM",
              "quoted_criticism": "QUOTING A CRITIC", "direct_question": "DIRECT QUESTION", "indirect_question": "INDIRECT QUESTION",
              "compound_question": "COMPOUND QUESTION", "follow_up": "FOLLOW-UP", "clarification_request": "ASKS TO CLARIFY",
              "evidence_request": "REQUEST FOR EVIDENCE", "commitment_request": "ASKS FOR COMMITMENT",
              "invitation_to_respond": "INVITES A RESPONSE", "challenge": "CHALLENGE", "correction": "CORRECTION",
              "interruption": "INTERRUPTION", "statement_as_question": "STATEMENT AS QUESTION",
              "rhetorical_question": "RHETORICAL QUESTION", "topic_transition": "NEW TOPIC", "own_assertion": "OWN ASSERTION",
              "acknowledgment": "ACKNOWLEDGES", "closing": "CLOSING", "soundbite_intro": "PLAYS A CLIP"}
FRAME_LABEL = {"favorable": "FAVORABLE FRAMING", "adversarial": "ADVERSARIAL FRAMING", "leading": "LEADING QUESTION",
               "loaded_language": "LOADED LANGUAGE", "attributed_criticism": "ATTRIBUTED CRITICISM",
               "embedded_assumption": "EMBEDDED ASSUMPTION", "presupposition": "PRESUPPOSITION",
               "false_alternatives": "FALSE ALTERNATIVES", "selective_context": "SELECTIVE CONTEXT",
               "personalization": "PERSONALIZED", "emotional": "EMOTIONAL FRAMING", "adopts_guest_terms": "ADOPTS GUEST'S TERMS",
               "contestable_premise": "CONTESTABLE PREMISE"}
TYPE_LABEL = {"reaction": "ASKS FOR REACTION", "explanation": "ASKS TO EXPLAIN", "factual_disclosure": "ASKS FOR FACTS",
              "justification": "ASKS FOR JUSTIFICATION", "clarification": "ASKS TO CLARIFY", "defense_of_position": "ASKS TO DEFEND",
              "policy_commitment": "ASKS FOR COMMITMENT", "reconciliation": "ASKS TO RECONCILE", "evidence_request": "ASKS FOR EVIDENCE",
              "accountability": "ACCOUNTABILITY", "hypothetical": "HYPOTHETICAL", "personal_reflection": "ASKS TO REFLECT",
              "response_to_attributed_criticism": "ANSWER A CRITIC", "confirmation": "ASKS TO CONFIRM"}
REL_LABEL = {"opening_question": "OPENING QUESTION", "new_question": "NEW QUESTION", "pursued_answer": "PURSUED THE ANSWER",
             "requested_evidence": "REQUESTED EVIDENCE", "clarified_claim": "CLARIFIED A CLAIM", "challenged_claim": "CHALLENGED A CLAIM",
             "identified_contradiction": "NAMED A CONTRADICTION", "corrected_claim": "CORRECTED A CLAIM",
             "returned_to_issue": "RETURNED TO ISSUE", "reformulated_question": "REPHRASED QUESTION", "changed_subject": "CHANGED SUBJECT",
             "acknowledged_and_moved_on": "ACKNOWLEDGED, MOVED ON", "closing": "CLOSING", "not_applicable": "N/A"}
FT_LABEL = {"acknowledged_response": "ACKNOWLEDGED, NO CHALLENGE", "moved_on_without_challenge": "MOVED ON, NO CHALLENGE",
            "changed_subject": "CHANGED SUBJECT", "challenged_assertion": "CHALLENGED", "requested_substantiation": "REQUESTED EVIDENCE",
            "pursued_unanswered_component": "PURSUED THE ANSWER", "returned_to_original_question": "RETURNED TO QUESTION",
            "accepted_response": "ACCEPTED ANSWER"}
SEVERITY = {"identified": 3, "possible": 2, "none": 1, "insufficient_context": 1, "no_argument": 0}


def _speakers(an):
    return {s["id"]: s for s in an["conversation"]["speakers"]}


def _chunks(words: list[dict], w0: int, w1: int, maxc: int = 52) -> list[tuple[int, int]]:
    """Split a turn into caption pages that FIT the host/guest caption box (two lines, ~30 chars each at 598 px).
    The old limit of 96 characters needed three or four lines, and the box clips at two, so the end of every long page
    was cut off the moment it was spoken (Max, 12-17, Warren Shorts). Prefer to break after a sentence end or comma."""
    out, start, n = [], w0, 0
    for i in range(w0, w1 + 1):
        L = len(words[i]["w"]) + 1
        if n + L > maxc and i > start:
            cut = i - 1
            # back up to the last sentence end or comma in the second half of the page, if there is one
            for j in range(i - 1, start - 1, -1):
                if sum(len(words[k]["w"]) + 1 for k in range(start, j + 1)) < maxc * 0.5:
                    break
                if words[j]["w"].rstrip().endswith((".", "?", "!", ",", ";", ":")):
                    cut = j
                    break
            out.append((start, cut))
            start, n = cut + 1, sum(len(words[k]["w"]) + 1 for k in range(cut + 1, i))
        n += L
    out.append((start, w1))
    return out


def _guest_state(an, ex, s):
    a = ex["answer"]
    if not a or s < a["t0"]:
        return None
    units = [u for u in a["units"] if u["t1"] <= s + 1e-6]
    st = {"exchange": ex["id"]}
    # p/H
    rd = [u for u in units if u["ph"]["reading"]]
    st["ph"] = ({"display": rd[-1]["ph"]["reading"]["display"], "band": rd[-1]["ph"]["reading"]["band"], "unit": rd[-1]["id"]}
                if rd else {"pending": True})
    # A reading belongs to the line it scored. While the guest is partway through a later line, the held reading is
    # marked stale so the screen never pairs line k's words with line k-1's score (the 12-14 roundup bug, where a
    # duck read one line late). The template dims a stale reading and labels it "last line".
    live = next((u for u in a["units"] if u["t0"] <= s + 1e-6 < u["t1"]), None)
    if rd and live is not None and live["id"] != rd[-1]["id"]:
        st["ph"]["stale"] = True
    # emphasis: the latest eligible statement's direction (never responsiveness)
    em = sorted([e for u in a["units"] for e in u["emphasis"] if e["display_at"] <= s + 1e-6], key=lambda e: e["display_at"])
    if em:
        e = em[-1]
        pos = {"downplay": -1, "overplay": 1}.get(e["direction"], 0) * (1.0 if e["basis"] == "demonstrated_against_evidence" else 0.62)
        st["emphasis"] = {"pos": pos, "direction": e["direction"], "target": e["target"], "basis": e["basis"]}
        own = next((u["id"] for u in a["units"] if e in u["emphasis"]), None)
        if live is not None and live["id"] != own:
            st["emphasis"]["stale"] = True
    else:
        st["emphasis"] = {"pending": True}
    # leaned on: dominance rule
    aps = [u["appeal"] for u in units if u["appeal"]["primary"] in ("reasoning", "emotion", "trust", "mixed")]
    if not units:
        st["appeal"] = {"pending": True}
    elif not aps:
        st["appeal"] = {"label": APPEAL_LABEL["none"], "lit": []}
    else:
        w: dict[str, float] = {}
        for ap in aps:
            for k in (["reasoning", "emotion", "trust"] if ap["primary"] == "mixed" else [ap["primary"]]):
                w[k] = w.get(k, 0) + {"high": 1.0, "medium": 0.7, "low": 0.4}[ap["confidence"]] / (3 if ap["primary"] == "mixed" else 1)
        tot = sum(w.values())
        top = max(w, key=w.get)
        latest = aps[-1]
        if w[top] / tot >= 0.6:
            desc = next((x["descriptor"] for x in reversed(aps) if x["primary"] == top), latest["descriptor"])
            st["appeal"] = {"label": APPEAL_LABEL[top], "descriptor": desc, "lit": [top]}
        else:
            st["appeal"] = {"label": "MIXED", "descriptor": " + ".join(sorted(k.title() for k, v in w.items() if v / tot >= 0.25)),
                            "lit": [k for k, v in w.items() if v / tot >= 0.25]}
    # fallacy: most severe verified status so far in this answer, shown only once its argument is complete
    fl = [u["fallacy"] for u in a["units"] if u["fallacy"]["display_at"] <= s + 1e-6]
    if not fl:
        st["fallacy"] = {"label": "PENDING", "null": True}
    else:
        best = max(fl, key=lambda f: (SEVERITY[f["status"]], f["display_at"]))
        lab = {"identified": (best.get("name") or "").upper(), "possible": "POSSIBLE " + (best.get("name") or "").upper(),
               "none": "NONE IDENTIFIED", "insufficient_context": "INSUFFICIENT CONTEXT", "no_argument": "NO ARGUMENT YET"}[best["status"]]
        st["fallacy"] = {"label": lab, "status": best["status"], "null": best["status"] in ("none", "no_argument", "insufficient_context")}
    # answer so far
    fin = a["responsiveness"]["final"]
    if s >= fin["display_at"] - 1e-6:
        st["answer"] = {"label": RESP_LABEL[fin["state"]], "final": True, "state": fin["state"], "at": fin["display_at"]}
    else:
        pr = [p for p in a["responsiveness"]["progression"] if p["display_at"] <= s + 1e-6]
        stt = pr[-1]["state"] if pr else "pending"
        st["answer"] = {"label": RESP_LABEL[stt], "final": False, "state": stt, "at": pr[-1]["display_at"] if pr else None}
    # evidence: the latest claim heard in this answer
    cl = sorted([c for u in units for c in u["claims"]], key=lambda c: c["span"]["t1"])
    if not units:
        st["evidence"] = {"label": "PENDING", "null": True}
    elif not cl:
        st["evidence"] = {"label": "NO CLAIM YET", "null": True}
    else:
        ev = cl[-1]["evidence"]
        lab = EVID_LABEL[ev["class"]]
        if ev.get("mentioned") and not ev["supplied"] and ev["class"] in ("unsupported_assertion", "attributed", "identifiable_source"):
            m = ev["mentioned"]
            for art in ("the ", "a ", "an "):
                if m.lower().startswith(art):
                    m = m[len(art):]
            lab = (m.upper()[:22] + " MENTIONED") if len(m) <= 22 else "SOURCE MENTIONED"
        st["evidence"] = {"label": lab, "class": ev["class"], "claim": cl[-1]["id"]}
    return st


def _ledger_counts(an, s, guest):
    from .analyze import eligible
    opp_at = {e["id"]: e["follow_through"]["display_at"] for e in an["exchanges"]}
    avail = {e["id"]: e["follow_through"]["available"] for e in an["exchanges"]}
    seen = [c for c in an["claims"] if c["speaker"] == guest and eligible(c) and c["span"]["t1"] <= s]
    passed = [c for c in seen if opp_at[c["exchange"]] <= s and avail[c["exchange"]] == "yes"]
    pending = [c for c in seen if opp_at[c["exchange"]] > s]
    challenged = [c for c in passed if any(x["at"] <= s and x["action"] in ("challenged_assertion", "requested_substantiation",
                  "pursued_unanswered_component", "identified_contradiction", "corrected_with_support", "returned_to_original_question",
                  "reformulated_question", "clarified_terminology") for x in c["actions"])]
    return {"challenged": len(challenged), "eligible": len(passed), "pending": len(pending)}


def _interviewer_state(an, s, guest, carry=False):
    conv = an["conversation"]
    u_by = {u["id"]: u for u in conv["utterances"]}
    cur = None
    for ex in an["exchanges"]:
        iu = [f["uid"] for f in ex["interviewer"]["utterance_functions"]]
        if iu and u_by[iu[0]]["t0"] - 0.05 <= s <= ex["interviewer"]["t1"] + 0.05:
            cur = ("ask", ex)
    if cur is None and carry:  # held pane: the guest has started, the host's last question is still the subject
        done = [ex for ex in an["exchanges"] if ex["interviewer"]["question"] and ex["interviewer"]["question"]["display_at"] <= s + 1e-6]
        if done:
            cur = ("ask", done[-1])
    if cur is None:  # a closing turn read only as an exchange's next turn
        for ex in an["exchanges"]:
            nt = ex["turns"]["next_turn"]
            if nt and ex is an["exchanges"][-1]:
                t = next(t for t in conv["turns"] if t["id"] == nt)
                if t["t0"] - 0.05 <= s:
                    cur = ("close", ex)
    st = {"ledger": _ledger_counts(an, s, guest)}
    opens = [r for r in an["unresolved"] if r["display_at"] <= s + 1e-6]
    if opens:
        best = sorted(opens, key=lambda r: (r["priority"], -r["display_at"]))[0]
        st["open"] = {"text": best["text"], "exchange": best["exchange"]}
    else:
        st["open"] = {"text": None}
    if cur is None:
        return st
    kind, ex = cur
    if kind == "close":
        ft = ex["follow_through"]
        acts = [p["action"] for p in ft["per_claim"]]
        top = max(set(acts), key=acts.count) if acts else "acknowledged_response"
        st.update(frame={"head": "CLOSING THE SEGMENT", "note": "Thanks the guest and ends the interview."},
                  target={"label": ex["interviewer"]["question"]["target"].upper() if ex["interviewer"]["question"] else "—"},
                  follow={"label": FT_LABEL.get(top, "ACKNOWLEDGED") if s >= ft["display_at"] - 0.6 else "CLOSING", "closing": True})
        return st
    q = ex["interviewer"]["question"]
    fx = [f for f in ex["interviewer"]["utterance_functions"] if f["display_at"] <= s + 1e-6]
    if q and q.get("preview_at", q["display_at"]) <= s + 1e-6:
        fr = q["framing"]
        if fr["label"] != "neutral":
            head = FRAME_LABEL[fr["label"]]
        elif q["directness"] == "compound":
            head = "COMPOUND QUESTION"
        elif q["type"] == "evidence_request":
            head = "REQUEST FOR EVIDENCE"
        else:
            head = q["directness"].upper() + " QUESTION"
        chips = [q["directness"].upper(), q["specificity"].replace("_", " ").upper(), TYPE_LABEL[q["type"]]]
        st["frame"] = {"head": head, "note": fr["note"], "chips": chips}
        st["target"] = {"label": q["target"].upper()}
    else:
        st["frame"] = {"head": FUNC_LABEL[fx[-1]["function"]] if fx else "LISTENING", "note": None, "provisional": True}
        st["target"] = {"label": "PENDING", "null": True}
    rel = ex["interviewer"]["relation_to_previous"]
    st["follow"] = {"label": REL_LABEL[rel["label"]] if rel.get("preview_at", rel["display_at"]) <= s + 1e-6 else "PENDING",
                    "null": rel.get("preview_at", rel["display_at"]) > s + 1e-6}
    return st


def speech_envelope(path: str, fps: int = 15) -> dict:
    """RMS of the clip's audio, `fps` steps a second, scaled 0-9 against the clip's own 95th percentile (same form as the
    meter66 spec.env). It moves the needle and marker while someone is talking; it never changes a reading."""
    import array
    import subprocess
    sr = 16000
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vn", "-ac", "1", "-ar", str(sr), "-f", "s16le", "-"],
                         check=True, capture_output=True).stdout
    a = array.array("h", raw)
    step = sr // fps
    rms = []
    for i in range(0, len(a) - step + 1, step):
        seg = a[i:i + step]
        rms.append((sum(x * x for x in seg) / step) ** 0.5)
    ref = sorted(rms)[int(len(rms) * 0.95)] if rms else 1.0
    return {"fps": fps, "v": [min(9, round(9 * r / ref)) if ref else 0 for r in rms]}


def meter_tally(spec_v1: dict, offset: float = 0.0) -> list[dict]:
    """Running counts of the meter's per-line calls, stamped when each line closes: [{t, down, up, straight, ducked}].
    A line is ducked when it carries a duck chip. The same counts feed the end screen and cover, so the body never
    disagrees with them (Shorts rubric row 11)."""
    out, c = [{"t": 0.0, "down": 0, "up": 0, "straight": 0, "ducked": 0}], {"down": 0, "up": 0, "straight": 0, "ducked": 0}
    for l in sorted(spec_v1.get("lines", []), key=lambda l: l.get("until", 0)):
        call = l.get("call")
        ducked = any(ch.get("kind") == "duck" for ch in l.get("chips") or [])
        if not call and not ducked:
            continue
        if call:
            c[{"downplaying": "down", "overplaying": "up", "straight": "straight"}.get(call, "straight")] += 1
        if ducked:
            c["ducked"] += 1
        out.append({"t": round(float(l["until"]) + offset, 2), **c})
    return out


def build_spec(an: dict, meta: dict, video: str | None, meter: dict | None = None, hold: bool = False) -> dict:
    an = copy.deepcopy(an)
    conv = an["conversation"]
    _by = {u["id"]: u for u in conv["utterances"]}
    for _ex in an["exchanges"]:
        _q = _ex["interviewer"]["question"]
        if _q:  # the rating comes up as the host starts the question the viewer is about to hear (never before)
            _u = [_by[x] for x in _q["request_ids"][-1:] if x in _by]
            if _u:
                _q["preview_at"] = _u[0]["t0"]
                _ex["interviewer"]["relation_to_previous"]["preview_at"] = _u[0]["t0"]
    edits = meta["excerpt"]["edits"]
    clip_len = round(sum(b - a for a, b in edits), 3)
    sp = _speakers(an)
    guest = next(k for k, v in sp.items() if v["role"] == "guest")
    words = conv["words"]
    ut = [u for u in conv["utterances"] if u["in_excerpt"] > 0]
    # transcript pages in clip time
    pages = []
    for u in ut:
        for c0, c1 in _chunks(words, u["w0"], u["w1"]):
            ws = []
            for i in range(c0, c1 + 1):
                a, b = src_to_clip(words[i]["t0"], edits), src_to_clip(words[i]["t1"], edits)
                if a is None and b is None:
                    continue
                ws.append({"i": i, "w": words[i]["w"], "t0": a if a is not None else b, "t1": b if b is not None else a})
            if ws:
                pages.append({"uid": u["id"], "speaker": u["speaker"], "role": u["role"], "ack": u["ack"], "t0": ws[0]["t0"],
                              "t1": ws[-1]["t1"], "words": ws})
    # highlights (word ranges) with the clip time they may appear
    hl = []
    def add(span, kind, at, label=None):
        if not span:
            return
        c = src_to_clip(at, edits)
        if c is None:  # the evidence ends in a cut: show at the next clip moment after it
            c = next((src_to_clip(a, edits) for a, b in edits if a >= at), None)
        if c is not None:
            hl.append({"w0": span["w0"], "w1": span["w1"], "kind": kind, "at": c, "label": label})
    for ex in an["exchanges"]:
        for u in (ex["answer"] or {}).get("units", []):
            for e in u["emphasis"]:
                if e["direction"] in ("downplay", "overplay"):
                    add(e["span"], e["direction"], e["display_at"])
            for f in u["ph"]["features"]:
                if f["functions"] and f["family"] in ("absolute", "superlative", "catastrophe", "certainty", "scope_inflation", "comparison"):
                    add(f["span"], "ph", u["ph"]["display_at"])
            if u["fallacy"]["status"] in ("identified", "possible"):
                for s_ in u["fallacy"]["spans"]:
                    add(s_, "fallacy", u["fallacy"]["display_at"], u["fallacy"]["name"])
        q = ex["interviewer"]["question"]
        if q:
            ru = [x for x in conv["utterances"] if x["id"] in q["request_ids"]]
            for x in ru:
                add({"w0": x["w0"], "w1": x["w1"]}, "request", x["t1"])
    # mode segments (clip time): substantive speaker of each page; acks and soundbites keep the current mode
    segs = []
    for p in pages:
        role = p["role"] if p["role"] in ("guest", "interviewer") and not p["ack"] else None
        if role and (not segs or segs[-1]["mode"] != role):
            segs.append({"mode": role, "t0": p["t0"]})
    merged = []
    for k, sgm in enumerate(segs):
        nxt = segs[k + 1]["t0"] if k + 1 < len(segs) else clip_len
        if merged and nxt - sgm["t0"] < MIN_DWELL:
            continue
        if merged and merged[-1]["mode"] == sgm["mode"]:
            continue
        merged.append(sgm)
    # sample states at every moment something can change
    times = {0.0}
    for p in pages:
        times.add(p["t0"])
    for h in hl:
        times.add(h["at"])
    def src_events():
        for ex in an["exchanges"]:
            yield ex["follow_through"]["display_at"]
            for f in ex["interviewer"]["utterance_functions"]:
                yield f["display_at"]
            if ex["interviewer"]["question"]:
                yield ex["interviewer"]["question"]["display_at"]
                yield ex["interviewer"]["question"].get("preview_at", 0.0)
            yield ex["interviewer"]["relation_to_previous"]["display_at"]
            for u in (ex["answer"] or {}).get("units", []):
                yield u["t0"]
                yield u["t1"]
                yield u["fallacy"]["display_at"]
                for e in u["emphasis"]:
                    yield e["display_at"]
            if ex["answer"]:
                for p in ex["answer"]["responsiveness"]["progression"]:
                    yield p["display_at"]
                yield ex["answer"]["responsiveness"]["final"]["display_at"]
        for r in an["unresolved"]:
            yield r["display_at"]
    acc = 0.0
    for a, b in edits:  # a source event inside a cut takes effect at the next shown moment
        for t in src_events():
            if a <= t <= b:
                times.add(round(acc + t - a, 3))
        acc += b - a
    acc = 0.0
    for a, b in edits:
        times.add(round(acc, 3))
        acc += b - a
    # A word that starts before an edit's end and finishes inside the cut was heard by the viewer. Events that land on
    # that word's end (a question finishing on "Court.") show from the word's start, not after the cut, so the
    # question's framing appears while the interviewer is still on screen. No later event is pulled forward.
    snaps = {}
    acc = 0.0
    for a, b in edits:
        for w in words:
            if w["t0"] < b < w["t1"] and w["t0"] >= a:
                ct = round(acc + max(w["t0"], b - 0.35) - a, 3)
                snaps[ct] = (round(acc + b - a, 3), w["t1"])
                times.add(ct)
        acc += b - a
    # Line by line: one cell per guest line heard in the clip, filled when the line ends. A line carries a p/H reading
    # when the meter scored it (per-line rubric score) or when it closes a scored unit; otherwise it is an unscored
    # cell. Purely a history of readings already shown: nothing here is new information.
    meter = meter or {}
    unit_end = {}
    for ex in an["exchanges"]:
        for u in (ex["answer"] or {}).get("units", []):
            if u["ph"]["reading"]:
                unit_end[round(u["t1"], 2)] = u["ph"]["reading"]
    lines = []
    for u in conv["utterances"]:
        if u["role"] != "guest" or u["ack"] or u["in_excerpt"] <= 0:
            continue
        end = src_to_clip(u["t1"], edits)
        if end is None:  # the line's end is cut: it lands where its last heard word ends
            heard = [w for w in words[u["w0"]:u["w1"] + 1] if src_to_clip(w["t0"], edits) is not None]
            if not heard:
                continue
            end = src_to_clip(heard[-1]["t0"], edits)
        start = src_to_clip(u["t0"], edits)
        rd = meter.get(u["id"]) or unit_end.get(round(u["t1"], 2))
        lines.append({"uid": u["id"], "t0": round(start if start is not None else end, 3), "at": round(end, 3),
                      "display": rd["display"] if rd else None, "band": rd["band"] if rd else None})
    # Question hold (Max 12-16: "very quick... lots of things flashing between the anchor's questions and the person's
    # response"). The host's pane used to give way to the guest's 0.3-0.8 s after her question landed, so her framing,
    # target and follow-up were on screen for a blink. Now the interviewer pane is held after a question lands:
    # at least HOLD_MIN s, at most HOLD_MAX s, and no longer than the guest's first scored line (the guest pane has
    # nothing to show before that anyway). Nothing is shown early: the held pane only carries what was already earned.
    holds = []
    for ex in (an["exchanges"] if hold else []):  # off by default: Max 12-16 9 AM, the hold made the guest's pane late
        q = ex["interviewer"]["question"]
        if not q:
            continue
        da = q["display_at"]
        c = src_to_clip(da, edits)
        if c is None:
            c = next((ct for ct, (_end, src) in snaps.items() if abs(src - da) < 1e-6), None)
        if c is None:
            continue
        gi = next((k for k, m_ in enumerate(merged) if m_["mode"] == "guest" and m_["t0"] >= c - 0.6), None)
        if gi is None or merged[gi - 1]["mode"] != "interviewer" if gi else True:
            continue
        nxt_int = next((m_["t0"] for m_ in merged[gi + 1:] if m_["mode"] == "interviewer"), clip_len)
        first_scored = next((l["at"] for l in lines if l["display"] is not None and l["at"] > c), None)
        end = c + HOLD_MAX if first_scored is None else min(c + HOLD_MAX, first_scored)
        end = min(max(end, c + HOLD_MIN), nxt_int - MIN_DWELL)
        g0 = merged[gi]["t0"]
        if end > g0 + 0.05:
            holds.append({"exchange": ex["id"], "t0": round(g0, 3), "t1": round(end, 3)})
            merged[gi] = dict(merged[gi], t0=round(end, 3))
    # One question at a time (Max 12-16 9:07 AM: "too much to anticipate 3 questions"): a question's whole rating (framing, target,
    # follow-up) comes up as the host STARTS asking it, so it is readable for the length of the question before the guest answers.
    # It is the only early item: it describes the question being heard, never a later one, and the guest pane is never delayed.
    preview = None
    timeline = []
    last = None
    for t in sorted(x for x in times if 0 <= x <= clip_len):
        s = clip_to_src(t, edits)
        for ct, (end, src) in snaps.items():
            if ct - 1e-6 <= t <= end + 1e-6:
                s = max(s, src)
        exg = [e for e in an["exchanges"] if e["answer"] and e["answer"]["t0"] <= s + 1e-6]
        g = _guest_state(an, exg[-1], s) if exg else None
        if g and g["answer"].get("at") is not None:
            # the state rests on words the edit cut: say so on screen rather than let the viewer assume they saw it
            g["answer"]["in_cut"] = src_to_clip(g["answer"]["at"], edits) is None
            del g["answer"]["at"]
        i = _interviewer_state(an, s, guest, carry=any(h["t0"] - 1e-6 <= t < h["t1"] for h in holds))
        qtxt, qtag = None, None
        for e in an["exchanges"]:
            q = e["interviewer"]["question"]
            if q and q["display_at"] <= s + 1e-6:
                qu = [x for x in conv["utterances"] if x["id"] in q["request_ids"][-1:]]
                qtxt = " ".join(x["text"] for x in qu)
                fr = q["framing"]["label"]
                qtag = [FRAME_LABEL.get(fr, q["directness"].upper() + " QUESTION"), TYPE_LABEL[q["type"]], q["target"].upper()]
                if not any(x["in_excerpt"] > 0 for x in qu):
                    # the viewer never heard this question: say so instead of presenting it as what was just asked
                    qtag = ["ASKED IN A PART CUT FROM THIS CLIP", q["target"].upper()]
        state = {"guest": g, "interviewer": i, "question": qtxt, "qtag": qtag}
        if state != last:
            timeline.append({"t": t, "src": s, **state})
            last = state
    cuts = []
    acc = 0.0
    for a, b in edits[:-1]:
        acc += b - a
        cuts.append(round(acc, 3))
    sc = an["scorecard"]
    sf = an["strongest_finding"]
    return {"template": "template-dash2.html", "lines": lines, "schema": "litmus.dash-spec/1", "analysis_method": an["method"],
            "interview": conv["interview"], "speakers": sp, "clip_seconds": clip_len, "end_card": END_CARD,
            "voice": {"file": video or "clip.mp4", "video": video or "clip.mp4", "start": 0.0, "end": clip_len, "fade_out": 0.04},
            "cuts": cuts, "source_seconds": conv["source"]["duration"], "pages": pages, "highlights": hl, "modes": merged, "holds": holds, "preview": preview,
            "timeline": timeline, "scorecard": sc, "strongest": sf,
            "top_open": an["unresolved"][0] if an["unresolved"] else None,
            "ph_scale": {"low": ph.LOW_END, "high": ph.HIGH_END, "max": 14, "mid": 7}}


def apply_statement_frames(spec: dict, frames: list[dict]) -> dict:
    """Stack a statement-maker's framing in the host pane the way a question's is stacked (Max 2026-12-18: "Kennedy's questions need
    to stack. Look at Elizabeth Warren. It stacks what she does, and then it says the way that she frames her question"). A host who
    asks no question (Kennedy, Dec 17: statements) got only a grey provisional "OWN ASSERTION" and no chips or note, because the
    analysis frames only questions. frames = [{"uids": ["U001", "U002"], "head": "...", "chips": ["a", "b", "c"], "note": "..."}]:
    from the first word of the first uid to the first word of the next host move, the pane shows head + chips + note, not provisional.
    Never overrides a question's own frame. Refuses a frame with no head, note or exactly three chips, an unknown uid, and any host
    unit left uncovered while no question's frame covers it (every statement the host makes is framed or the build stops)."""
    import copy
    spec = copy.deepcopy(spec)
    host = [p for p in spec["pages"] if p["speaker"] == "host"]
    first = {}
    for p in host:
        first.setdefault(p["uid"], p["t0"])
    seen = set()
    for f in frames:
        if not f.get("head") or not f.get("note") or len(f.get("chips") or []) != 3:
            raise ValueError(f"statement frame needs head, note and three chips: {f}")
        for u in f["uids"]:
            if u not in first:
                raise ValueError(f"statement frame names {u}, not a host unit")
            seen.add(u)
    frames = sorted(frames, key=lambda f: first[f["uids"][0]])
    starts = [first[f["uids"][0]] for f in frames]
    tl = spec["timeline"]
    for k, f in enumerate(frames):
        t0 = starts[k]
        # a frame holds from its first word to just before the next host unit that is not its own (pages are one run per unit)
        mine = [p["t1"] for p in host if p["uid"] in f["uids"]]
        nxt = [q["t0"] for q in host if q["uid"] not in f["uids"] and q["t0"] > t0 and q["t0"] >= max(mine) - 1e-6]
        t1 = min(nxt) if nxt else max(mine) + 1e-6
        if not any(abs(e["t"] - t0) < 1e-6 for e in tl):
            prior = [e for e in tl if e["t"] <= t0]
            base = copy.deepcopy(prior[-1]) if prior else copy.deepcopy(tl[0])
            base["t"], base["src"] = t0, t0
            if base.get("interviewer") and (base["interviewer"].get("frame") or {}).get("applied"):
                base["interviewer"]["frame"] = {"head": "LISTENING", "note": None, "provisional": True}  # earlier statement's frame, not a question's
            tl.append(base)
        for e in tl:
            if t0 - 1e-6 <= e["t"] < t1 - 1e-6:
                i = e.get("interviewer")
                if i is None or (i.get("frame") or {}).get("provisional") or not i.get("frame") or i["frame"].get("head") in (None, "LISTENING"):
                    i = e["interviewer"] = i or {}
                    i["frame"] = {"head": f["head"], "note": f["note"], "chips": list(f["chips"]), "applied": True}
    tl.sort(key=lambda e: e["t"])
    spec["frame_label"] = "Statement framing" if not any(e.get("question") for e in tl) else "Framing"
    def framed_at(t):
        cur = [e for e in tl if e["t"] <= t + 1e-6]
        return bool(cur and ((cur[-1].get("interviewer") or {}).get("frame") or {}).get("chips"))
    bare = [u for u in first if u not in seen and not framed_at(first[u] + 0.01)]
    if bare:
        raise ValueError(f"host units with no frame: {bare}")
    return spec


CALL_DIR = {"downplaying": "downplay", "overplaying": "overplay", "straight": "neutral"}


def apply_meter_lines(spec: dict, spec_v1: dict, offset: float = 0.0) -> dict:
    """Make the guest panel read the METER, line by line (Max 2026-12-17: Bessent v6 showed a reading only at 63.0 s and 79.2 s
    during Lutnick's answer, and a DUCKED label next to a counter that said 0 ducked; Cantor v6b showed a blue underline under a
    line the counter scored up). The analysis reads whole units; the meter's spec-v1 already scored every line (3 runs). With
    this, the p/H reading, the call word ("played down"), the answer label (ducked only when the meter's duck chip is on the
    line), the underline colour and the counters all come from spec-v1, so two scorers can no longer contradict each other on
    one screen. offset = seconds to add to spec-v1 times to land on this spec's clock (Bessent: -0.5, spec-v1 is clip.mp4 time and
    the dash clip is clip-d2). Appeal, fallacy and evidence stay what the analysis said at that time."""
    import copy
    from . import ph as phmod
    spec = copy.deepcopy(spec)
    lines = [l for l in sorted(spec_v1.get("lines", []), key=lambda l: l.get("until", 0)) if l.get("call") in CALL_DIR]
    guest_idx = [i for i, e in enumerate(spec["timeline"]) if e.get("guest") and (e["guest"].get("ph") or {}).get("unit")]
    originals = [(spec["timeline"][i]["t"], spec["timeline"][i]["guest"]) for i in guest_idx]
    closes = [round(float(l["until"]) + offset, 2) for l in lines]
    last_t = closes[-1] if closes else None

    pending = next((copy.deepcopy(e["guest"]) for e in spec["timeline"] if (e.get("guest") or {}).get("ph", {}).get("pending")), None)
    starts = [m["t0"] for m in spec.get("modes", []) if m.get("mode") == "guest"]

    def state(t, base):
        t0 = max((x for x in starts if x <= t + 1e-6), default=0.0)   # this guest turn: a reading from the previous answer is not shown
        k = max((j for j, c in enumerate(closes) if t0 - 1e-6 <= c <= t + 1e-6), default=None)
        g = copy.deepcopy(base)
        if k is None:
            return copy.deepcopy(pending) if pending else g
        l = lines[k]
        r = phmod.from_legacy_heat(l) or {}
        d = CALL_DIR[l["call"]]
        ducked = any(ch.get("kind") == "duck" for ch in l.get("chips") or [])
        stale = t > closes[k] + 1e-6
        g["ph"] = {"display": r.get("display"), "band": r.get("band"), "unit": f"M{k + 1}", **({"stale": True} if stale else {})}
        g["emphasis"] = {"pos": {"downplay": -0.62, "overplay": 0.62, "neutral": 0.0}[d], "direction": d,
                         "target": l.get("shrank") or l.get("grew") or "the line", "basis": "observable_language" if d != "neutral" else "none",
                         **({"stale": True} if stale else {})}
        g["answer"] = {"label": "DEFLECTED" if ducked else "ANSWERED", "final": k == len(lines) - 1 and not stale,
                       "state": "deflected" if ducked else "answered", "in_cut": False}
        return g

    def orig_at(t):
        prev = [g for (ot, g) in originals if ot <= t + 1e-6]
        return prev[-1] if prev else (originals[0][1] if originals else {})

    for i in guest_idx:
        e = spec["timeline"][i]
        e["guest"] = state(e["t"], e["guest"])
    have = {round(e["t"], 2) for e in spec["timeline"]}
    for c in closes:
        if c in have or not guest_idx:
            continue
        prior = [e for e in spec["timeline"] if e["t"] <= c]
        base = copy.deepcopy(prior[-1]) if prior else copy.deepcopy(spec["timeline"][0])
        base["t"], base["src"] = c, c
        base["guest"] = state(c, orig_at(c))
        spec["timeline"].append(base)
    spec["timeline"].sort(key=lambda e: e["t"])
    words = [w for p in spec["pages"] for w in p["words"]]
    hl = [h for h in spec.get("highlights", []) if h.get("kind") not in ("overplay", "downplay")]
    for l, c in zip(lines, closes):
        if l["call"] == "straight":
            continue
        norm = lambda x: "".join(ch for ch in x.lower() if ch.isalnum() or ch == "'")
        win = [w for w in words if float(l["at"]) + offset - 0.3 <= w["t0"] <= c + 0.05]
        for m in l.get("marks") or []:
            want = [norm(x) for x in str(m.get("words", "")).split()]
            hit = next((j for j in range(len(win) - len(want) + 1) if want and [norm(w["w"]) for w in win[j:j + len(want)]] == want), None)
            if hit is not None:
                ws = win[hit:hit + len(want)]
            else:  # the mark's own word times
                a, b = float(m["at0"]) + offset, float(m["at1"]) + offset
                ws = [w for w in win if a - 0.05 <= (w["t0"] + w["t1"]) / 2 <= b + 0.05]
            if ws:
                hl.append({"w0": ws[0]["i"], "w1": ws[-1]["i"], "kind": CALL_DIR[l["call"]], "at": c, "label": None})
    spec["highlights"] = hl
    spec["tally"] = meter_tally(spec_v1, offset)
    return spec
