# LINES: every scored line of the weekly long-form cut (2026-12-07)

Built by `build_inputs.py` (no model calls). Only the speaker under scrutiny is scored; questioners (Sanders, Banks, the reporter, McLaurin) are in the briefs and in the duck groups' `said_before` / `context_before` / `note`.
Wording: captions plus the reading that makes sense (src/*/EXCHANGE.md); CARRIED lines keep the Short's exact meter/reading text so their readings carry. Times: EXCHANGE.md audio-measured row edges; `~` marks a split row timed by Whisper words (+-0.3 s).

**Status.** NEW = needs scoring. CARRIED = already scored in the Short; keeps the Short's readings. The meter's three runs for carried lines are seeded from the Short's own runs (`meter/seed-carried.py`) and never re-asked; they stay in the plan because the meter scores each line with the previous two lines as context and gives each group a whole-answer verdict. In the duck groups, carried lines are re-read only because D1 reads the whole answer; the Short's label stands for them.

## No. 5 Trump, "best ever" (cut 3299.667-3353.667)
Clock: YouTube -jn6VTOXm2Q s. NEW 10, CARRIED 2.

| meter key | duck id | speaker | exact text | source time | status | carried from (spec-v27 id; meter; reading) | note |
|---|---|---|---|---|---|---|---|
| best-1 | - | Donald Trump | If you take a look at one industry, the furniture business, I did a lot of hotels and I go to North Carolina, buy furniture, for years. | 3299.72-3307.50 | NEW | - | 'buy' for the 'by' both tracks wrote (sense) |
| best-2 | - | Donald Trump | And all of a sudden I see it thinning out, thinning out, thinning out. | 3307.50-3310.70 | NEW | - |  |
| best-3 | - | Donald Trump | This was before I was in politics, but I'm a smart guy. | 3310.70-3314.48 | NEW | - |  |
| best-4 | - | Donald Trump | I saw what was happening. | 3314.48-3315.90 | NEW | - |  |
| best-5 | - | Donald Trump | And all the furniture, that entire industry moved to China. | 3315.90-3319.28 | NEW | - | sentence break after 'China' (captions; 0.75 s pause) |
| best-6 | - | Donald Trump | And North Carolina furniture, it was the capital of the world. | 3319.28-3323.72 | NEW | - |  |
| best-7 | - | Donald Trump | Most talented people, they could make a chair, just carve it right in front of your eyes. | 3323.72-3327.88 | NEW | - |  |
| best-8 | - | Donald Trump | I'd like to have a little higher back, bum bum bum. | 3327.88-3330.56 | NEW | - |  |
| best-9 | - | Donald Trump | It was an amazing place. | 3330.56-3332.96 | NEW | - |  |
| best-10 | - | Donald Trump | And now it's all coming back because we're charging tariffs in reverse. | 3332.96-3336.20 | NEW | - |  |
| best-11 | - | Donald Trump | Jobs and businesses are coming back in record numbers. | 3336.20-3339.36 | CARRIED | trump-best-1; meter-run/trump-best-1 heat 3.3, dial overplaying 3/3; s2-1 (readings/caller, readings/finder) |  |
| best-12 | - | Donald Trump | Our country's financial and jobs numbers are the best ever, best ever, all because of what I've done, because of our great election on November 3rd, and because of tariffs, and I guess because of me, because you have to have somebody sell it. | 3339.36-3353.67 | CARRIED | trump-best-2 (shown as 3 rows; one meter line); meter-run/trump-best-2 heat 4.2, dial overplaying 3/3; s2-2 (readings/caller, readings/finder) | carried as the Short's ONE meter line; captions break it into two sentences after the second 'best ever' |

## No. 4 Sanders and Zandi (cut 2025.515-2148.360)
Clock: Senate HELP hearing s (ISVP clock). NEW 6, CARRIED 7.

| meter key | duck id | speaker | exact text | source time | status | carried from (spec-v27 id; meter; reading) | note |
|---|---|---|---|---|---|---|---|
| zandi-1 | z1-1 | Matthew Zandi | Thank you for that question, Senator. | 2070.94-~2072.4 | CARRIED | zandi-a-1; meter-run/zandi-a-1 heat 1, dial straight 3/3; s3a-1 (readings/duck); D1 r1/r2: not ducked / not ducked |  |
| zandi-2 | z1-2 | Matthew Zandi | Since that's an active investigation by the Department of Justice, I can't comment on that, Senator. | ~2072.50-2076.3 | CARRIED | zandi-a-2; meter-run/zandi-a-2 heat 1.2, dial straight 3/3; s3a-2 (readings/duck); D1 r1/r2: Ducked / Ducked | audible 'I can't comment on that, Senator' (captions expand it to 'I cannot') |
| zandi-3 | z2-1 | Matthew Zandi | Thanks again, Senator. | 2089.67-~2090.4 | CARRIED | zandi-b-1; meter-run/zandi-b-1 heat 1, dial straight 3/3; s3b-1 (readings/duck); D1 r1/r2: not ducked / not ducked |  |
| zandi-4 | z2-2 | Matthew Zandi | Again, I'm not actually aware of that investigation. | ~2090.46-2093.6 | CARRIED | zandi-b-2; meter-run/zandi-b-2 heat 1.2, dial downplaying 2/3; s3b-2 (readings/duck); D1 r1/r2: Ducked / Ducked |  |
| zandi-5 | z2-3 | Matthew Zandi | I'm not, but | ~2093.86-2094.6 | CARRIED | zandi-b-3; meter-run/zandi-b-3 heat 1.1, dial downplaying 3/3; s3b-3 (readings/duck); D1 r1/r2: Ducked / Ducked | trails off under Sanders |
| zandi-6 | z2-4 | Matthew Zandi | That's not something within my purview, but again, I can't comment on it. | ~2096.1-2101.2 | CARRIED | zandi-b-4; meter-run/zandi-b-4 heat 1.2, dial straight 2/3; s3b-4 (readings/duck); D1 r1/r2: Ducked / Ducked | carried text; EXCHANGE.md reads 'I'm... that's not something within my purview. But again, I can't comment on it.' |
| zandi-7 | z2-5 | Matthew Zandi | If there is an investigation, I cannot comment on an active investigation. | 2101.37-2104.66 | CARRIED | zandi-b-5; meter-run/zandi-b-5 heat 1.2, dial straight 3/3; s3b-5 (readings/duck); D1 r1/r2: Ducked / Ducked |  |
| zandi-8 | z3-1 | Matthew Zandi | Senator, thank you. | 2111.84-~2112.9 | NEW | - |  |
| zandi-9 | z3-2 | Matthew Zandi | Actually, at the Civil Rights Department, we have a special section for that, our Special Litigation Section and our Criminal Section, which investigate officer shootings. | ~2113.02-2121.2 | NEW | - | 'Special Litigation Section' (Whisper both passes; caption 'MITIGATION' is a mishearing) |
| zandi-10 | z3-3 | Matthew Zandi | I can tell you, in the past year and a half while I have been there, over 50 police officers and prison guards have been prosecuted. | 2121.3-2127.85 | NEW | - |  |
| zandi-11 | z3-4 | Matthew Zandi | In particular, we had a scenario in San Diego when an unarmed individual was shot by a police officer in the back, and we tried that case, Senator, three times. | 2128.16-2137.6 | NEW | - | one sentence across EXCHANGE rows 22-23 |
| zandi-12 | z3-5 | Matthew Zandi | The first two times, the jury came back and it was a hung | 2137.6-2142.0 | NEW | - | cut off by Sanders; whether he says 'jury' is not established |
| zandi-13 | z4-1 | Matthew Zandi | Ms. Good's case is still under investigation. | 2145.80-2147.97 | NEW | - | 'Ms.' as the Short (captions 'MISS'; same sound, house style) |

## No. 3 Speaker Johnson (cut 58.695-150.820, minus 103.46-129.06)
Clock: The Hill file t (upload = t + 1360). NEW 8, CARRIED 3.

| meter key | duck id | speaker | exact text | source time | status | carried from (spec-v27 id; meter; reading) | note |
|---|---|---|---|---|---|---|---|
| johnson-1 | - | Mike Johnson | Well, welcome to the United States Capitol. | 59.10-60.84 | CARRIED | johnson-1; meter-run-johnson/johnson-1 heat 1, dial straight 3/3; none (no question; meter only) |  |
| johnson-2 | - | Mike Johnson | We are so happy to welcome you all here. | 60.84-63.31 | CARRIED | johnson-2; meter-run-johnson/johnson-2 heat 1.1, dial straight 3/3; none (no question; meter only) |  |
| johnson-3 | - | Mike Johnson | It's so great to be with Secretary Rollins and this incredible delegation. | 64.42-68.2 | NEW | - | under the loudest shouting; wording rests on captions + Whisper, flagged unsure in words.json |
| johnson-4 | - | Mike Johnson | The, the Idaho delegation, the senators and the representatives are some of the most powerful, the most important, most effective members of Congress. | 69.19-77.16 | NEW | - | pause 73.37-73.74 inside |
| johnson-5 | - | Mike Johnson | To all of you that are here to celebrate the Christmas spirit, I apologize on behalf of these folks who don't really believe in that, I guess. | 78.02-83.57 | CARRIED | johnson-3 (shown as 2 rows; one meter line); meter-run-johnson/johnson-3 heat 3, dial overplaying 3/3; none (no question; meter only) |  |
| johnson-6 | - | Mike Johnson | I want to extend my gratitude to everyone who helped make this evening possible. | 85.30-89.02 | NEW | - |  |
| johnson-7 | - | Mike Johnson | Our Architect of the Capitol, Thomas Austin, Chief Tom Schultz of the U.S. Forest Service, and all the workers and volunteers and students, and of course, the wonderful drivers who shepherded this tree all across the country. | 89.66-102.51 | NEW | - | one sentence across two EXCHANGE rows (pause 92.20-92.93) |
| johnson-8 | - | Mike Johnson | And I want to tell you that this is the largest crowd we've had since I've been involved, so thank you for being here. | 129.29-134.2 | NEW | - | first line after the 25.6 s trim |
| johnson-9 | - | Mike Johnson | That's a, a great testament to Idaho as well, I know. | 134.18-136.62 | NEW | - | stammer kept as captions have it |
| johnson-10 | - | Mike Johnson | Of all the responsibilities that come with being Speaker of the House, this is one of the ones that we look forward to every year. | 140.30-145.3 | NEW | - |  |
| johnson-11 | - | Mike Johnson | The tradition really does capture the very best of the American spirit, and even free speech. | 145.32-150.60 | NEW | - | one sentence; 0.83 s pause (148.73-149.56) before 'and even free speech' (display may split it) |

## No. 2 Banks and Huang, tight (cut 9703.73-9770.22)
Clock: Senate Banking hearing s. NEW 5, CARRIED 3.

| meter key | duck id | speaker | exact text | source time | status | carried from (spec-v27 id; meter; reading) | note |
|---|---|---|---|---|---|---|---|
| banks-1 | b1-1 | Jensen Huang | It wasn't a secret, it was a non-public agreement. | 9728.42-9733.04 | CARRIED | banks-1; meter-run-banks/banks-1 heat 1.8, dial downplaying 3/3; s2-1 (readings-v11); D1 r1/r2: not ducked / Ducked |  |
| banks-2 | b1-2 | Jensen Huang | The Mellanox is a company based in Israel and their engineers were based in Israel. | 9733.65-9738.35 | CARRIED | banks-2; meter-run-banks/banks-2 heat 1.2, dial downplaying 3/3; s2-2 (readings-v11); D1 r1/r2: not ducked / Ducked |  |
| banks-3 | b1-3 | Jensen Huang | We wanted, when we purchased Mellanox, we wanted to keep the engineers in Israel. | 9738.87-9744.52 | CARRIED | banks-3; meter-run-banks/banks-3 heat 1.3, dial downplaying 3/3; s2-3 (readings-v11); D1 r1/r2: not ducked / Ducked | an 'um' precedes it |
| banks-4 | b1-4 | Jensen Huang | We now have some 70, when we purchased Mellanox, we had 2,500 people. | 9744.50-9749.34 | NEW | - | restart kept (turbo; captions confirm the restart) |
| banks-5 | b1-5 | Jensen Huang | We now have about 7,000 employees in Israel, and they're excellent engineers. | 9749.42-9753.04 | NEW | - |  |
| banks-6 | b1-6 | Jensen Huang | They're really good at networking. | 9753.02-9753.81 | NEW | - |  |
| banks-7 | b1-7 | Jensen Huang | They're really good at cybersecurity, and we want to build that site there. | 9754.21-9758.87 | NEW | - |  |
| banks-8 | b2-1 | Jensen Huang | That's the way they describe it. | 9768.44-9770.06 | NEW | - | cut out at 9770.22, 0.06 s before an unsettled low aside |

## No. 1 a reporter and Trump (cut 1164.22-1238.15)
Clock: Factba.se Vimeo 1252185305 s. NEW 14, CARRIED 7.

| meter key | duck id | speaker | exact text | source time | status | carried from (spec-v27 id; meter; reading) | note |
|---|---|---|---|---|---|---|---|
| lawn-1 | - | Donald Trump | But only questions on this, please. | 1164.36-~1165.8 | NEW | - | before the question |
| lawn-2 | - | Donald Trump | Do you have any questions for Stuart? | 1165.84-1167.2 | NEW | - | before the question; 'Stuart' as published (Stewart McLaurin) |
| lawn-3 | - | Donald Trump | Right. | ~1175.9-1176.3 | NEW | - | said during the reporter's question; published transcript only (not separable in Whisper) |
| lawn-4 | l1-1 | Donald Trump | Yeah. | 1181.28-~1181.36 | NEW | - | published (Factba.se = White House captions) and YouTube auto; Whisper small drops it; the Short's text left it out |
| lawn-5 | l1-2 | Donald Trump | Well, not much of an update. | ~1181.36-1183.36 | CARRIED | trump-grass-1; meter-run/trump-grass-1 heat 1.1, dial straight 3/3; sb-1 (readings/duck); D1 r1/r2: Ducked / Ducked |  |
| lawn-6 | l1-3 | Donald Trump | I could just say that the grounds of the White House have been brought up to a new level. | 1183.36-1188.3 | CARRIED | trump-grass-2 (spec shows 'I can'; meter and reading text 'I could'); meter-run/trump-grass-2 heat 2.1, dial downplaying 3/3; sb-2 (readings/duck); D1 r1/r2: Ducked / Ducked | carried text 'I could'; published/on-screen reading is 'I can' |
| lawn-7 | l1-4 | Donald Trump | You know, the grass has been completely replaced. | 1188.3-~1191.8 | CARRIED | trump-grass-3; meter-run/trump-grass-3 heat 1.3, dial downplaying 3/3; sb-3 (readings/duck); D1 r1/r2: Ducked / Ducked |  |
| lawn-8 | l1-5 | Donald Trump | Grass, like people, has a life. | 1191.83-1193.16 | CARRIED | trump-grass-4; meter-run/trump-grass-4 heat 1.3, dial straight 3/3; sb-4 (readings/duck); D1 r1/r2: Ducked / Ducked |  |
| lawn-9 | l1-6 | Donald Trump | You know that? | 1193.16-1194.16 | CARRIED | trump-grass-5; meter-run/trump-grass-5 heat 1, dial straight 3/3; sb-5 (readings/duck); D1 r1/r2: Ducked / Ducked |  |
| lawn-10 | l1-7 | Donald Trump | And the grass was in very, very bad shape. | 1194.16-1196.68 | CARRIED | trump-grass-6; meter-run/trump-grass-6 heat 1.6, dial straight 2/3; sb-6 (readings/duck); D1 r1/r2: Ducked / Ducked |  |
| lawn-11 | l1-8 | Donald Trump | But we redid the entire grass using Scotts. | 1196.68-1200.3 | CARRIED | trump-grass-7; meter-run/trump-grass-7 heat 1.4, dial straight 3/3; sb-7 (readings/duck); D1 r1/r2: Ducked / Ducked |  |
| lawn-12 | l1-9 | Donald Trump | They did a fantastic job, elevated because | 1200.9-1203.9 | NEW | - | NEW in the long cut: the Short's duck reading sb-8 was the shorter 'They did a fantastic job.' (Ducked, carried from sb-2); 'because' is soft, under McLaurin's entry |
| lawn-13 | l1-10 | Donald Trump | Dale. | ~1205.5 | NEW | - | under McLaurin's cut-in; published transcript only, speaker not confirmed by ear |
| lawn-14 | l1-11 | Donald Trump | And he was getting ready to retire. | 1215.04-1216.44 | NEW | - |  |
| lawn-15 | l1-12 | Donald Trump | He takes care of the grounds, and I, I sort of fell in love with him. | 1216.44-1219.84 | NEW | - | published 'and I -- I sort of' |
| lawn-16 | l1-13 | Donald Trump | He's been there a long time, and I think he's in his 55th year or something. | 1219.84-1223.8 | NEW | - |  |
| lawn-17 | l1-14 | Donald Trump | And I said why don't you stay for another four years? | 1223.8-1227.32 | NEW | - | Trump, not McLaurin (published speaker-label slip) |
| lawn-18 | l1-15 | Donald Trump | And he liked what we were doing. | 1227.32-1228.52 | NEW | - |  |
| lawn-19 | l1-16 | Donald Trump | He loved the idea of the ballroom, the whole thing. | 1228.52-1230.48 | NEW | - |  |
| lawn-20 | l1-17 | Donald Trump | And him and Todd. You know Todd Robinson. | 1230.48-~1232.5 | NEW | - | one thought, two published sentences |
| lawn-21 | l1-18 | Donald Trump | They're some great people that I'll put you in touch with, and you'll get some very good stories. | ~1232.5-1238.15 | NEW | - | cut out at 1238.15 |

## Totals

| exchange | NEW | CARRIED |
|---|---|---|
| best | 10 | 2 |
| zandi | 6 | 7 |
| johnson | 8 | 3 |
| banks | 5 | 3 |
| lawn | 14 | 7 |
| all | 43 | 22 |

Duck groups (D1 lines.json, 39 lines): z1 (2, all carried), z2 (5, all carried), z3 (5 new), z4 (1 new), b1 (7: 3 carried, 4 new), b2 (1 new), l1 (18: 7 carried, 11 new). No duck group for best or johnson: no question was asked.

## Choices a reviewer should check

- **Carried text wins over the transcript where they differ** (so the reading carries): lawn-6/l1-3 "I could just say" (published "I can"); zandi-6/z2-4 drops the "I'm..." restart; best-12 is the Short's single meter line though captions break it into two sentences.
- **lawn-4/l1-1 "Yeah."** is NEW: in the published transcript (= White House captions) and YouTube auto, dropped by Whisper small and by the Short's text.
- **lawn-12/l1-9 "They did a fantastic job, elevated because"** is NEW: the Short's duck read the shorter "They did a fantastic job." as sb-8 (Ducked, carried from sb-2 on both reads); its meter never scored it.
- **lawn-3 "Right." and lawn-13 "Dale."** are Trump's by the published transcript only (overlapped; not confirmed by ear). They are scored on the meter because every Trump line of the cut is; "Right." falls inside the question, so it is context, not a duck line.
- **johnson-3** wording sits under the loudest shouting and is flagged unsure in src/3-johnson/words.json.
- **johnson-11** keeps "and even free speech" in the same sentence as the line before (0.83 s pause); split it only if the meter should score the add-on alone.
- **b1 said_before** carries "who you just defended moments ago" (word confirmed by Max 2026-12-07 per spec-v27); the Short's v11 reading used "..." for that clause.
- **"Ms." for "Miss"** (captions) on Zandi and Sanders lines, as in the Short.
