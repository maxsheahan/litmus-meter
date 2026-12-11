# trump-huang-limits-20261211: REPORT

**Mode: FULL. Result: UPLOADED UNLISTED.** Video id `_yIP2axkGVg` (https://youtube.com/shorts/_yIP2axkGVg), privacy unlisted (upload.json). Nothing was made public and nothing was cross-posted.

- **Paper tie:** the LEAD of 2026-12-11, "Nvidia chief Jensen Huang tells the House Intelligence Committee behind closed doors that he showed poor judgment on security, and lawmakers of both parties say they are not satisfied". The testimony was classified and not filmed; this is the filmed exchange about it from the same day.
- **Pitch:** issue #19, `pitch (paper): Donald Trump on the limits of his support for Jensen Huang (2026-12-10)`. Format `pivot`.
- **Exchange:** a reporter on the South Lawn (off camera, not named by NBC) asks President Donald Trump "Are there limits to your support of Jensen Huang? Will you be speaking with lawmakers on that?", Dec. 10, 2026.
- **Source:** NBC News' own page and player, Meet the Press NOW, Dec. 10, 2026 (`https://www.nbcnews.com/meet-the-press/video/trump-says-there-are-always-limits-to-his-support-for-jensen-huang-275059781897`), network footage owned by NBC News. Window: segment 116.9 to 152.9 s (clip.mp4, re-timed from 29.97 to 30 fps with ffmpeg `framerate`); footage shown clip 0.50 to 35.95. It is NBC's cut of a longer gaggle; LITMUS made no cut inside it. source_check.py: `"ok": true`.
- **Dashboard:** template-meter66.html, render23.mjs, duck reading, check_short gates. Current-dashboard gate: pass.
- **File:** final.mp4 (v2), 1080x1920, 71.5 s, 11.5 MB, -14.5 LUFS, -2.3 dBTP, md5 75cca4bf0c49b740b6f4de4210dafbd5.

## Reading
- **8 claims: 3 played it down, 1 played it up, 4 straight** (calls-3run.json, strict rule; 2 of the 3 played-down calls unanimous across the three runs). The one spoken sentence "There are always limits, certainly, but I'd like to see him get back..." was scored as two claims split at "but" (the pivot format); both read straight.
- **Heat 1.8, Grounded** (verdict runs 1.8, 1.8, 2.1). Style: "Concedes briefly, then pivots to chips". Hottest line 3.0: "nothing more important in terms of our country right now than a very simple, although actually very complex, chip."
- Made smaller: the concerns about Jensen Huang behind the question. Made bigger: the importance of the chip to the country.
- Moves: Selective answer x3, Raising the stakes x1 (the dial file build_spec.py reads; a majority of the three runs tags four lines Selective answer).
- **Duck reading: 6 of 8 claims ducked.** He answered the first part ("There are always limits"); limits-3 ducks the second part ("Will you be speaking with lawmakers on that?", changes the subject) and the duck carries to limits-4 through limits-8. None voided. The first duck run returned nothing because the plan had no line ids; it was rerun on video-plan-ids.json.
- Attack-only lines counted as made smaller: none.
- Scoring ran through `claude -p` (signed in), $0.

## Gates
| Gate | Result |
|---|---|
| Source gate (source_check.py) | exit 0, ok |
| spec_diff (spec-v2.json) | exit 0, 20 justified |
| add_marks.py | exit 0, 14 of 89 answer words underlined (16%) |
| check_short --stills | run 1 FAIL (items 5, 9, 25: one underline 0.16 s early, no call_at on unmarked claims, last call up 0.1 s); run 2 FAIL (items 14, 17: card pages turned under 0.9 s after their narration line); run 3 STILLS PASS. v2: one FAIL (item 19, two-line header 5 px over the footage), fixed with a shorter second part, then STILLS PASS, 0 FAIL |
| precheck.mjs | exit 1 on accepted findings only: overlaps at one sample (35.25 s) inside the footage-to-card cross-fade, and CARD TOO DENSE. No PANEL-TIME, no OUTSIDE SAFE BOX |
| precheck-worst.mjs | crashed on template-meter66 (the tool predates the v63+ card). Not a pass. check_short item 17 measured the layout and passed |
| open_card.mjs | exit 0, all text inside the safe box |
| Gates check 7b (`check_short --gates`) | not run as a separate step; the full check on the final file covers the same items |
| check_short full, build 1 (mix-throughout.sh) | without stems: 0 FAIL, 9 NOT-MEASURED. With stems, PACKAGE.md and SOCIAL.md: **FAIL items 31 and 37** (card music 6 to 11 LU under the speech per page, swelling 11 to 20 LU between narration lines). Rebuild 1, audio only: mix2.py |
| Audit v1 (audit-v1.md) | FAIL items 5 and 2: the duck label sat under a header showing only the first question; two caption spots unresolved. Rebuild 2 (v2): both parts of the question in the header; both false starts left out of the captions the same way (third model, large-v3-turbo); description reworded |
| check_short full, v2 (full-check/check-final.md) | **0 FAIL**, 1 NOT-MEASURED (item 39, no RULINGS.md in the cloud): INCOMPLETE, exit 3 |
| end_tail.py | **PASS**, tail 1.503 s, music -32.2 dBFS in the tail |
| Loudness | -14.5 LUFS, -2.3 dBTP |
| social_text.py | exit 0 |
| **Audit v2 (audit-v2.md)** | **11 PASS, 0 FAIL, 0 CANNOT-VERIFY** |
| Upload | unlisted, `_yIP2axkGVg`, thumbnail set |

Two rebuilds were used (the limit).

## Mix
mix2.py replaces mix-throughout.sh's card section for this run (the tool itself is unchanged): the footage section is the same (voice plus Straight bed); on the card each narration take is set to -17 LUFS, the Downplaying variant runs steady about 19 LU under the narrator with no ducking, rises 5 dB after the last line and fades over the last 0.8 s. mix-throughout.sh as written fails check_short items 31 and 37 once stems are supplied; earlier runs did not supply stems, so the items read NOT-MEASURED there. This is worth a fix in the tool.

## Narration
vo-v1, six lines, ElevenLabs, one take each. **Billed characters: 171.** Starts in final.mp4: 37.95 42.05 47.15 55.65 59.65 67.15.

## What I could not do, and open notes
- **Nobody listened to the audio.** Captions are machine readings. Two false starts are left out of the captions (a repeated "It's not" before "it's the genius", and "that's" before "there's nothing"); small.en and NBC's captions hear them, medium.en and large-v3-turbo do not. Listen at file 22.2 to 24.0 s and 25.9 to 27.3 s. Line 6 was scored with "It's not," in the sentence; the caption leaves it out.
- **The asker is not named.** NBC does not name the reporter; the label is "Reporter / White House press".
- **Header wording:** the on-screen header's second part is shortened to "Will you talk to lawmakers on that?" so the two-line header clears the footage; the reporter's exact words are in the captions.
- "Faulty reasoning: None named" is the verdict's list; the three dial runs each tag the hottest line "Unsupported superlative".
- The duck label does not say on screen which part was ducked; the description and social text do.
- NBC's lower third, bug and "THE WHITE HOUSE / EARLIER TODAY" tag are burned into the footage.
- Hosts that refused this box during scouting (their own 403, not worked around): cnbc.com, thehill.com, washingtontimes.com. None was needed for the source.
- final.mp4 is under 50 MB.
