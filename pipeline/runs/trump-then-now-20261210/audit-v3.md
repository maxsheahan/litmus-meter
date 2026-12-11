# Audit v3: trump-then-now-20261210 (out-v3/final.mp4)

This is an independent re-render audit, done on 2026-12-10. I did not rely on any account of what changed. I checked the following:

- **Frames:** pulled from final.mp4 (1080x1920, 64.03 s) at 32 timestamps across the intro, every caption line, both slates and the end card. I also looked at a native-resolution crop of the intro at 2.2 s and 2.3 s.
- **Loudness:** measured with ffmpeg ebur128 (peak=true) and loudnorm.
- **End-card audio:** a per-chunk RMS envelope over the end card.
- **Speech:** whisper (small.en, -t 4) on three 16 kHz mono excerpts.
- **Data:** cross-checked against out-v3/spec-c-v1.json, manifest.json, seg*/calls-3run.json, seg*/transcript.json and seg2/video-plan.json.

Timing: final = tape + 5.4 s. Slate 1 runs 31.1–34.1 and slate 2 runs 58.2–61.2. The end card runs 61.2–64.0.

## A. The audit-v1 FAIL items

| Item | Result | Evidence |
|---|---|---|
| A1 Intro needle direction vs the calls | PASS | The intro HTML sets the needle angle to +34° (UP side) for 2020 and +64° for 2026. Frames 1.0, 1.6, 2.6 and 3.2 s show the needle right of centre, in orange UP, during 2020. Frames 4.0 and 5.2 s show it further right for 2026. This agrees with the calls: 2020 is 3 of 3 played up, and 2026 is 5 of 7 played up and hotter (heat 2.4 vs 3.6). |
| A2 Context on the 2026 slate | PASS | Slate 2 (frames 58.6 and 60.0) reads: "On a 12-year-old charged in a fatal subway beating: "He's not going to change either."" This matches seg2/video-plan.json: the youngest suspect, 12, is charged with murder in Family Court over the Nov. 2026 subway-platform killing. "Charged" signals that he is not convicted. I CANNOT-VERIFY the underlying news facts beyond the brief; the brief is the only source in the folder. |
| A3 Slate 2 label | PASS | It reads "PRESIDENT, FBI NATIONAL ACADEMY GRADUATION" and fits on one line. |
| A4 Live "Played up" badge under a straight line | FAIL (known template behaviour, reported only) | Frames 47.5 and 48.9 show the line "I don't care if he's 12 years old or if he's 100 years old" with "▲ PLAYED UP" under it. All three runs called that line STRAIGHT (spec badge:false, call straight). The running box also lags one line throughout: "He's a sick, sick kid" (50.5) shows "1 of 3", and the end of seg2 shows "4 of 6" until the slate. That is the same template behaviour. |

## B. On-screen words, layout, numbering

| Item | Result | Evidence |
|---|---|---|
| B1 Intro text | PASS (cosmetic note) | The intro shows "LITMUS", "TRUMP ON SECOND CHANCES", "2020", ""This second chance at life"", "2026" and ""He's not going to change"". All of it is accurate. At 2.2 s the "S" of CHANCES overhangs the box for about 2 frames during the slam-in scale animation; it is settled inside the box by 2.6 s. The word space in "TRUMP ON" is tight but readable. |
| B2 Headers | PASS | Seg 1 reads "FEB. 2020" and seg 2 reads "DEC. 2026". Both carry "Do people who commit crimes deserve a second chance?" on one line within the column, with "DONALD TRUMP PRESIDENT" under the video. Both dates are correct per REPORT.md: Feb. 4, 2020 and Dec. 10, 2026. Nothing is clipped. |
| B3 Slates | PASS | Slate 1 reads "DONALD TRUMP / PRESIDENT, STATE OF THE UNION / 3 OF 3 CLAIMS PLAYED IT UP / On former prisoners who served their time: "I got it done."". Slate 2 is given in A2, with "5 OF 7 CLAIMS PLAYED IT UP". The counts match calls-3run.json: seg1 has made_bigger 3 of 3 claims, and seg2 has 5 bigger and 2 straight out of 7. Neither slate overflows. |
| B4 End card | PASS | It reads "READ THE FULL STORY / litmustimes.com / Video: PBS NewsHour, 2020 State of the Union; Fox News, FBI National Academy graduation. Scored by the LITMUS meter on December 10, 2026." This matches the spec source_line, and the text is centred with no clipping. |
| B5 No segment numbers | PASS | The spec has slates num "" and clips num null. No "1" or "2" segment marker appears on the intro, headers, slates or end card in any frame checked. The only digits on screen are dates, counts, heat and quoted ages. |

## C. Quotes are Trump's exact words

| Item | Result | Evidence |
|---|---|---|
| C1 Intro "This second chance at life" | PASS | It is verbatim. Whisper on final 15.3–21.3 gives "This second chance at life is made possible because we pass landmark criminal justice reform into law." |
| C2 Intro "He's not going to change" | PASS (trimmed) | The audio is "And then he's not going to change either". Whisper on 52.4–56.0 confirms it. The intro drops the leading "And then" and the trailing "either"; it is a contiguous excerpt and no words are altered. |
| C3 Slate 1 "I got it done." | PASS | It is verbatim (seg1 transcript: "but I got it done and the people in this room got it done"). |
| C4 Slate 2 "He's not going to change either." | PASS (trimmed) | It is a contiguous excerpt of "And then he's not going to change either". The leading "And then" is dropped, which is acceptable. |
| C5 Captions | PASS | Whisper on 44.8–49.3 gives "He's a bad guy, bad guy. I don't care if he's 12 years old or if he's 100 years old." This resolves the v1 doubt about "There's": this run hears "He's". The captions are lightly tidied; the transcript's "This, this law's … gonna" is shown as "this law is … going to". |

## D. Loudness and music

| Item | Result | Evidence |
|---|---|---|
| D1 Integrated loudness | PASS | ebur128 measures -14.1 LUFS and loudnorm measures -14.17. Both are within -14 to -15. |
| D2 True peak | PASS (at the limit) | ebur128 measures -1.5 dBTP and loudnorm input_tp measures -1.53 dBTP. That is ≤ -1.5, with only 0.03 dB of headroom. |
| D3 Music on end card, fading | PASS | Over 61.2–63.3 the RMS envelope sits at about -29 to -40 dB, which is a music bed with no speech. It then falls to -41, -45 and -47 dB over 63.3–63.8, which is a fade at the end. |

## E. Viewer objections and fairness

| Item | Result | Evidence |
|---|---|---|
| E1 Fairness of the pairing as now captioned | PASS (with reservation) | Slate 2 now tells the viewer the 2026 subject is a 12-year-old charged in a fatal beating. Slate 1 says the 2020 subject is former prisoners who served their time. With both captions on screen, the viewer can see the two situations differ, so the earlier overstatement is substantially fixed. Two reservations remain. (a) The intro still frames the piece as a flip ("Trump on second chances", "This second chance at life" vs "He's not going to change") before any context appears. (b) The header question "Do people who commit crimes deserve a second chance?" is applied to an unconvicted suspect. Both are defensible framing, but a careful viewer could still call the pairing a stretch. |
| E2 Slate 1 compression | PASS (note) | "On former prisoners who served their time: "I got it done."" In the source, "I got it done" refers to passing criminal justice reform, not to the prisoners directly. The passage is about former prisoners and the law, so the gloss is fair, though slightly compressed. |
| E3 Sticky badge / lagging count | FAIL (template; see A4) | A viewer reads "▲ PLAYED UP" as the call on "I don't care if he's 12…", which was scored straight. This is the only factual mismatch between screen and data in the render. |
| E4 Balance | REPORT | There is one speaker, Donald Trump (R), and the sources are PBS NewsHour (2020) and Fox News (2026). It is single-party by format. |

**Overall verdict: FAIL.** The only blocking item is the template's live "▲ PLAYED UP" badge shown under the line "I don't care if he's 12…", which all three runs scored straight. Every other v1 failure is fixed: the needle, the 2026 context and the slate 2 label. All words, quotes, numbering, loudness and the end card pass. If that template behaviour is accepted as known, the rest of the render passes.
