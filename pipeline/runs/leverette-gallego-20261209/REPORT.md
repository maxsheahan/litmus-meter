# Producer run leverette-gallego-20261209: REPORT (second slot, 2026-12-09)

- **Mode:** FULL. **Pitch:** maxsheahan/litmus-meter#7 (slot 2). **Private video: `hEd1TkUVWXc`** (https://youtube.com/shorts/hEd1TkUVWXc), privacy `private`, thumbnail = opening card (set). No other video was touched.
- **Format:** pitched as `pivot` (pivot_s = hearing 4157 s). **The meter did not read a pivot:** it read the answer as mostly straight (below). The Short is a standard kind-A exchange Short. The freeze on the turn that the vault's formats file describes for the pivot was **not built**: the template has no freeze and a run may not edit the template.
- **Source:** U.S. Senate ISVP, https://www.senate.gov/isvp/?comm=energy&type=arch&filename=energy120926 (format 712, 1280x720). U.S. government footage. Pulled `*4010-4185`, then cut to clip.mp4 = about hearing 4035.95 to 4162.6 s. Footage shown: clip 1.00 to 125.07 (about hearing 4036.95 to 4161.0), 124.07 s, no internal cut.
- **Exchange:** Sen. Ruben Gallego (D-Ariz.) to Mitchell Leverette, Eastern States State Director, Bureau of Land Management, on S. 157 (the CONTAINER Act), Senate Committee on Energy and Natural Resources, 2026-12-09.

## The reading (three runs, strict rule, $0)
- **11 claims. 1 played it down, 0 played it up, 10 straight.** Heat **1.1 Proportionate** (verdict runs 1.1 / 1.1 / 1.2). Style: **"Admits uncertainty, promises to follow up"**.
- The one line counted as made smaller: "In answering your question, this bill will allow temporary containers to go on BLM lands that are adjacent to the borders without special use permits." (asked about tribal land, answered about BLM land; Selective answer). It rests on **2 of 3 runs** (`unanimous_smaller` 0).
- "Made smaller: the concern that the bill reaches tribal land" is the Producer's wording of `shrinks_what` ("concern the bill lets structures onto tribal land"); there is no label-key tooling in the cloud.
- **Attack-only lines counted as made smaller:** none.
- **Obvious reading vs the meter (scout-bad B1):** the pitch called the last line ("We support the intent of this bill because we support border security.") a pivot. All three runs scored it straight, 1.3, the hottest line. Max should judge whether this Short shows what LITMUS is for or shows a miss: a viewer may see a dodge where the card says 10 of 11 straight.

## Cut points (5 ms RMS on clip.mp4)
- In: clip 1.00, inside silence 0.70 to 1.20 (-49 to -70 dB); Gallego's "So" starts 1.22.
- Out: clip 125.07. "security" decays by 125.00; the gap is only about 100 ms (125.03 to 125.13, -50 to -61 dB); Gallego's "Mr." starts about 125.15. Fade-out 0.04 s. The auditor's Whisper on the tail hears no "Mr.".

## Gates
| Gate | Result |
|---|---|
| spec_diff v1, v2 | exit 0, no deviations |
| precheck v1, v2 | exit 1, only "CARD TOO DENSE" (88 words, 17.8 s still; accepted by the prompt). No OUTSIDE SAFE BOX, no PANEL-TIME |
| precheck-worst v1, v2 | exit 0 |
| open_card | exit 0, all text inside the safe box |
| social_text | exit 0 |
| Final file | 1080x1920, 155.77 s (under 180), **-14.92 LUFS, -1.83 dBTP**, 22.5 MB (under 50 MB) |
| end_tail.py | `{"verdict": "PASS", "last_line_end_s": 154.255, "file_end_s": 155.767, "tail_s": 1.512, "tail_music_rms_dbfs": -18.4, "problems": []}` |
| Audit v1 (independent) | **FAIL**: item 2 (three caption word disagreements not logged, one of them not the majority reading) and one untrue sentence in the description ("the whole exchange, uncut") |
| Audit v2 (independent) | **PASS**, no FAIL (`audit-v2.md`) |

Rebuilds: 1 of the 2 allowed (v2). v2 changed one asker caption ("So since" to "And since you have a lot of questions"), logged three more rows in transcript-fixes.md, fixed the description sentence, and ended the card and title quote with an ellipsis because the spoken sentence goes on. No scored line changed; nothing was re-scored.

## Timeline and mix (final.mp4)
- Opening card 0 to 2.5 s. Footage audio starts 3.0. Close 127.27. End card 151.27. File end 155.77.
- The render ends 3.2 s after the end card; line 6 runs 2.88 s, so the end card was **held 1.3 s longer** (last frame frozen) to give the music tail: tail 1.51 s, PASS.
- Narration starts 127.67 / 132.08 / 136.65 / 140.98 / 143.68 / 151.37 (vo-v1, one take each).
- mix-throughout.sh, Straight bed bd9a4700, **Downplaying variant ff94f64e** at the card (the card's larger side: 1 down, 0 up; with 10 of 11 straight the Straight variant would also be defensible), BED=-32.
- True peak after the mix was -1.0 dBTP. The prompt's limiter pass alone gave -15.12 LUFS (out of range), so the final uses `volume=0.3dB` before `alimiter=limit=0.78` at 192 kHz, video copied: -14.92 LUFS, -1.83 dBTP. GAIN was not stepped down.

## Billed ElevenLabs characters: **146** (guard 1,500)
30 + 23 + 26 + 17 + 38 + 12. The six wavs and mp3s are committed in `vo-v1/` so a re-cut costs nothing.

## A human should listen to (nobody has; the Producer and the auditor cannot hear)
1. Final 60.1 (clip 58.1): a 0.45 s sound before "I am not sure about that"; three Whisper passes hear "I will.", three hear nothing. Not shown, not scored.
2. Final 87.3 (clip 85.3): "So since you... and since you have a lot of questions" (false start left out; shown "And since").
3. Final 92.0 (clip 90.0): "be held, passed?" ("held past" / "held pass" / "held passed").
4. Final 35.0 (clip 33.0): "Specifically to tribal land" (the Senate captions add "I'm ... speaking"; no Whisper pass hears "speaking").
5. Final 52.2 (clip 50.2): "do you believe in the tribal consultation would be needed".
6. Final 97.6 (clip 95.6): "OK, you support the intent of the bill, but you actually don't know..." (crosstalk).
7. Narration line 2 in the mix: Whisper hears "plated down" for "played it down" (as on the Banks Short).

## Notes
- The Senate captions differ from the unanimous Whisper reading in a few scored lines ("SPONSOR" for "sponsors", "WILL BE REQUIRED" for "is going to be required", "ASK THE QUESTION" for "ask that question"). Captions follow Whisper.
- The scoring brief quotes two asker lines in an earlier reading ("I'm specifically to tribal land", "So since you have", "You support ... but you don't know"). Asker words are not scored; nothing was re-scored.
- The short title "CONTAINER Act" is not on the committee's hearing page (it gives the long title of S. 157); it comes from the ranking member's and the witnesses' spoken testimony in the same hearing (Senate captions).
- Leverette is a career official (nearly 40 years at BLM by his own statement), speaking for the Department. The card and title call him "BLM official".
- Title option 3 paraphrases "So we still have some questions as well." as "We still have some questions"; not recommended, not used.

## Could not do / environment
- `bash pipeline/setup.sh`: `npx playwright install --with-deps chromium` was refused by the proxy (403, "no rule or allowlist entry allows host playwright.download.prss.microsoft.com", URL playwright.azureedge.net). The render used the Chromium build 1148 already in the box (`PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`), the build Playwright 1.49.1 expects. Nothing was done to get around the refusal.
- Scout: every TV network host was refused by the proxy (listed in the pitch, issue #7), so only Senate archives could be tested. gizmodo.com did not resolve for a news read.
- No first-slot pitch issue existed for today at scouting time.

## Wall-clock (Pacific, approx.)
08:05 start; setup and scouting to 08:40; pitch #7; clip, transcripts, three scoring runs to 08:55; spec, gates, render v1 (5.6 min), narration, mix to 09:10; audit v1 (11 min); v2 fixes and render (5.6 min); audit v2 (5 min); upload.
