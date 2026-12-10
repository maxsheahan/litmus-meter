# leverette-gallego-v2-20261209: REPORT

- **Private video: `PcjmJndBwWc`** (https://youtube.com/shorts/PcjmJndBwWc). Read back from the YouTube API: `privacyStatus: private`. Thumbnail = opening card. No cross-posting.
- Template **template-meter65.html** (yosemite branch). 1080x1920, 156.7 s, -15.0 LUFS, -2.60 dBTP, 30.9 MB.
- Narration: the committed vo-v1 wavs, **no ElevenLabs spend**. Starts 126.57 130.83 136.37 140.55 144.17 152.27.
- Reading: 11 claims, 1 played down, 10 straight; heat 1.1; **ducked 7 of 11**.

## Gates
| Gate | Result |
|---|---|
| spec_diff | exit 0 |
| check_short --stills (template-meter65) | **STILLS PASS** |
| end_tail | PASS, tail 1.58 s |
| check_short full (`full-check/check-final.md`) | **0 FAIL**, 6 NOT-MEASURED (no social file, no RULINGS.md, no narration-only stem, two badge words Whisper did not hear at their landing time) |
| Independent audit (`audit-v2.md`, on the build before the fixes below) | FAILs it found are fixed here: "undefined" under Selective answer (move def added), loudness (-15.13 -> -15.0), "Played down" chip held under Gallego's follow-ups (each follow-up is now a question clip) |

## Changes from the earlier v2 spec
Name line "Interior Department" (was "Nat'l Congress of American Indians"); voice.end 128.0 -> 125.07 (ran into Gallego's next question); card pages given `at`; two-column line-by-line page (template v65); Gallego's five follow-ups are question clips with short headers; mix: Gallego's loud follow-ups leveled 2.5-4 dB so the bed sits 17-22 LU under every speaker; hold 26 s so each card page holds 0.9 s after its narration line.
