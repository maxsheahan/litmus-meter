# Independent audit: Carter funding Short (v2)

- Auditor: independent subagent. I only read and measured. I edited and uploaded nothing.
- File checked: `final.mp4` as re-rendered at 21:51:35 UTC. sha1 8e508562…fa15. 1080x1920, 30 fps, h264 + AAC 48 kHz stereo, 95.533 s.
  - Its decoded audio is byte-identical to the audio I extracted before the re-render, so the audio measurements hold.
  - I re-extracted every frame check from the current file.
- Clock check: cross-correlating `clip.wav` into the final audio puts the footage audio at **final = spec + 2.21 s** (measured at spec 1, 10, 40 and 56 s). The nominal offset is 2.20 s; the extra 10 ms is AAC priming.
  - The narration lines are also +10 ms from `starts.txt`: found at 67.510, 71.030, 74.670, 77.530, 82.210 and 91.210 s.

## Results

| # | Item | Result |
|---|------|--------|
| 1 | Calls and counts match calls-3run.json | PASS (with a note) |
| 2 | Caption words and speakers | PASS |
| 3 | Captions locked to the audio | PASS |
| 4 | Cut points | PASS |
| 5 | Card fields traced to source | PASS (scope notes flagged) |
| 6 | Loudness and true peak | PASS |
| 7 | Text overflow and overlap | PASS |
| 7b | End-card music tail | PASS |
| 8 | Names, titles, parties | PASS for Carter; CANNOT-VERIFY O'Donnell's NBC title (not displayed in the Short) |

**There are no FAILs.** The viewer-facing issues under "Viewer notes" below are recommendations, not checklist failures.

---

### 1. Calls and counts — PASS

**Per-line calls.** `../v1/calls-3run.json` has 7 lines: index 1, "The parts are moving.", is `noclaim`; the other six are `call: straight`, with `claims: 6`, `made_smaller: 0` and `made_bigger: 0`.

In `spec-v1.json`:
- c1–c6 all have `call: "straight"`.
- "The parts are moving." has `claim: false`.
- c5 and c6 are split into caption lines marked `cont: true`, which match calls-3run index 5 and index 6 exactly.

Heats in the spec are 1.3 / 1.1 / 1.3 / 1.3 / 1.5 / 1.5. They match calls-3run.json.

**Card on screen at final 69 s.** It reads "0 of 6 / PLAYED IT UP OR DOWN / 6 STRAIGHT" in ink, which confirms the coordinator's re-render.

**Ducked count.** Map `duck-out/ducked.json` carter-1..7 in order onto Carter's spec lines:
- carter-1 → c1
- carter-2 → "The parts are moving." (no claim, excluded)
- carter-3 → c2
- carter-4 → c3
- carter-5 → c4
- carter-6 → c5
- carter-7 → c6

All six claim lines are labelled "Ducked", so the card's "DUCKED: 6 OF 6" (final 74.8–90.9 s) and `answer_row.ducked: 6` are correct.

**NOTE (not a fail).** calls-3run.json index 3 ("We know that even as we speak…") still carries `"move": "selective_answer"`. That move came from dial run 3. The combined `video-dial.json` and `runs-v1/dial-1..3.json` all have `move: null`, and the spec has `report.moves: []`. The narration "The meter tagged no move" and the empty moves list therefore follow the majority/combined result, not the raw calls-3run field. This was already flagged in `../v1/audit-v2.md` line 10; Max may want to know before publishing.

### 2. Caption words and speakers — PASS

**Speakers.** Lines 0–4 are O'Donnell; lines 5 onward are Carter. There is no Carter caption on O'Donnell's speech:
- O'Donnell's "war." ends about spec 33.13 (RMS falls to −45 to −50 dB from 33.14).
- Carter's "Well" starts at 33.895 (RMS jumps from −40 to −23.7 dB at 33.900).
- Carter's first caption starts at 33.90.

**Words.** All 13 caption texts match NBC's own captions (`../v1/transcripts/subs.en.vtt`, source 140–225 s) word for word.

**Disputed spots, re-transcribed from `clip.wav` with whisper-cli small.en:**
- **"I've given you top line hard items…"**
  - Plain 8 s window (spec 50.5–58.5): "I've given you top line hard items that are very important to me, but I also understand that because this is a moving mosaic,"
  - The 33 s window mis-hears it as "giving you".
  - NBC VTT has "I'VE GIVEN YOU / TOP LINE HARD ITEMS".
  - `words.json` has "I've@51.16 given you top line, hard items".
  - Verdict: the caption is correct.
- **"but I also understand"**
  - Plain decode of 50.5–58.5 and of 53.8–58.8: both say "but I also understand".
  - NBC VTT has "BUT I / ALSO UNDERSTAND".
  - `words.json`, the 33 s decode, the word-level (`-ml 1`) decode and `runs-v1/calls-3run.json` drop the "I". At 5 ms RMS the "but" onset is at 54.645, and "I" is fused into "but"/"also" with no separate peak.
  - Verdict: the caption ("but I also") is supported by NBC's captions and by 2 of 4 decodes. Keep it.
  - Minor: `runs-v1/calls-3run.json` scored the text without "I". That is the stale copy; the `../v1/calls-3run.json` the card uses has "I".
- The narration, transcribed from final.mp4 at 67.3 s onward, matches `lines.md` exactly. It ends "Litmus litmus times.com".

### 3. Captions locked to the audio — PASS

Method: frames at 10 fps (from final 34.0 s), cropped to the caption box and diffed. The table gives the first frame showing each new caption, converted to the spec clock (−2.21), against the word onset from 5 ms RMS of `clip.wav`.

| Caption | On screen (spec) | Word onset (spec) | Offset |
|---|---|---|---|
| "Well, and that's…" | 33.89 | 33.895 | 0.00 |
| "We know that…" | 40.09 | 40.075 | +0.02 |
| "So it's prudent…" | 45.59 | 45.55 | +0.04 |
| "I've given you…" | 51.19 | 51.215 | −0.03 |
| "but I also…" | 54.49 | 54.645 | −0.15 (early, leading) |
| "wisdom dictates…" | 58.19 | ~58.28 | −0.09 |
| "ready to vote…" | 62.09 | ~62.11 | −0.02 |

- Other transitions are also within 0.1 s of the spec: "The parts…" at 37.09 (spec 37.05); "We haven't…" at 38.39 (spec 38.36).
- O'Donnell's first caption fades in at about final 2.7 (spec 0.47 = final 2.68). "Here" onset is 0.475.
- All captions are within ±0.15 s, and none lags.

### 4. Cut points — PASS

**In point, spec 0.30.** The 5 ms RMS from 0.18 to 0.40 is −40 to −50 dB, and "Here" rises at 0.475. The cut lands in silence, with no tail from Carter's earlier answer.

**Out point, spec 65.30.**
- "analysis" decays by 64.80 (−41.8 dB).
- From 64.80 to 65.80 the level is −40 to −49 dB. There is one −28 dB 5 ms click at 65.18 (a breath or click, not speech).
- O'Donnell's "Let me" starts at 65.82 (−20.8 dB, then −11.3 at 65.86).
- No fragment survives in the final:
  - Normalized correlation of final against `clip.wav` for spec 65.8–66.3 is **0.026**, versus 0.921 for spec 64.0–64.8.
  - Whisper of final from 67.3 s begins "Troy Carter deferred…" with no "Let me".
- The audio added from final 67.3 s (residual −21 dB) is the music bed rising under the card, not clip audio.
- The footage frame at the cut is Carter's single shot.

### 5. Card fields traced — PASS, with scope notes

| Card field | Source | Status |
|---|---|---|
| Opening card quote "Everything is still a moving part." | c1 text, trimmed of "Well, and that's because"; `card.json` | ok |
| Opening card attribution "Rep. Troy Carter (D-La.) · Meet the Press NOW, Dec. 8" | NBC video page dated 2026-12-08 | ok |
| Opening card turn line "Asked for a hard position if the funding bill keeps paying for the Iran war." | Paraphrase of O'Donnell, spec 21.6–33.12 | ok |
| Header "NBC News / Hard position on the funding bill if it keeps paying for the Iran war?" | Same paraphrase | ok |
| Line by line: "0 of 6", "6 straight" | calls-3run `claims 6`, `made_smaller 0`, `made_bigger 0` | ok |
| Line by line: six heats 1.3/1.1/1.3/1.3/1.5/1.5 | calls-3run scores | ok |
| Line by line: short labels | spec `short` | ok ("WE HAVEN'T SEEN…" is a truncated label, see viewer notes) |
| How he spoke: style "Defers commitment until final text" | `verdict.json` `style_name`, 3 of 3 `style_runs` | ok |
| How he spoke: heat "1.1 Proportionate" | `verdict.json` score 1.1, band, `verdict_runs` 1.1/1.1/1.1 | ok |
| How he spoke: Leaned on 6 Reasoning / 0 / 0 | `video-dial.json` appeal `logos` on the six claims | ok |
| How he spoke: "Ducked: 6 of 6" | `ducked.json`, claim lines only | ok |
| End card: litmustimes.com and source line | spec `endcard`, `source_line` | ok |

**Scope flags (not fails):**
- (a) **"1.1" is not the same scope as the line rows.** "HEAT 1.1 Proportionate" on the "How he spoke" page is the whole-answer verdict, which also covers the no-claim line. The line-by-line page directly before it shows six per-line heats averaging 1.33; `verdict.json` `line_stats.score` is 1.3. A viewer sees an overall heat lower than five of the six line heats. Nothing on screen labels 1.1 as the whole-answer reading. Narration line 5 ("one point one out of five") uses the same answer-level number.
- (b) **Only 3 of the 6 "Ducked" are independent readings.** In `ducked.json`, carter-1, -5 and -7 are read `said: "ducks"`. The other three are `said: "aside"`, carried from an earlier line (`carried_from`), so "Ducked: 6 of 6" partly counts carried readings. The count follows the duck-reading rule, but the description's "marks all six as ducking" reads stronger than three independent reads.
- (c) **"Leaned on" and the verdict cover different line sets.** "Leaned on" counts 6 claims; the verdict covers 7 lines. These are adjacent rows on one page.
- (d) **Spec oddity, not shown on screen.** `report.use.numbers` is 6, but no line contains a number; `plain` is also 6. The page has `noUse: true`, so nothing renders. Worth fixing in the data.

### 6. Loudness — PASS

I measured `final.mp4` myself:

| Measurement | Integrated | True peak | LRA |
|---|---|---|---|
| ffmpeg ebur128 (`peak=true`) | −14.5 LUFS | −1.9 dBFS | 3.5 LU |
| loudnorm (summary only) | −14.6 LUFS | −1.9 dBTP | — |

This is within −14 to −15 LUFS, and the true peak is ≤ −1.5 dBTP. It matches `loudness.txt`.

### 7. Text overflow and overlap — PASS

Frames checked:
- Opening card at 1.2 and 2.45 s.
- Captions and dashboard at 2.7, 4, 10, 20, 30, 36.5, 39, 45, 50, 55, 57, 61, 64.5 and 66.9 s, plus a 1 fps tile from 35.5 to 66.5 s.
- Line-by-line page at 67.3, 69, 72 and 74.3 s.
- How-he-spoke page at 74.8, 78, 85, 89.5 and 90.9 s.
- End card at 91.3, 93 and 95.45 s.

Measured extents:
- Below the footage, the darkest content on every 0.5 s sample from 34 to 68 s reaches x = 887, which is the frame rule's own right edge. Card and dashboard frames span x 54/60–887, and the end card x 81–873.
- The opening card text spans x 70–836, y 825–1271.

Nothing overflows or overlaps:
- STATUS.md's item 17 ("Reasoning" overflowing to x = 910) is no longer true in this render. "REASONING" ends inside 887.
- The two-line captions clear the chip row.
- Crossfades at 67.3 (footage → card) and 91.3 (card → end card) briefly ghost two layers, which is normal for a dissolve.

### 7b. End-card music tail — PASS

- The last narration ("LITMUS. Litmustimes dot com.") is found at 91.210, and its speech ends at **93.96 s**. It is complete: whisper gives "Litmus litmus times.com".
- Music continues at about −19 to −28 dB (5 ms RMS) from 94.2 to 95.2.
- It fades over about 95.25–95.50: −27.8 → −32.9 → −38.4 → −45.3 → −61.7 dB at 95.50.
- The file ends at 95.533.
- The music tail is about **1.57 s**, with no cut-off and no dead silence. `end_tail.json` says 1.495 s, measured to 94.039.
- The fade is short (about 0.3 s) but present.

### 8. Names, titles, parties — PASS for Carter, CANNOT-VERIFY for O'Donnell's title

**Carter:**
- `troycarter.house.gov` (HTTP 200):
  - The /about page: "serves as Congressman for Louisiana's 2nd District".
  - The home page: "As incoming Chair of the Congressional Black Caucus, I'm making Black opportunity…". This supports "chair-elect".
  - Stale: the /about bio still says "elected 1st Vice Chairman of the Congressional Black Caucus".
- `clerk.house.gov/members/C001125`: "Troy A. Carter, Louisiana (LA) – 2nd, Democrat". This supports "D-La.".
- The NBC video page (`nbcnews.com/meet-the-press/video/congressional-black-caucus-chair-elect-…-274897989634`, uploadDate 2026-12-08T21:53Z) says: "Rep. Troy Carter (D-La.), the newly elected chair of the Congressional Black Caucus, joins Meet the Press NOW…"
- NBC's on-air chyron in the footage (final about 45–50 s) reads "REP. TROY CARTER (D) LOUISIANA | CHAIR-ELECT, CONGRESSIONAL BLACK CAUCUS".

**Khanna and Ansari** (named in the description only): NBC's own on-screen graphic (final about 10 s) reads "Rep. Ro Khanna (D-CA) & Rep. Yassamin Ansari (D-AZ)". This matches "D-Calif." and "D-Ariz.".

**O'Donnell:**
- The name is confirmed by NBC's own captions for this show (`../v1/host-source-nbc-captions.txt` [0]: "I'M KELLY O'DONNELL IN WASHINGTON").
- The NBC video page does not name her.
- Her NBC author page (`nbcnews.com/author/kelly-odonnell-ncpn1215` and `/author/kelly-odonnell`) returned HTTP 404, so her title cannot be confirmed on an official page.
- The Short labels her only "NBC News", which is safe.

---

## Viewer notes (things a viewer could find wrong or confusing; not checklist FAILs)

1. **The dashboard "HEAT" number lags one claim behind the caption.** Each value appears only when its claim ends (change times, final): 38.80 → 1.3 (c1 ends at 38.76), 42.30 → 1.1 (c2 ends at 42.25), 47.40 → 1.3 (c3 ends at 47.40), 60.40 → 1.5 (c5 cont ends at 60.35). So:
   - While "We know that even as we speak…" is on screen (final 42.3–47.4), HEAT reads 1.1, which is c2's heat; c3 is 1.3.
   - While "I've given you top line hard items…" and "but I also understand…" are on screen (53.4–60.4), HEAT reads 1.3; c5 is 1.5.
   - At final **65.6** (spec 63.4), while Carter is still saying "ready to vote, and then we can make a proper analysis" (c6, 1.5), HEAT drops to **1.1**, the whole-answer number.

   A viewer pairing the number with the caption on screen reads the wrong heat for most lines.
2. **The STRAIGHT badge and "DUCKED THE QUESTION" chip first appear under the no-claim line.** They show at final 38.8 and 39.4–39.5, which is under "The parts are moving." (no-claim, final 39.3–40.6), not under c1. They then stay unchanged under every later caption, by design ("one call per answer", spec `deviations.lines[].badge`).

   The "PLAYED IT DOWN/UP" gauge is greyed from about 39.5 s to the end of the footage. A viewer may read the gauge as switched off and the chips as belonging to "The parts are moving."
3. **The "WE HAVEN'T SEEN..." row label looks clipped.** This line-by-line label comes from spec `short: "We haven't seen…"` and is the only row label with an ellipsis. Something like "No final product" would read better.
4. **The card pages use only the left 43% of the frame** (x 60–465). The right half is blank on both card pages for about 24 s. This is not an overflow, but it reads as empty.
5. **Narration and card page are out of step.** Narration line 3 ("Nothing made smaller. Nothing made bigger.", from 74.67) plays over the "How he spoke" page, which shows neither count. The line-by-line page, which carries "0 of 6", left at 74.5.
6. **Housekeeping.** `STATUS.md` (18:36) still says "STOPPED AT STILLS GATE" and "Duck reading: 0 ducks (ducked.json empty)". Both contradict the current `ducked.json` (7 entries, all Ducked) and the render. Update it before anyone relies on it.
7. **Stale scoring copy.** `../v1/runs-v1/calls-3run.json` differs from `../v1/calls-3run.json`: heat 1.4 vs 1.3 on line 0, 1.6 vs 1.5 on line 5, no "I" in "but also understand", and no selective_answer move. The card follows `../v1/calls-3run.json` as instructed; the other copy is stale and could confuse a later rebuild.

## Working files

`/tmp/claude-0/s/359477686497/scratchpad/w/audit/`:
- Frames: `fr/`, `fr2/`
- 10 fps crops: `seq/`
- Whisper segments: `seg_*.wav`
- Scripts: `xc.py`, `vo.py`, `seg.py`
