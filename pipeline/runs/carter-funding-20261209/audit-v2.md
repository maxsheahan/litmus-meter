# Audit v2: Carter Short (final.mp4, 1080x1920, 96.67 s)

Independent audit, 2026-12-09. No file changed except this report. No upload, push or paid API. Names taken from text only (chyrons, NBC captions), never from faces.

## 1. Calls, counts, report vs the three runs: PASS (one note)

- spec-v2.json Carter lines vs calls-3run.json, line by line: text identical on all 7; calls straight / noclaim / straight x5 in both; heat 1.3, 1.1, 1.1, 1.3, 1.3, 1.5, 1.5 equals the 3-run medians. Counts: 6 claims, 0 smaller, 0 bigger, 1 noclaim ("The parts are moving.").
- Report: style "Defers commitment until final text" (all 3 verdict runs), heat 1.1 Proportionate (runs 1.1/1.1/1.1), dims 1.2 / 1.1 / 1 / 1 / 1.1 = verdict.json. (verdict3-3 has structure 1.2; verdict.json carries 1.1, the 2-of-3 value.)
- Scored text: all 7 Carter caption strings in spec-v2.json are present verbatim in dial-1..3, readings-1..3, video-dial, video-readings and video-plan.json. "but also understand" appears in none of them; it survives only in runs-v1/. File times 16:51 (after card.json 16:50) confirm these are new runs. The lines were scored as shown.
- NOTE, not a fail: v2 run 3 (dial-3.json) called line 4 ("We know that even as we speak...") "downplaying" with move "selective_answer" / device "Selective answer". Runs 1 and 2 say straight, and all three readings say shrinks=false, so the strict rule in combine3.py gives straight (runs_agree 0). calls-3run.json still records move "selective_answer" for that line because combine3 takes the first non-null move from any run, while the spec (built from run 1) has tag null and report.moves []. The on-card result is the majority result, but v1's runs had no such dissent and this one is new. spec-v2 target.source says "in all three runs": true under the strict rule, not true of the raw dial in run 3.

## 2. Caption words and speakers vs audio: PASS (caption 11 is audibly marginal)

- My own Whisper small.en pass on clip.mp4 (16 kHz mono), diffed word by word against the 12 captions over clip 0.30-65.30: the only difference in the whole window is the caption 11 "I" (my full-clip pass printed "but also understand"). Every other word matches (ignoring punctuation and "top line"/"top-line").
- Caption 11, my five excerpt passes: windows starting 50.5 and 51.0 hear "but I also understand"; windows starting 49, 53, 54.5 hear "but also understand". So 2 of 6 of my passes hear the "I". NBC's own captions (subs.en.vtt) read "BUT I ALSO UNDERSTAND". The "I" is a reduced syllable; the fix follows NBC's captions and v1's 7 of 8, and my passes do not contradict it firmly enough to fail it. Caption 11 in spec-v2, video-plan, base-spec, package.json all read "but I also understand", and the rendered frames (56 s, 59 s) show it.
- NBC captions agree with all 12 captions word for word otherwise.
- Speakers: NBC caption speaker changes (">>") fall at "HERE IS WHAT", "WELL, AND THAT'S" and "LET ME ASK", the same split as captions 1-5 (O'Donnell) and 6-12 (Carter). Frames show label KELLY O'DONNELL at 5/12/20/30 s and TROY CARTER from 38 s. No cross-labelled line.

## 3. Caption lock: PASS

- Cross-correlation of clip audio against final audio at clip 5, 30, 50, 60 s: offset 2.71 s every time (r 0.95), no drift.
- Frames either side of a switch: 8.30 old / 8.50 new (spec 5.70 + 2.70 = 8.40; speech onset 8.45); 36.50 question / 36.70 "Well, and that's because" (onset 36.61); 39.65 / 39.85 "The parts are moving." (spec 39.75; onset ~39.78); 53.80 / 54.00 caption 11 (spec 53.90; onset ~53.93); 60.80 / 61.00 "wisdom dictates" (spec 60.90; onset ~61.03).
- Worst case caption leads speech by about 0.13 s (last line). None late.

## 4. Cut points: PASS

- In: clip 0.18-0.42 is -41 to -50 dB, "Here" onset 0.44-0.48; cut at 0.30 is in the gap. Whisper on final 0-6 s: "Here is what two of your house colleagues have said." No "govern".
- Out: clip 64.78-65.76 is -40 to -47 dB; "Let" onset 65.78-65.84; cut at 65.30 is mid-gap. Whisper on final 64-70 s: "in front of us ready to vote and then we can make a proper analysis." Full-file pass goes from "analysis." straight to "Troy Carter deferred". No "Let me ask".

## 5. Card fields and scope: PASS

| Field | On screen | Source | Result |
|---|---|---|---|
| Opening quote | "Everything is still a moving part." | caption 6, clip 33.9-36.6, inside the window; a fragment of "Well, and that's because everything is still a moving part." | OK |
| Opening attribution | Rep. Troy Carter (D-La.) · Meet the Press NOW, Dec. 8 | NBC chyron "REP. TROY CARTER (D-LA)" | OK |
| Turn line | "Asked for a hard position if the funding bill keeps paying for the Iran war." | "Are you in a place where you have a hard position on this? ... whether you would include a yes vote if there was ongoing funding for the Iran war." | OK: conditional kept; now agrees with the ASKED line. v1 overclaim fixed. |
| Asked | Do you have a hard position on a yes vote if the bill keeps funding the Iran war? | same question | OK |
| Style | Defers commitment until final text | verdict.json, 3 of 3 runs | OK |
| Count | 0 of 6 played up or down: straight | calls-3run.json | OK (see item 1 note) |
| Heat | 1.1 Proportionate | verdict.json | OK |
| Dims | 1.2 / 1.1 / 1 / 1 / 1.1 | verdict.json | OK |
| Faulty reasoning | None named | fallacies [] | OK |
| Leaned on | 6 Reasoning, 0 Trust, 0 Emotion | appeal logos on all 6 claims in all 3 runs | OK |
| End card | "Video and audio: NBC News, Meet the Press NOW, December 8, 2026. Scored by the LITMUS meter on December 9." | scored_at 2026-12-09 | OK |

No overclaim found. open.png frame at 1 s shows the new turn line.

## 6. Loudness: PASS

ebur128: I = -14.5 LUFS, true peak -1.7 dBFS, LRA 4.1 LU.

## 7. Overflow / overlap: PASS

Looked at frames at 1, 5, 12, 20, 30, 38, 45, 50, 56, 59, 63, 67, 71, 76, 80, 86, 91, 94 s (540 px wide, tiled 3 up). No text overlaps another item; nothing is cut at an edge; longest captions (3 lines) clear the meter panel; the ASKED line wraps to 2 lines clear of the LITMUS mark; report card tiles and the end card sit inside the frame. Not a fail, for the record: gate-precheck-v2.txt prints "CARD TOO DENSE: 63 words needs ~18.0s, holds still 17.8s" (0.2 s short; the gate treats it as not judged).

## 7b. End-card music tail: PASS

end_tail.py: PASS, last line ends 95.139, file ends 96.667, tail 1.528 s, tail music -19.1 dBFS. My RMS (100 ms steps): 95.2-96.3 s sits at -15 to -27 dB (music audible after the last word), then -34, -45, -74 over the last 0.3 s (fade). No dead silence before the fade. Audio stream is 96.618 s against 96.667 s video (49 ms).

## 8. Names, titles, party labels: PASS

- Carter: on screen "Troy Carter", "Rep. Troy Carter (D-La.)"; NBC chyrons in the footage read "REP. TROY CARTER (D-LA)" and "(D) LOUISIANA | CHAIR-ELECT, CONGRESSIONAL BLACK CAUCUS", which also supports package.json's "chair-elect of the Congressional Black Caucus". Consistent with the House listing given in the brief (Carter, Troy, Louisiana 2nd, D); I did not re-fetch house.gov.
- Kelly O'Donnell: host-source-nbc-captions.txt opens "WELCOME TO MEET THE PRESS NOW. I'M KELLY O'DONNELL IN WASHINGTON". That supports the name and spelling by text. Limits: the file's provenance is the builder's statement (I did not download it), and it names the episode's anchor, with the interview segment opening "JOINING ME NOW" in the same anchor voice track per NBC's captions. v1's CANNOT-VERIFY is resolved to that extent.
- Khanna / Ansari: NBC's on-screen graphic at final 12 s reads "JOINT STATEMENT ON FUNDING BILL ... Rep. Ro Khanna (D-CA) & Rep. Yassamin Ansari (D-AZ)". package.json: "Rep. Ro Khanna (D-Calif.) and Rep. Yassamin Ansari (D-Ariz.)", "joint statement". Spellings match.
- Spellings in package.json and on screen: O'Donnell, Khanna, Yassamin Ansari, Carter all correct.

## 9. Narration and package: PASS (one note)

- Whisper on the six wavs: "Troy Carter deferred a commitment until the final text." / "Six claims, none played it up or down." / "Nothing made smaller, nothing made bigger." / "The meter tagged no move. All six were plain statements." / "The language stayed cool. 1.1 out of 5. Straight is not the same as answered." / "Litmus. LitmusTimes.com." Words equal lines.md.
- Facts vs spec-v2.json: style, 6 claims, shrank/grew null on all, report.moves [] and every tag null, use "plain" x6, heat 1.1. All supported by the spec.
- NOTE: "The meter tagged no move" is true of the combined result and of runs 1 and 2; run 3 tagged "Selective answer" on line 4 (item 1). lines.md's comment "none in any of the three runs" was written for v1 and is no longer literally true of the raw v2 runs. Max may want to know before publishing; the majority result is unchanged.
- No narration over footage: footage speech ends about final 68.0; first narration word at 68.4-68.8. Whisper finds no narration words before "analysis."
- package.json: the question quote equals captions 1-5 joined, and the answer quote equals captions 6-12 joined, character for character. "It has to end." is in NBC's captions earlier in the interview. Title quote is caption 6's fragment; "six claims, none played up or down", "1.1 out of 5", social_text "0 of 6 ... 1.1 of 5" match the spec. Date and programme match.

AUDIT: PASS
