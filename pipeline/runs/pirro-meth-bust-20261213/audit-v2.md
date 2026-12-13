# Audit v2: Pirro / McEnany, "Did anyone push back?" (friendly), rebuild 2

Independent re-check of `/root/run/final.mp4` (1080x1920, 30 fps, 123.133 s) against the four v1 failures. Auditor did not build it. Nothing changed except this file. Nothing uploaded, pushed or posted.

**Verdict: no FAIL. A, B, C, E PASS; D is template design, not a run defect.**

| Item | Verdict |
|---|---|
| A. Caption bust-c10 "force them into a port" | PASS |
| B. End screen "7 of 18 lines" + social_text line 2 | PASS |
| C. Description | PASS (one note) |
| D. End-screen tab at y 176 | Template design, not a run defect; nothing else outside the box |
| E. Regression | PASS (one wording note on the silence window) |

## What changed between v1 and v2 (measured, not taken from the build notes)

- Audio: v2 and `v1/final-v1.mp4` decode sample-identical (max abs difference 0.0 over 123.07 s).
- Video (per-frame PSNR v2 against v1): frames differ only in 58.30 to 71.97 s (the line-10 caption), 116.60 to 119.17 s (the end-screen guest line), and 119.87 to 122.87 s (re-encode noise on the "Read the full story" beat: at most 35 pixels differ by more than 12 levels, no text change). Every other frame is identical.

## A. PASS

- Frames at final 63, 64, 65 s read: "Here there was 468,000 kilograms from the high seas, force them into a port so that we can take these precursor chemicals," under JEANINE PIRRO U.S. ATTORNEY FOR D.C. The v1 frame at 64 s reads "forced"; side-by-side crop confirms the single-word change.
- spec-v1.json bust-c10 text: "...from the high seas, force them into a port...".
- Diff of all 22 `lines[].text` against `v1/spec-v1-audited.json`: bust-c10 is the only difference. No other key of any line changed (speaker, at, until, who all equal). Only other top-level difference: `reference_note` (records the rebuild).

## B. PASS

- Frame at 117.5 s (and 118.5): "PIRRO'S ANSWER: 7 OF 18 LINES PLAYED IT UP" under the HER QUESTION / STRAIGHT stamp. end-data.json guest_line: "Pirro's answer: <b>7 of 18</b> lines played it up". "13 OF 13 CLAIMS" (110 and 113.5 s) is now the only count called claims.
- package.json social_text line 2, exact: "13 of 13 claims left standing. 7 of 18 lines played it up. Language 2.9 of 5."
- Cosmetic, not failed: the bold "7 OF 18" has visibly wider word gaps than the rest of the line; fully readable.

## C. PASS

- Description says: "The Short shows the question and the whole answer in one take, with no cut inside; the host's reply is quoted on the end screen." It does not say the reply is in the footage. The reply quote ("It is, and that FTO designation of a terrorist organization enabled this to happen. It's an incredible accomplishment.") is introduced as "McEnany's next words" and equals the first two sentences of host_next in standing-plan.json and src-tr.json.
- Quotes against captions (whitespace and first-letter case aside): the question (host lines 1 to 3), "A year ago I was in Houston ... We doubled it." (lines c1 to c4), "President Trump was the first person ... before they come to our shores." (c14, c15), "Fentanyl deaths are lower than ever, meth deaths are lower than ever. I mean, it's working, Kayleigh." (c17 to c19): all four are word-for-word substrings of the caption text. Line 10 is not quoted.
- "false" appears once: "It does not say any claim is false, and LITMUS does not check the numbers." No statement that a claim is false, in description, title, title options or social text.
- Counts: 13 checkable claims, all 13 left standing, 18 scored lines, 7 played up, none down, 11 straight, 2.9 of 5 Mixed Signals: equal to the spec and the v1-audited numbers. Claims and lines are now kept apart.
- Note, not failed: "Captions are a machine transcript (Whisper) checked against Fox News's own captions." For line 10 the caption now follows the Whisper window tally ("force", 13 of 17) where Fox's captions read "forced". The sentence is still true as a description of method.

## D. Template design, not a run defect

Facts checked:
- `pipeline/cards/end-friendly.html` line 26: `.tag{position:absolute;right:192px;top:176px;...}`. `pipeline/cards/focus-end.html` line 94: `.tag{position:absolute;right:60px;top:176px;...}`. True in both. Both set the text "The story" / "Also" in the template script.
- focus-end.html entered the repo on 2026-12-11 (commits 0ee2852, 33526a2); end-friendly.html on 2026-12-13 (3029922). `git status` and `git diff HEAD -- pipeline/cards` are empty: the run did not edit a card template.
- `intro_render.mjs` line 29 carries the gate ("every box stays inside the Shorts safe box ... x 60..888, y 230..1500") and exits 1 on a breach. `focus_end_render.mjs` exits only on usage, bad card name, page error or ffmpeg failure; it has no box gate. True.

Frames:
- 110 s: red tab "THE STORY", pixels x 608..887, y 176..229. 117.5 s: paper tab "ALSO", x 733..887, y 176..229. Both fully readable, whole pill visible, not clipped by the frame, and clear of the panel below (panel rule starts about y 250). Inside x 60..888; 54 px above y 230.
- Everything else, bright-pixel extents: intro (2.6 and 5.2 s) x 60..867, y 260..1499, nothing outside. End screen 113.5 s: only the tab is outside the box (panels x 60..887, lowest panel text to y 1301; grey footnote ends about y 1400). 117.5 / 118.5 s: only the tab outside (content to y 1254). 122.5 s: x 109..846, y 700..1275, nothing outside.
- 110 s also catches the third row mid slide-in from the left (x from 10); it is landed inside x 60..887 by 113.5 s. Entry animation, not landed text.

No other text on the intro or end screen is outside x 60..888, y 230..1500.

## E. PASS

- Loudness (ffmpeg ebur128=peak=true): integrated -14.3 LUFS, true peak -1.6 dBTP, LRA 19.5 LU. Same as v1 (audio is identical).
- `python3 $X/end_tail.py /root/run/final.mp4 none ""`: `{"verdict": "PASS", "narration": "none", "file_end_s": 123.133, "tail_music_rms_dbfs": -35.6, "problems": []}`, exit 0.
- 123.133 s (< 180), 1080x1920, 30 fps.
- No "It is": Whisper small.en on final 102.0 to 107.6 and 104.8 to 107.6: "...Meth deaths are lower than ever. I mean, it's working, Kaley." and nothing after. Speech stem 106.4 to 107.6: BLANK_AUDIO after "Kayleigh"; stem level -57.6 dB at 107.00 and digital silence from 107.05 on.
- Wording note on the brief: final 106.4 to 107.0 is not silent and should not be; it is the end of Pirro's own "...working, Kayleigh" (speech stem -11 to -28 dB until 106.95), exactly as in v1 (cut at clip 101.98 = final 106.98; McEnany's "It is" would start at final 107.02). The window that must be free of speech, 107.0 onward, is. The mix there carries only the music bed (-30 to -35 dB).
- Footage frames at 10, 30, 50, 70, 90, 105 s (plus 63, 64, 65, 106.9): header, Fox frame, speaker label, caption (2 or 3 lines), call chip and dashboard are all whole, none clipped or overlapping. Counter 1 of 6 (50 s), 1 of 9 (70), 2 of 12 (90), 5 of 16 (105), 7 of 18 with heat 2.9 at 106.9.

## Carried over from v1, unchanged (notes, not failures)

- The call chip under a caption is the previous line's call until the current line's call lands (visible at 50 s: PLAYED UP under the "And it also is an indication..." line, whose own call is Straight).
- Pirro's title against justice.gov was CANNOT-VERIFY in v1; not re-checked here.
