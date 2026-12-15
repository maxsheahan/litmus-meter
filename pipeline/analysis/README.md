# pipeline/analysis: LITMUS interview analysis engine

Full-segment analysis of an interview (guest and interviewer), and the spec that drives the two-state dashboard
(`scripts/shorts/template-dash2.html`). Methodology: `docs/methodology/README.md`.

```
python3 -m litmus_analysis conversation <fixture> <out.json>
python3 -m litmus_analysis analyze <fixture> <out.json> [--cache DIR] [--model sonnet]
python3 -m litmus_analysis dashboard <analysis.json> <fixture> <dash-spec.json> [--video clip.mp4]
python3 -m unittest discover -s tests
node scripts/shorts/dash-qa.mjs <dash-spec.json> $F <outdir>                 # layout + safe areas
node scripts/shorts/render23.mjs <dash-spec.json> out.mp4 $F --stills <dir> <t...>
```

A fixture folder holds `meta.json` (source, speakers, ASR fixes, excerpt edits), `source-words.json` (whisper.cpp -ojf of
the FULL source), `turns.json` (speaker turns, typed by hand), optional `legacy-spec-v1.json` (the Short's meter scores),
`model-cache/` (model answers keyed by hash), `out/`, `audit/`.

Model calls use the `claude -p` contract (`$LITMUS_CLAUDE_BIN`, `LITMUS_ANALYSIS_MODEL`, default sonnet). Where `claude -p` is
not signed in, `pipeline/tools/claude-queue.py` queues requests for a session agent (pipeline/reference/queue-scoring.md).

Not wired to any scheduled task. Adopting it in scheduled Shorts is a recipe change that needs Max's word.
