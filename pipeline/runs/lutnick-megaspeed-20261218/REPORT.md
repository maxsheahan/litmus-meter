# lutnick-megaspeed-20261218: REPORT

**Mode: FULL, v2 built and gated (fix round 1); NOT YET UPLOADED (waiting on a fresh blind judge for rubric rows 18 to 20; the first audit's FAILs are fixed in v2).** final.mp4 86.2 s, 1080x1920, md5 see SHORT-build section. No ElevenLabs call (narration off). Nothing is public.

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

## v2 (fix round 1, after the audit and the first blind judge)
final.mp4 md5 `24af5e5fd644740e1a3e365e84ee73dc` (86.2 s). First judge scored v1 2 of 6 on rows 18-20 (grade C 30/40); audit FAILs: body label "THIS LINE: PLAYED DOWN" under line 3, caption lost the spoken "quote,", Bessent's quote end. Changes:
- dash2 `emphasis` downplay entries and the "downplay" highlight removed from out/dash-spec.json (the meter and the end card say 0 played down; body, end card, caption and cover now all read 0 of 3). Patched in the JSON, not by a new model run: the dash2 analysis itself still reads Warren's "sourcing" as downplayed.
- Caption restores "quote," (U003 "were, quote, \"in"); Bessent's quote now ends after "for months." and "But Commerce has the pen," is Warren's own gloss (clip.txt, spec-v1, package.json, caption.txt, base-spec, qtimes).
- Framing card: "QUOTING A CRITIC" became "SETTING CONTEXT" and "EMBEDDED ASSUMPTION" (with its note about Warren's wording) became "DIRECT QUESTION", no note; nothing now labels a quoted speaker.
- Intro facts: Lutnick's source is the banking.senate.gov hearing page (it names him); justFacts equal in spec-v1 and intro-data.
- Title now names the roles: "Commerce Sec. Lutnick to Sen. Warren: “He was wrong when he said that on television”" (84 characters); social_text line 1 matches.
- Cut end unchanged ("The CBS report was wrong."): ending on "...fake news, unsourced." would change the 3-claim count, spec-v1 and the end card; kept.
- Funnel: body-side group rerun with body, intro, thumb and end in parallel (funnel-timing.json).
- Not changed: p/H meter shows two scales (2.8 Grounded then 7.0 Mixed Signals on 0 to 14) and the end card heat 2.9; the audit flagged it as mixed scopes.

### v2 gates
| Gate | Result |
|---|---|
| dash-qa | failures 0 |
| blame_gate | PASS |
| social_text exit 0 | social_text.py package.json exit 0 |
| check_spotlight | PASS S1 to S8 |
| end_tail | PASS (tail -38.3 dBFS) |
| Loudness | -14.5 LUFS, -2.2 dBTP |
| thumb_open | ok (audio padded to 86.2 s first) |
| Rubric scripted (no judge) | 31/40 with rows 18-20 unmeasured; row 17 waits on the upload preflight line, which only runs once the grade is A: record it after the judge |

## Gates run on final.mp4 md5 24af5e5fd644740e1a3e365e84ee73dc (v2)
- upload preflight (--before-grade): preflight ok (title, description, tags, thumbnail gate)
- social_text exit 0

## Upload (2026-12-18, Pacific ~03:15)
- Rubric A 37/40 on md5 24af5e5fd644740e1a3e365e84ee73dc; uploaded UNLISTED, video id Gdz2DPDoc98, thumbnail "set after processing".
- ALERT: cross-post keys missing for facebook and x; Gdz2DPDoc98 is recorded (CROSSPOST.json) and will not reach X or Facebook until Max adds them; TikTok is by hand.
- videos_page stage REFUSED here: no shared folder (/mnt/project-files or LITMUS_RUN_MIRROR), so the cut is not staged on the day's videos page.
- Not fixed in v2 (judge notes): the cut ends on "The CBS report was wrong."; the p/H meter shows two scales; dash2 analysis still reads Warren's sourcing as downplayed (JSON patched only); page_match not run (the paper page is not built yet at 03:15).
- Refused hosts: thehill.com (403).
