# carter-funding-v2-20261209: REPORT

- **Private video: `BdVZM_r7tZE`** (https://youtube.com/shorts/BdVZM_r7tZE). Read back from the YouTube API: `privacyStatus: private`. Thumbnail = opening card. No cross-posting.
- Template **template-meter65.html** (yosemite branch), render23 with the range fix (707aee6) and crf 14 (3639d6e). 1080x1920, 95.47 s, -14.6 LUFS, -2.40 dBTP, 27.5 MB.
- Narration: the committed vo-v1 wavs, **no ElevenLabs spend**. Starts 67.4 70.82 75.4 78.16 82.74 91.1.
- Reading: 6 claims, all straight; heat 1.1 Proportionate; **ducked 6 of 6** (D1 duck reading with line ids).

## Gates
| Gate | Result |
|---|---|
| spec_diff | exit 0 (every deviation listed with its reason) |
| check_short --stills (template-meter65) | **STILLS PASS** |
| precheck | only CARD TOO DENSE (accepted) and CALM/HOT "clipped" for 0.5 s during the dashboard fade-in (frames look whole; stills item 17 passes) |
| end_tail | PASS, tail 1.53 s, music -18.9 dBFS |
| check_short full (`full-check/check-final.md`) | 1 FAIL, 5 NOT-MEASURED. **FAIL item 28**: one repeated footage frame at 10.20-10.30 s, on NBC's static full-screen "Joint statement" graphic; the source steps there are 0.204-0.214 (compression noise on a still image), just over the checker's 0.2 near-still exemption. Not visible. NOT-MEASURED: no social file, no RULINGS.md, no narration-only stem (items 1 part, 22, 31, 37, 39). |
| Independent audit (`audit-v2.md`, on the build before the in-point and card-wording fixes) | no FAIL; Carter's title and party confirmed on house.gov; captions word for word with NBC's own captions |

## Changes from the earlier v2 spec
Report card pages had no `at` (blank card); header showed "(D-LA.)"; voice.end ran into O'Donnell's next question (now 65.3); in-point 0.30 -> 0.40 (two frames of NBC's previous shot); clip conformed 29.97 -> 30 fps; duck chips and counts merged; captions 5/6 split into cont chunks; one call pair per answer on screen (v64/v65 stack every claim's chips); card rows one line each; hold 24, end card for a 1.5 s music tail.
