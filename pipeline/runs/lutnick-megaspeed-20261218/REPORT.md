# lutnick-megaspeed-20261218: REPORT

**Mode: FULL, built and gated; NOT YET UPLOADED (waiting on the blind judge, rubric rows 18 to 20, and the independent audit, which a worker fork cannot spawn).** final.mp4 86.2 s, 1080x1920, md5 see SHORT-build section. No ElevenLabs call (narration off). Nothing is public.

dash2: yes (direct, 3 model calls in one analysis run, dash-qa failures 0, body counters set to the meter's tally with --meter-spec)

- **Slot:** paper. **Tied to:** brief 1, Commerce Secretary Howard Lutnick grilled by the Senate Banking Committee over Nvidia chips sold to China. The lead (Congress overrides the Epstein veto) had no filmed exchange on a source's own player that downloads here (Blanche's roundtable had no posted video found; Massie spoke in hallways; Senate floor video is C-SPAN, refused); the Scout used brief 1.
- **Pitch:** issue #139, `pitch (paper): Howard Lutnick on whether Bessent told the truth about Megaspeed (2026-12-18)`. **Format:** `did-they-answer`.
- **Source:** official Senate Banking Committee archive, ISVP `banking121726`, format 712 (720p), hearing seconds 2949.9 to 3012.3 (downloaded 2890 to 3125). U.S. government footage. source_check.py ok. (The issue body's JSON shows `source_url` with a stray two-backtick prefix that the GitHub API adds on write; the Producer used the clean local copy `pitch.md`.)
- **Exchange:** Sen. Elizabeth Warren (D-Mass.) asks Commerce Secretary Lutnick, yes or no, whether Treasury Secretary Bessent was telling the truth that Lutnick refused for months to put Megaspeed on the export blacklist. Lutnick: "No, he was wrong when he said that on television, and you quoted all sorts of fake news. I'm tired of listening to fake news, unsourced. The CBS report was wrong."
- **Out point:** ends sentence "The CBS report was wrong." / next words: "We know from October of 2025, there was public reporting..." (same speaker, answer continues). The pitch's planned end (about 3040 s, through Lutnick's "It was a mistake") was dropped: from hearing 3012 to 3037 Warren and Lutnick talk over each other and two Whisper passes disagree on the words ("That's why I said so" vs "So if I could just be clear"), so no honest caption or silent cut exists there.

## Reading
- Meter, three runs, strict rule: 3 claims, **0 played it down, 0 played it up, 3 straight**; heat 2.9 Mixed Signals (verdict runs 2.9, 2.9, 3.2); style "Denies, then dismisses the sources"; fallacy: Poisoning the well. Hottest line 3.4 ("you quoted all sorts of fake news"). Attack-only lines counted as made smaller: none (nothing counted as smaller).
- Duck reading: 0 Ducked of 3 lines (line 1 answers; lines 2 and 3 are asides). Blame gate: PASS.
- The dash2 body's counters follow the meter's tally (`--meter-spec spec-v1.json`); without it the body said "Played down 1" where the meter said 0 (two readings; fixed for the file, the dash2 analysis itself still reads the line differently).

## Gates
| Gate | Result |
|---|---|
| source_check.py | exit 0 |
| spec_diff | exit 0 (17 justified) |
| add_marks.py | exit 0 (19% underlined) |
| ruling_lint.py | PASS |
| punct.py | ok |
| blame_gate | PASS |
| dash-qa.mjs | failures 0 |
| facts_block (justFacts) | valid for a Short; check_spotlight S8 PASS |
| intro_render.mjs | exit 0 (first pass failed OUTSIDE SAFE BOX: four-line facts card; shortened to three lines) |
| focus_end_render.mjs | exit 0 (beats D then E, 9.2 s, Straight variant) |
| thumb_card.mjs | exit 0 after one refusal (my first words were not word for word); "Fake news, unsourced", teal theme, face frame from the source footage |
| thumb_open.py | exit 0 after padding the audio 0.08 s to the picture length (same tool fault as 12-16 and 12-17) |
| check_spotlight.py | PASS S1 to S8 |
| end_tail.py | `{"verdict": "PASS", "narration": "none", "file_end_s": 86.2, "tail_music_rms_dbfs": -38.2, "problems": []}` |
| Loudness | -14.5 LUFS, -2.2 dBTP |
| check_short --stills / --gates / full | not run: they read the meter66 layout and the body is dash2 (producer.md 5-dash2 item 5) |
| Audit (independent) | NOT RUN: a worker fork may not spawn subagents |
| Rubric rows 18 to 20 (blind judge) | NOT RUN, same reason |

## Needs Max's eye
- The end screen carries "Denies, then dismisses the sources" and "stated plainly" for a reply the duck reading calls an answer; there is no "Did he answer?" beat because he answered.
- The dash2 analysis and the meter disagree on line 3 (see Reading).
- Captions are majority readings across Whisper passes; Whisper small.en spells Bessent "Besant" and Megaspeed "mega-speed" (fixed by hand).
