# AUDIT: narrator script, weekly long-form v3 DRAFT

Audited 2026-12-07 15:23 PST onward by an independent agent (did not write the script). Read only; nothing voiced, rendered or scored.
Script audited: `cut-list-and-script-v3-DRAFT.md`. Max's ask (RULINGS.md 15:23): "Audit the script. Don't need to say this time in the open. Who what where when why how — do those apply here?"

Read in full for this audit: the v3 script; RULINGS.md (this folder); src/5 EXCHANGE.md and youtube-metadata.txt; src/4 EXCHANGE.md and FACTS.md; src/3 EXCHANGE.md; src/2 EXCHANGE.md and FACTS.md; src/1 EXCHANGE.md; verify/{best-tight, zandi-wide, johnson-wide, banks-tight, banks-wide, lawn-wide}.json (turbo transcripts of the cuts); the Short's spec-v27.json (slates, clips, lines, sources, readings, endcard, opening) and its RULINGS.md; the Short's readings/duck r1 and r2 (ducked.json, lines.json for the Zandi and lawn groups); CANDIDATES.md section 2 (the jobs report); sources/1-trump-grass.md; plain-words.md; WORKFLOW-longform.md "Who decides" and "Next long-form".
Not read: the readings for the added lines (none exist); the BLS release itself (CANDIDATES.md quotes it with its URL); the listen-aside wav (no ear).

**Verdict: FAIL as written, fixable without new tape.** Eleven of 38 narrator sentences fail. Four are content-rule or tape-refutable failures (an allegation stated as fact, a line the Banks tape refutes, an unmarked (R) sentence, an "of the week" claim). The rest are fairness, plain-words or ear problems. Three of the six W's fail on three exchanges (who on No. 4, where on No. 3 and No. 1); each is fixed by a short line over the number card, which costs about 5 s in total.

**Length found while auditing:** the v3 narration is 291 words. At 2.6 words per second that is 112 s, not 85 s, so the v3 total is about 8:56, not 8:30. The revised script below is 332 words, 53 of them over the number cards; it projects to about 8:57 (details in section 3).

---

## 1. Who, what, where, when, why, how, per exchange

"Gets it from" = where the viewer learns it in v3: narration, the on-screen header or name line (spec-v27 `clips[].label/asked/who`, `slates[].name/role/line`), the tape itself, or nowhere. "Applies" says whether the question makes sense for that exchange at all.

### Opening

| | Applies? | Gets it from (v3) | v3 | Note / fix |
|---|---|---|---|---|
| Who | Barely (five people, named per number) | Nowhere; per-number name lines | PASS | Not needed in the open. |
| What | Yes | Narration "top five non-answers" | PASS | |
| Where | No | | n/a | |
| When | Yes | Narration "This week's" | PASS | "This week" dates a long-form. Put the spec's own "Week of Dec. 1, 2026" (`occasion`) on the opening card; keep the spoken words. |
| Why | Weakly (why watch) | End card ("scores the language, whatever the side") | PASS | Belongs at the end, where it is. |
| How | Yes | Narration "scored line by line" | FAIL | "This time, the whole exchange" is refuted by the tape: No. 3 carries a 25.6 s trim and No. 5 is 54 s of a 74-minute speech (4470 s). "Scored line by line" is true only after the added lines are read. Fix: "with more of the tape, scored line by line" (R). |

### No. 5, Trump, "best ever" (a speech: no question)

| | Applies? | Gets it from (v3) | v3 | Note / fix |
|---|---|---|---|---|
| Who | Yes | Name line "Donald Trump · Reagan Foundation · Dec. 4"; slate role "President" | PASS | |
| What | Yes | Tape; header "No. 5 · In a speech" | PASS | |
| Where | Yes | Name line "Reagan Foundation" (the video's publisher, not a place) | PASS, weak | Place is the Reagan Library, Simi Valley (src/5 FACTS, event page). Revised pre-card line says "in a speech"; the name line can carry the place. |
| When | Yes | Name line "Dec. 4"; narration "That morning's" | PASS | Report out 8:30 a.m. ET Dec. 4, speech 4 p.m. PT Dec. 4 (CANDIDATES.md s.2; src/5 FACTS). |
| Why asked | No (nobody asked) | | n/a | |
| Why it matters | Yes | Narration: the jobs report | PASS | Plays after 54 s of furniture; the payoff placement is right. |
| How | Yes | Meter; narration | PASS | |

### No. 4, Sanders and Zandi

| | Applies? | Gets it from (v3) | v3 | Note / fix |
|---|---|---|---|---|
| Who | Yes | Name lines "Sen. Bernie Sanders · Senate hearing · Dec. 2", "Matthew Zandi · Nominee, job-discrimination agency" | FAIL | The cut opens at 2025.515, after Sanders's line 3 ("your job as chief of staff at the Department of Justice Civil Rights Division", src/4 EXCHANGE line 3). Sanders then says "your office" four times and the viewer only knows Zandi as a nominee to a different agency. src/4 EXCHANGE already flags this ("'your office' needs a lower third"). Fix: pre-card line (4.6 s) or move the in-point back to 2014.310 (+11.2 s of tape). |
| What | Yes | Tape; header "Was Ms. Good a 'professional agitator'?" then "Is investigating her widow appropriate?" | PASS | The long-form also needs a header for the added third question (line 18). |
| Where | Yes | Name line "Senate hearing" | PASS | |
| When | Yes | Name line "Dec. 2" | PASS | |
| Why asked | Yes | Tape (Sanders's charges about "your office"); "Nominee" on the name line | FAIL | Same gap as Who: without his current job, the viewer cannot see why a job-discrimination nominee is asked about a shooting investigation. Fixed by the same line. |
| How | Yes | Meter; narration | PASS | |

### No. 3, Speaker Johnson (a speech: no question)

| | Applies? | Gets it from (v3) | v3 | Note / fix |
|---|---|---|---|---|
| Who | Yes | Name line "Speaker Mike Johnson · R-La. · C-SPAN · Dec. 2" | PASS | The name line says C-SPAN but the long-form footage is The Hill's stream (v3 script; src/3 recommendation). Change the credit. |
| What | Yes | Tape; header "To a booing crowd" (RULINGS 15:21 makes it "Booed by protesters"); slate "Booed by anti-war protesters" | PASS | |
| Where | Yes | Tape "welcome to the United States Capitol" | FAIL (occasion) | The place is on tape; the occasion is not. The trim removes "the official lighting of the People's Tree" (src/3 t 119.00); only "this tree" survives. Nothing on screen says it is the Capitol Christmas tree lighting. Fix: pre-card line (4.2 s) or header. Source: The Hill title "Mike Johnson hosts annual Capitol Christmas Tree lighting ceremony" (src/3 Facts). |
| When | Yes | Name line "Dec. 2" | PASS | |
| Why asked | No (nobody asked) | Narration says so | n/a | |
| Why it matters | Yes | Narration | PASS | |
| How | Yes | Meter; narration | PASS | |

### No. 2, Banks and Huang

| | Applies? | Gets it from (v3) | v3 | Note / fix |
|---|---|---|---|---|
| Who | Yes | Name lines "Sen. Jim Banks · Senate Banking · Dec. 3", "Jensen Huang · Nvidia CEO" | PASS | Mellanox explained on tape by Huang ("a company based in Israel"). |
| What | Yes | Tape; header "What was the China deal a senator called secret?" | PASS | |
| Where | Yes | Name line "Senate Banking" | PASS | |
| When | Yes | Name line "Dec. 3"; tape "yesterday" | PASS | |
| Why asked | Yes | Tape: Banks says the general counsel "revealed" it yesterday | PASS | Why Huang was testifying at all: nowhere, and no source for it (src/2 FACTS: hearing title not verified). Leave it out. |
| How | Yes | Meter; narration | PASS | |

### No. 1, a reporter and Trump

| | Applies? | Gets it from (v3) | v3 | Note / fix |
|---|---|---|---|---|
| Who | Yes | Name lines "Reporter · White House · Dec. 2", "Donald Trump · White House · Dec. 2" | PASS | The added tape needs a name line for the host who cuts in (Stewart McLaurin, src/1 EXCHANGE), and "Stuart" in any caption must be "Stewart" (src/1 Facts). His title is "from general knowledge" in src/1; say "host" unless it is sourced. |
| What | Yes | Tape; header "Can you give us an update on Russia and Ukraine?" | PASS | |
| Where | Yes | Name line "White House" | FAIL | He is touring The People's House, a museum next to the White House, standing in its Oval Office replica (src/1 Facts; Factba.se title). The v3 narration then says "questions about the museum" with no museum ever named, and the picture looks like the real Oval Office. Max ruled "White House · Dec. 2" for the Short's name line (spec `sources.trump_grass_name_line`); the long-form needs the museum somewhere. Fix: pre-card line (4.6 s). |
| When | Yes | Name line "Dec. 2" | PASS | |
| Why asked | Yes | Tape: "you talked about the treaties... signed in the White House" | PASS | |
| How | Yes | Meter; narration | PASS | |

### End card

| | Applies? | Gets it from (v3) | v3 | Note |
|---|---|---|---|---|
| Who / What | Yes | One card by grading point, names per point (v3 "End card") | PASS | |
| Where / When | No | | n/a | |
| Why | Yes | "LITMUS scores the language, whatever the side." | PASS | |
| How | Yes | Card | PASS | "Hottest line" and the tallies need the added lines read first (R). |

---

## 2. Every narrator sentence (v3)

| # | Sentence | Verdict | Reason and source checked |
|---|---|---|---|
| 0.1 | "This week's top five non-answers." | PASS | Matches the Short's header (spec `opening.top`). |
| 0.2 | "This time, the whole exchange, scored line by line." | FAIL | Max: drop "This time". "The whole exchange" is refuted by the No. 3 trim (103.46 to 129.06) and by No. 5 being 54 s of a 4470 s speech (src/5 youtube-metadata.txt). "Scored line by line" depends on readings not yet run, unmarked (R). |
| 5.1 | "Number five." | PASS | |
| 5.2 | "He played it up." | PASS | spec lines trump-best-1 and -2: overplaying 3 of 3 runs. |
| 5.3 | "'Best ever' is a superlative with nothing behind it in the speech." | FAIL | "In the speech" claims all 74 minutes; only 3210 to 3480 s was transcribed (src/5 EXCHANGE). Inside the 54 s cut it holds (verify/best-tight.json: no figure given). "Superlative" is a grammar word a general viewer may not hold by ear. |
| 5.4 | "That morning's jobs report showed six thousand jobs lost." | PASS | CANDIDATES.md s.2: BLS release 8:30 a.m. ET Dec. 4, "Total nonfarm payroll employment was essentially unchanged in November (-6,000)", bls.gov URL; spec `sources.bls`; Max's wording, RULINGS 10:15. Fairness note: the same release calls it "essentially unchanged", and he said "financial and jobs numbers". A fair-minded Trump voter will say so. Max's slate wording stands; his call whether the narrator adds "a month the report called essentially flat". |
| 5.5 | "Then he gives the credit to himself, twice in one sentence." | PASS | src/5 EXCHANGE line 41 ("what I've done" ... "because of me"), one sentence by the captions. Wording note: he also credits the election and tariffs; "credited the election, tariffs, and himself, twice" is fuller and names the move. Tense shifts from "played" to "gives". |
| 4.1 | "Number four." | PASS | |
| 4.2 | "He ducked." | PASS | Short's readings/duck r1 and r2: s3a-2 Ducked (refuses), s3b-2 Ducked (says does not know), s3b-4, s3b-5 Ducked (refuses); both reads agree. |
| 4.3 | "Asked if she was a professional agitator, he could not comment." | FAIL (fairness) | Fact holds (src/4 lines 9, 10). It drops the reason he gave, "Since that's an active investigation by the Department of Justice", which is his strongest fair reading and standard practice. "He cited an active investigation" keeps the duck and the reason. "She" works only if the viewer holds the name from 60 s earlier. |
| 4.4 | "Asked about the investigation of her widow, he said he was not aware of it, then that it was not his department." | FAIL (content rule) | "The investigation of her widow" states Sanders's charge as fact (src/4 FACTS: line 7 is Sanders's words; Zandi: "If there is an investigation", line 17). Must be "what Sanders called an investigation of her widow". "Not his department" also misleads by ear: his word was "purview" (line 16), and he works at the Department of Justice, so "department" sounds like a claim that the case sits outside the Justice Department. |
| 4.5 | "(R) When the question turned general, he answered at length." | FAIL (claims more than the tape) | The length holds (lines 19 to 24, about 30 s). "Answered" is a reading word: he never says yes or no to the question (src/4 Q3 row), and no duck reading exists for it. Fairer and safer: what he cited, "over 50 police officers and prison guards have been prosecuted" (line 21). |
| 4.6 | "Brought back to her case, he said it is still under investigation." | PASS | Lines 25, 26. Sanders cut in mid-sentence (line 24 to 25), so "brought back" is fair. |
| 3.1 | "Number three." | PASS | |
| 3.2 | "He played it up." | PASS | spec johnson-3: overplaying 3 of 3, Us vs. them 3 of 3, Poisoning the well 2 of 3 (meter-run-johnson). Short's count 1 of 3 (RULINGS 15:21). |
| 3.3 | "Nobody asked him a question." | PASS | spec `readings.johnson`: "no question was asked"; src/3 transcript. |
| 3.4 | "Protesters were shouting about the war in Iran, and he told the crowd they do not really believe in the Christmas spirit." | FAIL (ear, fairness) | First half sourced (C-SPAN description, IBTimes, Daily Beast in src/3 Facts). Second half: to the ear "he told the crowd they" makes the crowd the subject. He apologized to the rest of the crowd for "these folks", and hedged, "I guess" (src/3 t 78.02 to 83.57). Dropping the hedge reads him harder than he spoke. |
| 3.5 | "That gives the shouting a motive it never stated." | PASS, ear note | Backed by the reading (Poisoning the well 2 of 3, Us vs. them 3 of 3), and the protest's stated subject was the war (src/3 Facts). It is abstract to hear ("it" = the shouting). "The protest was against the war in Iran. He never mentioned the war" (src/3 "What is happening") says the same with facts only, and then the move can be named: us versus them. |
| 3.6 | "(R) A minute later he praised the tradition for capturing the best of the American spirit." | FAIL (minor) | True in the source (t 145.32, 62 s after the apology). On screen it arrives about 36 s later because of the 25.6 s trim, so the viewer's own clock contradicts "a minute". Use "Later". |
| 3.7 | "And, after a pause, even free speech." | PASS | Pause 0.83 s measured (src/3 t 148.73 to 149.56); words t 149.56 to 150.60. Fairness: it invites a smirk; his fair reading is a nod to the protesters' right to protest. The narrator asserts no meaning, so it stands; keep it neutral and (R). |
| 2.1 | "Number two." | PASS | |
| 2.2 | "He played it down." | PASS | spec banks-1 downplaying 3 of 3 ("Swaps the word"), banks-3 downplaying 3 of 3. |
| 2.3 | "The senator said secret agreement." | PASS, ear note | src/2 line 7. Hard to hear as a quote without a cue; the revised line folds it into "not secret, non-public". |
| 2.4 | "He swapped the word: non-public." | PASS | src/2 line 10; reading note "Swaps the word". |
| 2.5 | "Then he talked about engineers in Israel, which was not the question." | FAIL (tape refutes it) | The question was "What does that mean?" about an agreement made "as a condition of its acquisition of Mellanox" (lines 8, 9). Keeping the Mellanox engineers in Israel is his account of what it meant (src/2 FACTS, lines 11 to 12, "Huang's account"). The reading itself calls banks-2 "straight" and tags banks-3 "Selective answer", not off-topic. What the tape supports: he did not say who the agreement was with or what it required (src/2 Q1 row). |
| 2.6 | "Asked again, he said that is the way they describe it." | FAIL | Unmarked (R): line 19 is outside the Short's window; "Nothing after 'keep the engineers in Israel' (line 12) has been read or scored anywhere" (src/2 EXCHANGE, last section). "They" needs a quote cue or the voice owns it. And the TIGHT cut ends 0.06 s before an unsettled aside that large-v3-turbo hears as "I don't think it's the way we describe it" (src/2 disagreements, 89.3 to 90.1; verify/banks-wide.json 66.62). If that is what he said, "that's the way they describe it" disowns the CCP framing rather than conceding it, and cutting before it is the cheap shot. Needs Max's ear on `listen-aside-hearing-9767.48-9772.48.wav` before T is locked. |
| 2W.1 | "(R) Then the senator read a headline about en-vidia chips and Iran." | PASS | src/2 lines 21 to 23; attribution kept. Only with OPTION W. |
| 2W.2 | "He said he did not know how it happened, and that he would look into it." | PASS | src/2 lines 27, 32. |
| 1.1 | "Number one." | PASS | |
| 1.2 | "He ducked." | PASS | readings/duck r1 and r2: sb-1 Ducked (has nothing on it), sb-2 Ducked (changes the subject). The readers were told he had asked for museum questions only (lines.json setting). |
| 1.3 | "He had just asked for questions about the museum only." | PASS, depends on Where | Tape 1164.22 "But only questions on this, please" (src/1 transcript; reading setting "(about the museum)"). Good fairness line. But no museum has been named anywhere, so the viewer cannot place it (see table). |
| 1.4 | "Asked for an update on Russia and Ukraine, he gave it seven words." | PASS | src/1 "Ukraine versus grass": 7 words, 1181.28 to 1183.36. Recounted: "Yeah. Well, not much of an update." = 7. |
| 1.5 | "The lawn got sixty." | PASS | Recounted from the published text, 1183.36 to 1203.90: 60. |
| 1.6 | "The groundskeeper got ninety-four more." | FAIL (fairness, precision) | Recount = 94, but the host brought up the groundskeeper, not Trump (McLaurin, 1203.9 to 1215.0: "And using wonderful people like Dale Haney"), and the 94 words include the ballroom and Todd Robinson. As written it says Trump wandered there by himself; a fair-minded viewer who watched the tape will call that. It is also about ADDED tape and not marked (R); a count needs no reading, but "more" carries the duck call onto lines nobody has read. |
| E.1 | "(R) Across the five: two ducked, two played it up, one played it down." | PASS | spec slates: 5 up, 4 ducked, 3 up, 2 down, 1 ducked. |
| E.2 | "The hottest line of the week was 'best ever'." | FAIL | "Of the week" claims all the week's news; the meter read only these five. Inside them, trump-best-2 heat 4.2 is the highest scored line in spec-v27, but the added lines are unscored, so it is (R) until they are read. |
| E.3 | "Calm is not the same as straight." | FAIL (plain words) | "Straight" is the meter's label for the center of the dial; a general viewer hears "calm is not honest". Plain version: "A calm answer can still duck the question" (Zandi: heat 1.0 to 1.3, Ducked). |
| E.4 | "LITMUS scores the language, whatever the side." | PASS | Max 2026-12-04 (launch-preview memory); spec `endcard.lead`. |
| E.5 | "Litmustimes dot com." | PASS, ear note | Write it "litmus times dot com" in the voice text so the AI voice splits it. |

Standing-rule sweep of v3: no "accurate", "calibrated" or "unproven"; American spelling throughout; no knowledge, espionage, cover-up or causation asserted; "en-vidia" spelled phonetically only in the W line (the revised script spells it wherever Nvidia is voiced). Tone is judged on the speaker's own framing everywhere except 4.4 (narrator adopts Sanders's charge).

---

## 3. Revised script, complete

Where it plays: OPEN over the opening card. Each PRE line over that number's card, BEFORE the tape. Each POST line over the verdict card AFTER the tape (the call comes first, so "Number N" moves to the PRE line). END over the one overall card.
(R) = depends on a reading not yet run (the added lines). Do not voice an (R) sentence until its reading is back; if the reading disagrees, the sentence changes or comes out.
Voice text: "en-vidia" as written. Flag for the voice: Huang ("hwahng"), Renée ("ruh-NAY").

**OPEN**
This week's top five non-answers, with more of the tape, scored line by line. (R: "scored line by line" is true once the added lines are read)

**5 PRE**
Number five. The President, in a speech, December fourth.
**5 POST**
He played it up. He called the jobs numbers the best ever, and gave no figure. That morning's jobs report showed six thousand jobs lost. Then the self-praise: he credited the election, tariffs, and himself, twice.

**4 PRE**
Number four. Sanders questions the Justice Department's civil rights chief of staff.
**4 POST**
He ducked. Asked if Renée Good was a professional agitator, he cited an active investigation. Asked about what Sanders called an investigation of her widow, he said he was not aware of one.
(R) On police shootings in general, he cited over fifty officers and guards prosecuted. On her case, he said it is still under investigation.

**3 PRE**
Number three. Speaker Mike Johnson, at the Capitol Christmas tree lighting.
**3 POST**
He played it up. The protest was against the war in Iran, which he never mentioned. Instead, us versus them: he apologized for people who, in his words, don't really believe in the Christmas spirit, I guess.
(R) Later he said the tradition captures the American spirit, and, after a pause, even free speech.

**2 PRE**
Number two. Senator Jim Banks questions en-vidia's Jensen Huang.
**2 POST**
He played it down. He swapped one word: not secret, non-public. Then a selective answer. He did not say who the agreement was with, or what it required.
(R) Asked if that was his view, he said, quote, that's the way they describe it. (Also blocked on Max's listen to the aside. If he hears "I don't think it's the way we describe it", end the cut after the aside (or use WIDE) and word any narration about it from what he heard, not from a model's transcript.)
If OPTION W: (R) Then the senator read a headline about en-vidia chips and Iran. He said he did not know how it happened, and that he would look into it.

**1 PRE**
Number one. The President, touring a museum next to the White House.
**1 POST**
He ducked. He had just asked for questions about the museum only. Russia and Ukraine got seven words. Then he changed the subject: the White House lawn got sixty.
When his host raised the groundskeeper, he added ninety-four more. (A measured count, no reading needed; drop it if the reading of the added lines calls them anything but a continued duck.)

**END** (over the one overall card)
(R) Across the five: two ducked, two played it up, one played it down. (R) The hottest line here: best ever. A calm answer can still duck the question. LITMUS scores the language, whatever the side. Litmus times dot com.

### Sources for every new fact in the revision

| Words | Source |
|---|---|
| "in a speech, December fourth" | src/5 Facts: event page, Friday Dec. 4, 2026 |
| "gave no figure" | verify/best-tight.json (scoped to the cut, which is what the viewer sees) |
| "the Justice Department's civil rights chief of staff" | src/4 EXCHANGE line 3, Sanders on tape |
| "cited an active investigation" | src/4 line 10 |
| "what Sanders called an investigation of her widow" / "not aware of one" | src/4 lines 7, 13, 17 |
| "over fifty officers and guards prosecuted" | src/4 line 21 |
| "at the Capitol Christmas tree lighting" | src/3 Facts, The Hill title |
| "against the war in Iran, which he never mentioned" | src/3 Facts (C-SPAN description); src/3 "What is happening" ("He never mentions the war") |
| "us versus them" | spec johnson-3 devices: Us vs. them, 3 of 3 runs |
| "in his words... I guess" | src/3 t 78.02 to 83.57 |
| "not secret, non-public" / "selective answer" | src/2 line 10; spec banks-1 and banks-3 devices: Selective answer, 3 of 3 |
| "did not say who the agreement was with, or what it required" | src/2 EXCHANGE Q1 row; FACTS lines 11 to 12 |
| "touring a museum next to the White House" | src/1 Facts, Factba.se title "Tours the People's House Museum Next to the White House" |
| "changed the subject" | readings/duck r1, r2: sb-2 "changes the subject" |
| "his host raised the groundskeeper" / "ninety-four" | src/1 transcript 1203.9 to 1215.0 (McLaurin); src/1 "Ukraine versus grass" (94, recounted) |
| "hottest line here: best ever" | spec trump-best-2 heat 4.2, the highest scored line (R until the added lines are read) |

### Length (2.6 words per second, measured word counts)

| | Words | Seconds |
|---|---|---|
| v3 as written | 291 | 112 (the draft says 85) |
| Revision, POST + OPEN + END | 279 | 107 |
| Revision, PRE lines (five) | 53 | 20.4, of which 15 s already sits in the five 3 s number cards; overflow 5.4 s (each card grows by about 1 s) |

Projected totals, using the draft's own tape and card figures (tape 383 s, cards 41 s): v3 as written about 536 s (8:56); revision about 537 s (8:57). Against the draft's stated 85 s baseline the revision adds about 28 s, 3 s over the 25 s allowance; against the measured baseline it adds about 1 s. Either way it is under 9:00 by only about 3 s.
If Max wants headroom: the two Johnson (R) and "added ninety-four" sentences are the cheapest cuts (26 words, 10 s); or move the No. 4 in-point back 11.2 s and drop the 4 PRE line, which trades 4.6 s of narration for 11.2 s of tape.

---

## 4. What else a viewer or Max would catch

1. **The length number is off.** 291 words of narration is about 112 s at 2.6 words per second, so v3 runs about 8:56, not 8:30. That changes Max's "Open for Max" choices: OPTION W (40 s more) puts the video at about 9:36, not 9:10.
2. **Banks TIGHT ends 0.06 s before an aside that may reverse the last line.** One model hears "I don't think it's the way we describe it." If so, the cut makes "That's the way they describe it" sound like a concession it was not. Max's ear on the 5 s wav decides it; WIDE avoids it.
3. **Party labels only on the Republican.** Johnson's name line carries "R-La."; Sanders's and Banks's carry none. A viewer of either side will read that as a choice. Sanders is sourced (Independent, src/4 FACTS); Banks's party and state are not sourced anywhere in these files (src/2 FACTS). Either source Banks and label all three, or drop "R-La."
4. **Two of the five "non-answers" answer no question.** Nos. 5 and 3 are speeches. The narrator now says so for No. 3, and No. 5's jobs-report line carries the reason. A viewer may still ask why a speech is a non-answer. This is a title and framing call (the header was the lead's call, RULINGS 10:31), so it is Max's, not the narrator's.
5. **Johnson is not whole.** The 25.6 s trim drops "I'm the 56th Speaker" and the "Ohio, Idaho" slip (good: src/3 says do not caption the slip without a listen). Any copy saying "the whole exchange" or "in full" is refuted by it.
6. **The Johnson credit and source line.** The long-form uses The Hill's footage throughout; the name line and the credit strip must say The Hill, not C-SPAN, and quote C-SPAN only as the source of "anti-Iran war protestors".
7. **"Stuart" is Stewart.** Factba.se's published text spells the host "Stuart" at 1164.22; any caption must read "Stewart" (src/1 Facts). The host needs a name line when he cuts in.
8. **No. 1 opens on "But."** "But only questions on this, please" starts mid-thought; "this" is the museum. The 1 PRE line resolves "this"; without it the opening word dangles.
9. **"Ms." against "Miss."** src/4 transcribes "Miss Good" from the captions; spec-v27 headers use "Ms. Good." Pick one for every caption and header in the long-form (it is a style call, not a hearing call, per src/4 disagreement 5).
10. **No. 4 has a third question with no header.** The Short's headers stop at "Is investigating her widow appropriate?" The added Q3 ("Should the Justice Department investigate officers who shoot unarmed citizens?") needs its own "Asked" header, or the viewer reads Zandi's long answer under the widow question.
11. **The jobs-report line is fair but thin.** The release itself says "essentially unchanged". Max ruled the slate wording; the narrator repeating it without that half is the place a hostile commenter will start.
