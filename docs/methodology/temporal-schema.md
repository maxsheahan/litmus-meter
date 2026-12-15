# Temporal conversation model

`litmus.conversation/1`: words (source seconds) -> turns (speaker, role, substantive) -> utterances (sentence-level, ack flag,
in_excerpt share). `litmus.analysis/1` adds exchanges whose every item has a `display_at` in source seconds.

Rules:
- An item displays at the end of the last word it rests on (fallacy: argument completion; final answer: end of answer;
  follow-through: end of the next interviewer turn).
- Clip mapping: source -> clip through the excerpt edits. An event inside a cut takes effect at the next shown moment.
- A question whose last word straddles an edit shows from that word's start (the viewer heard it).
- A question asked only in a cut is labelled "ASKED IN A PART CUT FROM THIS CLIP".
- The spec samples states at every event time; the template never computes analysis.
