"""CLI.
  python3 -m litmus_analysis conversation <fixture_dir> <out.json>
  python3 -m litmus_analysis analyze <fixture_dir> <out.json> [--cache DIR] [--model sonnet]
  python3 -m litmus_analysis dashboard <analysis.json> <fixture_dir> <out-spec.json> [--video clip.mp4] [--env-from clip.mp4] [--hold]
Run from pipeline/analysis (or with PYTHONPATH=pipeline/analysis)."""
from __future__ import annotations

import json
import os
import sys

from . import conversation, legacy, words


def load_fixture(d: str) -> dict:
    meta = json.load(open(os.path.join(d, "meta.json")))
    ws, hints = words.load_whisper(os.path.join(d, "source-words.json"))
    words.apply_fixes(ws, meta.get("asr_fixes", []))
    turns = json.load(open(os.path.join(d, "turns.json")))
    edits = meta.get("excerpt", {}).get("edits")
    conv = conversation.build(meta, ws, turns, edits)
    conv["turn_hints"] = hints
    meter = {}
    lp = os.path.join(d, "legacy-spec-v1.json")
    if os.path.exists(lp) and edits:
        meter = legacy.meter_scores(json.load(open(lp)), conv, edits)
    return {"meta": meta, "conv": conv, "meter": meter}


def main(argv: list[str]) -> int:
    cmd = argv[0]
    if cmd == "fixture":
        from . import make_fixture
        return make_fixture.main(argv[1:])
    if cmd == "conversation":
        fx = load_fixture(argv[1])
        json.dump(fx["conv"], open(argv[2], "w"), indent=1)
        for u in fx["conv"]["utterances"]:
            m = fx["meter"].get(u["id"])
            print(f"{u['id']} {u['turn']} {u['role'][:5]:5} {u['t0']:7.2f}-{u['t1']:7.2f} ex={u['in_excerpt']:.1f} {'ACK ' if u['ack'] else ''}{'[p/H ' + str(m['raw']) + '] ' if m else ''}{u['text'][:110]}")
        return 0
    if cmd == "analyze":
        from .analyze import analyze
        fx = load_fixture(argv[1])
        cache = argv[argv.index("--cache") + 1] if "--cache" in argv else os.path.join(argv[1], "model-cache")
        model = argv[argv.index("--model") + 1] if "--model" in argv else None
        res = analyze(fx["conv"], cache, fx["meter"], model, log=lambda s: print(s, file=sys.stderr))
        json.dump(res, open(argv[2], "w"), indent=1)
        print(json.dumps({"exchanges": len(res["exchanges"]), "claims": len(res["claims"]), "rejected": len(res["rejected"])}))
        return 0
    if cmd == "dashboard":
        from . import dashboard
        an = json.load(open(argv[1]))
        fx = load_fixture(argv[2])
        video = argv[argv.index("--video") + 1] if "--video" in argv else None
        spec = dashboard.build_spec(an, fx["meta"], video, fx["meter"], hold="--hold" in argv)
        if "--meter-spec" in argv:  # the body's counters follow the meter's own per-line calls (spec-v1), so body, end screen and cover agree
            spec["tally"] = dashboard.meter_tally(json.load(open(argv[argv.index("--meter-spec") + 1])))
        if "--env-from" in argv:  # speech envelope of the clip's audio (drives the meters' reading bounce, as in meter66)
            spec["env"] = dashboard.speech_envelope(argv[argv.index("--env-from") + 1])
        json.dump(spec, open(argv[3], "w"), indent=1)
        print(json.dumps({"events": len(spec["timeline"]), "seconds": spec["clip_seconds"]}))
        return 0
    if cmd == "meter-lines":  # <dash-spec> <spec-v1> <out> [--offset s]: the guest panel, underlines and counters follow the meter's lines
        from . import dashboard
        off = float(argv[argv.index("--offset") + 1]) if "--offset" in argv else 0.0
        out = dashboard.apply_meter_lines(json.load(open(argv[1])), json.load(open(argv[2])), off)
        json.dump(out, open(argv[3], "w"), indent=1)
        print(json.dumps({"events": len(out["timeline"]), "tally": out["tally"][-1]}))
        return 0
    if cmd == "statement-frames":  # <dash-spec> <frames.json> <out>: stack a host's statements' framing in the host pane
        from . import dashboard
        out = dashboard.apply_statement_frames(json.load(open(argv[1])), json.load(open(argv[2])))
        json.dump(out, open(argv[3], "w"), indent=1)
        print(json.dumps({"events": len(out["timeline"])}))
        return 0
    print(__doc__)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
