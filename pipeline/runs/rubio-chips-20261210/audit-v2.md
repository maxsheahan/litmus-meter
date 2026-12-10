# Independent audit: final.mp4 (Rubio chips Short), 2026-12-10

Audited file: `/root/run/final.mp4`, md5 `589d7666938450d881c93545236eb962`, 1080x1920, 30 fps, 63.333 s (audio stream 63.296 s).
Spec: `spec-v2.json`. Nothing in /root/run was modified except this report. Nothing was uploaded.
All measurements below are my own (ffmpeg, numpy, whisper.cpp small.en and medium.en), not copied from the build logs.

## GATE: FAIL

FAIL items: 1, 2, 3, 4, 5, 8 (8 only through the Mitchell quote in the description). PASS: 6, 7, 7b.

| # | Item | Verdict | One-line evidence |
|---|---|---|---|
| 1 | Calls, counts, moves, heat, duck | **FAIL** | Calls/counts/heat/leaned-on match the 3 runs, but card page 3 draws "DUCKED: 0 OF 0" although the spec says no Ducked row is drawn and all 3 duck runs read "not asked"; move count x2 disagrees with the runs' own `move` field ("both" on line 2, 3 of 3 runs) |
| 2 | Caption words and speakers | **FAIL** | "It's" is not audible from the in point (0 of 16 passes that start at or after 0.80 return it); "and there's a failure." is unresolved (no majority in 30+ passes) and a second, male-pitched voice (about 125 Hz) speaks at clip 6.54-6.82 while the on-camera speaker's mouth moves |
| 3 | Captions locked to audio | **FAIL** | 5 of 6 captions within +/-20 ms; "We now know China has those chips." appears 0.28 s before it is spoken (caption 9.40, onset 9.68 clip; 11.10 vs 11.35 in final) |
| 4 | Cut points | **FAIL** | In point 0.83 cuts into Mitchell's first word (voiced sound at clip 0.67-0.79 is needed for "It's"); no white-flash frames (PASS); out point in digital silence (PASS) |
| 5 | Report-card fields | **FAIL** | Style line "Reframes failure as ongoing challenge" states the failure as fact; "DUCKED: 0 OF 0" drawn; "answered a narrower question" x2 vs "no question was asked"; overall heat 1.4 is below every line heat (1.6-1.8) with no scope label |
| 6 | Loudness | PASS | -14.5 LUFS integrated, true peak -2.3 dBTP, LRA 5.2 LU |
| 7 | Overflow / overlap | PASS (notes) | No overflow or overlap on opening card, 6 captions, 3 card pages, end card; three-line captions sit about 5 px under the name line; NBC's "U.S. SECRETARY OF STATE" lower third is cut by the footage crop |
| 7b | End-card music tail | PASS | Last word ends about 61.68-61.76; music -15 to -28 dBFS until 62.9, fades to -41 by 63.25; tail about 1.55-1.6 s; no cut-off |
| 8 | Names, titles, narration, package | **FAIL** (quote only) | Names/titles PASS (history.state.gov, NBC lower thirds, NBC page); narration wavs match lines.md; description quotes Mitchell "word for word" with the two unverified pieces from item 2 |

---

## 1. Calls and counts — FAIL

What matches:
- Per-line dial: `downplaying` on all three lines in dial-1/2/3 (3 of 3 runs each); readings-1/2/3 `shrinks: true, inflates: false` on all three lines in all runs. calls-3run.json: claims 3, made_smaller 3, made_bigger 0, unanimous_smaller 3.
- Line heats on card page 1: 1.7 / 1.8 / 1.6. Runs: line 1 = 1.8, 1.6, 1.7 (median 1.7); line 2 = 1.8 x3; line 3 = 1.6, 1.6, 1.5 (median 1.6). Match.
- On screen: card page 1 "3 of 3 PLAYED IT DOWN", three down-arrow rows; page 2 "3 of 3 made it smaller". Dashboard "1 of 1", "2 of 2", "3 of 3 PLAYED IT DOWN". Narration 02 "Three claims. All three played it down." Description "of his 3 claims in this answer, 3 played it down". Social "3 of 3 claims played it down". All equal calls-3run.json.
- Clip window: the three scored lines run clip 10.78-30.12, inside voice 0.83-30.55. No scored line is outside the window.
- Leaned on: "3 Reasoning, 0 Trust, 0 Emotion"; appeal `logos` on every line in all three runs. Match.
- Heat: card "1.4 Proportionate"; verdict.json score 1.4, band Proportionate, verdict_runs [1.3, 1.4, 1.5] (median). Note run 1 alone gave band "Grounded" (1.5).

What fails:
- **Duck reading misrepresented.** duck-out-1/2/3 read "not asked" on all three lines. spec `deviations["card.answers_page"]` says: "'none': ... the card draws no Ducked row; a 'Ducked: 0 of 0' row would say nothing". The video draws exactly that row: frame at 53.0 s and 57.0 s, card page 3, bottom: "DUCKED: 0 OF 0". Cause: template-meter65.html line 572 draws `answersRow` on page 3 unless `answers_page === "lines"`; the value "none" is not handled. Fix: make the template skip the row for "none" (or remove `columns[].answers`), re-render, re-check the frame.
- **Move count.** Card "SELECTIVE ANSWER x2", narration "Twice". The `devices` lists support 2 (lines 1 and 3, 3 of 3 runs; line 2 has no device in any run). But the same runs' `move` field is `selective_answer` on lines 1 and 3 and `both` on line 2 in all three runs, and rubric.ts defines `both` as comfort_or_credit plus selective_answer. calls-3run.json carries `"move": "both"` for line 2. By that field the selective answer applies to 3 lines and a comfort/self-credit move ("we work hard") to 1, and the card shows neither. Fix: Producer ruling on which field the card counts; if `move` governs, the card and narration need x3 (and the credit move); if `devices` governs, say so in the spec source note.
- Minor: duck-out/ducked.json has `"said": "not asked"` with `"asked": true` on every line (self-contradicting field).

## 2. Caption words and speakers — FAIL

My passes (whisper.cpp small.en and medium.en) on clip.wav and on final.mp4's audio:

Rubio's three lines: identical to the captions in every pass (whole window, 10.7-30.55, and three short windows, both models). PASS for those. NBC's captions add a stutter ("AGAIN. THE THE THE ISSUE") that the caption drops; acceptable as clean verbatim.

"The failure is that China has those chips. We now know China has those chips.": stable in every pass that covers it (12+ passes, both models). NBC's own captions (read live from the NBC page today) say "WE NOW KNOW CHINA HAS." without "those chips"; resolved for the caption by unanimous Whisper passes.

**Failure A: "It's".** Caption: "It's been judged a failure by the CIA director,".
- Windows that start at or after clip 0.80 (0.80, 0.83, 0.86; with 1 s digital silence in front; with NBC room tone in front; the final.mp4 audio from 2.5; with a prompt): 0 of 16 passes return "It's". They return "been judged a failure..." (medium) or "You can judge the failure..." / "can judge" / "I've been judged" (small).
- Windows that start at clip 0.48 or 0.60: 4 of 4 return "It's been judged a failure by the CIA director." Whole clip from 0: 2 of 2.
- Ablation: clip 0.48-5.6 with 0.66-0.83 muted returns "I can judge" / "can judge" (no "It's").
- So the word depends on the sound at clip 0.67-0.79 (voiced, F0 about 143 Hz, 12 dB over the room floor at 0.67-0.72, then 6-8 dB over it to 0.78). The in point 0.83 removes it. Either the caption shows a word that is not audible in the Short, or the first word is clipped. The spec note "Mitchell's first word at 0.90" is wrong: 0.90 is "been".

**Failure B: "and there's a failure."** Between clip 5.82 and 6.86 the passes split with no majority:
- "and there's a failure (is/in)": 3 passes (small only).
- "and there's a --" (breaks off, no "failure"): 7 passes.
- "What do you mean by / think is the failure?": 10 passes (medium on final.mp4 marks it as a new speaker: "-What do you mean by the failure?" "-The failure is that China has those chips.").
- phrase dropped ("director, and the failure is that China..."): 9 passes.
- A leading "what" appears in 4 passes ("by the CIA director what and there's a"); the builder's own probe/p.txt reads "by the CIA director what and there's a failure". The caption omits "what".
- NBC's captions: "AND THERE'S A FAILURE. THE FAILURE IS THAT CHINA HAS THOSE CHIPS" (no speaker marks in the page text).

Speaker evidence (autocorrelation pitch on clip.wav, 40 ms frames):
- Mitchell 0.90-5.35: median 163 Hz (p10 140); 7.1-9.1: 205 Hz; 9.4-10.7: 193 Hz. Rubio's answer: median 139-148 Hz (p10 124-131).
- 5.80-5.88: 144-158 Hz. 5.96-6.40: 170-210 Hz (Mitchell's range, loud, -15 dBFS). **6.54-6.80: 121-133 Hz, flat, 10 dB quieter (-24 to -30 dBFS)**: below anything Mitchell produces in 7.08-10.76 (no frame under 138 Hz) and inside Rubio's range. 6.86 onward: 181-285 Hz (Mitchell, "The failure is...").
- Picture (clip.mp4, 30 fps face crops 5.60-7.17): the on-camera speaker's mouth opens at about 5.77-5.90, 6.07-6.27 and moves through 6.50-7.00.
- Reading that fits all of it: Rubio interjects (a "What?" at about 5.82 and a low phrase containing "failure" at 6.54-6.82) while Mitchell says "and there's a --" and restarts "The failure is that China has those chips." If so, the caption puts Rubio's word(s) on Mitchell's line and under her name, and drops "What". I cannot confirm by ear; it is unresolved, which under the checklist is a FAIL.

Fix: a human listens to clip 5.6-7.1 (headphones, with picture). Caption what is actually said by whom (for example Mitchell "and there's a..." / Rubio's interjection on his own line or left uncaptioned with the line shortened to what Mitchell says), and fix "It's" with item 4's fix. Then update `asked`, the description quote, and re-run Whisper.

## 3. Captions locked to the audio — FAIL (one caption)

Mapping check: final.mp4 audio 5-25 s against clip.wav, best correlation 0.978 at -10 ms from the spec mapping (final audio 10 ms early; under one frame).
Caption first-visible frames in final (frame differencing of the caption box): 2.600, 7.533, 11.100, 12.433-12.467, 20.100, 26.500; each within one frame of 2.5 + (at - 0.83).

| Caption | `at` (clip) | Spoken onset (clip, 10 ms RMS) | Offset |
|---|---|---|---|
| It's been judged... | 0.90 | 0.89 | +10 ms |
| and there's a failure... | 5.84 | 5.82 | +20 ms |
| **We now know China has those chips.** | **9.40** | **9.68** (silence 9.18-9.66) | **caption 280 ms early** |
| Well, let me just back up... | 10.78 | about 10.78 (no silence; pitch changes at 10.78) | about 0 |
| Because just as we work hard... | 18.42 | 18.41 | +10 ms |
| And so it's a constant challenge... | 24.80 | 24.80-24.82 | 0 to -20 ms |

In final.mp4: caption 3 on at 11.100; speech onset 11.34-11.36. Fix: set line 3 `at` to 9.68 (and keep caption 2 up until then).
Note: caption 3 `until` 10.72 and Rubio's `at` 10.78 meet with no silence; the on-camera mouth is already open from about clip 10.23. No caption sits on the other speaker's words there.

## 4. Cut points — FAIL (in point), PASS (white flash, out point)

In point (clip.wav, 10 ms RMS, dBFS): prior speech decays to 0.46; floor -41 to -45 at 0.47-0.66; **a voiced sound at 0.67-0.79 (-27 to -39)**; floor -40 to -44 at 0.80-0.86; rise 0.87 (-37), 0.88 (-32), 0.89 (-30); speech -15 from 0.90. The cut at 0.83 is at floor level (final.mp4: -43 to -46 dBFS at 2.50-2.54, speech from 2.56), so there is no click and no fragment of Rubio's earlier statement or of the anchor. But per item 2 the 0.67-0.79 sound is the start of Mitchell's "It's", so the cut is not "in silence before the first word": it is 40 ms after the first word's vowel. NBC ran her audio under its own dip to white, so a picture-clean in point at 0.80+ cannot hold the whole word.
Fix: start the tape audio at about clip 0.62 under the last frames of the opening card (audio lead of about 0.2 s; picture still starts at the first clean frame 0.80/0.83), then re-run Whisper on final.mp4 and confirm "It's" is returned.

White flash: clip.mp4 mean luma 75.7 until 0.43, ramps to 211 at 0.63, back to 75.6 at 0.80. final.mp4 footage box (x60-888, y344-770) luma 76.2 on every frame from 2.500 to 2.87: no white-dip frame. PASS.

Out point: clip.wav "them." ends 30.12; -45 to -54 at 30.14-30.22; digital silence (-90 to -120) 30.24-30.66; anchor's bed returns at about 30.70 (-55). Out 30.55 is inside the digital silence. final.mp4 31.86-32.14 carries -23 to -28 dBFS, dominant 54-114 Hz with almost nothing above 300 Hz: the card's music, not speech. Footage box fades to paper 31.87-32.23 with no dark or white frame. PASS.

## 5. Report-card fields — FAIL

| Field on screen | Source | Scope | Result |
|---|---|---|---|
| Page 1 "3 of 3 PLAYED IT DOWN" | calls-3run.json (dial, 3 of 3 runs) | Rubio's 3 lines in the clip | OK |
| Page 1 rows 1.7 / 1.8 / 1.6 | dial-1..3 medians | per line | OK |
| Page 2 "SELECTIVE ANSWER x2 / Answers a narrower question." | `devices` in dial-1..3 | per line | Disputed, see item 1 (`move` field says 3) |
| Page 2 "FAULTY REASONING None named" | verdict.json fallacies [] (all 3 runs) | whole answer | OK |
| Page 2 "HOTTEST LINE 1.8 Because just as we work hard to block things..." | verdict.json line_stats.hottest[0] | per line | OK |
| Page 2 "3 of 3 made it smaller" / "3 made it smaller" | readings-1..3 shrinks, spec report.use.narrower = 3 | per line | Count OK; same count is worded "played it down" on page 1 and in narration |
| Page 3 STYLE "Reframes failure as ongoing challenge" | verdict.json style_name (run 2 of 3; the three runs gave three different names) | whole answer | **FAIL**, below |
| Page 3 HEAT "1.4 Proportionate" | verdict.json | whole answer | OK, but see scope note |
| Page 3 LEANED ON 3/0/0 | appeal logos x3 | per line | OK |
| Page 3 "DUCKED: 0 OF 0" | columns[].answers {ducked 0, asked 0} | - | **FAIL**, spec says not drawn |
| Header "ANDREA MITCHELL 'The failure is that China has those chips.'" | tape | - | OK, verbatim in every pass |

Failures and contradictions:
1. **Style line asserts the charge.** "Reframes failure as ongoing challenge" says in LITMUS's voice that there is a failure which he reframes. The narration corrects it ("reframed a charge of failure as an ongoing challenge") but the card text does not, so narration and card differ, and the lines.md header misquotes the field as "Reframes a failure as ongoing challenge". Fix: card style to "Reframes a charge of failure as ongoing challenge" (or similar), with the deviation recorded.
2. **"DUCKED: 0 OF 0"** drawn on page 3 (item 1).
3. **"Answered a narrower question" vs "no question".** Card and narration 04 say he "answered a narrower question" twice; the description says "Mitchell made a statement, not a question" and the duck reading says no question was put (3 of 3 runs). A viewer reading both is told there was no question and that he answered a narrower one. Fix: reword the move line for this Short ("Twice, he answered a narrower point than the one put to him") or drop the "not a question" sentence; pick one frame.
4. **Heat scopes mixed without a label.** Whole-answer heat 1.4 is lower than every line's heat (1.6, 1.7, 1.8; line_stats mean 1.7, band "Grounded") while the verdict band is "Proportionate". The dashboard tile under "HEAT - LINE BY LINE" shows 1.7, then 1.8, then switches to 1.4 at 30.30 s. Not a numeric error (two scopes), but nothing on screen says so.
5. "Made smaller: the charge that China having the chips is a failure" (target.smaller) is worded as the asker's charge, not as fact: OK. It is spoken (narration 03) and in the description but is not printed on any card page; page 2 shows only "3 of 3 made it smaller" with no object.
6. spec report.use has `"numbers": 3` with no source (not drawn because `noUse` is true). Harmless on screen; unexplained in the spec.

## 6. Loudness — PASS

`ffmpeg -af ebur128=peak=true`: I -14.5 LUFS, LRA 5.2 LU, true peak -2.3 dBFS. Inside -14 to -15 and under -1.5 dBTP. Matches loudness.txt.

## 7. Overflow and overlap — PASS (with notes)

Frames read at full resolution from final.mp4: 1.0 (opening card), 2.52, 3, 5, 7, 9, 11, 12.3, 13, 15, 17, 19, 20, 21, 23, 25, 27, 29, 31, 31.7, 34, 38, 44, 48, 53, 57, 60, 63.2.
- Opening card: quote, attribution, teal line all inside the frame; nothing overlaps the photo.
- Captions: all six seen; each sits under its own speaker's name line (Mitchell captions under "ANDREA MITCHELL NBC NEWS", Rubio's under "MARCO RUBIO SECRETARY OF STATE"). No overflow, no overlap with the "PLAYED DOWN" chip or the dashboard.
- Card pages 1-3 and end card: no overflow or overlap.
Notes, not failures:
- The three-line Rubio captions (13-20 s, 20-26 s) start about 5 px under the name line; two-line captions have about 30 px. Tight, not touching.
- NBC's burned-in lower third "MARCO RUBIO / U.S. SECRETARY OF STATE" (visible at 19-20 s) is cut through its second line by the bottom of the footage box. NBC's banner "RUBIO: '100% CONFIDENT' NSC & STATE DEPT. PROPERLY WARNED ABOUT DANGERS OF POTENTIAL CHIP SMUGGLING" is legible throughout and refers to a statement the Short does not show.
- A teal bar appears left of the caption at x about 32-42 (frame 20.0), outside the 60 px content margin.
- I did not render the 320 px phone view.

## 7b. End-card music tail — PASS

50 ms RMS over 59.9-63.33: narration "LITMUS. Litmustimes dot com." last energy at about 61.3-61.7 (06.wav is 2.84 s from 58.92, so ends by 61.76); music alone -22 to -15 dBFS from 61.85 to 62.70, then -23 (62.70), -26 (63.00), -35 (63.10-63.20), -41 (63.25); audio stream ends 63.296. Tail about 1.55-1.6 s, inside 1.0-2.5 s, faded over about 0.4 s, no dead silence before the end and no hard cut at level.

## 8. Names, titles, narration, package — FAIL (description quote only)

Names and titles: PASS.
- www.state.gov/secretary/ and /biographies/marco-rubio/ returned the site's own HTTP 403 "Technical Difficulties" page. history.state.gov (State Department Office of the Historian) returned 200 and lists "Marco Rubio (2025)" after Blinken in the list of Secretaries of State.
- NBC's page for this clip (200): "Secretary of State Marco Rubio"; anchor in NBC's captions: "NBC NEWS CHIEF FOREIGN AFFAIRS CORRESPONDENT AND CHIEF WASHINGTON CORRESPONDENT ANDREA MITCHELL, WHO WAS IN THE ROOM". NBC author pages for Mitchell returned 404.
- Burned into src.mp4 (lower-third strip sampled every 5 s): "MARCO RUBIO / U.S. SECRETARY OF STATE" and "ANDREA MITCHELL / NBC NEWS CHIEF WASHINGTON CORRESPONDENT". On-screen labels "Marco Rubio, Secretary of State" and "Andrea Mitchell, NBC News" agree.
- Date: NBC page datePublished 2026-12-09T21:41:31Z; footage bug "THE STATE DEPT. EARLIER TODAY". "Dec. 9, 2026" OK.

Narration: PASS. medium.en returns all six wavs word for word as in lines.md ("Marco Rubio reframed a charge of failure as an ongoing challenge." / "Three claims, all three played it down." / "Made smaller, the charge that China having the chips is a failure." / "Twice, he answered a narrower question." / "The language stayed calm, 1.4 out of 5. Calm is not the same as straight." / "Litmus, litmustimes.com."). small.en misheard two ("the charge", "plated down"); medium and the pass on final.mp4's own audio agree with lines.md. Starts in final 32.22, 37.32, 41.82, 46.72, 50.72, 58.92 = starts.txt. Every narrated number is in the spec (3 claims, 3 down, x2, 1.4).

Package:
- Title "an ongoing challenge": verbatim. Rubio quote in the description: verbatim, equals the captions. Social text numbers match.
- **Mitchell quote in the description** ("It's been judged a failure by the CIA director, and there's a failure. The failure is...") is presented as her words; "It's" and "and there's a failure." are the two unverified pieces from item 2. FAIL until item 2 is resolved.
- "the Nvidia chips China has" / "the Nvidia chips that reached China": nobody says "Nvidia" in the Short. It is supported by NBC's own page text ("China's illegal acquisition of powerful Nvidia computer chips"), so not unsourced, but the description states it in LITMUS's voice with no attribution. Suggest "what NBC News describes as...".
- "Captions are a machine transcript ... checked against NBC's own captions": true as far as it goes, but the captions differ from NBC's in two places (NBC: "WE NOW KNOW CHINA HAS."; "THE THE THE ISSUE") and the disputed phrase follows NBC, not the Whisper majority.
- "with no cut by LITMUS inside it": consistent with a single lag across 5-25 s (corr 0.978).
- End card "Read the full story / litmustimes.com": CANNOT-VERIFY that a story on this exchange exists there.

## Other things a careful editor would stop

1. **Live count reaches "3 of 3" only as the fade begins.** Dashboard count box changes at 19.70 (1 of 1), 25.93 (2 of 2) and 31.80 (3 of 3); the footage/dashboard fade starts at 31.82. "2 of 2" is what the viewer sees for the whole third line; "3 of 3" is at full opacity for about one frame. The project's own check item 46 (count settles at least 1 s before the slate) is listed as left to the audit; it is not met.
2. **Live HEAT switches to the final 1.4 at 30.30 s**, 1.5 s before the third line finishes (31.79) and before its call lands. The third line's own heat (1.6) is never shown live.
3. **Context.** The pitch planned Rubio's "100 percent confident" statement as the lead-in inside the window; the Short drops it, yet the scoring brief (video-plan.json) gave the meter that statement as context, and NBC's banner about it stays on screen. The opening card's "A reporter had just told him..." is true only within NBC's edit; the description does say NBC's excerpt is an edit.
4. **The machine check is INCOMPLETE** (0 FAIL, 9 NOT-MEASURED, exit 3) and ran against spec-check.json, not spec-v2.json (they differ only by the added `opening` block). Package lints (items 22, 23, 30, 34) were not run because no --package was given.
5. spec `voice.cut_note` states "silence 0.785-0.880 before Mitchell's first word at 0.90"; my measurement puts a voiced sound at 0.67-0.79 and the first word before 0.90 (item 4).
6. verdict.json style_runs gives three different style names across the three runs; the card uses run 2's. The style line is not a 3-run-stable field.

## What would fix each FAIL

- 1: stop the template drawing the Ducked row when `answers_page` is "none"; rule on `devices` vs `move` for the Selective answer count and make card, narration and description follow.
- 2: human listen of clip 5.6-7.1 and 0.6-1.3; re-caption who says what; restore or remove "It's" per item 4; update `asked` and the description quote; re-run both Whisper models on final.mp4.
- 3: line 3 `at` 9.40 to 9.68.
- 4: lead the tape audio in from about clip 0.62 under the opening card (picture in point unchanged), confirm "It's" is heard in final.mp4.
- 5: reword the style line as a charge; remove the Ducked row; reconcile "narrower question" with "not a question"; label or explain overall heat vs line heat.
- 8: follows from 2; add attribution for "Nvidia".
