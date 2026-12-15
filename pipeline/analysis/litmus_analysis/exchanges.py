"""Exchange segmentation and the one model call per exchange.

Exchange = one substantive interviewer turn (with any acknowledgment / soundbite turns before it), the guest turn(s)
that answer it, and the next substantive interviewer turn (read only for follow-through). Segmentation is
deterministic: a new exchange starts at every substantive interviewer turn. Classification of what each utterance
DOES is the model's job (an exchange's interviewer turn may hold context, a quoted critic and a question).

Model contract: the same one the meter uses everywhere (pipeline/tools/local-meter.mjs):
  $LITMUS_CLAUDE_BIN -p --model M --system-prompt <rubric> --json-schema <schema> --output-format json  (stdin = user)
In scheduled cloud tasks that is `claude -p`; in project threads it is pipeline/tools/claude-queue.py (a session
subagent answers). Answers are cached by sha256(model, rubric, schema, user) so re-rendering never re-runs inference.
"""
from __future__ import annotations

import hashlib
import json
import os
import subprocess
from pathlib import Path

from . import lexicon

HERE = Path(__file__).resolve().parent.parent
RUBRIC = HERE / "rubric" / "exchange-analysis-v1.md"
SCHEMA = HERE / "schema" / "exchange-analysis-v1.schema.json"
METHOD_VERSION = "exchange-analysis-v1"


def segment(conv: dict) -> list[dict]:
    """Rules: (1) a new exchange starts at each substantive interviewer turn; (2) an interviewer turn followed by no
    guest turn before the next interviewer turn (a lead-in to a soundbite) joins the following exchange; (3) a final
    interviewer turn answered by nothing substantive (a sign-off) is not an exchange of its own: it is read as the
    previous exchange's next turn (follow-through) only."""
    turns = conv["turns"]
    starts = [k for k, t in enumerate(turns) if t["role"] == "interviewer" and t["substantive"]]
    groups: list[list[int]] = []
    lead: list[int] = []
    for n, k in enumerate(starts):
        nxt = starts[n + 1] if n + 1 < len(starts) else len(turns)
        has_guest = any(turns[j]["role"] == "guest" and turns[j]["substantive"] for j in range(k + 1, nxt))
        if not has_guest and n + 1 < len(starts):
            lead.append(k)
            continue
        groups.append(lead + [k])
        lead = []
    if groups:
        last = groups[-1][-1]
        if not any(turns[j]["role"] == "guest" and turns[j]["substantive"] for j in range(last + 1, len(turns))):
            groups.pop()
    exchanges = []
    for n, g in enumerate(groups):
        k = g[-1]
        nxt_start = groups[n + 1][0] if n + 1 < len(groups) else next((s for s in starts if s > k), None)
        stop = nxt_start if nxt_start is not None else len(turns)
        lead_turns = [turns[j]["id"] for j in range(g[0], k) ]
        body = turns[k + 1:stop]
        exchanges.append({"id": f"E{n + 1}", "interviewer_turn": turns[k]["id"],
                          "lead_in_turns": [t for t in lead_turns if turns[[x["id"] for x in turns].index(t)]["role"] == "interviewer"],
                          "answer_turns": [t["id"] for t in body if t["role"] == "guest"],
                          "other_turns": [t for t in lead_turns if turns[[x["id"] for x in turns].index(t)]["role"] != "interviewer"]
                                         + [t["id"] for t in body if t["role"] not in ("guest", "interviewer")],
                          "next_turn": turns[nxt_start]["id"] if nxt_start is not None else None})
    return exchanges


def _lines(conv: dict, turn_ids: list[str], meter: dict) -> list[str]:
    uix = {u["id"]: u for u in conv["utterances"]}
    tix = {t["id"]: t for t in conv["turns"]}
    sp = {s["id"]: s for s in conv["speakers"]}
    out = []
    for tid in turn_ids:
        t = tix[tid]
        for uid in t["utterances"]:
            u = uix[uid]
            ind = lexicon.scan(conv["words"], u["w0"], u["w1"])
            tag = ""
            if ind:
                tag = "  [candidates: " + "; ".join(f"{h['family']}: \"{h['phrase']}\"" for h in ind) + "]"
            m = meter.get(uid)
            mtag = f"  [meter p/H {m['raw']}]" if m else ""
            shown = "" if u["in_excerpt"] >= 0.5 else "  (not in the video excerpt)"
            out.append(f"{uid} {sp[t['speaker']]['name']} ({t['role']}): {u['text']}{tag}{mtag}{shown}")
    return out


def build_request(conv: dict, ex: dict, ledger: list[dict], prev_summary: str, meter: dict) -> str:
    meta = conv["interview"]
    parts = [
        f"INTERVIEW: {meta['title']}. {meta['program']}, {meta['network']}, {meta['date']}.",
        f"SPEAKERS: " + "; ".join(f"{s['name']} ({s['role']}, {s.get('affiliation', '')})" for s in conv["speakers"]),
        f"BACKGROUND (from the editor, not from a speaker): {meta.get('background', '')}",
        f"SOURCE: {conv['source']['description']} The source runs {conv['source']['duration']:.0f} s and is the complete "
        f"segment as published; nothing before or after it is available. The video excerpt shows source seconds "
        + ", ".join(f"{a:.1f}-{b:.1f}" for a, b in conv["edits"]) + ".",
        f"EXCHANGE: {ex['id']}. PREVIOUSLY: {prev_summary or 'This is the first exchange.'}",
        "LEDGER OF EARLIER CLAIMS (id: speaker: quote [status so far]):",
        *([f"  {c['id']}: {c['speaker']}: \"{c['quote']}\" [{c['status']}]" for c in ledger] or ["  (none)"]),
        "", "INTERVIEWER TURN:", *_lines(conv, ex.get("lead_in_turns", []) + [ex["interviewer_turn"]], meter),
    ]
    if ex["other_turns"]:
        parts += ["", "OTHER VOICES INSIDE THIS EXCHANGE (soundbites the program played; not the guest):",
                  *_lines(conv, ex["other_turns"], meter)]
    parts += ["", "ANSWER:", *(_lines(conv, ex["answer_turns"], meter) or ["(no answer in the source)"])]
    parts += ["", "NEXT INTERVIEWER TURN (read for follow-through only):",
              *(_lines(conv, [ex["next_turn"]], meter) if ex["next_turn"] else ["(the source ends; no next turn)"])]
    parts += ["", "Give claims local ids c1, c2... Refer to ledger claims by their ledger id."]
    return "\n".join(parts)


def _key(model: str, system: str, schema: str, user: str) -> str:
    return hashlib.sha256("\x00".join([model, system, schema, user]).encode()).hexdigest()[:20]


def call(user: str, cache_dir: str, model: str | None = None) -> tuple[dict, dict]:
    """Returns (answer, usage_record). Raises on a malformed answer (no silent fallback)."""
    model = model or os.environ.get("LITMUS_ANALYSIS_MODEL", "sonnet")
    system = RUBRIC.read_text()
    schema = SCHEMA.read_text()
    key = _key(model, system, schema, user)
    os.makedirs(cache_dir, exist_ok=True)
    path = os.path.join(cache_dir, key + ".json")
    rec = {"key": key, "model": model, "method": METHOD_VERSION, "chars_in": len(system) + len(schema) + len(user),
           "est_tokens_in": (len(system) + len(schema) + len(user)) // 4}
    if os.path.exists(path):
        with open(path) as f:
            cached = json.load(f)
        rec.update(cached.get("usage", {}), cached=True)
        return cached["answer"], rec
    binp = os.environ.get("LITMUS_CLAUDE_BIN", "claude")
    p = subprocess.run([binp, "-p", "--model", model, "--system-prompt", system, "--json-schema", schema,
                        "--output-format", "json", "--tools", "", "--setting-sources", "", "--strict-mcp-config",
                        "--no-session-persistence"], input=user, capture_output=True, text=True,
                       timeout=float(os.environ.get("LITMUS_ANALYSIS_TIMEOUT", "3600")))
    if p.returncode != 0:
        raise RuntimeError(f"model call failed ({p.returncode}): {p.stderr[:300]}")
    env = json.loads(p.stdout)
    ans = env.get("structured_output")
    if not isinstance(ans, dict) or "interviewer" not in ans:
        raise RuntimeError(f"malformed answer for {key}")
    usage = {"model_usage": env.get("modelUsage", {}), "cost_usd": env.get("total_cost_usd")}
    with open(path, "w") as f:
        json.dump({"answer": ans, "usage": usage, "user": user}, f, indent=1)
    rec.update(usage, cached=False)
    return ans, rec
