# Audit v5: trump-then-now-20261210 (out-v5/final.mp4 vs out-v3/final.mp4)

This is an independent re-render audit, done on 2026-12-11. I measured the differences myself rather than relying on any account of what changed. Timing: final = tape + 5.4 s. Seg 1 runs 5.4–31.1, slate 1 runs 31.1–34.1, seg 2 runs 34.1–58.2, slate 2 runs 58.2–61.2 and the end card runs 61.2–64.0.

## 1. Frame difference (measured)

**Method:** I extracted both renders with `fps=2,scale=270:480,format=gray`, giving 128 frames each, and computed the per-frame mean absolute difference with numpy. I also split each frame into 16 horizontal bands of 120 px (full resolution) to locate the changes.

**Whole-frame MAD never reaches 2 luma levels.** The maximum is 1.1, at 50.5 s. At the requested threshold, no time range differs. Every change is local, so I report the per-band results:

| Range (final s) | Band (full-res y) | Band MAD | What changed |
|---|---|---|---|
| 0.0–5.4, 31.0–33.5, 58.0–63.5 | all | 0.0 | Nothing. The intro, both slates and the end card are pixel-identical to v3. |
| 5.5–30.5, 34.0–57.5 | 240–360 (header) | 9.6 constant | The header question changed from "Do people who commit crimes deserve a second chance?" to "Who deserves a second chance?". |
| 5.5–30.5, 34.0–57.5 | 360–840 (video) | 0.2–0.5 | Re-encode noise only. The frames show the same picture, with no layout shift. |
| 7.0–10.0, 26.5–27.5, 42.0–42.5, 45.0–48.0, 50.0–53.0 | 840–900 (caption underline) and 1200–1320 (heat strip) | 0.4–4.4 | The underline marks were retimed: 7 of the 9 marks moved. The "sick, sick" mark became "sick kid". The heat-strip fill moves with the new mark timing. |

The spec diff (out-v3 vs out-v5 spec-c-v1.json) agrees exactly with this. It shows the `asked` and `question` text and the `marks` at0/at1 for c1–c3 of seg 1 and c1–c5 of seg 2. Nothing else in the spec changed.

## 2. Changed ranges, checked

**Method:** I looked at full-resolution frames from both renders side by side and at a caption-strip montage of v5 at 22 timestamps. For the audio, I ran whisper (small.en, -t 4) on 16 kHz mono excerpts cut from v5 final at the exact underline windows, and also on the audio just before each window.

| Item | Result | Evidence |
|---|---|---|
| Header text, seg 1 and seg 2 | PASS | Frames 6.0 and 36.0 read "FEB. 2020 / Who deserves a second chance?" and "DEC. 2026 / Who deserves a second chance?". This matches spec `clips[].asked`, spec `question` and manifest `question`. The text sits on one line with no clipping or overlap. |
| Mark 1, "for the first time ever" (7.52–8.68) | PASS | Whisper on 7.52–8.68 hears "for the first time ever". The audio just before (6.0–7.52) is "roaring economy has" and just after (8.68–10.0) is "given many". The underline grows under exactly those words: it starts at "for" at 7.8 and covers "ever" by 8.9. In v3 the window was 6.68–9.28, which was early and long. |
| Mark 2, "landmark" (19.04–19.55) | PASS | Whisper on the window hears "landmark". The underline appears under "landmark" at 19.4. |
| Mark 3, "but I got it done" (26.45–27.63) | PASS | Whisper on the window hears "but I got it done". The audio just before is "done." (from "couldn't be done"). The underline sits on "but I got it done". |
| Mark 4, "a year and be out" (41.75–43.57) | PASS | Whisper on the window hears "A year in B.S." (a mishearing of "a year and be out"), and on 40.5–41.75 hears "to a school for". The underline runs from "a year" at 42.6 to "a year and be out" at 43.5. |
| Mark 5, "bad guy" (45.94–46.59) | **FAIL** | The underline is drawn under the **first** "bad guy" in "He's a bad guy, bad guy." (frames 46.2 and 46.6), but that window holds the **second** utterance. Whisper on 45.94–46.70 hears "Bad guy."; on 44.4–45.3 it hears "There's a bad" and on 45.3–45.94 it hears "guy.". So the first "bad guy" ends before the underline starts. The underline therefore sits on words that were spoken about a second earlier. v3 (44.94–45.57) was timed to the first utterance, so this is a regression. To fix it, either return the window to about 44.6–45.9, or make the template underline the second occurrence. |
| Mark 6, "sick kid" (51.12–51.65) | PASS | Whisper on the window hears "Sick kid."; on 50.0–50.6 it hears "You're sick", which is the first "sick". The underline is on the second "sick" plus "kid" (frames 51.3 and 51.7), which is correct and matches the spec words. v3 underlined "sick, sick". |
| Mark 7, "not going to change" (53.02–53.75) | PASS (minor) | Whisper on the window hears "He's not going to change". The audio on 51.6–53.02 is "And then he's", so the window starts on the tail of "he's". The underline covers "not going" at 53.3 and "not going to change" at 53.8, so it is on the right words while they are spoken. |
| Overflow and overlap in changed ranges | PASS | In every checked frame the captions, badge, heat strip and box sit inside their columns. The orange left-edge bar at 51.7 appears identically in v3. |
| Heat strip | CANNOT-VERIFY (cosmetic) | The fill state of the line-by-line strip differs mid-line between v3 and v5. For example, at 50.6 v5 is nearly empty while v3 is filled. This follows the retimed marks. I found no spec value to check the fill against. |
| Carried over from v3, A4/E3 | FAIL (template, unchanged) | Seg 2 frames 47–49 are unchanged (band MAD 0.1). The live "▲ PLAYED UP" badge under the line "I don't care if he's 12…", which all runs scored straight, is therefore still present. The running count still lags one line: it shows "1 of 3" on "sick kid" and "2 of 4" on "not going to change". |

## 3. Fairness of "Who deserves a second chance?"

| Item | Result | Evidence |
|---|---|---|
| Question fair to the 2020 segment | PASS | The 2020 State of the Union passage is literally about a "second chance at life" for former prisoners, and the question fits it exactly. |
| Question fair to the 2026 segment | PASS | The question no longer says "people who commit crimes". That removes the v3 reservation (E1b) that it presumed guilt of an unconvicted 12-year-old. Slate 2 still says "charged". Asking whether a 12-year-old charged in a fatal beating deserves a second chance is a neutral, open framing of exactly what Trump answers ("he's not going to change"). |
| Residual reservation | NOTE | The intro is pixel-identical to v3. It still frames the piece as a flip ("Trump on second chances", "This second chance at life" vs "He's not going to change") before any context appears. The pairing also sets a class of people who served their sentences against one juvenile accused of a killing. The slates disclose both facts, so a careful viewer can see the difference. I judge this defensible but not airtight. |

## 4. Loudness (ebur128 peak=true on out-v5/final.mp4)

| Item | Result | Evidence |
|---|---|---|
| Integrated loudness | PASS | -14.2 LUFS, which is within -14 to -15. |
| True peak | PASS | -2.2 dBTP, which is at or below -2.0. In v3 it was -1.5. |

**Overall verdict: FAIL.** The new header question is accurate and fair to both segments, and loudness passes. Six of the seven retimed underlines are correct, but the "bad guy" underline now sits under the first "bad guy" while the repeated "bad guy" is spoken. The known template issue also remains: the "PLAYED UP" badge appears under a line scored straight.
