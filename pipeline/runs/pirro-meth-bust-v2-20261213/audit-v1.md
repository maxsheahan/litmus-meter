# Audit v1: Pirro / McEnany, "Did anyone push back?" (friendly)

Independent audit of `/root/run/final.mp4` (1080x1920, 30 fps, 123.133 s = intro 5.30 + footage to 107.00 + end 16.13). Auditor did not build it. Nothing in the run folder was changed except this file. Nothing uploaded or posted.

**Verdict: FAIL (4 items need a change: 2, 5, 7, package). Do not upload v1.**

| # | Item | Verdict |
|---|---|---|
| 1 | Calls and counts | PASS (one display note) |
| 2 | Caption words and speakers | **FAIL** (one word: "forced") |
| 3 | Captions locked to audio | PASS |
| 4 | Cut points | PASS |
| 5 | End-screen and intro fields traced | **FAIL** (two different counts both called "claims") |
| 6 | Loudness / true peak | PASS |
| 7 | Text on frames | **FAIL** (end-screen tab above the safe box) |
| 7b | End music tail | PASS |
| 8 | Names and titles | PASS; Pirro's title against justice.gov CANNOT-VERIFY |
| P | package.json | **FAIL** (one false sentence; same "claims" mix in social_text) |

## 1. Calls and counts: PASS

- Recomputed from dial-1/2/3 and readings-1/2/3 with the strict rule in combine3.py: 19 lines, 18 scored (bust-5 "And it's an indication of two things." is noclaim in 3 of 3 runs), 7 played up (bust-7, 13, 14, 15, 17, 18, 19), 0 played down (no run has dial downplaying or shrinks true on any line), 11 straight. Equal to calls-3run.json (claims 18, made_bigger 7, made_smaller 0) and to the spec (7 overplaying, 11 straight, 1 noclaim; every median heat equal).
- Only split line: bust-19 "I mean, it's working, Kayleigh." dial straight / overplaying / overplaying, majority overplaying. Correct as shown.
- On screen: counter ends "7 of 18 PLAYED IT UP" (frames at final 106.0 and 106.9); intermediate counts seen 1 of 6, 1 of 8, 1 of 9, 1 of 10, 1 of 11, 2 of 12, 4 of 14, 5 of 16, all consistent with the call order.
- standing.json: claims 13, left_standing 13, checked 0. End screen "13 OF 13 CLAIMS" matches. The three rows are word for word the `words` of bust-14, bust-17, bust-18 in standing.json, and those are exactly the lines that are overplaying and tagged Unsupported superlative (the stated rule; endrows.py reproduces it).
- Note, not failed (template behaviour, same on every line): the chip under a caption is the previous line's call until the current line's call lands at its end. Longest case: "▲ PLAYED UP" (the call for "to get the poison into our neighborhoods") sits under "And it also is an indication that with President Trump and his creation of and designation of these cartels..." from final 42.4 to 53.8 (11.4 s); that line's own call is Straight. Same at final 96.5 to 101.2: PLAYED UP under "And that's why we are working so hard..." (Straight). A viewer can read the chip as belonging to the caption above it.
- Note: the dashboard HEAT box shows per-line heat during the answer and 2.9/5 (the whole-answer verdict) at the close, under the same label.

## 2. Caption words and speakers: FAIL (one word)

Spec captions against both Whisper passes: the only differences are the name spelling (Kaylee/Kayleigh), "2.5"/"two and a half" (src pass; clip pass and Fox captions say "two and a half"), and the words below. Window re-transcriptions of clip.wav, whisper small.en, different starts:

| Words | Caption | Tally | Result |
|---|---|---|---|
| line 5 "largest precursor of methamphetamine bust" | same | 8 of 8 windows "precursor of methamphetamine bust" (starts 9.1, 10.0, 11.5, 12.2, 12.9, 13.0, 13.6, 14.0); src pass and Fox captions agree | PASS |
| line 6 "shattered it" | same | 7 of 7 "shattered it" (starts 15.0 to 19.5) | PASS |
| line 14 "amount to" | same | 9 "amount", 1 "amounts" (start 62.2); src pass and Fox captions "amount" | PASS |
| line 13 "forced them into a port" | "forced" | **13 "force them", 4 "forced them"** over 17 windows. "forced" only in windows starting at 50.0, 52.0, 52.6, 53.2; every window starting 53.8 or later (10 of 10) says "force". Full passes: clip "forced", src "force". Fox's own captions: "forced them into a port". | **FAIL by the stated rule**: the caption follows the minority reading of the window tally |

The difference is one unreleased consonant before "them"; ASR cannot settle it and Fox's captions side with the caption. It still fails the rule as written.

Speakers: lines 1 to 3 carry "KAYLEIGH MCENANY FOX NEWS", lines 4 to 22 "JEANINE PIRRO U.S. ATTORNEY FOR D.C.". Pirro's first caption appears at final 14.13; her "Well" starts at 14.06 and McEnany's "it?" ends about 14.00. No Pirro caption on McEnany's words or the reverse.

## 3. Captions locked to audio: PASS

Caption-in times read from the frames (30 fps frame diff of the caption area) equal spec `at` + 5.00 within 0.04 s on 21 of 22 lines (line 17: 0.10 early, a cross-fade). Against audio onsets in final.mp4 (whisper word times on the final audio, RMS where a pause makes it clear), caption minus audio:

| Line | First word | Caption in | Audio onset | Offset |
|---|---|---|---|---|
| 1 | You | 5.30 | 5.335 (RMS) | -0.03 |
| 3 | How | 13.13 | 13.04 | +0.09 |
| 4 | Well | 14.13 | 14.06 (RMS) | +0.07 |
| 5 | saying | 17.93 | 18.08 to 18.13 | -0.15 to -0.20 |
| 8 | And it's | 28.00 | 27.80 (RMS) | +0.20 |
| 13 | Here | 58.27 | 58.09 (RMS) | +0.18 |
| 16 | The violence | 79.17 | 78.96 (RMS, after 0.14 s of silence) | +0.21 |
| 19 | And that's | 96.50 | 96.32 to 96.35 | +0.15 |
| 20 | And fentanyl | 101.17 | 101.16 | +0.01 |
| 22 | I mean | 105.27 | 105.28 | -0.01 |

Range -0.20 to +0.21 s, no drift from start to end. Lines 8, 13 and 16 come up about 0.2 s (6 frames) after their first word; inside the tool's own 0.25 s tolerance.

## 4. Cut points: PASS

- Start (final 5.30): speech stem is digital silence to 5.28, -59 dB at 5.30, speech by 5.34. In the source the in-point is a 20 ms dip (-43 to -45 dB at src 28.86 to 28.87), not a silence, as the spec states. Source cut just before it (src 26.0 to 28.87) transcribes as "...Thank you for having me." complete; source from 28.88 transcribes as "you have been quite busy lately". Whisper on final.mp4 from 4.0, 5.0, 5.2, 5.28, 5.40 and on the speech stem: "You have been quite busy lately", nothing before it. Two passes put a stray syllable in front ("me, you have been" from a window starting inside the word at 5.34; "Amy, you have been" in the full-file pass). No word of Pirro's survives; a listen by ear to the first 60 ms is worth 10 seconds.
- End: speech stem falls to -57 dB at 107.00 and is digital silence after. In the source the gap is clip 101.96 to 102.02 (-58 to -62 dB) and McEnany's "It is" starts at about clip 102.02 (spec says 102.045; same within the 0.01 to 0.02 s offset uncertainty). The cut at clip 101.98 is inside the gap. Whisper on final 103.0 to 107.6 and 105.2 to 107.6: "...I mean, it's working, Kaylee." No "It is".
- Disclosure checked: the held frame and silence run from clip 101.98 to 102.00, 0.02 s in final.mp4. "A fraction of a second" is accurate.

## 5. End-screen and intro fields: FAIL (one field)

- Intro "KAYLEIGH MCENANY ASKED PIRRO: “We learned this week about the largest meth precursor bust in United States history. How did you do it?”": host lines 2 and 3 word for word. PASS.
- Footage header “How did you do it?” [the record meth bust]: line 3 plus a bracket, as disclosed. PASS.
- "13 OF 13 CLAIMS / KAYLEIGH MCENANY MOVED ON WITHOUT CHECKING": standing.json 13, 13, checked 0. PASS.
- "WHAT CAME NEXT: 10 MORE STOOD TOO. HER REPLY: “IT'S AN INCREDIBLE ACCOMPLISHMENT.”": 13 - 3 = 10; the quoted words are the second sentence of host_next in standing-plan.json and in both transcripts. PASS.
- "HOW SHE ASKED" quote: host line 2 word for word. "HER QUESTION: STRAIGHT": all three host lines are dial straight in host-dial-1, 2 and 3 (9 of 9), so the whole question is straight, not only the quoted line. PASS. (Readings say host-2 inflates in 3 of 3 runs and "largest" is highlighted in the played-up orange; the strict rule still gives Straight.)
- Source line "Video and audio: Fox News, Saturday in America, December 12, 2026. Scored by the LITMUS meter on December 13.": Dec. 12, 2026 is a Saturday; chyron shows Saturday in America. PASS.
- **FAIL: "PIRRO'S ANSWER: 7 OF 18 CLAIMS PLAYED IT UP"** (final about 117.6 to 119.1) follows "13 OF 13 CLAIMS" on the same end screen. The 13 are F1 checkable claims (a number, a cause, a charge); the 18 are scored lines. Two different counts of one answer are both called "claims" with nothing on screen saying why. The numbers themselves are right.

## 6. Loudness: PASS

ffmpeg ebur128=peak=true on final.mp4: integrated -14.3 LUFS, true peak -1.6 dBTP (LRA 19.5 LU). Inside -14 to -15 and under -1.5. (check_short's own limit is -2.0 dBTP; it was run on body.mp4 only.)

## 7. Text on frames: FAIL (one element)

Frames read: 1.2, 2.6, 5.2; 6, 9, 14, 20, 27, 34, 40, 50, 60, 70, 78, 84, 90, 97, 101, 104, 106, 106.9; 107.1, 110, 113.5, 116, 118, 118.3, 119.0, 121, 122.8.

- Intro: box x 60..867, y 260..1499. Inside the safe box, no clipping. PASS.
- Footage: every caption fits its area, longest is three lines (lines 11, 13, 17) and clears the chip row; header and logo do not touch; no clipped or overlapping text. PASS.
- **FAIL: end screen tab "THE STORY" (page 1) and "ALSO" (page 2) starts at y 176 (about y 176..234, x about 607..887). The safe box starts at y 230, so the tab is 54 px above it,** in the top-right corner where the Shorts interface sits. Everything else on the end screen is inside: x 60..887, lowest text y about 1395.
- Cosmetic, not failed: "PIRRO'S ANSWER: 7  OF  18" has wide gaps around "OF"; “IT'S” uses a straight apostrophe inside curly quotes.

## 7b. End music tail: PASS

`end_tail.py final.mp4 none ""`: PASS, tail music -35.6 dBFS, no problems. RMS per 0.25 s over the last 3 s (dBFS): -34.8, -34.8, -36.4, -34.0, -35.5, -34.9, -38.0, -37.5, -34.3, -37.4, -42.3, -47.9. Music to the end, fade over the last 0.5 s, no cut-off and no dead silence.

## 8. Names and titles: PASS, one part CANNOT-VERIFY

- "Jeanine Pirro" / "U.S. Attorney for D.C.": Fox chyron in clip.mp4 at 40 s reads "JEANINE PIRRO | U.S. ATTORNEY FOR D.C."; at 5 s "U.S. ATTY FOR D.C. JEANINE PIRRO JOINS KAYLEIGH". Screen, package.json and tags match.
- "Kayleigh McEnany", "Fox News", "Saturday in America": foxnews.com/person/m/kayleigh-mcenany returned 200, title "Kayleigh McEnany - Co-Host of Outnumbered and Host of Saturday in America | Fox News". Matches screen, package.json, thumb.json (MCENANY, PIRRO).
- CANNOT-VERIFY: Pirro's title against justice.gov (blocked here, not attempted). The network's own chyron is the only check.

## Package: FAIL (one sentence, one line)

- Title 95 characters. PASS. Options 80 and 90.
- Numbers: 13 of 13, 7 of 18, none played down, 11 straight, 2.9 of 5 Mixed Signals, question straight in three runs: all equal the spec and the runs. PASS.
- Quotes: the question and the three answer quotes are word for word in the captions (the title and two quotes capitalise a mid-sentence first word and drop the leading "And"/"is that"; "in part" covers it). McEnany's reply matches host_next and both Whisper passes; Fox's captions drop the "a" in "of a terrorist organization".
- Banned words: "accurate", "calibrated", "unproven" absent. "false" appears once, in the denial "It does not say any claim is false". PASS.
- social_text.py exits 0.
- **FAIL: "The Short shows the question, the whole answer and the host's reply in one take, with no cut inside"**. The host's reply is not in the footage: the cut is at clip 101.98, before "It is", and the reply appears only as quoted text on the end screen (the spec's own cut_note says so).
- **FAIL (same as item 5): social_text "13 of 13 claims left standing. 7 of 18 played it up."** reads as 7 of 18 claims next to 13 claims.
- CANNOT-VERIFY: "The Justice Department this week announced what it calls the largest seizure of meth-making chemicals in U.S. history" (justice.gov blocked; the host's words and Fox's chyron say the same).

## What must change for v2

1. Line 13 caption (spec lines[12], clip 53.24): "forced them into a port" to "force them into a port", or have a person listen at clip 58.0 to 59.5 and record the ruling. The scored text in video-plan.json and standing-plan.json uses "forced" too.
2. End screen `guest_line`: "Pirro's answer: 7 of 18 claims played it up" to "7 of 18 lines played it up". Same word in package.json `social_text` ("7 of 18 lines played it up").
3. End screen tab ("THE STORY" / "ALSO"): move down at least 54 px so it starts at y 230 or lower, or drop it.
4. package.json description: "The Short shows the question, the whole answer and the host's reply in one take" to "The Short shows the question and the whole answer in one take, with no cut inside; the host's reply is quoted on the end screen".

Worth a decision, not failed: the PLAYED UP chip sitting 11.4 s under the Straight line about Trump's cartel designation (final 42.4 to 53.8).
