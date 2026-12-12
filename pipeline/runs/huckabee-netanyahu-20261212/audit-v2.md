# Audit v2: Huckabee / Netanyahu Short (rebuilt final.mp4)

Re-audit, 2026-12-12. File: final.mp4 md5 d49fcc8741db90581ac9c55b8279c9ab, 1080x1920, constant 30 fps, video 118.900 s (3567 frames), audio 118.826 s. Nothing edited, uploaded or paid for. Mapping: final = clip + 4.50 s. Spec diff against spec-v1-audited.json shows only: lines[9].marks[0].at0 54.48 -> 55.79, voice.end 105.68 -> 105.6, voice.cut_note and one deviation note. No call, heat, text or card field changed.

## 1. Calls and counts: PASS
Calls, heats and texts in the spec are unchanged from v1 (recomputed there: 0 mismatches with calls-3run.json). On screen in the new file: "1 of 6" at 61.0, "2 of 8" at 70.0, "5 of 13" at 109.5 (just before the close at 109.7). End screen at 115.5: 8 stated plainly / 5 made it bigger / 0 made it smaller; "5 claims inflated."

## 2. Caption words and speakers: PASS (one disclosure)
Caption texts unchanged from v1. Disclosure not written up in v1: on four short small.en windows starting between clip 54.6 and 55.9 Whisper prints "dismissed out of hand IS ridiculous"; on the two longer small.en windows in v1 (44-60, 49.2-59) it prints "AS ridiculous". CBS's captions and the CBS page transcript both read "as ridiculous", and "dismissed ... as ridiculous" is the only reading that parses. The unstressed vowel cannot be separated by ear from the level data; judged correct as captioned on CBS's two readings and the grammar. Flagged so the caller can listen once.

## 3 / (b). Caption lock and sync after the 30 fps conform: PASS
- Audio is untouched: clip.mp4 vs src.mp4 cross-correlation peak at 0 samples lag, 0.99996.
- All 16 caption changes land +0.00 to +0.03 s from spec `at` + 4.50, the same as v1, so the caption-to-voice offsets are the v1 ones (0.26 to 0.66 s before the first word, one 0.04 s late).
- Picture: the camera cut to Huckabee is at final 21.700 (v1: 21.733), one frame earlier, consistent with a 29.97 to 30 conform. Picture-to-sound shift is within one frame (33 ms).
- Still present, not failed: Phillips's name line and caption stay under Huckabee's face from 21.700 to 21.900 (6 frames, both silent).

## 4 / (a). Cut points: PASS
- Frame by frame, final 109.033 to 109.667: every frame is Huckabee (frame-to-frame difference 0.3 to 0.6; difference from v1's Phillips frame 40.2 to 40.7 throughout). The only change is at 109.700, which is the switch to the end screen. Looked at all 12 frames from 109.3 to 109.667: Huckabee under "MIKE HUCKABEE" in each; Phillips never appears.
- clip.mp4 picture is frozen from clip 105.167 (frame differences exactly 0.0 from there to the end).
- Last word: speech in clip.mp4 ends at 105.18 (20 ms RMS -47 at 105.16, -61 at 105.18); the close is at clip 105.20. "people." is complete. The spec's 0.04 s fade can only touch the last 20 ms of a -47 dB tail.
- Next question: clip 105.18 to 105.70 is -58 to -68 dB; Phillips's next question starts at clip 105.75 (v1 measurement on src.mp4), 0.55 s after the close. Not heard.
- In point unchanged: onset at final 5.15 to 5.20, quiet before.

## (c). Underline on "dismissed out of hand as ridiculous": PASS
"often" ends clip 54.36; silence (-49 to -66 dB) to 55.70; "dismissed" onset clip 55.72 (-38 at 55.72, -23 at 55.80). Whisper windows starting at 55.3, 55.6 and 55.75 all begin with "dismissed". In final.mp4 the underline is absent at 60.2 and first visible at 60.3 (10 fps sampling), i.e. clip 55.7 to 55.8; spec at0 55.79 = final 60.29. It starts about 0.07 s after the word begins, not before.

## 5. Fields, scope, framing
- Template behaviour, needs a ruling: the dashboard "HEAT" number under "HEAT · LINE BY LINE" shows per-line heat (2.2 at 61.0, 2.0 at 70.0), changes at 102.67 with the last caption, then switches to 3.0 (whole-answer verdict) at final 108.17 and holds it to the close at 109.7. The last line's own 2.0 is not shown. Same as v1; template-meter66.
- Anything else under item 5: no FAIL. Header, 8 / 5 / 0, "5 claims inflated", the appeal bar (run 1's values, equal to the 3-run majority), the style line and the source line trace as in v1. Pivot framing supported as in v1. Notes carried over, not failed: three words for one count (played up / made bigger / inflated); the intro background is Phillips's blurred frame.

## 6. Loudness: PASS
Integrated -14.7 LUFS, true peak -2.2 dBTP.

## 7. Overflow and overlap: PASS with the same flags
Fresh frames looked at: 4.7 (intro), 61.0 and 70.0 (captions with underlines), 109.5, 115.5 (end screen), 118.5 (end card), plus strips 109.3-109.8 and 59.6-61.1. No text overlaps text, nothing clipped. Carried flags: intro arrowhead ends inside the TRUMP box close to the "P"; grey bar left of the last caption at x 32-42.

## 7b. Music tail: PASS
50 ms RMS 115.8 to 118.5: -29 to -46 dBFS, no gap; fade -43 at 118.50 to -54 at 118.75; audio ends 118.826, video 118.900. Builder's end_tail.txt agrees (-35.3 dBFS, PASS).

## 8 / (d). Package: PASS
Description now reads "CBS News's Trevor Phillips put Netanyahu's promise to bring the new government down to the U.S. ambassador": the vow is attributed to Phillips's question, which is then quoted in full. New sentence "the last frame of Huckabee is held for a fraction of a second at the end" matches the file (hold from clip 105.167 to 105.20). Numbers (13 / 5 / 0 / 8, 3.0 Mixed Signals, 11 of 13 emotion, no line ducked) and social_text ("5 of 13 claims played it up. Language 3.0 of 5.") still trace. Names and titles confirmed against the CBS page in v1.

Template behaviour, needs a ruling: item 5 heat readout (per-line heat switching to the whole-answer 3.0 at final 108.17).

GATE: PASS
