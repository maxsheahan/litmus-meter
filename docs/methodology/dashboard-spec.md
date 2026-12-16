# Dashboard layout (template-dash2, 1080x1920)

| Zone | y | Content |
|---|---|---|
| Brand | 132-176 | LITMUS mark, mode pill (GUEST / INTERVIEWER + name), "EDITED CLIP · N CUTS" |
| Question | 184-296 | tags + verbatim question (2 lines, Newsreader italic) or Context + title |
| Footage | 300-840 | 960x540 |
| Speaker + transcript | 852-1048 | name, role; 3 lines, word reveal, highlights |
| Dashboard | 1058-1540 | guest pane or interviewer pane, same 860x482 footprint |
| Clearance | 1540-1920 | platform UI |

Guest pane: p/H strip (PRACTICAL and HYPERBOLIC at the ends, one band word under the marker: Calm, Grounded, Mixed Signals, Running Hot, Hyperbolic; never all five on the strip) with a LINE BY LINE row (one cell per guest line, filled in its band colour when the line ends, hatched if unscored, current line outlined and pulsing); EMPHASIS needle + LEANED ON; LOGICAL FALLACY; ANSWER SO FAR; EVIDENCE.
Interviewer pane: QUESTION FRAMING; QUESTION TARGET; FOLLOW-UP; CLAIM ACCOUNTABILITY; STILL OPEN.

Question hold (Max 12-16): after a question lands the interviewer pane stays up HOLD_MIN 1.5 s to HOLD_MAX 3.0 s, and never past the guest's first scored line (spec.holds); the pill reads THE QUESTION while held. The held pane shows only what the question already earned. Mode: interviewer pane during substantive interviewer speech; acknowledgments and soundbites do not switch; minimum dwell 1.2 s.
Swap is sequential (old out 0.15 s, new in 0.2 s), never both panes at once. p/H marker (0.45 s) and needle (0.5 s) move with an ~8% spring overshoot. Any value that changes pops (scale + warm flash, 0.32 s). Meter bounce is LIGHT by default (Max 12-15): while a guest line is read, marker (±0.3 of 14) and needle (±2.5°) wobble around the reading already shown, scaled by the speech envelope (spec.env), settling as the line is scored; never toward a future value. spec.bounce off/faint/full remain. A red live dot by the speaker's name pulses while words are being spoken; LISTENING ticks while the host listens. All motion is a pure function of t over precomputed states (no new information appears early).
The dashboard is 860 wide (not 960) to stay clear of the right-hand action column.
End card: "The exchange, scored", full-segment scope, machine-analysis label, strongest finding, five counts with populations.
