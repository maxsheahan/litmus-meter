# Producer run: Huang / Scott, chip smuggling (cloud reproduction of youtube.com/shorts/Qv4A-h9xdBw)

- **Mode:** QUICK. No ElevenLabs, no upload, no music mix (see "Could not do"). Run date 2026-12-04, scheduled cloud routine.
- **Source:** official Senate Banking archive, ISVP `https://www.senate.gov/isvp/?comm=banking&type=arch&filename=banking120326`, format 712 (1280x720), downloaded hearing 2260–2405 s (`--download-sections "*2260-2405"`, 4.5 s).
- **Window (measured, rms.py 5 ms RMS):** clip.mp4 = hearing 2298.80–2368.60 s. Voice in 0.35 s clip = **hearing 2299.15** (silence; Scott's "Do" onset 0.66). Voice out 69.65 s clip = **hearing 2368.45** (silence after "...comply with export control laws." ends 69.47; next onset 69.86 is Huang's "It's extremely complex", then Scott's "Thank you very much", both outside). The pitch's 2296–2382 was a rough window; the measured answer ends at 2368.5.
- **Lead-in:** hearing 2280–2300 transcribed (leadin.json) and joined to the brief.
- **Final file:** `final-v2.mp4` (14.5 MB, committed): 2.5 s opening card + render, 99.7 s, 1080x1920, voice only (no music, no narration). v1 (`spec-v1.json`) was rebuilt as v2 after the audit; v1's mp4 is not committed. The only change from v1 to v2 is Scott's caption, "rather than" -> "rather as".

## Gates

| Gate | Result |
|---|---|
| setup.sh | exit 0 on the second try (see deviations: node 24 installed; relative-path bug) |
| combine3.py | exit 0: 7 claims, 6 smaller, 0 bigger, 6 unanimous |
| verdict3.py | exit 0: runs 1.3 / 1.3 / 1.4, median 1.3 Proportionate |
| build_spec.py | exit 0, "no problems" |
| spec_diff.py (GATE) | **exit 0, PASS**, 0 unjustified, 0 deviations needed (first try failed on hold.secs 24.4 vs 24.0; rebuilt with --hold-still 17.8 to match the reference) |
| precheck.mjs (GATE: no PANEL-TIME) | **no PANEL-TIME finding**; exit 1 on card findings: CARD TOO DENSE (accepted) and OUTSIDE SAFE BOX on the "What he leaned on" row (y 1525–1559, safe box ends 1500). precheck prints only the first 3 timestamps per finding; the contact sheet shows the row stays ~40 px under the box for the whole card hold. Cause: 3 move chips (reference had 1 chip type), making the card taller. Not a gate failure by the rules, but a real layout defect to fix before any upload. |
| precheck-worst.mjs (GATE) | exit 0, panel PASS |
| render19.mjs | exit 0, 97.2 s, 2917 frames, 209 s wall |
| open_card.mjs (GATE) | exit 0, all text inside safe box. First try also exited 0 while the two-line attribution **overlapped** the turn line: the gate checks the safe box only, not overlap. Fixed by shortening the attribution to one line ("Jensen Huang, NVIDIA CEO · Dec. 3, 2026") and re-cropping the photo so Huang's face is centered (frame at clip 14 s, no text over the photo). |
| Loudness (step 10) | first pass -14.3 LUFS, true peak **-1.1 dBTP (over)**; applied -0.5 dB (the prompt's GAIN=-0.5 fix, as a plain volume pass since no mix ran): **-14.9 LUFS, -1.6 dBTP**. PASS |
| Contact sheet | `contact-sheet.png` (1, 4, 40, 73, 76, 78, 84, 92, 98.5 s), looked at: see precheck row |
| Audit (step 11) | see "Audit" below |

## Count and style

- **6 of 7 claims played it down** (strict rule, three runs; all 6 unanimous across runs). Line 1 ("Regretfully, I do believe...") is a claim called **straight** in all three runs (dial straight, readings: no shrink).
- Style: **"Concedes, then explains the supply chain"** (2 of 3 runs verbatim, third "Concedes, then explains supply chain").
- Heat **1.3, Proportionate**. Dims: framing 1.5, language 1.2, sourcing 1.2, fallacies 1.0, structure 1.3. No fallacies.
- Moves: Selective answer x3 (lines 2, 4, 6). Hottest: line 6, 1.9.
- Made smaller (target.smaller): "NVIDIA's responsibility for chips smuggled to China" (readings-2, line 7; every run's shrinks_what is about NVIDIA's chips/responsibility, none about Megaspeed).

## Attack-only lines counted as made smaller

None. No line attacks another side; every "smaller" line describes the supply chain or NVIDIA's compliance.

## Reason spot-read (against the transcript)

- All reasons quote words that are in the lines. One context artifact: dial reasons for lines 4, 5, 6 and 7 say he answers "without a yes or no" / "in place of a direct answer". In the full answer he did say yes in line 1; the scorer's context is only the previous two lines, so it cannot see the concession. This pushes the count up, and should be known when reading "6 of 7". Reported, prompt unchanged.

## Transcript fixes (Whisper small.en; a machine transcript, not the record)

- "Mr. Wong" -> "Mr. Huang" (lead-in); "mega speed"/"MegaSpeed" -> "Megaspeed"; "chips smuggling" -> "chip smuggling" (the prompted second Whisper pass heard "chip").
- Line 3 keeps "from ours... From our company" (word-level pass of the source heard "ours from our company"; the clip-level pass heard only "from our company"). Matches the public caption.
- **Unresolved, needs a human listen:** Scott's question. Whisper heard "Do you believe, rather **as** mega speed or someone else, that chips smuggling..." and, with a name prompt, "rather **than** MegaSpeed or someone else, that chip smuggling...". v1's caption used "rather than Megaspeed" (audit FAIL: "than" is in no transcript). v2 uses the literal reading "rather as Megaspeed", which is supported but ungrammatical. The public Short's caption reads "that there's Megaspeed". "Rather than" can read as excluding Megaspeed, the opposite of the question. The plan brief paraphrased it as "whether it's Megaspeed or someone else" (not a transcript reading; the scores were made with that brief). The on-screen "Asked" line ("Do you believe chip smuggling is taking place, by Megaspeed or someone else?") is the reference's paraphrase, unaffected.

## Comparison with the public Short (`pipeline/reference/spec-reference-v1.json`)

| Field | Public Short | This run | Why |
|---|---|---|---|
| Window | clip 0.47–68.53 (footage), fade 0.04; same answer, ends "...comply with export control laws." | clip 0.35–69.65 (hearing 2299.15–2368.45), fade 0.04; same ending | Same words in and out. Line times run ~1.1–1.3 s later than the reference's because the clip files start at different points (reference times look Deepgram-derived; mine are RMS onsets). Scott's caption ends 7.63 here vs 6.25 (RMS says he speaks to 7.63). |
| Captions | 8 lines (Scott + 7 Huang) | 8 lines, same split, same Huang words except "U.S." for "US" and a lowercase "it" in line 6 | **Scott's line differs:** "that there's Megaspeed" vs v2's "rather as Megaspeed" (see above). |
| Count | 6 of 6 claims (OR rule, one run; line 7 was noclaim) | **6 of 7** (strict rule, three runs) | Numerator same, denominator +1. Line 7 ("across the entire supply chain...") is a scored claim in all three runs here (was noclaim). Line 1 is straight here (was downplaying). **The counting rule is not the cause:** calls-3run.json's call_or equals the strict call on every line, so the OR rule would also give 6 of 7. The differences come from the scorer (different runs, and a brief that now names the speaker, role and parties, which the reference's brief did not). |
| Style | "Concedes, then pivots to complexity" | "Concedes, then explains the supply chain" | Verdict model wording; same shape (concession first). Matches the long-form's style for this exchange. |
| Heat | 1.9 | **1.3** (runs 1.3/1.3/1.4) | Line heats are lower here (max 1.9 vs 2.8). Dims: framing 2 -> 1.5, language 1.5 -> 1.2, sourcing 2 -> 1.2, fallacies 2 -> 1.0, structure 2.5 -> 1.3. |
| Band | Grounded | **Proportionate** | Follows the heat. |
| Moves | Selective answer x2 (lines 2, 5) | Selective answer x3 (lines 2, 4, 6) | Tags come from run 1's device labels. |
| Card fields | Made smaller "NVIDIA's responsibility for its chips smuggled to China" (Opus label-key run); appeals facts 4 / trust 2; use narrower 3, plain 3; hottest line 2 (2.8) | "NVIDIA's responsibility for chips smuggled to China" (readings run); appeals 6 / 1 / 0; narrower 6, plain 1; hottest line 6 (1.9) | Target wording nearly identical, from a different source (the label-key tool is not in this pipeline). Appeals/use follow the per-line scores. Endcard, template, tagDelay, card flags, hold 24.0 s: identical (spec_diff PASS). |

## Narration (QUICK: written, not voiced)

`vo-v1/lines.md`: "Jensen Huang conceded, then explained the supply chain. / Seven claims. Six played it down. / Made smaller: NVIDIA's responsibility for chips smuggled to China. / Three times, he answered a narrower question. / The language stayed calm, one point three out of five. Calm is not the same as straight. / LITMUS. Litmustimes dot com." Billed ElevenLabs characters: **0** (not called).

## Package

`package.json`: three titles (recommended: "Huang on chip smuggling: \"Regretfully, I do believe\" | LITMUS"), description line 1 `https://litmustimes.com/`, tagline, credit "Video: U.S. Senate Committee on Banking, Housing, and Urban Affairs", 10 tags (132 chars). Thumbnail = `open.png`. Private video id: **none** (QUICK).

## Wall-clock minutes per step

| Step | Minutes |
|---|---|
| Setup (node 24 download + setup.sh twice: whisper build, Chromium, model) | ~4.0 (setup.sh 1.6 + 0.5, node fetch, debugging) |
| 1. Clip (download 4.5 s, RMS measuring, cut) | 1.4 |
| 2. Transcript (Whisper small.en, clip + lead-in) | 0.3 (+0.5 for word-level and prompted passes) |
| 3. Plan | 0.4 |
| 4. Score: 3 x (dial + readings) ~20 s each, combine, 3 verdicts | 1.6 |
| 5. Spec (caption timings by RMS, build, spec_diff x2) | 1.4 |
| 6. Precheck x2 | 0.5 |
| 7. Render (209 s) + opening card (in parallel, 2 tries) | 3.6 |
| 9. Mix | skipped |
| 10. Verify (card prepend, loudness x2, contact sheet) | 1.5 |
| 11. Audit (independent subagent), v1 | 2.4 |
| v2 rebuild (spec, prechecks, render 206 s, prepend) + re-audit | ~6 |
| Total to a finished file (v1) | ~15 |
| Total including audit and v2 | ~25 |

## Audit

**Verdict: FAIL** (v1 and v2). Independent subagent; full checklist in its two replies, summarized here.

| # | Item | v1 | v2 |
|---|---|---|---|
| 1 | Calls and counts (strict rule recomputed) | PASS | unchanged |
| 2 | Caption words and speakers | **FAIL**: "rather than" is in no transcript and reverses the meaning | PASS with caveat: "rather as Megaspeed" is the literal Whisper reading; it reads ungrammatically (probably "whether it's"), and the on-screen ASKED header ("...by Megaspeed or someone else?") does not match it |
| 3 | Caption sync (auditor's own RMS) | PASS, every at/until within 0.13 s | unchanged |
| 4 | Cut points in silence | PASS (-53 dB at in, -66 dB at out, next onset 69.86 outside) | unchanged |
| 5 | Card fields traced | PASS | unchanged |
| 6 | Loudness | PASS (-14.9 LUFS, -1.6 dBTP) | PASS (-14.9, -1.7) |
| 7 | Overflow on frames | **FAIL**: report card's "What he leaned on" row below y=1500 | **FAIL**: unchanged |
| 8 | Names and party labels | CANNOT-VERIFY: senate.gov not reached; the nameplates read "MR. SCOTT / CHAIRMAN" and "MR. JENSEN HUANG" | unchanged |
| 9 | Narration facts | PASS (note: report.use.narrower = 6 vs the "three times" moves line; use is hidden, noUse) | unchanged |
| 10 | Package | PASS (inherited #2) | PASS |

Other auditor notes: no attack-only "smaller" lines. In dial-1, line 4 says he "never answers yes or no" and line 5 cites "vast" (a word from line 4). Move tags come from run 1 only (combine3 design); a majority vote would also tag line 7, giving 4 moves. While Scott speaks, the strip under the footage reads "Jensen Huang · Senate Banking Committee" (template behavior, same as the reference).

**v2 rebuild** (prompt: fix and rebuild, at most twice): the caption was changed to the literal machine reading, then build_spec exit 0, spec_diff exit 0 PASS, precheck with no PANEL-TIME finding, precheck-worst exit 0, render exit 0 (206 s), -14.9 LUFS and -1.7 dBTP. I did not try a second rebuild: item 7 needs a change to the shared template (template-meter19.html) or to the card content (dropping the moves/leaned-on rows is a spec deviation from the reference). A QUICK reproduction should not make either change unreviewed. In FULL mode this FAIL would have stopped the upload.

## Deviations from the prompt, and what I could not do

- **Node:** the cloud image has node 22.23; setup.sh requires >= 23. Installed node 24.11.1 from nodejs.org into ~/nodebin. Even on node 24, `local-meter.mjs` fails under plain type stripping (server/spend.ts uses a TypeScript parameter property); ran it with `NODE_OPTIONS=--experimental-transform-types`. Fix to land: either that flag in the prompt or rewrite the constructor in spend.ts.
- **setup.sh bug:** `bash pipeline/setup.sh` (relative path, as the prompt writes it) fails at line 30 (`cd pipeline/..` after `cd $E`). Works when called with an absolute path. Fix: resolve REPO before the first `cd`.
- **WORKFLOW-shorts.md is not in the repo** (the prompt points to it for step 6's ffmpeg card line and step 10's audit checklist). I wrote my own card-prepend ffmpeg line and gave the auditor the checklist items named in producer.md step 11.
- **Mix skipped:** mix-throughout.sh needs the VO wavs (amix with zero narration inputs fails). Final file is voice only; loudness corrected with a -0.5 dB volume pass instead of GAIN=-0.5 on the mix.
- **No ElevenLabs, no upload** (QUICK; no secrets exist here).
- **Card layout defect** (precheck row above) is unfixed in this file: a v2 would need a template change or fewer chips, both outside a QUICK reproduction.
- **Scott's caption wording** needs a human listen (above).
- **Processes:** the render finished on its own. The first `kill $(cat meter.pid)` after scoring did not stop the local meter, and I only found it still running at the end of the run. It is stopped now, and nothing else is left running.
