# Producer run: Huang / Scott, chip smuggling (FULL run 1: narration, mix, PRIVATE upload)

- **Mode:** FULL. Scheduled cloud routine, 2026-12-04.
- **Result:** the v2 audit passed, so v2 was uploaded **PRIVATE**. Video id **`NPhSglsxQX4`** (https://youtube.com/shorts/NPhSglsxQX4), thumbnail set (open.png). The upload is a private duplicate of the public Qv4A-h9xdBw, as the pitch expected.
- **Source:** official Senate Banking archive, ISVP `https://www.senate.gov/isvp/?comm=banking&type=arch&filename=banking120326`, format 712 (1280x720, 48 kHz). Download: `--download-sections "*2260-2405"`, 2.5 s.
- **Window (re-measured with rms.py at 5 ms; the same as quick run 1):** clip.mp4 is hearing 2298.80–2368.60 s.
  - **Voice in:** clip 0.35 = **hearing 2299.15**, inside the silence from 2298.80 to 2299.44. Scott's "Do" starts at clip 0.67.
  - **Voice out:** clip 69.65 = **hearing 2368.45**, inside the silence after "...comply with export control laws.", which ends at clip 69.47. Huang's next phrase, "It's extremely complex", starts at clip 69.84 and is outside the window.
- **Lead-in:** hearing 2280–2300, transcribed (leadin.json) and joined to the brief.
- **Final file:** `final-v2.mp4` (15 MB, committed). It is 99.7 s at 1080x1920: a 2.5 s opening card, the hearing, the report card and the end card, with narration and music throughout.

## Gates

| Gate | Result |
|---|---|
| setup.sh | exit 0 in 87 s. The Playwright browser download was blocked (see Network); the preinstalled /opt/pw-browsers chromium-1148 matches playwright 1.49.1 and worked. |
| combine3.py | exit 0: 7 claims, 6 smaller, 0 bigger, 5 unanimous |
| verdict3.py | exit 0: runs 1.3 / 1.3 / 1.4, median **1.3 Proportionate** |
| build_spec.py | exit 0, no problems |
| spec_diff.py v1 (GATE) | exit 0, PASS. A first try with a `card_note` field in the spec exited 1; I moved the note to card-note.txt. |
| precheck.mjs v1 (GATE) | **FAIL on the first build** (spec-v1-pre.json, precheck-pre.log). The card overflowed the safe box for the whole hold: 5 "Selective answer" rows (one per tagged line) pushed "What he leaned on" to y 1620–1735, past the 1500 limit. I fixed it in the content by keeping only 2 tags (card-note.txt), and the gate then reported no PANEL-TIME and no OUTSIDE SAFE BOX. That fix was the cause of the audit FAIL below. |
| precheck-worst.mjs | exit 0 (v1 and v2), panel PASS |
| render19.mjs | v1: exit 0, 97.2 s, 2917 frames, 178 s wall. v2: exit 0, 182 s wall. |
| open_card.mjs (GATE) | exit 0, all text inside the safe box. I looked at the frame: attribution on one line, no overlap. |
| Loudness (step 10) | Mix at GAIN=0: −14.8 LUFS, **−1.2 dBTP (over)**. The prompt's fix, GAIN=−0.5, gave **−15.3 LUFS (under)**. No GAIN value met both limits: −0.2 gave −15.0/−1.4, −0.25 gave −15.1/−1.5, −0.3 gave −15.1/−1.6. A bed at −31 or −32 made no difference. I used the GAIN=0 mix with a 4x-oversampled limiter pass (`alimiter limit=0.80`), video stream copied: **−14.9 LUFS, −1.8 dBTP, PASS** for v1 and v2. See mix.log. |
| Verify (step 10) | 1080x1920, 99.7 s, h264/aac. I looked at both contact sheets (contact-sheet.png, contact-sheet-v2.png). |
| Audit (step 11) | v1 **FAIL** (items 5 and 9). v2 **PASS**. Details in audit.md. |
| spec_diff.py v2 | exit 0, PASS, 2 justified deviations (card.moves, card.noUse) |
| precheck.mjs v2 | no PANEL-TIME, no OUTSIDE SAFE BOX. CARD TOO DENSE (86 words, 17.8 s still) was accepted. |
| upload_youtube.py | `{"video_id": "NPhSglsxQX4", "privacy": "private", "thumbnail": "set"}` |

## v1 to v2 (the one rebuild)

The v1 audit failed on two items, both caused by the layout fix:
- **Item 5:** the moves tile showed 2 rows, but the data tags 4 to 5 lines and marks 6 of 7 claims as narrower answers.
- **Item 9:** the narration said "Twice, he answered a narrower question."

Changes in v2:
- `card.moves` false and `card.noUse` false, both justified in spec-v2.json `deviations`. The card now shows the template's use tile, "What he did with his claims: 6 of 7 answered a narrower question.", in one row that fits (ink to y 1452).
- All 5 combined move tags are back as live pills on lines 2, 4, 5, 6 and 7.
- Narration line 4 is now "Six times, he answered a narrower question."

The re-audit passed all 10 items. Because this changes two card flags against the reference, Max should look at it. A template change that labels the moves tile ("2 of 6 shown") would be the other fix, but templates cannot be edited in a run.

## Count and style

- **6 of 7 claims played it down** (strict rule, three runs). Lines 2, 3, 4, 6 and 7 were unanimous; line 5 was 2 of 3. Line 1 ("Regretfully, I do believe...") was called **straight** in all three runs.
- Style: **"Concedes, then explains the supply chain"** in all three runs.
- Heat **1.3, Proportionate** (dims: framing 1.5, language 1.2, sourcing 1.2, fallacies 1.2, structure 1.4). No fallacies. Hottest line is line 6, at 1.8.
- Made smaller: "NVIDIA's responsibility for chips smuggled to China". This is one run's wording (readings-3, line 3). Every run's shrinks_what concerns NVIDIA's chips or responsibility.
- Narrower answers: 6 of 7 (report.use.narrower). Selective answer was tagged on lines 2, 4, 6 and 7 in all runs, and on line 5 in two runs.

## Attack-only lines counted as made smaller

None. No line attacks another side.

## Reason spot-read

Every dial reason quotes words that are in its own line. Examples: "the important thing is to realize" (line 2), "leakages" (line 5), "fully comply" and "protecting our national security" (line 6), "many companies that all have to comply" (line 7). This run has none of the cross-line or "never answers yes or no" artifacts that quick run 1 saw. The scorer still sees only two lines of context, and line 1's concession is called straight.

## Transcripts (Whisper small.en: a machine transcript, not the record)

All fixes are logged in transcript-fixes.md:
- "Mr. Wong" changed to "Mr. Huang".
- "mega speed" changed to "Megaspeed".
- **Scott's question:** the caption, the brief and the package use the **Deepgram nova-3 transcript** reading given in the pitch, "Do you believe that there's Megaspeed or someone else that chip smuggling is taking place?". This matches the public Short. Whisper heard "rather as mega speed" in two passes. **A human listen is still owed.** This resolves audit item 2 for this word only.
- **Line 3:** every Whisper pass this run heard "assemble chips from our company among other companies", and that is what the caption says. The public Short reads "from ours... From our company". The auditor counted about 6 voiced bursts, which fits the public reading, a false start. The meaning is the same either way. **A human listen is owed here too.**

## Narration and mix

- **vo-v2/lines.md** (voiced and used):
  - "Jensen Huang conceded, then explained the supply chain."
  - "Seven claims. Six played it down."
  - "Made smaller: en-vidia's responsibility for chips smuggled to China."
  - "Six times, he answered a narrower question."
  - "The language stayed calm, one point three out of five. Calm is not the same as straight."
  - "LITMUS. Litmustimes dot com."
- vo-v1 is the same except line 4, "Twice...", which failed the audit. I checked both against narration-bad.md: style comes before count (R3), the target is the speaker's own (R2), line 5 doesn't end on heat alone (R1), and the sign-off is short (R4).
- Voice: Anchorman hbl1ApCfXrFbjNowsAUZ, eleven_v4, one chained take per set.
- Starts (final s): 72.9, 76.662, 79.727, 84.495, 87.28 and 96.6 (end card at 96.5, plus 0.1). Close is 72.5 (0.5 + 69.3 + 0.2 + 2.5). Narration ends at about 99.4 of 99.7.
- Mix: mix-throughout.sh with the Straight bed (bd9a4700) and the Downplaying variant (ff94f64e), because the rating is played it down. Bed at −33 LUFS, about 19 LU under the −14.4 LUFS dialogue track.

## Billed ElevenLabs characters

**276 in total**: vo-v1 137 and vo-v2 139, from the `x-character-count` response headers in vo-v*/gen.log. That is two full six-line sets: gen_vo.py voices all six lines chained and refuses to overwrite, so the v2 fix re-voiced every line.

## Package

package.json:
- Recommended title: "Huang on chip smuggling: \"Regretfully, I do believe\" | LITMUS". Two alternates are included.
- Description line 1 is `https://litmustimes.com/`. The question and answer are quoted word for word from the spec. The description gives the finding and the tagline "LITMUS scores the language, whatever the side.", and credits "Video: U.S. Senate Committee on Banking, Housing, and Urban Affairs".
- 10 tags, 132 characters.

## Wall-clock minutes per step

| Step | Minutes |
|---|---|
| Setup (setup.sh, including the whisper build and model) | 1.5 |
| 1. Clip (download 2.5 s, RMS measuring, cut) | 0.7 |
| 2. Transcript (clip, lead-in, word level, two segment passes) | 1.0 |
| 3. Plan | 0.2 |
| 4. Score: 3 x (dial + readings), run in parallel, about 20 s each; combine; 3 verdicts | 0.7 |
| 5. Spec plus spec_diff | 0.5 |
| 6. Precheck, card overflow fix, rerun | 1.7 |
| 7. Render v1 (opening card built during the render) | 3.0 |
| 8. Narration v1 (6 ElevenLabs calls) | 0.1 |
| 9. Card prepend, mix, loudness iterations | 3.7 |
| 10. Verify and contact sheet | 0.3 |
| 11. Audit v1 (independent subagent) | 4.5 |
| v2: spec, gates, narration, render | 3.5 |
| v2: prepend, mix, limiter, verify | 1.0 |
| Re-audit v2 | 1.5 |
| 13. Upload (15 MB) | 0.1 |
| **Total, setup to private upload** | **about 24** |

## Network blocks in the new environment

- **`playwright.download.prss.microsoft.com`** (redirected from playwright.azureedge.net), during **setup.sh** (`npx playwright install --with-deps chromium`), was refused with 403 "no rule or allowlist entry allows host". Setup still exited 0. The preinstalled `/opt/pw-browsers` (chromium-1148 and ffmpeg-1010, which match playwright 1.49.1) covered it: render, precheck, stills and open_card all launched fine.
- Nothing else was blocked:
  - senate.gov ISVP and yt-dlp worked.
  - The whisper.cpp clone and the Hugging Face model download worked.
  - npm worked.
  - api.elevenlabs.io worked through its network secret.
  - oauth2.googleapis.com worked through its network secret, as did the googleapis.com upload.
  - The auditor reached banking.senate.gov.
- At session start, several unrelated MCP plugin servers (apify, asana, notion, slack and others) were refused with 403 by the proxy. None is used by this pipeline.

## Deviations and what I could not do

- **Card flags changed against the reference** in v2 (card.moves and card.noUse), justified in the spec and passed by spec_diff. Max should rule on whether this is the standing fix for answers with more than 2 tagged moves.
- **Loudness:** the prompt's GAIN=−0.5 re-mix took integrated loudness below −15. I used an oversampled limiter pass on the GAIN=0 mix instead (mix.log). mix-throughout.sh may want a true-peak-aware final limiter so that GAIN alone can land both limits.
- **Scoring passes ran in parallel**, not one after another. They are independent runs against the same local meter.
- **Human listens owed:** Scott's "that there's Megaspeed" (Deepgram reading, by instruction) and line 3's "from our company" versus "from ours... from our company".
- **Precheck "CARD TOO DENSE"** is still flagged (accepted by the rules).
- **Auditor notes, not failures:**
  - Heat 1.3 is the holistic verdict; the line mean is 1.5. The card doesn't say which.
  - "Made smaller" is one run's wording applied to the whole answer.
  - The window ends mid-answer, as the public Short's does.
  - Scott's caption reaches 1 px past the safe box at x 889.
- **Processes:** I stopped the local meter and checked that it was gone. Both renders finished on their own. Nothing I started is still running.
- **Not committed:** clip, source and intermediate mp4s; .dev.vars. No PR and no issue: no pitch issue number was given.
