# Independent audit (step 11): Huang / Scott FULL run 1

The auditor was a subagent that did not build the Short. It got the spec, the plan, the transcripts, the three runs, the narration and the final file, along with the producer.md checklist (items 1 to 8) and two extra items: 9, narration facts, and 10, the package. Its scratch files stayed in the run box and are not committed. Its verdicts and evidence are summarized below.

## v1 (final.mp4, spec-v1.json, vo-v1): AUDIT FAIL on items 5 and 9

| # | Item | v1 | Evidence |
|---|---|---|---|
| 1 | Calls and counts | PASS | 6 smaller and 1 straight, matching calls-3run.json; every scored line falls inside voice 0.35–69.65. Line 5 is 2 of 3 runs (dial-3 called it straight). |
| 2 | Caption words and speakers | PASS, human listen owed | The Huang captions match Whisper word for word. Scott's line uses the Deepgram nova-3 reading, by instruction. Line 3: the audio shows about 6 voiced bursts where "from our company" needs about 4, which fits the public Short's "from ours... from our company". |
| 3 | Caption sync | PASS | Measured clip-to-final offset is 2.656 s against 2.65 s nominal. Caption starts run 0 to 35 ms early; caption ends run 0 to 120 ms late. |
| 4 | Cut points | PASS | In-point at −55 dB, with Scott starting at 0.64–0.68. Out-point at 69.65, inside silence (69.475 to 69.79); the next phrase starts at 69.84. The audio at final 72.4–72.9 is the music bed (correlation with the clip 0.02). |
| 5 | Card fields and scope | **FAIL** | The moves tile showed 2 "Selective answer" rows with no qualifier. The data shows 4 lines tagged in all three runs, 5 lines in the combined tags, and 6 of 7 claims marked narrower (report.use.narrower). The cut to 2 rows was made to pass the layout gate, not on editorial grounds. |
| 6 | Loudness | PASS | −14.9 LUFS, −1.8 dBTP. |
| 7 | Overflow and overlap | PASS | The card sits at y ≤ 1467, the end card is clean, and captions don't overlap. Nit: the italic "r" of "or" in Scott's caption reaches x 889, 1 px past the box. |
| 8 | Names and titles | PASS | The banking.senate.gov hearing page lists "Mr. Jensen Huang, President and Chief Executive Officer, NVIDIA" (Dec. 3, 2026). The membership page lists "Chairman Tim Scott (R - SC)". The on-screen nameplates agree. |
| 9 | Narration facts | **FAIL** | "Twice, he answered a narrower question." contradicts report.use.narrower = 6 in the same spec. |
| 10 | Package | PASS | Line 1 is the litmustimes.com homepage. The question and answer are quoted word for word. Tags total 132 characters. The credit is present. |

## v2 (final-v2.mp4, spec-v2.json, vo-v2): AUDIT PASS

v2 makes these changes. Both card changes are justified in spec-v2.json `deviations`, and spec_diff exits 0.
- `card.moves` is now false, which removes the moves tile.
- `card.noUse` is now false, which shows the use tile: "6 of 7 answered a narrower question."
- All 5 move tags are back on the lines as live tags.
- Narration line 4 now reads "Six times, he answered a narrower question."

Items 1 to 4, 6, 8 and 10 are unchanged and remeasured: offset 2.656 s, −14.9 LUFS, −1.8 dBTP.

- **Item 5, PASS.** The use tile and its 7-square strip (6 narrower, 1 plain) match report.use.narrower, the dial's move field and the per-run counts (6, 6, 5). The live pills on lines 2, 4, 5, 6 and 7 underline words that are in each line.
- **Item 7, PASS.** At full hold (80–96 s) the card's ink stays within x 60–881 and y 230–1452, 48 px clear of the safe-box bottom (y 1500), with no overlaps. Narration runs back to back with no overlaps and ends at 99.40 s.
- **Item 9, PASS.** Every narration line traces to spec-v2.json. None of the banned words ("accurate", "calibrated", "unproven") appears.

Auditor notes that are not failures:
- A viewer sees 5 pills but hears "6 of 7". Line 3 is marked narrower by the dial but carries no tag. Its square in the strip shows it.
- Scopes are not labelled on screen. Heat 1.3 is the holistic verdict; the mean of the line scores is 1.5.
- "Made smaller" is one run's wording, applied to the whole answer, and "China" is never said inside the window.
- The window ends mid-answer.
- The 1 px caption nit from v1 is still there.
- CARD TOO DENSE is still flagged.
