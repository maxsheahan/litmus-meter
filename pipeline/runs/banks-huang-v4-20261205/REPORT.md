# Producer run banks-huang-v4-20261205: REPORT (v4 of the approved Banks/Huang Short)

- **Mode:** FULL. **Pitch:** maxsheahan/litmus-meter#4. **New private video: `LbCUZ-zQxXQ`** (https://youtube.com/shorts/LbCUZ-zQxXQ), privacy `private`, thumbnail = opening card (set). `lcpCcBF9L9U` (v3) was not touched.
- **The one change (Max, 2026-12-05, on lcpCcBF9L9U):** "a little chatter at the end before the grade", "Under Huang's last line". The footage now ends on "...they're really good at cybersecurity." and drops "and we want to build that site there" and the talk under it.
- **Source:** U.S. Senate ISVP, https://www.senate.gov/isvp/?comm=banking&type=arch&filename=banking120326 (format 712), pulled again. clip.mp4 was aligned to v3's time base by cross-correlating against v3's final.mp4 (final_v3 = clip + 2.020), so every v3 clip time still holds.
- Everything else is reused from v3: the opening card (card.json, open.png), captions 1-8, the made-smaller target, the asked line, the package (titles, tags, description apart from the edits listed below), and the hold and layout.

## Out point (measured, 5 ms RMS on clip.mp4)
- "cybersecurity" decays by **clip 53.215**. The silence runs **53.22-53.56** (-57 to -69 dB). Huang's "and" starts at **53.565**.
- render19 trims up to ~95 ms early, so I set voice.end by replicating its audio chain with v3's `gates/vtrack.py`: **voice.end 53.45 puts the last audible sample at clip 53.400**, mid-gap and 165 ms before "and". In v5-voice.mp4 the footage audio reaches digital silence at render 52.925 (clip 53.415).
- **Whisper on the rendered tail** (`gates/tail5-whisper.json` on final.mp4, `gates/tail5dry-whisper.json` on the pre-mix render) ends on "They're really good at cybersecurity." with no word after it. The v5 auditor confirmed this with its own Whisper passes and a correlation check.
- The footage is now 52.46 s, the Short 82.86 s (was 85.33 s).

## Did the count change? No: **6 of 6 played it down, heat 1.5 Grounded**, but the card changed
"And we want to build that site there" shared a line with "cybersecurity", so I trimmed that line's text and did not drop the line.
- **v4 (first build): independent audit FAIL on item 1** (`audit-v4.md`). I had kept the trimmed line's v3 scores, but no run had scored the line as shown. All 3 dial reasons cited the cut words, and all 3 runs had put the Selective-answer chip on "we want to build that site there".
- **Fix (v5):** I re-scored **only that line**, three times, on the trimmed text with the same context and brief. That took 6 local-meter calls at $0. Lines 1-5 carry over from v3's runs unchanged (`r4/`). I then re-ran the whole-answer verdict three times on the trimmed answer (`c4/`, 3 more `claude -p` calls, $0). Strict three-run rule:
  - Trimmed line: downplaying 3/3, shrinks 3/3, grows 0/3, heat 1.6 (1.6 ×3). Selective answer is tagged 3/3 on "really good at networking", so the card shows **4 chips again**. Appeal is ethos 2/3 (that tile is hidden).
  - Verdicts 1.4 / 1.5 / 1.5 give a median of **1.5 Grounded**, unchanged. **The style changes** from "Relabels the term, then explains context" to **"Relabels the term, then pivots"**. Dims: framing 2.0, loaded words 1.3, one-sided 1.2, faulty reasoning 1.3, built for effect 1.3 (were 1.8 / 1.5 / 1.3 / 1.0 / 1.3).
  - `calls-3run-v5.json`: 6 claims, 6 made smaller, 5 unanimous.
- **Narration:** line 2 ("Six claims. All six played it down.") and line 4 ("Four times, he answered a narrower question.") read the same as v3. **Line 1 is now "Jensen Huang relabeled the term, then pivoted."** to match the new style.
- **Package:** the quoted answer ends at "cybersecurity.", followed by "(The Short ends there; his answer goes on.)". The finding sentence is unchanged ("Four times"). `social_text` is added without [defended?]. [defended?] stays in the description with its note.

## Billed ElevenLabs characters: **182**, against the ask
**The run spent new ElevenLabs characters although the count did not change.** v3's narration wavs were never committed, and mix-throughout.sh needs them, so I could not reuse the v3 audio.
- **143** characters: all six lines voiced for v4 (`vo-v4/`, which said "Three times" because of the dropped chip).
- **39** characters: lines 1 and 4 voiced again for v5 (`vo-v5/`). Lines 2, 3, 5 and 6 reuse the v4 takes.
- One take each. **Commit the narration wavs/mp3s in future runs** so a re-cut costs nothing.

## Music
- Current `mix-throughout.sh` (713c7cb, light bed ducking 0.1/2). Straight bed bd9a4700, Downplaying variant ff94f64e at the card, BED=-32.
- **Post-duck bed stem over the hearing section (final 3.0-55.4): -33.9 LUFS against the voice stem's -14.3 LUFS, so 19.6 LU under.** The v5 auditor heard it as audible.
- Narration starts at final 56.06 / 59.76 / 63.28 / 68.36 / 71.33 / 79.76. Close is 55.66 and the end card 79.66.

## Gates (final = v5)
| Gate | Result |
|---|---|
| spec_diff v4, v5 | exit 0. One justified deviation, `card.lean: false` (as v3) |
| precheck v4, v5 | exit 1, only "CARD TOO DENSE" (accepted). No OUTSIDE SAFE BOX, no PANEL-TIME |
| precheck-worst v4 | exit 0 |
| precheck-worst v5 | exit 1, only the known tool artifact "PANEL-TIME TAG TOO BRIEF (-25.9 s)" (padded copies placed out of time order, as in v3). v3's `gates/precheck-worst-ordered.mjs` gives **exit 0** (`gates/precheck-worst-v5-ordered.txt`). **The tool still needs fixing.** |
| open_card | not re-run: open.png and card.json are reused unchanged from v3, which gave exit 0 |
| social_text | exit 0 |
| Final file | 1080x1920, 82.83 s, **-14.8 LUFS, -1.6 dBTP** (0.1 dB inside the limit, so no limiter pass), 12.3 MB |
| Audit v4 | **FAIL** on item 1 (trimmed line not scored as shown); everything else PASS |
| Audit v5 (independent) | **PASS**, all 8 items plus the package (`audit-v5.md`) |

**Attack-only lines counted as made smaller:** none.

## A human should listen to
1. final 54.4-55.7: that the tail ends cleanly after "cybersecurity", with no talk under "networking / cybersecurity".
2. Carried from v3: "it's" vs "it was" (final 27.4-29.3); "defended" vs "offended" (final 6.6-8.6).
3. The style title "pivots" comes from one of the two 1.5 verdict runs (the median pick). The other 1.5 run said "Corrects the term, then explains".
4. Narration line 2: Whisper again hears "plated down" for "played it down".

## Wall-clock minutes per step (UTC 20:10-20:36)
setup 2 · clip re-pull, alignment and out-point measurement 2 · spec v4 and gates 1 · render v4 3.5 (narration v4 and package written alongside) · mix and verify v4 1 · audit v4 5.5 · re-score of the trimmed line and 3 verdicts 2.5 · spec v5 and gates 1 · render v5 3.5 (narration v5 alongside) · mix and verify v5 1 · audit v5 4.5 · upload 0.2 · report and commit 1.5 · **total ~26**

## Not done / notes
- `lcpCcBF9L9U` is untouched. No PR opened.
- The v3 narration audio was not reusable (not in git), which is why there was ElevenLabs spend.
- `combine3.py` (run-1 readings) and precheck-worst (padding order) still carry the bugs v3 reported. I worked around both and edited neither tool.
