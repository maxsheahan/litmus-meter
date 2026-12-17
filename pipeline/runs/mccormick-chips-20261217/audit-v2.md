# Independent audit v2: McCormick / chips Short (final.mp4, 63.27 s)

Auditor did not build this. Scope: items 3, 4, 5a, 2b, 6 only. Measured with 10 to 20 ms RMS envelopes of clip.wav (numpy), cross-correlation of clip.wav against final.mp4 audio, ffmpeg ebur128, and 30 fps frame sheets of final.mp4 that were looked at. No Whisper pass this time; word boundaries below are read from the envelope and zero-crossing rate. Nothing in /root/run was changed except this file.

| # | Item | Result |
|---|------|--------|
| 3 | Captions locked to audio | **FAIL** (the 5 v1 words are fixed; "must" 0.35 s early, "And the" 0.28 s late, "win." 0.20 s early, "are" 0.18 s late, "reports" borderline 0.08 to 0.11 s early) |
| 4 | Out point | **FAIL** on picture (footage keeps moving until 54.57 s; still only 54.60 to 54.87). Audio part PASS |
| 5a | Last body readout | PASS ("ANSWER SO FAR · final: REFUSED") |
| 2b | Speakers at handover | PASS |
| 6 | Loudness | PASS (-14.3 LUFS, -2.3 dBTP) |

## Offset note
Cross-correlating clip.wav against the decoded final.mp4 audio at clip 5, 11, 25, 31, 40, 47 s gives final = clip + **5.317 s** every time (not 5.30). Both streams start at 0. "Audio in final" below uses 5.317; using 5.30 moves every offset by 0.017 s and changes no result except that "reports" becomes 0.08 to 0.10 s early instead of 0.10 to 0.11.

## 3. Captions locked to audio: FAIL
Caption time = first frame showing the word (frame n / 30, so ±0.033 s). Offset = caption minus audio; negative is early. Limits: -0.10 / +0.15.

| Word | Audio onset (clip) | Audio in final | Caption first frame | Offset | |
|---|---|---|---|---|---|
| "There's" | 0.17 | 5.487 | f165 = 5.500 | +0.01 | PASS |
| "You know, do" | 11.38 | 16.697 | f501 = 16.700 | 0.00 | PASS |
| "Well," | 16.82 | 22.137 | f664 = 22.133 | 0.00 | PASS |
| "lagging" | 31.25 (voiced from 31.29) | 36.567 | f1097 = 36.567 | 0.00 | PASS |
| "unverified" | 47.02 | 52.337 | f1569 = 52.300 | -0.04 | PASS |
| "reports." | 47.73 to 47.74 (see below) | 53.047 to 53.057 | f1588 = 52.933 | **-0.11** (-0.08 to -0.10 at 5.30) | borderline, at or just over the limit |
| "really" (after 0.5 s pause) | 39.28 | 44.597 | f1337 = 44.567 | -0.03 | PASS |
| "And the" (after 0.54 s pause) | 27.30 | 32.617 | f987 = 32.900 | **+0.28 late** | **FAIL** |
| "must" (after 0.5 s pause) | 45.20 | 50.517 | f1505 = 50.167 | **-0.35 early** | **FAIL** |
| "win." | 45.42 | 50.737 | f1516 = 50.533 | **-0.20 early** | **FAIL** |
| "are" (after 0.4 s pause) | 35.03 | 40.347 | f1216 = 40.533 | **+0.18 late** | **FAIL** (less certain, see below) |

Evidence for the failures:
- **"must"**: clip.wav is at -85 to -94 dB from 44.70 to 45.19 ("really" ends 44.68). Speech restarts at 45.20: voiced 45.20 to 45.30, a fricative (zero-crossing 6 kHz) 45.32 to 45.40 = "must", then a loud voiced syllable 45.42 to 45.74 = "win". dash-spec.json has "must" t0 44.87 and "win." t0 45.25; "must" appears on screen in dead silence, the same fault v1 found for "lagging". It is not in meta.json word_time_fixes.
- **"And the"**: clip.wav is below -88 dB from 26.75 to 27.28. A voiced burst at -21 to -30 dB runs 27.30 to 27.44, a dip to -50 dB at 27.48 to 27.52, then speech from 27.54. The 27.30 burst is the first spoken sound after the pause (the "And" that asr_fixes prepends); the caption page "And the President's" (t0 27.57) appears all at once at 32.900, 0.28 s after it. If that burst is judged a filler and not "And", the caption is on time for "the" (27.54) and the word "And" is not where it is spoken.
- **"are"** and "chips,": silence (-82 to -94 dB) from 34.68 to 35.02, speech from 35.03. dash-spec.json has "chips," t0 34.70 (caption f1200 = 40.000, i.e. it appears inside the silence) and "are" t0 35.24. By the envelope "chips" is spoken at about 34.25 to 34.64 (affricate, vowel, /ps/), which would make "chips," about 0.4 s late and "are" 0.18 s late. I did not run Whisper, so the word identities here are from the envelope only.
- **"reports."**: envelope 47.02 to 48.34: "un" 47.02, "veri" 47.22, stop 47.50 to 47.54, "fied" 47.56 with a voiced closure 47.64 to 47.72, "re" from 47.73 to 47.74 (-27 rising to -22 dB), /p/ closure 47.94 to 48.01, "ports" burst at 48.02. v1 took 48.02 as the word onset; that is the second syllable. The caption (dash t0 47.65) shows at 52.933 = clip 47.62, about 0.11 s before "re". Borderline at the -0.10 limit, within frame quantisation.
- Minor, not scored: in "You know, do you have", "have" appears at f505 (16.83) with a blank slot where "you" will go; "you" (t0 moved to 11.90) fills in later than "have" (t0 11.55). Words appear out of order.

Fix: the onset snap was applied to a list, not to every word after a pause. Re-run it for every word whose t0 falls in a gap: at least "must" to 45.20, "win." to 45.42, "And the" to 27.30, "chips," / "are" around 34.25 / 35.03, and check "reports." (47.73).

## 4. Out point: audio PASS, picture FAIL
- Audio: clip.wav is digital silence from 48.37. stems/speech.wav is digital silence (-180 dB) from 53.70 to 54.90. final.mp4 50 ms RMS 53.65 to 54.90 is -27 to -40 dB and matches stems/bed.wav in the same windows (bed -30 to -38 dB) within about 2 dB. Last speech energy in final: 53.60 to 53.65 (-25 dB, decay of "reports"). No fragment after it.
- Picture (footage area, crop 800x450 at 60,440, frame-to-frame differences): the footage **keeps moving from 53.68 to 54.57**. Consecutive-frame mean difference 0.2 to 0.3 with single-pixel maxima 77 to 163 on every frame from f1611 to f1637; f1612 vs f1620 has 2,006 pixels changed by more than 30 levels, f1620 vs f1637 has 6,656. It is truly still only from f1638 to f1646 (54.60 to 54.87: mean 0.00 to 0.02, max 3 to 7). So the "1.2 s frozen last frame" is about 0.9 s of continuing footage plus about 0.3 s of freeze.
- What is on screen there: Fox's B-roll (a still-style shot of President Trump seated beside a smiling man in glasses, slowly moving), not McCormick's face. So there is no visible mouth movement of the speaker, but the stated condition (still frame for 53.68 to 54.90) is not met, and footage from after the audio out point (after clip 48.38) is shown.

## 5a. Last body readout: PASS
Frames f1620 (54.00), f1635 (54.50), f1646 (54.87) all read, in the body panel:
- CALM (p/H bar), LINE BY LINE strip
- EMPHASIS gauge toward Overplay, "advantage from advanced chips"; LEANED ON: MIXED, Reasoning + Trust
- LOGICAL FALLACY: NONE IDENTIFIED
- **ANSWER SO FAR** (sub-label "final"): **REFUSED**
- EVIDENCE: OPINION

f1647 (54.90) is the first end-screen frame. REFUSED is consistent with the end screen's "DUCKED IT". Notes: the field label still says "ANSWER SO FAR" beside "final"; the emphasis gauge still ends on Overplay (v1 item 5 point 3, out of scope here).

## 2b. Speakers at handover: PASS
Frames f655 to f668 (21.83 to 22.27): f655 to f663 show MARTHA MACCALLUM · FOX NEWS over "Do you think it's true?"; f664 (22.133) switches to DAVE MCCORMICK · SENATOR, R-PA with "Well," on the same frame. No frame has a caption under the other speaker's name.

## 6. Loudness: PASS
ebur128=peak=true on final.mp4: integrated -14.3 LUFS, true peak -2.3 dBFS (LRA 18.0 LU).

VERDICT: FAIL (items 3, 4)
