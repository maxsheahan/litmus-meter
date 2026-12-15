"""Merge model answers into the canonical analysis artifact (schema litmus.analysis/1).

Everything here is deterministic: quote verification, display times, the claim ledger, eligibility, denominators,
dominance of appeals, the strongest finding. The model classifies; code decides what may be counted and when it may
be shown. Rules are documented in docs/methodology/*.md and tested in pipeline/analysis/tests.
"""
from __future__ import annotations

from . import exchanges as X
from . import lexicon, ph
from .words import norm

MATERIAL = {"low": 1, "medium": 2, "high": 3}
CONF = {"high": 1.0, "medium": 0.7, "low": 0.4}
CHALLENGE_ACTIONS = {"pursued_unanswered_component", "challenged_assertion", "requested_substantiation",
                     "identified_contradiction", "corrected_with_support", "returned_to_original_question",
                     "reformulated_question", "clarified_terminology"}
EVIDENCE_REQUEST = {"requested_substantiation"}
NO_OPPORTUNITY = {"no_reasonable_opportunity", "opportunity_unavailable_in_source", "interrupted_before_completion", "pending"}


class Ctx:
    def __init__(self, conv: dict):
        self.conv = conv
        self.u = {u["id"]: u for u in conv["utterances"]}
        self.t = {t["id"]: t for t in conv["turns"]}
        self.rejected: list[dict] = []

    def span(self, uids: list[str], quote: str | None, where: str):
        """Verify a quote is verbatim in the given utterances; returns {w0,w1,t0,t1,uid} or None (and logs)."""
        if not quote:
            return None
        for uid in uids:
            u = self.u.get(uid)
            if not u:
                continue
            hit = lexicon.find_span(self.conv["words"], u["w0"], u["w1"], quote)
            if hit:
                w = self.conv["words"]
                return {"w0": hit[0], "w1": hit[1], "t0": w[hit[0]]["t0"], "t1": w[hit[1]]["t1"], "uid": uid}
        # multi-utterance quote: try the joined range
        us = [self.u[x] for x in uids if x in self.u]
        if us:
            hit = lexicon.find_span(self.conv["words"], min(u["w0"] for u in us), max(u["w1"] for u in us), quote)
            if hit:
                w = self.conv["words"]
                return {"w0": hit[0], "w1": hit[1], "t0": w[hit[0]]["t0"], "t1": w[hit[1]]["t1"], "uid": None}
        self.rejected.append({"where": where, "quote": quote, "reason": "not verbatim in the cited utterances"})
        return None

    def end(self, uids: list[str]) -> float:
        return max(self.u[x]["t1"] for x in uids if x in self.u)

    def start(self, uids: list[str]) -> float:
        return min(self.u[x]["t0"] for x in uids if x in self.u)


def _turn_uids(ctx: Ctx, tids: list[str]) -> list[str]:
    return [uid for tid in tids for uid in ctx.t[tid]["utterances"]]


def merge_exchange(ctx: Ctx, ex: dict, ans: dict, meter: dict) -> dict:
    iu = [x for tid in ex.get("lead_in_turns", []) + [ex["interviewer_turn"]] for x in ctx.t[tid]["utterances"]]
    au = _turn_uids(ctx, ex["answer_turns"])
    nu = ctx.t[ex["next_turn"]]["utterances"] if ex["next_turn"] else []
    known_i = set(iu)
    out = {"id": ex["id"], "turns": ex, "interviewer": {}, "answer": None}

    # --- interviewer
    fx = []
    for f in ans["interviewer"]["utterances"]:
        if f["id"] in known_i:
            fx.append({"uid": f["id"], "function": f["function"], "display_at": ctx.u[f["id"]]["t1"]})
    q = ans["interviewer"].get("question")
    if q:
        req = [x for x in q["request_ids"] if x in known_i] or iu
        q = dict(q, request_ids=req, display_at=ctx.end(req))
        for p in q["premises"]:
            p["interviewer_adopts"] = bool(p["interviewer_adopts"]) and p["status"] != "attributed"
    rel = ans["interviewer"]["relation_to_previous"]
    first_sub = next((f["uid"] for f in fx if f["function"] not in ("acknowledgment",)), iu[0])
    rel = dict(rel, display_at=ctx.u[first_sub]["t1"])
    asserts = []
    for a in ans["interviewer"].get("assertions", []):
        ids = [x for x in a["utterance_ids"] if x in known_i]
        sp = ctx.span(ids or iu, a["quote"], f"{ex['id']} interviewer assertion")
        if sp:
            asserts.append(dict(a, span=sp, ph=ph.reading(a.get("ph_raw"), "exchange analysis"), display_at=ctx.end(ids or [sp["uid"] or iu[-1]])))
    out["interviewer"] = {"speaker": ctx.t[ex["interviewer_turn"]]["speaker"], "utterance_functions": fx, "question": q,
                          "relation_to_previous": rel, "assertions": asserts,
                          "t0": ctx.start(iu), "t1": ctx.end(iu)}

    # --- answer
    a = ans.get("answer")
    if a and au:
        units = []
        for un in a["units"]:
            uids = [x for x in un["utterance_ids"] if x in set(au)]
            if not uids:
                ctx.rejected.append({"where": f"{ex['id']} unit {un['id']}", "reason": "no valid utterance ids"})
                continue
            end = ctx.end(uids)
            # p/H: the meter's per-line score is canonical where it exists (reuse, not re-inference); the exchange
            # reading is kept as a second reading and a disagreement over one band is flagged for review.
            mvals = [meter[x]["raw"] for x in uids if x in meter]
            ex_raw = un["ph"]["raw"]
            if mvals:
                main = ph.reading(round(max(mvals), 1), "meter rubric.ts (per line, max over unit)")
            else:
                main = ph.reading(ex_raw, "exchange analysis (rubric.ts bands)")
            ph_rec = {"reading": main, "second_reading": ph.reading(ex_raw, "exchange analysis") if mvals else None,
                      "review": bool(mvals and ex_raw is not None and abs(max(mvals) - ex_raw) > 1.0),
                      "features": [], "note": un["ph"]["contextual_note"], "display_at": end}
            for ft in un["ph"]["features"]:
                sp = ctx.span(uids, ft["quote"], f"{ex['id']} {un['id']} p/H feature")
                if sp:
                    ph_rec["features"].append(dict(ft, span=sp))
            emph = []
            for e in un["emphasis"]:
                sp = ctx.span(uids, e.get("words"), f"{ex['id']} {un['id']} emphasis") if e.get("words") else None
                if e["direction"] in ("downplay", "overplay") and e["basis"] == "observable_language" and not sp:
                    continue  # an observable-language call must point at verbatim words
                if e["basis"] == "demonstrated_against_evidence" and not e.get("reference_point"):
                    e = dict(e, basis="observable_language")  # no reference point -> cannot claim demonstrated misstatement
                disp = ctx.u[sp["uid"]]["t1"] if sp and sp["uid"] else end
                emph.append(dict(e, span=sp, display_at=disp))
            ap = un["appeal"]
            ap_span = ctx.span(uids, ap.get("quote"), f"{ex['id']} {un['id']} appeal")
            appeal = dict(ap, span=ap_span, display_at=end)
            if ap["primary"] in ("reasoning", "emotion", "trust", "mixed") and not ap_span:
                appeal["review_note"] = "supporting quote not verbatim"
            fl = un["fallacy"]
            fl_spans = [s for s in (ctx.span(uids, w, f"{ex['id']} {un['id']} fallacy") for w in fl.get("words", [])) if s]
            fl = dict(fl, spans=fl_spans)
            if fl["status"] in ("identified", "possible") and (not fl["name"] or not fl_spans):
                fl.update(status="insufficient_context", downgraded="no verbatim words or no name")
            if fl["status"] == "identified" and fl.get("context_resolves"):
                fl.update(status="possible", downgraded="context may resolve the defect")
            ca = fl.get("complete_after")
            fdisp = max(end if ca not in ctx.u else ctx.u[ca]["t1"], max((s["t1"] for s in fl_spans), default=0))
            fl["display_at"] = fdisp
            devs = []
            for d in un["devices"]:
                sp = ctx.span(uids, d["words"], f"{ex['id']} {un['id']} device")
                if sp:
                    devs.append(dict(d, span=sp, display_at=ctx.u[sp["uid"]]["t1"] if sp["uid"] else end))
            claims = []
            for c in un["claims"]:
                sp = ctx.span(uids, c["quote"], f"{ex['id']} {un['id']} claim")
                if not sp:
                    continue
                claims.append(dict(c, local_id=c["id"], id=f"{ex['id']}.{c['id']}", span=sp, display_at=end,
                                   speaker=ctx.u[uids[0]]["speaker"]))
            units.append({"id": f"{ex['id']}.{un['id']}", "utterance_ids": uids, "function": un["function"],
                          "t0": ctx.start(uids), "t1": end, "ph": ph_rec, "emphasis": emph, "appeal": appeal,
                          "fallacy": fl, "devices": devs, "claims": claims})
        prog = []
        for p in a["responsiveness"]["progression"]:
            if p["after"] in ctx.u:
                prog.append(dict(p, display_at=ctx.u[p["after"]]["t1"]))
        prog.sort(key=lambda p: p["display_at"])
        fin = dict(a["responsiveness"]["final"], display_at=ctx.end(au))
        out["answer"] = {"speaker": ctx.t[ex["answer_turns"][0]]["speaker"], "t0": ctx.start(au), "t1": ctx.end(au),
                         "units": units, "responsiveness": {"progression": prog, "final": fin}}
    # --- follow-through: known only once the next turn has been heard
    ft = ans["follow_through"]
    ft_at = ctx.end(nu) if nu else (ctx.end(au) if au else ctx.end(iu))
    out["follow_through"] = dict(ft, display_at=ft_at)
    out["missed_opportunities"] = [dict(m, display_at=ft_at, editorial=True) for m in ans["missed_opportunities"]]
    out["unresolved"] = [dict(r, display_at=ft_at, editorial=True) for r in ans["unresolved"]]
    return out


def ledger_update(ledger: list[dict], merged: dict):
    """Add this exchange's claims; apply follow-through actions to them and to earlier claims."""
    if merged["answer"]:
        for un in merged["answer"]["units"]:
            for c in un["claims"]:
                ledger.append({"id": c["id"], "exchange": merged["id"], "speaker": c["speaker"], "quote": c["quote"],
                               "span": c["span"], "t0": c["span"]["t0"], "type": c["type"], "checkable": c["checkable"],
                               "materiality": c["materiality"], "invites_scrutiny": c["invites_scrutiny"],
                               "evidence": c["evidence"], "actions": [], "status": "open"})
    ids = {c["id"]: c for c in ledger}
    local = {c["id"].split(".", 1)[1]: c for c in ledger if c["exchange"] == merged["id"]}
    ft = merged["follow_through"]
    for pc in ft["per_claim"]:
        c = ids.get(pc["claim_id"]) or local.get(pc["claim_id"])
        if c:
            c["actions"].append({"exchange": merged["id"], "action": pc["action"], "note": pc["note"], "at": ft["display_at"]})
    for c in ledger:
        acts = [x["action"] for x in c["actions"]]
        if any(x in CHALLENGE_ACTIONS for x in acts):
            c["status"] = "challenged"
        elif c["exchange"] == merged["id"] and ft["available"] == "interview_ended":
            c["status"] = "segment_ended"  # the next turn closed the segment: acknowledged, no time to test it
        elif c["exchange"] == merged["id"] and ft["available"] != "yes":
            c["status"] = "no_opportunity_in_source"
        elif c["status"] == "open" and c["exchange"] == merged["id"]:
            c["status"] = "left_standing" if acts and not any(x in NO_OPPORTUNITY for x in acts) else "open"


def eligible(c: dict) -> bool:
    """Eligible for journalistic scrutiny (methodology: interviewer.md 8.8): a guest claim that is checkable or
    consequential (materiality medium/high) AND that the analysis says reasonably invites scrutiny."""
    return c["invites_scrutiny"] and (c["checkable"] or MATERIAL[c["materiality"]] >= 2)


def scorecard(ex_list: list[dict], ledger: list[dict], guest: str) -> dict:
    qs = [e for e in ex_list if e["interviewer"]["question"] and e["answer"]]
    fin = [e["answer"]["responsiveness"]["final"]["state"] for e in qs]
    units = [u for e in ex_list if e["answer"] for u in e["answer"]["units"]]
    gclaims = [c for c in ledger if c["speaker"] == guest]
    elig = [c for c in gclaims if eligible(c)]
    opp = [c for c in elig if c["status"] not in ("no_opportunity_in_source", "segment_ended")]
    fall = [u for u in units if u["fallacy"]["status"] == "identified"]
    poss = [u for u in units if u["fallacy"]["status"] == "possible"]
    supported = [c for c in gclaims if c["checkable"] and c["evidence"]["class"] in ("documented", "identifiable_source", "data_supplied")]
    missed = [m for e in ex_list for m in e["missed_opportunities"]]
    def item(key, n, d, pop, rule):
        return {"key": key, "n": n, "of": d, "population": pop, "rule": rule}
    return {"scope": "full source segment", "items": [
        item("questions_asked", len(qs), None, "substantive interviewer questions that got an answer in the source", "exchange has a parsed question and an answer"),
        item("answered", sum(s == "answered" for s in fin), len(qs), "substantive questions", "final responsiveness = answered"),
        item("partially", sum(s in ("partially_answered", "indirectly_answered") for s in fin), len(qs), "substantive questions", "final = partially or indirectly answered"),
        item("not_answered", sum(s in ("pivoted", "deflected", "evaded", "refused") for s in fin), len(qs), "substantive questions", "final = pivoted, deflected, evaded or refused"),
        item("checkable_claims", sum(c["checkable"] for c in gclaims), len(gclaims), "claims the guest made (all types)", "claim.checkable"),
        item("supported_in_exchange", len(supported), sum(c["checkable"] for c in gclaims), "checkable guest claims", "evidence class documented, identifiable source or data supplied"),
        item("eligible_for_scrutiny", len(elig), len(gclaims), "claims the guest made", "invites scrutiny AND (checkable OR materiality medium/high)"),
        item("challenged", sum(c["status"] == "challenged" for c in opp), len(opp), "eligible claims the interviewer had a chance to answer", "a later interviewer turn challenged, sought evidence, clarified or returned"),
        item("left_standing", sum(c["status"] == "left_standing" for c in opp), len(opp), "eligible claims the interviewer had a chance to answer", "next turn(s) acknowledged, accepted or moved on"),
        item("unanswered_at_close", sum(c["status"] == "segment_ended" for c in elig), len(elig), "eligible claims", "made in the last answer; the interviewer's next turn closed the segment"),
        item("missed_follow_ups", len(missed), None, "LITMUS editorial findings", "all four conditions in interviewer.md 8.9"),
        item("fallacies_identified", len(fall), sum(u["fallacy"]["status"] != "no_argument" for u in units), "guest units that present an argument", "status identified after verification"),
        item("fallacies_possible", len(poss), sum(u["fallacy"]["status"] != "no_argument" for u in units), "guest units that present an argument", "status possible"),
    ]}


def strongest_finding(ex_list: list[dict], ledger: list[dict], guest: str) -> dict | None:
    """Deterministic pick (rendering.md §scorecard): the most material eligible claim that was left standing with a
    real opportunity, repeated claims first; else an identified fallacy; else a non-answer. Ties: earliest."""
    elig = [c for c in ledger if c["speaker"] == guest and eligible(c) and c["status"] == "left_standing"]
    if elig:
        def rep(c):  # how many other left-standing claims repeat this one's closing words (a repeated line)
            tail = " ".join(norm(x) for x in c["quote"].split()[-4:])
            return sum(1 for d in elig if d is not c and tail in " ".join(norm(x) for x in d["quote"].split()))
        reps = {c["id"]: rep(c) for c in elig}  # computed first: list.sort empties the list while it sorts
        c = sorted(elig, key=lambda c: (-MATERIAL[c["materiality"]], -reps[c["id"]], c["t0"]))[0]
        return {"kind": "claim_left_standing", "claim_id": c["id"], "quote": c["quote"], "t0": c["t0"],
                "repeats": reps[c["id"]], "evidence": c["evidence"]["class"], "actions": c["actions"]}
    for e in ex_list:
        for u in (e["answer"] or {}).get("units", []):
            if u["fallacy"]["status"] == "identified":
                return {"kind": "fallacy", "unit": u["id"], "name": u["fallacy"]["name"], "t0": u["t0"]}
    return None


def analyze(conv: dict, cache_dir: str, meter: dict | None = None, model: str | None = None, log=print) -> dict:
    meter = meter or {}
    ctx = Ctx(conv)
    exs = X.segment(conv)
    ledger: list[dict] = []
    merged_all, usage = [], []
    prev = ""
    for ex in exs:
        req = X.build_request(conv, ex, [{"id": c["id"], "speaker": c["speaker"], "quote": c["quote"], "status": c["status"]} for c in ledger], prev, meter)
        ans, rec = X.call(req, cache_dir, model)
        usage.append(dict(rec, exchange=ex["id"]))
        m = merge_exchange(ctx, ex, ans, meter)
        ledger_update(ledger, m)
        merged_all.append(m)
        q = m["interviewer"]["question"]
        prev = (prev + f" {ex['id']}: asked '{q['central_request']}'" + (f", answer {m['answer']['responsiveness']['final']['state']}." if m["answer"] else ".")) if q else prev
        log(f"{ex['id']}: {len(m['answer']['units']) if m['answer'] else 0} units, cached={rec.get('cached')}")
    guest = next(s["id"] for s in conv["speakers"] if s["role"] == "guest")
    for c in ledger:
        c["eligible_for_scrutiny"] = eligible(c)
        if not c["eligible_for_scrutiny"] and c["status"] == "open":
            c["status"] = "not_eligible"
    unresolved = sorted([dict(r, exchange=e["id"]) for e in merged_all for r in e["unresolved"]], key=lambda r: (r["priority"], r["display_at"]))
    return {"schema": "litmus.analysis/1", "method": X.METHOD_VERSION, "conversation": conv, "exchanges": merged_all,
            "claims": ledger, "unresolved": unresolved, "scorecard": scorecard(merged_all, ledger, guest),
            "strongest_finding": strongest_finding(merged_all, ledger, guest), "rejected": ctx.rejected,
            "usage": usage, "review": {"status": "machine analysis; not human-adjudicated",
                                       "flags": [u["id"] for e in merged_all if e["answer"] for u in e["answer"]["units"] if u["ph"]["review"]]}}
