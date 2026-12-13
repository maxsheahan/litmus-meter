Audited file: /Users/maxsheahan/litmus-shorts-work/weekly-long-2026-12-07/build/render-v2/weekly-long-v2.mp4 (md5 355e5645c091a51d5c1229c123ea0190)

Auditor: independent, local tools only ($0), 2026-12-07 evening. Read the full check (build/check-v2/check-weekly-long-v2.md) and did not redo it. Known failures NOT re-raised: item 1 Zandi source flash 152.37-152.57 and the 2-frame sync reading, item 28 single held frames, item 33 close fade 572.4-572.8. Times below are output-clock seconds. Method: stills at about 45 points (1920 wide and a 640 px downscale), whisper-cli (large-v3-turbo) on every narration take, on every clip out point (3.2 s window ending at the cut), the Johnson internal join, the Banks follow-up, the lawn answer and the Mullin tape; spec-lf4f.json, RULINGS.md, vo-v3/lines.md, EXCHANGE/FACTS, PACKAGE-long-v3.md.

## Judgment items

| # | Item | Result | Evidence |
|---|---|---|---|
| 1 | Whole thought at every in/out, no clipped word (excluding the known flash/sync) | PASS | Out points, last words heard: 68.27 "sell it"; 145.71 "was a professional agitator"; 153.48 "I can't comment on that. Really?"; 164.50 "office is appropriate"; 179.72 "...cannot comment on an active investigation"; 186.79 "who shoot unarmed citizens"; 216.87 "...did not"; 223.27 "Ms. Good's case is still under investigation"; 321.70 "and even free speech"; 357.53 "a secret agreement with China"; 412.73 "we want to build that site there"; 425.27 "I don't think it's the way we describe it"; 528.70 "you'll get some very good stories"; 572.4 "issued a CDL illegally". Johnson internal join (source 102.51 to 129.29, video about 299.6-300.0): "...shepherded this tree all across the country. And I want to tell you that this is the largest crowd we've had since I've been involved" reads whole; the picture cuts about 0.2 s before the caption changes, no clipped word. |
| 2 | Questions on screen match the tape | PASS | Banks 407-416 heard: "Not a secret agreement, but what you're calling a non-public agreement with the Chinese Communist Party? That's how you assess it?" equals the quoted header "That's how you assess it?". Sanders header "Was Ms. Good a 'professional agitator'?" quoted words are his. Mullin header "Are they all immigrants?" in quotes: reporter said "are they all immigrants or are they any of them"; the quoted words are a contiguous run. Lawn header "Can you give us an update on Russia and Ukraine?" is unquoted and fair. |
| 3 | Pairing | N/A | Five separate exchanges. |
| 4-6 | Onsets, notes after words, underlines | PASS (check) | Check items 4-6 PASS. Spot read: Johnson "gives the booing a motive: don't really believe" is up by 285 s, words at 276.98-280.04, so after; "the most powerful" note present by 285, line at 265.66-271. |
| 7 | Chip rows | PASS | Stills at 170, 200, 262, 300, 395, 412, 490, 515: chips stack beside the caption, none covers another, none over a face. |
| 8 | Calls with their man | PASS | Check item 8 PASS; stills: UP with Trump/Johnson, DOWN with Huang, DUCKED boxes with Zandi, Trump (lawn), Mullin. |
| 9, 10 | Needle, heat bars | PASS | Check PASS; stills show the needle inside the call arc at 285, 300, 412, 425. |
| 11 | Live heat equals card heat | UNSETTLED (video not at fault) | Check could not read card heat (NOT-MEASURED). The long-form has no per-answer card; the ledger carries no heat figures, so nothing to disagree with. |
| 12 | Narration true to tape and sourced | PASS | All 13 takes heard from the video equal vo-v3/lines.md (13 from vo-v2; 01,03,05,07,09 from vo-v1) word for word; only TTS variants ("Zandy", "Litmusstimes"). Claims against sources: Zandi "Justice Department civil rights official" (FACTS: chief of staff, DOJ Civil Rights Division); "over fifty officers and guards prosecuted" (EXCHANGE line 21); Johnson protest "against the war in Iran, which he never mentioned" (3-johnson/EXCHANGE.md l.29); apology line (l.55); Trump No. 1 "seven words" / "sixty" (1-trump-lawn/EXCHANGE.md l.91). Whisper hears only "Well, not much of an update" (6 words) in the video; the caption reads "Yeah. Well, not much of an update." (7). See N3. |
| 13 | Spoken numbers equal the screen | PASS | "6,000 jobs lost" on the verdict slate (68-85 s); "over 50" caption at 200 s; ledger "7 words on Ukraine, 60 on the lawn" equals narration; Mullin 5,188 on caption. |
| 14 | Narration on its page, holds | PASS (check) | Check item 14 PASS (holds 0.9 s or more). |
| 15 | Ledger shows only what the video shows | PASS | Names, calls, tells match: Trump "Best ever,"; Zandi "Not actually aware" (note at 170); Johnson "Don't really believe" in the Christmas spirit; Huang "Non-public," not secret ("It wasn't a secret, it was a non-public agreement"); Trump 1 "7 words on Ukraine, 60 on the lawn". Thumbnails carry no overlays. Calls equal the verdict slates (up, duck, up, down, duck). |
| 16 | Style lines plain, not disprovable | PASS | "Calls it non-public", "Talks lawn", "Gives the booing a motive" all rest on his own words. |
| 17, 18 | Layout, text size | PASS (check) | Check PASS; at 640 px wide the dashboard rows (gauge, call box, heat, leaned on) and notes are legible (stills 300.4 and 392); the speaker name line is the smallest text, borderline but readable. |
| 19 | Header off the footage | PASS | Header sits on its own tab, never on a face (Trump 40, Sanders 105, Banks 358, Huang 385). |
| 20, 31, 36, 37 | Audio levels | PASS (20, 36, 37); 31 NOT-MEASURED by the check | Check: -14.5 LUFS, -5.2 dBTP, bed 19-20 LU under speech. Item 31: the check's rows show 19.4 LU for every page it listed; the flag is a missing page, not a level. Not re-measured here. |
| 21 | Thumbnail claims | PASS | thumb-long-A-v1: "Asked about Ukraine. Talks lawn." plus "Ducked the question"; both are on screen at 523-529 s. |
| 22 | Package lints (long-form: chapters allowed) | FAIL | See the chapter row and N1. No em dashes or banned words found in PACKAGE-long-v3.md. |
| 24 | Graphics self-explanatory at 640 px | PASS | Gauge, "2 of 7 PLAYED IT UP", heat bar with CALM/HOT, "Leaned on" all readable; "N of M" is not explained in words but follows the narrator's "played it up". Soft note only. |
| 25, 26 | Read time, no shifting | PASS (check) | Check PASS. |
| 27 | Captions clean verbatim | PASS | Huang "It wasn't a secret, it was a non-public agreement" and "I don't think it's the way we describe it" match the tape; lawn "Yeah. Well, not much of an update." (turbo does not pick up "Yeah"; unsettled, see N3); reporter's "elusive" in the lawn caption vs whisper "a loser" (turbo unreliable there; caption follows the Factba.se text; not settled). |
| 32, 47 | Factual claims sourced; headers add no fact | PASS | Parties: Sanders I-Vt., Banks R-Ind., Johnson R-La. all in spec.sources. Note "Brand: Scotts" (lawn, 475 s): Trump says "Scotts"; rests on the transcript only. Mullin card equals FACTS.md (no party, no place). Reporter line "Associated Press" sourced (FACTS: "Rebecca from the Associated Press"). |
| 42 | Plain words, no initials | FAIL | Ledger row 4, 540-572 s (stills at 545, 549, 552): "MATTHEW ZANDI / EEOC nominee". EEOC is an agency initialism; Max's 2026-12-07 ~10:20 ruling ("BLS this morning is too opaque") and the narration and name line ("job-discrimination agency") say it in plain words. The checker passes it because EEOC is on its 25-initials list. Fix: "Nominee, job-discrimination agency". |
| 43-45, 48 | Headers, empty boxes, name lines, credits | PASS | Every footage segment has a header (14 to 572 s); no empty footage box on any slate; name lines follow the speaker; credits are "Reagan Foundation", "Senate hearing", "The Hill", "Senate Banking", "White House". |
| 46 | Running count settles >= 1 s before the slate | PASS | Last scored line starts: Zandi 220.72 (slate 223.27), Huang 424.08 (slate 425.27, 1.19 s; thin). Johnson and Trump 5 have no scored tail. |
| 49 | Out points and internal joins clipped-word test | PASS | See item 1. |
| 50 | Needle rests inside its call's arc | PASS | Stills 285, 300 (Johnson, inside orange arc), 412, 425 (Huang, inside teal arc). |
| 51 | End card text in the safe box, words apart | PASS | End slate at 580 s: two-line headline and litmustimes.com centered, source line clear. |
| 52 | Crowd or sound headers | PASS | "Booed by protesters" (header) and "Booed by anti-war protesters" (note) per ruling; protesters audible 251-285 s. |
| 53 | Name line names someone not on camera over 0.5 s (list) | LISTED, not a FAIL | About 160-175 s: Sanders's name line and caption ("You're not? The whole world is.") while the picture is Zandi. 458-466 s: "REPORTER" name line over Trump and McLaurin. 557-561 s: Reporter line over Mullin at the podium. Lead picks the fix. |
| 54, 55 | Duck gray-out, onsets | PASS (check) | Zandi and lawn call boxes show DUCKED with the needle grayed; check 4-6 PASS. |

## Long-form points

| Point | Result | Evidence |
|---|---|---|
| Chapter times land on number cards within 1 s | FAIL | PACKAGE-long-v3.md still carries "TBD" for every chapter time except 0:00 and lists "The report card" as the last chapter. Actual cards on this render: No. 5 at 5.53 s, No. 4 at 84.80, No. 3 at 246.30, No. 2 at 344.53, No. 1 at 446.43, ledger at 540.20, BONUS card 554.93, Mullin tape 557.93-572.4, end slate 572.4-592.4. The package must carry these (0:00, 0:05, 1:25, 4:06, 5:45, 7:26, 9:00, 9:15) before upload. |
| Package completeness | FAIL | No BONUS credit (Markwayne Mullin, DHS press conference Dec. 3, Associated Press question, DHS YouTube WheCXZQFY2s) in "Video and audio, in order"; no BONUS or end-slate line; the "End screen plan" still says there is no separate end slate and the elements sit over the report card (the render has a 20 s end slate). The description's "two ducked, two played it up, one played it down" equals the ledger. |
| Full-screen footage, dashboard band, text panel | PASS | Dashboard readable at 1920 and at 640 (stills 300.4, 392). No overlay covers a face for 1 s or more in any still; the Zandi "Ducked the question" chip (170, 200 s) sits over the man behind Zandi. |
| End card: five-row ledger | FAIL (item 42 only) | All five rows equal the readings and the video (calls up, ducked, up, down, ducked; quotes are the speakers' own words; thumbnails carry no overlays). Only defect: "EEOC". |
| Sync (five points, two slates) | UNSETTLED | The check's reading is the known 2-frame item 1 finding, accepted by Max unless found. I took no picture-to-sound measurement in the time box, so this is recorded unsettled, not PASS. |
| Mullin BONUS | PASS | Card only, no narration (the ledger take 12 ends before 555); card text equals FACTS.md, no party, no place; edges whole ("Can you clarify, of those 5,200 arrests..." through "issued a CDL illegally"); meter on his lines (heat 1.0 then 2.0, Facts and process). His DUCKED is the lead's call (RULINGS 18:13) and the box shows it at 572. |
| End slate about 20 s, report card not under it | PASS | 572.4-592.4 s; lead line and URL only, centered, clear of the left tile and right circle. |
| Standing rulings shown as ruled | PASS | No. 2 shows Played it down (stills 412-440, ledger) and ends on "I don't think it's the way we describe it"; header "No. 3 · Booed by protesters"; parties on Sanders, Banks, Johnson; Johnson credit The Hill; "Leaned on: Facts and process"; chips above the band beside the caption; closing names Zandi and Trump; Renée Good "shot by an ICE officer" stated plainly. |
| Narration against lines.md | PASS | See item 12. |
| Viewer at 640 px, sound on | PASS | See item 24. |

## New defects the checklist missed

N1. (proposed item 56) Package chapter list and credits equal the render: every chapter time filled from the spec (card start plus the 5.533 s opening), BONUS and end slate named, the BONUS source credited, the end-screen plan matching the render. Found failing in PACKAGE-long-v3.md.
N2. (proposed item 57) The plain-words rule applies to the ledger and to every row label, not only name lines and headers; the checker's known-initials list (25 entries) lets EEOC through although Max's rule bans agency initials. Remove EEOC from the list or fail any initialism on the end card.
N3. (proposed item 58) A spoken or captioned word count ("seven words") is verified against the audio in the file, not only the published text: the render's audio carries "Well, not much of an update" (6 words by turbo; 7 on the caption). Settle by one listen; if "Yeah" is not in the audio, drop it from the caption and the count, or say "seven written words".
N4. For the lead's eye only: the Johnson internal join cuts the picture about 0.2 s before the caption changes (299.6 vs 300.16); not a clipped word.

## Not covered
Picture-to-sound sync (unsettled above). Item 11 against a card (a long-form has none).

Processes: none left running (ps checked).

Overall: FAIL
