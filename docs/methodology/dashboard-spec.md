# Dashboard layout (template-dash2, 1080x1920)

Since 2026-12-16 everything sits in the LITMUS safe box x 60-860, y 270-1500 (`profiles.json` house_box; measured TikTok
overlays, Max approved the mockup). Was brand at 132, footage 960x540 at 300, dashboard 48-908 to 1540.

| Zone | y | Content |
|---|---|---|
| Brand | 284-328 | LITMUS mark, mode pill (GUEST / INTERVIEWER + name), "EDITED CLIP · N CUTS" (x 60-860) |
| Question | 336-438 | tags (one line, 22 px) + verbatim question (2 lines, Newsreader italic 31 px) or Context + title |
| Footage | 442-892 | 800x450 at x 60 (setup() returns this box to render23) |
| Speaker + transcript | 900-1042 | name, role; 2 lines, word reveal, highlights |
| Dashboard | 1051-1499 | guest pane or interviewer pane, the 860x482 footprint scaled 0.93 from its top-left (800x448) |
| Clearance | 1500-1920 | platform UI (TikTok caption from 1530) |

Guest pane: p/H strip (PRACTICAL and HYPERBOLIC at the ends, one band word under the marker: Calm, Grounded, Mixed Signals, Running Hot, Hyperbolic; never all five on the strip) with a LINE BY LINE row (one cell per guest line, filled in its band colour when the line ends, hatched if unscored, current line outlined and pulsing); EMPHASIS needle + LEANED ON; LOGICAL FALLACY; ANSWER SO FAR; EVIDENCE.
Interviewer pane: QUESTION FRAMING; QUESTION TARGET; FOLLOW-UP; CLAIM ACCOUNTABILITY; STILL OPEN.

Host pane (Max 12-16, 9:07 to 10:42 AM, fourth statement of the same rule): the interviewer pane shows ONLY the question being asked now: its framing and rating (head, one-line note, directness / specificity / type chips). It appears as the host STARTS the question (`preview_at`), with no pause or freeze (a freeze tool was tried and removed), and never shows another question, the target, the follow-up label, segment totals or the open question in the pane (those stay in the analysis and on the end card). Each later question shows its own framing only when asked. Optional `--hold` keeps the host pane over the guest's first words and is off by default.
Swap is sequential (old out 0.15 s, new in 0.2 s), never both panes at once. p/H marker (0.45 s) and needle (0.5 s) move with an ~8% spring overshoot. Any value that changes pops (scale + warm flash, 0.32 s). Meter bounce is LIGHT by default (Max 12-15): while a guest line is read, marker (±0.3 of 14) and needle (±2.5°) wobble around the reading already shown, scaled by the speech envelope (spec.env), settling as the line is scored; never toward a future value. spec.bounce off/faint/full remain. A red live dot by the speaker's name pulses while words are being spoken; LISTENING ticks while the host listens. All motion is a pure function of t over precomputed states (no new information appears early).
The dashboard draws 800 wide (860 scaled 0.93) to stay clear of the right-hand action column, which TikTok starts at x 880 from y 725.
End card (scaled 0.93 from x 60, y 272): "The exchange, scored", full-segment scope, machine-analysis label, strongest finding, five counts with populations.
