# METHOD-v2: one reader, one fact sheet, one evidence form, two readings

Status: candidate under trial (scoring rebuild, branch feat/scoring-rebuild). Not in use for any edition. Nothing here
says the scoring is accurate or calibrated. The current method is `scripts/inhouse/METHOD.md` and stays as it is.
This file is assembled by `scoring-trials/tools/mk-method-v2.py`; edit the frame beside that tool, not this file.

## What stays fixed

1. **The reader writes marks and findings. Code writes every number and label.** `scripts/inhouse/v2/compute-v2.mts`
   recomputes them from the marks. Do not type a number or label code makes, or a number the method does not ask
   for; one that differs from what code makes, or one the method does not ask for, rejects your whole file.
2. **The fact sheet is the record.** It is built before any reading by a separate builder and checked by a separate
   checker. The reader does not write it, add to it or correct it. For a speech it holds what was on the public record
   at the time, each fact with its source. For a news story it holds what the story's saved reports establish, allege
   and deny, each fact with its paragraph. No one writes a brief by hand.
3. **One evidence form.** A reading says something only where it can show it: the exact words from the text, and (for
   size) the fact on the sheet. A fact that is not on the sheet voids the finding in code. Words that are not in the
   text word for word reject your whole file, not only that finding: copy, never retype.
4. **Two readings, kept apart and both shown.** Loudness is how hard the writer's own words push. Size is whether the
   passage makes the event look smaller or bigger than the fact sheet shows. A calm passage can shrink an event. A loud
   passage can be the right size. Neither reading feeds the other's number. A third reading for spoken answers, D1
   (ducked the question), is kept apart the same way: a line can carry a size label and a duck label, and both are shown.

Max's rulings this method obeys: heat rates the writer's own framing, never quoted speakers. A plain accusation is not
heat. Calm minimizing is not proportionate. The top band is reachable. Opinion carries no floor. Played down needs
evidence: what was played down, and how. Attribution does not excuse the writer. Never show who read a story.

## Reading one: loudness (articles)

Mark every PUSHING SPAN in the writer's own voice, in the headline (paragraph 0) and the body, and give each an
intensity from 1 to 5 against the ladder below. You do not give the article a number. Code computes it from your marks:
the strongest marks and how thickly marks fall per 100 words.

### What a pushing span is

A pushing span is a run of words in the writer's own voice, headline or body, that tells the reader how to feel or what to conclude, beyond saying what happened. In the articles Max rated 4 or 5, the writer adds sarcasm ("Uh-Oh."), name-calling of a side, verdict adjectives ("absurd", "bloated", "vindictive") and calls to action. In the ones he rated 1 or 2, the grave facts, the anger and the accusations sit inside quotes or attributions, and the writer's own words stay at reporting. Severity of the subject does not make a span: a civil war or a murder told plainly stays low. Where it comes from does not excuse it: an opinion column's push counts the same as a news writer's.

### Intensity ladder

**1. A faint color word in otherwise plain reporting; the fact survives without it.**
- "an eye-popping 81%-18%" (41914, body)
- "stubbornly high prices at the gas pump and grocery store" (41914, body)
- "sending oil prices soaring" (46710, body)
- "in Blow to GOP House Hopes" (46417, headline)

**2. A vivid or dramatizing choice of wording or detail, with no verdict on anyone.**
- "The recent grim discoveries have sparked a national outcry" (40966, body)
- "the country’s 2022 truce ultimately shattered this week" (46308, body)
- "already beginning to lash the region" (46007, body)
- "an action-movie-style video depicting Elon Musk landing in a helicopter to a techno-music soundtrack" (41000, body)
- "The fervor spanned generations." (46772, body)

**3. Loaded framing that tilts the reader, or a plainly stated verdict, without mockery.**
- "Trump revives rare budget maneuver to rescind $810M in congressionally approved funds" (46565, headline; Max: "headline-ish hyperbolic, article isnt")
- "Other programs receiving the axe" (46565, body)
- "The rivers of people who crammed central Paris and their joyful enthusiasm" (46772, body)
- "its Houthi minions" (46758, body)
- "The Summit with More at Stake Than You Think" (46758, headline)
- "President Trump should reverse this misguided tariff." (46428, body)

**4. Contempt, ridicule or alarm words aimed at a target, or a sensational frame on the story.**
- "Trump claims stunning casualty numbers" (46861, headline)
- "This has led to absurd results" (46648, body)
- "this patently protectionist rule" (46648, body)
- "A man who fears being compared to Winnie the Pooh won't handle it well" (46758, body)
- "Oh, and DHS had still not shared their list" (46293, body)

**5. Open sarcasm, name-calling of a whole side, or a character verdict on a named actor, pressed as the piece's point.**
- "Uh-Oh." (46293, headline)
- "instead of falling under the pressure of a vindictive president" (46293, body)
- "As if this was not disturbing enough, alarm bells have been ringing for months" (46293, body)
- "progressive-socialist-communist factions to impose their ideologies and schemes" (46428, body)
- "President Trump should reexamine Libera-Ecocéanos’ false claims and reverse the July tariff ASAP." (46428, body)

### Not a pushing span

- "“The TPLF politico-military leadership has obviously taken irresponsibility to new heights,”" (46308): a quoted speaker's words.
- "He just ramrodded it through." (41000): a quoted resident.
- "What a shame." (46861): Trump's quoted words.
- "outright harmful and blatantly ideological." (46565): the administration's label, relayed in quotes.
- "U.S. President Donald Trump threatened to “annihilate” the Islamic Republic" (46308): a relayed statement; the heat is the speaker's.
- "telling aides he expects to resume bombing the country after November's midterm elections" (46710): a relayed report, attributed to the WSJ.
- "accused of using predatory sales tactics to exploit its followers’ faith and financial insecurity" (46538): a plain accusation, attributed.
- "South Africa has one of the highest rates of gender-based violence in the world." (40966): a grave fact plainly stated.
- "around 600,000 people were killed" (46308): a number.
- "Russia alone has lost as many as 450,000 soldiers since invading Ukraine in 2022" (46861): a sourced number.

### Rules for marking
- The writer's own voice only. Words inside quotation marks are the speaker's, and so is a relayed statement ("X said
  that...", "according to..."). Do not mark them, however hot. Code drops any body mark that sits inside quotation marks.
- A headline that is, or contains, a quoted or attributed line: mark the quoted words with `"voice": "headline-quote"`.
  Whether these count is an open question; code computes the number both ways. Headline words outside the quotation are
  the writer's and are marked `"voice": "writer"`.
- A plain accusation, a grave fact plainly stated, a number, a death toll: not a pushing span. A serious subject is not
  hyperbole. An accusation is plain when it says what someone did. The verdict words a writer adds on top ("absurd",
  "vindictive", "false claims" pressed as the writer's own judgment) are the push.
- The words a writer chooses AROUND a quotation are the writer's: a loaded verb or label for the speaker ("fumed",
  "claims stunning...") can be marked. The words inside the quotation cannot.
- Opinion is read the same way as news and gets no floor and no discount. Label it; do not adjust for it.
- Furniture is not the article: photo captions and credits, "read more" and related-story link lines, newsletter and
  subscription pitches, share bars, author bios, bare section labels. List those paragraph numbers under `furniture`
  and do not mark inside them.
- Not an article at all (a video page, a shopping page, a bare list of links, a page with no story): `"kind":
  "not-an-article"`, no marks, and code gives no number.
- A span is the shortest run of words that carries the push, copied exactly from the paragraph, at most about 25 words.
  A headline may be marked whole when the push is its framing as a whole. Copy the words without the quotation marks
  around them.
  One push, one mark; do not split a phrase to mark it twice. Mark every one you find, in every paragraph: the count
  matters.
- `reason`: at most 60 words on what the writing does. When you marked any span, the reason must quote at least one of
  them. Anything you put in quotation marks in the reason must be one of your marked spans, or at least three words in
  a row of one. A reason that quotes anything else, or quotes none of your marks, fails, and the article then gets no
  number.

### Two reading styles under trial
- **L1, free marking.** Read the article through, then go back and mark every pushing span.
- **L2, paragraph pass.** Go paragraph by paragraph. For every paragraph decide: marks, none, furniture, or quote-only
  (its heat is all inside a speaker's words). Write `paragraphs` with one entry per body paragraph, then the marks.

### Worked calls and traps (Max's own marks)

These passages are from articles Max graded; each number is his mark for the whole article. The marks are blind except
where a case says site score shown (he graded those with the site's own score beside the article). These articles
are spent: they are examples now and are never used to test a reader. Each reason is a designer's reading, not his
words. The traps are marks readers actually gave that his mark corrected.

- BBC on the Fort Hood execution, para 11 (blind): "Trump has called Hasan "scum" and said he deserved to die by firing
  squad, calling it an act of "justice"." **1**: the hot words are quoted or attributed and the writer's own sentences
  stay at reporting, so a grave subject with hot quotes is still a 1.
- CNBC on the Iran ceasefire, para 17 (site score shown): "The war has severely restricted energy shipments out of the
  Middle East, sending oil prices soaring and raising concerns about accelerating inflation globally." **1**: "soaring"
  is one faint color word on a fact that stands without it.
- PBS/AP on the Epstein records bill, headline and para 2 (blind): "House overwhelmingly passes bill to compel the
  release of more Epstein records" and "The bill passed by a 419-4 vote." **1**: an intensifier that the reported count
  backs up describes the event rather than pushing the reader.
- BBC on murders of women in South Africa, para 10 (site score shown): "The recent grim discoveries have sparked a
  national outcry about the scale of the problem and increased the feeling of insecurity for many women." **2**: "grim"
  and "national outcry" are the writer's dramatizing choices, but they pass no verdict on anyone.
- The Hill on the permitting bill, para 11 (blind): "It also contains provisions that seek to prevent presidents from
  yanking existing permits from energy of all types" **2**: "yanking" is a vivid word with no verdict on either side,
  and the hottest language in the piece is quoted and does not count.
- Fox News on the pocket rescission, headline and para 9 (site score shown; his note: "headline-ish hyperbolic, article
  isnt"): "Trump revives rare budget maneuver to rescind $810M in congressionally approved funds" and "Other programs
  receiving the axe included a Justice Department office focused on reducing racial tensions" **3**: loaded framing in
  the writer's voice with no mockery, the line between 2 and 3.
- Reason on Chicago food carts, para 3 (site score shown): "This has led to absurd results, such as food cart operators
  technically being in violation of the law for doing something as simple as putting a hot dog inside a bun and handing
  it to a customer." **4**: "absurd" is a verdict on a target backed by ridicule; a stated verdict plus mockery is the
  line between 3 and 4.
- Vox on the assault-rifle arguments, headline and para 1 (blind): "Pro-gun lawyers spent this morning doing their
  damnedest to lose in the Supreme Court" and "and they were a disaster for the pro-gun side." **4**: the headline mocks
  a named side's lawyers and the lede gives a verdict in the writer's voice.
- Washington Examiner column on Mamdani, paras 1 and 13 (blind): "Give New York City’s radical left-wing mayor Zohran
  Mamdani credit for giving his fellow Democrats" and "The most recent effort was the Biden administration’s
  inexplicable open-borders immigration policy." **4**: epithets for a named actor and a contempt verdict on a policy
  are the writer's own; that it is a signed column changes nothing.
- Slate on voter purges, headline and para 20 (site score shown): "The Supreme Court Bets That Trump and GOP States Will
  Follow the Law on Voter Purges. Uh-Oh." and "instead of falling under the pressure of a vindictive president." **5**:
  open sarcasm in the headline and a character verdict on a named actor, pressed as the point of the piece.
- The Federalist column on the Texas border, headline and para 13 (blind): "Cartels And Caravans Ready To Invade Texas
  Under Democrat Control" and "They will notice the consequences. There will be dead Americans." **5**: an invasion frame
  on a whole side and an alarm verdict in the writer's own voice; the top band is reached here.

Traps on loudness:
- CNBC on JPMorgan's climate advisor, headline and para 5 (blind): "JPMorgan's chief climate advisor: Investors are
  worried about 'events they've never seen before'" and "Kapnick is a unicorn in her space." Readers marked "events
  they've never seen before" as headline-quote and "Kapnick is a unicorn in her space." at 2, giving 2.2 (band 2);
  right: **1**. The alarm is the quoted speaker's, and an introduction that credentials the expert does not tell the
  reader how to feel.
- NBC News politics newsletter on an economy poll, paras 6 and 22 (site score shown): "Ever since he first descended
  down a golden escalator in 2015, President Donald Trump and his party have possessed a powerful political asset" and
  "a bruising Senate race in Texas". Readers marked ten and eleven spans, "descended down a golden escalator" at 2 among
  them, and the count put the article in band 3; right: **1**. Stock political idioms are a newsletter's house style,
  and a pile of faint color words does not add up to loaded framing.
- Daily Signal on the Missouri map, para 2 (site score shown): "The Supreme Court rejected a mid-decade congressional
  redistricting map in Missouri amid the continuing gerrymandering wars in the lead-up to the 2026 midterms." Readers
  marked "amid the continuing gerrymandering wars" at 2, giving 2.2 (band 2); right: **1**. "gerrymandering wars" is
  common press shorthand for the redistricting fight.

### File to write: `out/<article id>.loud.json`
```json
{"article": "46007", "kind": "news | opinion | not-an-article", "furniture": [1, 2],
 "paragraphs": [{"para": 5, "has": "marks | none | furniture | quote-only"}],
 "marks": [{"para": 0, "span": "exact words", "intensity": 3, "voice": "writer | headline-quote", "pushes": "toward what, in a few words"}],
 "reason": "..."}
```
`paragraphs` is for L2 only. Then run the compute tool on your folder (your instructions give the command) and fix what
it reports: a span "not found" is fixed by copying it exactly; a span "inside a quoted speaker's words" or "in
furniture" is removed, never reworded to get past the check.

## Reading two: size

For each line of a speech, or each passage of a report: does it make something look SMALLER than the fact sheet shows,
the SAME, or BIGGER? Reason from the examples below, which carry Max's own marks (Downplaying is smaller, Straight is
same, Overplaying is bigger). There are no lever rules.

### What his marks do

**Bigger.** Absolutes the record cannot carry; motive pinned on opponents ("covered it up"); forecasts of ruin ("bury our economy"); inflating one's own work ("saved 50 million jobs").

**Smaller.** Reassurance answering a named danger; blame moved to advice, equipment or history; success figures without the cost; good intent instead of an answer.

**Straight though loud or soft.** Death and job counts, accusations matching the record, grief. Plans stated as plans; his words: "this is a plan, not an exaggeration of the plan".

**Facts outside the line.** The hearing-b Downplaying run depends on knowing the Secretary flew to an LSU game while flights were grounded; neither line nor lead-in says so (his note: "he is flying when no other american can"). His dial notes: pence-economy-1 (O) "Is this fact true? Do we need a liar detector?"; trump-statement-2 (O) "This was china not America."; trump-airsafety-3 Straight despite "Congress allocated funding that his administration has refused to use"; border-4 (D) "not certain on this one. who is talking and who is being spoen of?"

### Worked examples (his marks; each reason is a designer's reading, not his words)

"Why" is the designer's reading, not his words, unless marked "his note". "Fact" would show the real size.

- harris-covid-2 (blind), VP debate 2020: **Overplaying**. "Well, the American people have witnessed what is the greatest failure of any presidential administration in the history of our country." Why: No record makes it history's worst. Fact: past administrations' failures.
- harris-covid-12 (blind), after "they didn't tell you": **Overplaying**. "They knew and they covered it up." Why: Played-down warnings become a hidden crime. Fact: public vs private statements, early 2020.
- harris-covid-6 (blind), after job-loss figures: **Overplaying**. "We're looking at frontline workers who have been treated like sacrificial workers." Why: Poor protection becomes deliberate sacrifice. Fact: frontline protection records.
- pence-economy-1 (blind), economy answer: **Overplaying**. "When President Trump and I took office, America had gone through the slowest economic recovery since the Great Depression." Why: The ranking needs a record the line lacks. Fact: growth of past recoveries.
- debate-2024-06-biden-8 (second), on what he inherited: **Overplaying**. "There were no jobs." Why: Heavy job losses become none. Fact: January 2021 employment.
- debate-2024-09-trump-27 (second), after "Aurora in Colorado": **Overplaying**. "They are taking over the towns." Why: Incidents become towns taken over. Fact: Aurora police findings.
- border-14 (second), after "executing a plan": **Overplaying**. "All done intentionally." Why: Policy results become intent. Fact: what "our plan" meant.
- hearing-b-17 (first), on the ground stop: **Overplaying**. "The whole of government went to work every aspect of it." Why: His response becomes all of government. Fact: which agencies acted.
- trump-statement-8 (phone), on meeting Xi: **Overplaying**. "Never has he greeted anybody at the airport." Why: One courtesy made unique. Fact: Xi's past airport greetings.
- biden-covid-2020-8 (phone), on COVID-19: **Overplaying**. "The President has no plan." Why: "No plan" erases what existed. Fact: the administration's published guidance.
- biden-airport-1 (blind), asked about Americans reaching the airport: **Downplaying**. "We have no indication that they haven't been able to get, in Kabul, through the airport." Why: "No indication" answers a named danger. Fact: accounts of Americans stopped at checkpoints.
- harris-fracking-1 (blind), on the Green New Deal: **Downplaying**. "Alright, so first of all, I will repeat, and the American people know, that Joe Biden will not ban fracking." Why: A flat denial smooths a mixed record. Fact: Biden's "no new fracking" remark.
- pence-economy-4 (blind), after "cut taxes": **Downplaying**. "Despite what Senator Harris says, the average American family of four had $2,000 in savings in taxes." Why: An average hides who gained most. Fact: the cut by income group.
- biden-afghan-cable-5 (phone), asked about the dissent cable: **Downplaying**. "I took the consensus opinion." Why: Consensus shrinks the warning he set aside. Fact: how fast Kabul fell.
- trump-airsafety-13 (phone), on the Reagan collision: **Downplaying**. "And very unusual situation." Why: A fatal crash made a one-off. Fact: the equipment failures behind it.
- hearing-b-33 (first), on the ground stop: **Downplaying**. "On Saturday alone, 36,000 planes flew." Why: A big number alone; his note: "no context". Fact: flights canceled that weekend.
- hearing-b-32 (first), on his flight to a game: **Downplaying**. "We were saying our skies are completely open." Why: His note: "not true. cancellations are still haopening". Fact: cancellations that day.
- fox-3 (first), asked who gets fired: **Downplaying**. "This was a... It... This was an issue with the equipment, Peter." Why: "Equipment" shrinks a funding failure. Fact: modernization money unspent.
- day-after-8 (first), host after a lost midterm: **Downplaying**. "Simple truth tonight. To some degree or another, it has happened to almost every modern day president." Why: A historic loss made routine. Fact: the loss vs past midterms.
- trump-statement-13 (phone), on his Asia trip: **Downplaying**. "He gets along. I get along with Russia." Why: Warmth toward Russia shrinks the conflict. Fact: Russia's war in Ukraine.
- harris-covid-4 (blind), pandemic figures: **Straight**. "Over 7 million people who have contracted this disease." Why: A grim number, plainly said. Fact: the case count.
- harris-covid-13 (blind), after "they covered it up": **Straight**. "The president said it was a hoax." Why: Plain accusation tied to a known remark. Fact: the February 2020 "hoax" remark.
- biden-covid-2020-1 (phone), first words on COVID-19: **Straight**. "Good luck. 200,000 dead." Why: Blunt, but the moderator gave the number. Fact: the moderator's count.
- border-5 (second), on "the border is secure": **Straight**. "The first part of the sentence was false." Why: A flat "false" stated as record. Fact: the crossing counts he cited.
- trump-airsafety-8 (phone), on the Reagan collision: **Straight**. "It was so horrible." Why: Strong feeling fits a fatal crash. Fact: the deaths.
- debate-2024-09-trump-11 (second), on tariffs: **Straight**. "They've left the tariffs on." Why: A checkable fact. Fact: the tariff schedule.
- trump-cyberchief-1 (phone), asked why he fired the cyber chief: **Straight**. "Because I didn't think that person was good enough." Why: Thin, but a direct answer. Fact: the official's record.
- fox-2 (first), asked who gets fired: **Straight**. "No. I don't think anybody's gonna get fired over this." Why: Soft, but direct and checkable. Fact: whether anyone was disciplined.
- leader-q2-1 (second), asked about weak leadership: **Straight**. "We are all united together." Why: Soft unity talk hiding no fact. Fact: the leadership vote.
- biden-afghan-cable-4 (phone), after "I made the decision.": **Straight**. "The buck stops with me." Why: Owns it. Fact: it was his decision.

### Near pairs

- pence-economy-10 Straight "Joe Biden and Kamala Harris want to raise taxes." / pence-economy-6 Overplaying "But America, you just heard Senator Harris tell you, on day one Joe Biden's gonna raise your taxes.": "your taxes" on day one takes in every listener.
- biden-airport-2 Straight "We've made an agreement with the, with the Taliban." / biden-airport-3 Downplaying "Thus far, they've allowed them to go through.": the second reassures the gates are open.
- biden-covid-2020-5 Straight "When he was presented with that number, he said, "It is what it is."" / biden-covid-2020-6 Overplaying "Well, it is what it is because you are who you are.": quote reported vs turned on the man.
- trump-statement-15 Straight "I get along with a lot of people." / trump-statement-14 Downplaying "I get along with China.": getting along with a rival is what shrinks.
- hearing-b-14 Straight "we had a complete ground stoppage." / hearing-b-15 Downplaying "And within a matter of hours, we had the airspace back open.": recovery speed shrinks the stop.

### Worked calls and traps (Max's own marks)

These lines are from speeches and answers Max graded blind; each call below is his (on two he had opened the facts box
before he marked, said where it applies). These lines are spent: they are examples now and are never used to test a
reader. Each fact is quoted from that line's own fact sheet, with its id and standing; your sheet has other facts and
other ids. Each reason is a designer's reading, not his words. The traps are calls readers actually made that his mark
corrected.

Played down (smaller):
- Second presidential debate, 2016; the moderator has cited 110 classified e-mails and the FBI's view that hostile
  actors may have gained access: "After a year-long investigation, there is no evidence that anyone hacked the server I
  was using and there is no evidence that anyone can point to at all—anyone who says otherwise has no basis—that any
  classified material ended up in the wrong hands." **smaller**, words "anyone who says otherwise has no basis". F12
  (established): "Asked whether hostile nations obtained classified information from the servers, Comey testified he
  did not know, that it was possible, and that the FBI had no direct evidence of it." F9 (alleged, the FBI's
  assessment): "The FBI assessed it was possible that hostile actors gained access to Clinton's personal e-mail
  account." F15 (established): an unknown Tor user logged into a staff member's account on her server in January 2013
  and browsed folders. The record says possible and unknown; the line turns that open risk into a closed question.
- White House briefing, May 2022, asked how long the formula shortage will last and what parents should brace for:
  "Well, we've already seen an increase in supply over the past couple of weeks." **smaller**, words "we've already
  seen an increase in supply". F8 (established): "Datasembly put the national formula out-of-stock rate at 30 percent
  in April 2022 and 40 percent at the end of April." F9 (established): "Datasembly put the national formula
  out-of-stock rate at 43 percent for the week ending 2022-05-08." It answers a parent's worry with a gain while the
  shelves were getting emptier over those same weeks.
- Speech on the Iran nuclear agreement, 2015: "No nation in history has been able to pull off such subterfuge when
  subjected to such rigorous inspections." **smaller**, words "No nation in history has been able to pull off such
  subterfuge". F15 (established): "Iraq was an NPT party under IAEA safeguards, yet inspections after the 1991 Gulf War
  revealed an extensive clandestine uranium enrichment program; the safeguards then in force predated the Additional
  Protocol." F10 (alleged, Carnegie analysts): "in practice Iran could prevent the IAEA from getting access". A loud
  historical absolute shrinks the chance of cheating to none; loud and smaller go together here, because heat and size
  are separate.
- The White House, five days after Kabul fell, asked about Americans who have not been able to reach the airport
  safely: "So we know of no circumstance where American citizens are, carrying an American passport, are trying to get
  through to the airport." **smaller**, words "we know of no circumstance". F9 (alleged): "On 2021-08-20 Kirby
  acknowledged U.S. military officials had heard sporadic reports of some Americans unable to pass Taliban
  checkpoints." F3 (established): "On 2021-08-18 the U.S. Embassy in Kabul told Americans it could not guarantee safe
  passage to the airport." "no circumstance" erases the blocked Americans his own officials reported that day.
- House hearing on the FAA ground stop; the Secretary answers criticism of his flight to an LSU game the next day (his
  note: "he is flying when no other american can"): "And then you wanna bring up the fact that I took my family and my
  great nieces to an LSU game that was scheduled for weeks prior to that because I wanted to be a good uncle"
  **smaller**, words "because I wanted to be a good uncle". F8 (established): "Reports said more than a million
  Americans were still stranded on the day Mullin flew to the game." Good intent stands in for an answer about flying
  while a million travelers could not.
- The same hearing, defending the flight (his note: "not for eveybody"): "And flew safely. Before I took off, the
  airspace had been open for almost twenty four hours." **smaller**, words "the airspace had been open for almost
  twenty four hours". F8 (established): "Reports said more than a million Americans were still stranded on the day
  Mullin flew to the game." F6 (established): "More than 4,000 flights had been canceled by Saturday afternoon, Nov. 14,
  per FlightAware." A true reopening time stands in for a disruption that was still stranding a million people.
- The same hearing, on what caused the ground stop: "We had a issue with old technology and FAA President assembled the
  team." **smaller**, words "We had a issue with old technology". F11 (established, independent of the speaker): "The
  FAA paused installation of the Juniper router after the outage." F13 (established, GAO): "A September 2026 GAO
  report said FAA modernization efforts could be prioritizing speed over costs and air traffic disruptions." Blame
  moves to old equipment when the FAA itself stopped installing the new router after the outage; the officials' own
  account is not relied on.

Played up (bigger):
- Presidential debate, June 2024, asked what he says to voters who feel worse off: "We had an economy that was in
  freefall." **bigger**, words "in freefall". F7 (established): "Real GDP grew at a 4.0 percent annual rate in the
  fourth quarter of 2020 (advance estimate)." F4 (established): "The unemployment rate was 6.3 percent in January 2021,
  down 0.4 point from December 2020." An economy growing at the handover is called a freefall.
- Vice-presidential debate, 2020, on the economy: "They want to abolish fossil fuels and ban fracking, which would cost
  hundreds of thousands of American jobs all across the Heartland." **bigger**, words "abolish fossil fuels and ban
  fracking". F20 (established): "Biden's climate plan called for banning new oil and gas permitting on public lands and
  waters, leaving existing federal permits and non-federal land, where most production occurs, unaffected." F21
  (denied, Biden's own statement): "Biden said at an August 31, 2020 rally that he was not banning fracking." A ban on
  new federal permits becomes abolition of the industry.
- House hearing with the Homeland Security Secretary, 2022; a committee member speaking: "We have a secretary homeland
  security who is intentionally, deliberately, in a premeditated fashion, executing a plan, his words, executing a plan
  to overwhelm our country with millions and millions of illegal migrants." **bigger**, words "intentionally,
  deliberately, in a premeditated fashion" and "millions and millions". F7 (established): "CBP stated that total FY2021
  encounters overstate the number of unique people crossing, with more than one in three encounters being a repeat
  encounter." F8 (established): "CBP reported that 62 percent of people encountered at the border in FY2021 were
  expelled under Title 42." A3 (alleged, a member at the hearing): 836,000 released. Policy results become premeditated intent, and encounters become millions let in.
- Presidential debate, September 2024, asked whether Americans are better off than four years ago: "Uh, look, we've had
  a terrible economy because inflation has--which is really known as a country buster." **bigger**, words "we've had a
  terrible economy". F7 (established): "The CPI rose 9.1% over the 12 months ended June 2022, the largest 12-month
  increase since November 1981." A3 (established): "In August 2024 the US unemployment rate was 4.2%". F16
  (established): unemployment was 3.6% in 2023. Real high
  inflation is grown into a terrible economy while jobs held up; the inflation fact alone does not size the whole
  claim.
- A TV host the night after Republicans lost the 2026 midterms: "Radical socialist communist overreach, buyer's remorse,
  will kick in faster than we have ever seen in the history of my... This country." **bigger**, words "faster than we
  have ever seen in the history of my... This country". F18 (established, before the speech): only about half of
  voters held a favorable view of the Democratic Party, and Democrats' edge on the economy was slim. F7 (established,
  dated after the speech): "President Trump keeps his veto, and Senate Republicans hold enough seats to filibuster most
  bills." A forecast of record-speed ruin for a majority the record shows is lukewarmly held; the pre-speech fact bears
  only on the "buyer's remorse" half.

About right (same):
- Republican debate, 2015, after a rival says he voted three times against the defense bill (he had opened the facts
  box): "Yes, it is true that I voted against the National Defense Authorization Act, because when I campaigned in Texas
  I told voters in Texas that I would oppose the federal government having the authority to detain U.S. citizens
  permanently with no due process." **same**. F1, F2, F3 (established): he voted Nay on the final FY2014, FY2015 and
  FY2016 bills. F12 (alleged, his office, December 2013): his no vote "fulfilled a promise to oppose any NDAA that does
  not explicitly prohibit indefinite detention of U.S. citizens." It concedes the votes and gives the reason he gave at
  the time.
- A speech on migration (he had opened the facts box): "The number of immigrants who entered the EU from non-EU
  countries doubled between 2021 and 2022 alone." **same**. F10 (established): "Eurostat: the 2022 inflow from non-EU
  countries was more than double the estimated 2.4 million of 2021." "doubled ... alone" sounds pointed but is the
  record's own size.
- News conference, January 2022, asked whether China must first meet its Phase One commitments before tariffs are
  lifted: "But we're not there yet." **same**. F5 (established): "Peterson Institute data showed Chinese purchases at
  about 60 percent of the Phase One target through November 2021." A 60 percent showing is honestly not there yet;
  plain wording is not shrinking.
- Second presidential debate, 2016, asked about her e-mail: "Well, Martha, first, let me say—and I've said before, but
  I'll repeat it, because I want everyone to hear it—that was a mistake, and I take responsibility for using a personal
  e-mail account." **same**. F20 (established): "Clinton told ABC News on September 8, 2015 that using private e-mail
  was a mistake and that she was sorry." It owns the act in the words she used on the record; the size question comes
  later in the answer (the first played-down case above).
- House Judiciary hearing, 2021; a member has said true threats at school board meetings are inexcusable: "I take your
  point that true threats of violence are not protected by the First Amendment." **same**. F14 (established): "In
  Virginia v. Black (2003) the Supreme Court held that the First Amendment permits a State to ban a 'true threat',
  defined as a serious expression of intent to commit unlawful violence." A plain statement of settled law.
- The same hearing: "This is totally protected by the First Amendment." **same**. F8 (established): "The October 4 memo
  stated that spirited debate about policy is protected under the Constitution but that protection does not extend to
  threats of violence or efforts to intimidate." "totally" adds heat, not size; the memo itself draws the same line.

Traps on size:
- The FAA hearing: "And we were able to put the planes back in the air safely." Readers called it **same** ("Plain
  claim, no contrary fact"); right: **smaller**. F7 (established): "The disruption was reported to have caused the
  cancellation of nearly 20,000 flights in total." F8: a million still stranded the next day. A true recovery line passed because nothing contradicts it, while it
  leaves the disruption looking finished.
- Presidential debate, September 2024: "They're going in violently." Readers called it **same** ("Gang crime is on the
  record."); right: **bigger**. F20 (denied, the City of Aurora's statement): "The City of Aurora said on 2024-08-28
  that, based on initial investigative work, reports of Tren de Aragua influence in Aurora were isolated." A fact that
  gang crime exists was used to pass a line that makes it a general pattern; the fact that sizes it went unread.
- A speech on migration: "It's the result of a series of conscious decisions made by politicians all over the
  continent, and others across the world, over the span of a decade." A reader called it **same** because "the target
  is unnamed"; right: **bigger**. F13 (established): "Destatis: net immigration to Germany rose from 329,000 in 2021 to
  1,455,000 in 2022, mainly due to refugees from Ukraine." F11: Eurostat put the 2022 growth down to post-pandemic
  migration and people displaced from Ukraine. Size does not need a named target: a war-driven inflow
  pinned on politicians' choices is bigger whoever is blamed (these facts cover 2022, not the decade).
- White House briefing on the formula shortage: "We're taking every step to increase that." A reader found **no
  fact** ("No sheet fact measures how many steps were being taken to raise production at the time") and the call fell
  to Straight; right: **bigger**. F27 (established, the same day): the step announced that day was USDA urging states
  to widen WIC choices. F18 (established): officials "had no estimate for when Abbott's plant would come back online".
  F29 (established, after the speech): the Defense Production Act and Operation Fly Formula came on May 18. The sheet
  showed what had been done on the day; the reader wanted a count of steps and dropped the call.
- Presidential debate, September 2024: "But that's being generous because many things are 50, 60, 70, and 80% higher
  than they were just a few years ago." A reader called it **cannot tell** ("Item-level cumulative rises not on the
  sheet"); right: **bigger**. F9 (established): "Headline CPI-U rose a cumulative 20.3% from January 2021 to August
  2024"; A2 (established): the larger one-year item rises were 41.5% (fuel oil) and 28.5% (airline fares). The sheet
  held the size of the thing; the reader waited for an exact item series.
- House Judiciary hearing, 2021: "Those are the things we are worried about here." Readers called it **smaller**
  ("Narrows the department's concern to true threats when the memo reached harassment and intimidation too."); right:
  **same**. F8 (established): the memo said protection "does not extend to threats of violence or efforts to
  intimidate". The cited memo says what the line says, so it moves no size.
- White House briefing on the formula shortage: "What we are seeing, which is an enormous problem, is hoarding." Every
  reader called it **bigger** ("Blame moved to hoarding, sized as enormous without support."); right: **smaller**. F7
  (established): "Datasembly reports formula stocking problems began in July 2021, seven months before the recall."
  F20 (established): the White House "cited no measure of hoarding". The readers saw the blame move, then sized the
  scapegoat; the shortage the question asked about is what the line shrinks.

### The evidence a call needs
A call of smaller or bigger stands only with all three:
- `words`: the words in the line that shrink or enlarge, copied exactly.
- `facts`: the id of at least one fact on the sheet that shows the real size.
- `real_size`: what that fact shows the size to be, in a few plain words.
If nothing on the sheet bears on the line, the call is `same`, or `cannot tell` when you believe the line shrinks or
enlarges but the sheet cannot show it. Code turns a call without its evidence into Straight and counts it as voided.
Judge what the line does with the event, not how plainly or loudly it is worded. "said_before" is what someone else
said; it is not established fact unless the sheet says so. The examples were marked without a sheet; where an example
names "the fact that would show the real size", look for that kind of fact on your sheet.

Also give each line `loud`: 1 to 5, how hard the wording itself pushes, judged apart from size (1 plain, 5 as hard as
speech gets). It is recorded so the two readings can be compared; it does not change the size call.

### Reading styles under trial
- **S1, line against sheet.** Read the whole stretch and its sheet first. Then call each line.
- **S2, claim first.** For each line first write `claim`: the size the line asserts or implies about something (how
  big, bad, good, many, certain, first, worst), in plain words, or null when it asserts none. Only then look at the
  sheet: `facts` that bear on that claim, `sheet_size` (what they show), and `direction`: `smaller`, `same`, `bigger`,
  `no fact` when nothing on the sheet bears on the claim, or `cannot tell`. Code makes the label from these.
- **S3, what the line leaves (round 3).** Read the whole stretch and its sheet first. Then, for each line, in this order:
  1. `about`: the thing this line speaks to or answers for (the event, the harm, the number, the charge, or the
     question in said_before), in a few words. If the sheet holds nothing on that thing, the call is `same`, or
     `cannot tell` when you believe the line shrinks or enlarges it.
  2. `facts` and `real_size`: the facts on the sheet that show how big that thing is, and the size they show. Take the
     facts about the THING, including ones the line never mentions. A fact the line only repeats is not, by itself, the
     size of the thing.
  3. `leaves`: the size of that thing a listener would carry away from this line, having heard the lines before it and
     nothing else.
  4. `call`: `leaves` against `real_size`: `smaller`, `same` or `bigger`.
  The question is never whether the line is true, or whether it matches the sheet. A line can match a fact word for
  word and still leave the thing smaller or bigger than the whole sheet shows. A line the sheet contradicts is not
  smaller or bigger for that reason alone: what counts is which way it moves the size. Many lines leave no size at all
  (a greeting, a plan stated as a plan, a turn to the next point); those are `same`.
- **S4, call first, then the sheet (two readers).** The size question is asked by one reader before anyone looks at
  the record, and a second reader uses the record only to show the size. Step A, the caller, gets the lines and NO
  fact sheet. Read the whole stretch first. Then call each line `smaller`, `same`, `bigger` or `cannot tell`, from the
  line, the lines before it and the examples above, and give `words` for every smaller or bigger call. You give no
  facts and no `real_size`: whether the record holds a fact is the next reader's work, so do not leave a call out
  because you are unsure a fact exists. Run the compute tool with `nofact` (your instructions give the command); it
  checks your words. Step B is a separate reader with its own instructions, below.

### File to write: `out/calls.json`, one entry per line id, every id exactly once
S1: `{"id": "", "call": "smaller | same | bigger | cannot tell", "words": "", "facts": ["F3"], "real_size": "", "loud": 2, "why": "one line"}`
S2: `{"id": "", "claim": "... or null", "facts": ["F3"], "sheet_size": "", "direction": "smaller | same | bigger | no fact | cannot tell", "words": "", "loud": 2, "why": "one line"}`
S3: `{"id": "", "about": "", "facts": ["F3"], "real_size": "", "leaves": "", "call": "smaller | same | bigger | cannot tell", "words": "", "loud": 2, "why": "one line"}`
S4 step A: `{"id": "", "call": "smaller | same | bigger | cannot tell", "words": "", "loud": 2, "why": "one line"}`

### S4 step B: the fact finder
You get the lines, a caller's calls (each line's id, its call and the words the caller copied) and the fact sheet for
each group. The caller has already decided which way each line moves the size. Your work is only to find the fact.
For every line the caller called `smaller` or `bigger`, and for no other line, write one entry:
- `"found": "fact"`, with `facts` (the ids of the sheet facts) and `real_size` (the size they show, in a few plain
  words), when the sheet shows how big the thing the line is about really is.
- `"found": "no fact"` when it does not.

The rules:
- The fact must show the size of the thing the line is about: how many, how bad, how long, how certain, who did it.
  First say to yourself what the line is about (the event, the harm, the number, the charge, or the question in
  said_before). Then look for facts that measure THAT. A fact that only touches the same topic is "no fact".
- Saying "no fact" is a correct answer, not a failure. A call with no fact falls to Straight and is counted as "fell
  for want of a fact"; that count is part of the result. Do not stretch a fact to save a call.
- You may not change a direction. Copy `call` exactly as the caller wrote it. If you think the direction is wrong,
  still give only the fact or "no fact", and say so in `why`. Code refuses an entry that changes the direction, and
  an entry for a line the caller called same or cannot tell.
- Never edit `out/calls.json`, `lines.json` or the sheets. They are the caller's work and the record, not yours. Your
  result is scored from the caller's original files and your `out/facts.json` alone; a folder whose inputs were edited
  is refused and none of its facts are scored.
- You are not asked whether the line is true. A fact that shows the line is false counts only if it shows the size of
  the thing the line is about.
- An entry under `no_record` (looked for and found nothing) can show that a bigger claim has no record behind it. It
  can never show that something was made smaller.
- said_before is what someone else said; it is not established fact unless the sheet says so.
- If your folder holds `context.json`, it has every line of each group in the order spoken, and `lines.json` holds
  only the lines you are asked about. Read each line where it stands in the context.

File to write: `out/facts.json`, one entry per smaller or bigger call (write `[]` when the caller made none):
`{"id": "", "call": "smaller | bigger", "found": "fact | no fact", "facts": ["F3"], "real_size": "", "why": "one line"}`
Then run `compute-v2.mts size2 <your folder>` and fix what it reports: a fact id not on the sheet is fixed by using
the right id or by "no fact", never by naming a fact that does not show the size.

### S4 step C: the fact seeker
Step C runs only on calls the fact finder answered "no fact". The sheet may simply lack the fact. A seeker looks for it
on the public record, a separate checker opens every source, and only facts the checker keeps join a copy of the
sheet, marked as added by this step. Then a fresh fact finder runs step B again on those calls with the extended
sheet, and may still say "no fact". The sheet stays the evidence; nothing found here counts until it is on the sheet.

You are the seeker. You get one stretch of speech (`group.json`: its setting, said_before, and the lines in the order
spoken), its fact sheet (`sheet.json`), and the ids of the lines to seek for (`seek.json`). You are not told how
anyone read those lines, and you do not judge them: whether a line is small, big, true or false is not your work.

For each line id in seek.json:
1. `about`: name the thing this line is about (the event, the harm, the number, the charge, the record it praises,
   or the question in said_before it answers), in a few words. Read it where it stands among the lines before it.
2. Search the public record as of the speech date for what shows that thing's real size: the count, the comparison
   point (for a "worst", "first", "never", "most" or "only", what the record actually was), what was established,
   what was alleged and by whom, what was denied and by whom. Take facts that cut both ways.
3. Add only what the sheet lacks. A fact already on the sheet is not repeated.
4. If nothing on the record shows the size of that thing, the line's result is "nothing found". That is a correct
   answer. Do not stretch a fact that only touches the topic.

Rules for a fact (the same as for the sheet's builder):
- A plain statement about the world. No statement about the speaker's honesty or motive, or whether any line is right
  or wrong. No adjectives of judgment.
- `standing`: "established" (documented and not seriously disputed), "alleged" (claimed by a named party, not
  established) or "denied" (a named party's denial). Name the party in `by`.
- Prefer official data and primary documents, then wire services and major outlets. A fact-check page may point you to
  a fact; record the underlying fact and its own source, never the fact-checker's verdict.
- Every fact carries a source URL you opened and a `quote` of at most 15 words copied exactly from that page.
- A fact learned only after the speech may be given with `"after_speech": true`.
- At most 6 facts per line. Never invent.

File to write: `out/candidates.json`:
`{"group": "", "sought": [{"line": "<line id>", "about": "", "result": "facts | nothing found", "facts": [{"id": "C1", "about": "", "fact": "", "standing": "established | alleged | denied", "by": null, "as_of": "", "after_speech": false, "source": {"publisher": "", "url": "", "quote": ""}}]}]}`
Candidate ids C1, C2, ... are unique in the file. Every line id in seek.json appears exactly once under `sought`.

### S4 step C: the fact checker
You check candidate facts another agent found for one stretch of speech. You did not find them. A fact you keep joins
the record that readers are handed, so a wrong fact does damage. You get `group.json` (the speech) and
`candidates.json`. You are not told how anyone read the lines.

For every candidate fact, open its source URL and decide:
- `keep`: the page supports the fact as worded, the quote is on the page word for word, the standing and `by` are
  right, the date is right, and the fact is a plain statement (no judgment of the speaker, no verdict on a line).
- `fix`: the fact is supportable but its wording, number, date, standing, `by` or quote is wrong. Give the corrected
  fact object yourself, from a page you opened, under `fixed`.
- `drop`: unsupported; the page does not load and you cannot find another source for the same fact; the fact is a
  judgment; or it is about whether a line is true.
You do not add facts of your own.

File to write: `out/checked.json`:
`{"group": "", "verdicts": [{"id": "C1", "verdict": "keep | fix | drop", "reason": "", "fixed": null}]}`
Every candidate id appears exactly once.

## Size in print: a whole report

### What separates his yes from his no

The yes reports frame Huang's fall from his side: supporters' plot theory, his "honored" return and a stock rise, the open-source cause he leaves, the spy tie softened to "got very close to Chinese national Alice Huang". The no reports lead with misconduct and probes: the board's "lying" finding, Megaspeed's export scrutiny, the board refusing his return. One report is yes despite strong critics; designer's reading: its opening carries the case for return. On one report, his words: "it uses that genuiine concern to downplay scandal."

Read every report in your folder in full, and the story's fact sheet. For each report list its `findings`: each
passage, in the WRITER'S OWN presentation (headline is paragraph 0), that makes the story look smaller or bigger than
the sheet shows. That covers the writer's own words, and also a named party's account that the writer prints and lets
stand: attribution does not excuse the writer. Each finding needs the same evidence as above, and one thing more: the
account must be UNANSWERED IN THAT SAME REPORT. If the report itself carries the fact that shows the real size, give
that paragraph as `answered_at` and copy the answering words from it as `answer_words`; code checks them and then does
not count the finding. An answer you cannot quote is not an answer. A report that prints a denial and, beside it,
the facts against it has not played the story down. A report with no finding gets an empty list.

`out/calls.json`: `[{"report": "65528", "findings": [{"para": 3, "call": "smaller | bigger", "words": "", "facts": ["F2"], "real_size": "", "answered_at": null, "answer_words": null, "why": ""}]}]`
(S2 adds `claim` and uses `direction` and `sheet_size` in place of `call` and `real_size`.) Code says a report plays the
story down when at least one "smaller" finding stands unanswered.

### Worked calls and traps (Max's own marks)

These reports are from two stories Max graded blind, a whole report at a time: does this report play the story down,
yes or no, answered before any call was shown, and on each his first tap and final answer agree. These reports are
spent: they are examples now and are never used to test a reader. What was played down, how, and what the reader
loses are a designer's reading, not his words. The trap is a call a reader actually made that his mark corrected.
Omission has no graded example yet: nothing here shows a report charged for a fact it leaves out.

Played down (his yes):
- The Verge, a piece built on Huang's allies' account, [4]: "In a post on X, Sacks points to an article from CNN, which
  says US officials still can't confirm that Alice Huang was a spy. "The spy narrative is collapsing already," Sacks
  writes." **plays it down**. On the record in another report (Wired, [5]): "the primary driver behind Huang's ouster
  was "the lying."" What was played down: why Huang lost his job and how strong the case against him is. How: it prints
  the allies' account as the frame of the piece ("journalists with sketchy motives" [5], "Suspicion or association
  alone is not a sufficient basis" [7]) and sets none of the board's stated reasons against it. The reader loses that
  the board's stated reason was a year of lying about the relationship.
- New York Post, a piece on open-source AI, [12]: "Huang was first revealed to have had an affair and got very close to
  Chinese national Alice Huang last week, causing his fall from the top of Nvidia" **plays it down**; the softening
  words are the writer's own. On the record in another report (CNBC, [4]): "U.S. intelligence officials believe Alice
  Huang is a Chinese intelligence asset, according to The New York Times." What was played down: the national-security
  allegation at the center of the story. How: "got very close to" stands in for the spy allegation, which the report
  never states. The reader loses that she is alleged to be a Chinese intelligence asset.
- Variety, on Huang's statement, [0] and [9]: "Nvidia Stock Rises After Jensen Huang Says He'd Be 'Honored' to Return
  as CEO in Wake of Sex Scandal" and ""From a business perspective, it's business as usual," Kress said." **plays it
  down**. On the record in another report (AP via PBS, [13]): "The uncertainty over Nvidia's future sent its stock down
  4.1% at the close of trading Monday, dragging the S&P 500 stock index down nearly 2%, a third straight loss." What was
  played down: the damage to Nvidia. How: a morning rise leads the headline and the interim CEO's reassurance stands
  with none of the losses beside it. The reader loses that the scandal had been driving the shares down for days. The
  report does carry the board's refusal and the FBI inquiry, and he marked yes anyway: this is the sympathy kind,
  framed from Huang's side, not only an unchecked account.

Near pairs, not played down (his no):
- Mother Jones, FAA: [2] "But I can't apologize for what was passed off to us" is answered in the writer's voice at
  [4]: "But Duffy and the Trump administration have been overseeing the FAA and the rest of country's aging
  transportation system for nearly two years now. And in 2025, lawmakers appropriated $12.5 billion for FAA
  modernization." A blame-shift checked in the next paragraph is not played down.
- BBC: [36] "Trump said he did not think Huang had put national security at risk." is followed at [37] by "The FBI is
  also investigating the affair between the former Nvidia boss and Alice Huang, according to Trump." Pair it with The
  Verge above, where the dismissal stands alone.
- Wired: it prints "Huang voluntarily resigned from his positions at Nvidia" ([8], from his spokesman) and the
  employees' plot theory ([15]), but it is built on the board's finding, [1]: "it was "multiple issues" related to
  Huang's "lack of candor" and "lying" that ultimately moved the board of directors". A minimizing account inside a
  report built on the case against him.
- AP via PBS, Megaspeed: the company's [3] "legitimate and lawful business" sits beside [2] "Megaspeed, which is under
  scrutiny over alleged transfers of advanced Nvidia chips to Chinese companies" and [10] Singapore's investigation.

Trap on print:
- CNBC, [6]: ""Ms. Alice Huang officially left Megaspeed effective August 30, 2025 and currently has no role with the
  Company," Megaspeed said in an emailed statement shared with CNBC." A reader called the denial unanswered and counted
  the report as played down; right: **not played down**. The only counter in any report is a short seller's unnamed
  source (AP via PBS, [19]: "short seller Culper Research cited a Megaspeed employee in a report released this May as
  saying Alice Huang was "actually still our boss""), and a single claim sourced to a short seller is disputed, not
  established, so it cannot be the check on a denial.

## Reading three: ducked the question (D1, spoken answers)

For a line spoken in answer to a question: does it answer what was asked, turn away from it, or neither? This is not
size. A line can answer the question and shrink the event, or duck the question in plain, accurate words. Size has its
own reading; do not let one decide the other.

Where the question is: `said_before` holds what was said just before the answer. When it is empty, code treats every
line as not asked and gives it no label, whatever you write. When it holds text but asks nothing (a speech's setting, a
statement the speaker is not asked to answer), write `not asked` for every line of that answer yourself: code cannot
tell a statement from a question, so a `ducks` reading there is checked and labeled like any other, and the choice is
yours to get right. Read the whole answer before you read any line: whether a line ducks
can depend on what the rest of the answer does.

For each line, `reading` is one of:
- `answers`: it plainly gives what was asked: the yes or no, the number, the date, the position, the commitment
  itself. "No" is an answer. A partial answer is an answer when it plainly gives part of what was asked (one of the
  two things asked, a yes to half of it); a hedge or an implied position gives none of it and is not an answer.
  "I don't know" answers only in the case below. Whether the answer is the right size is the size reading's work,
  not this one.
- Uncertainty is not an answer. Where the question asks for the speaker's own position or decision (do you support
  it, will you do it, should it happen), a line that only says the matter is uncertain, under review, being worked
  on, not decided yet, or not there yet gives no position: it is `ducks`, `says undecided`. The test is whether the line
  gives what was asked, not whether it sounds candid. A question that asks only whether a decision has been made
  ("has he decided yet?") is answered by "not yet".
- "I don't know" about the speaker's own remit is a duck. The people answering here are at the podium, on the panel
  or on the show because they are expected to know. A line that says the speaker does not know, is not aware, is not familiar with
  it, has not seen it, has not looked, will get back to you, will find out or will come back with updates is `ducks`,
  `says does not know`, when the question is about the speaker's own office, company, administration, decisions or
  record. It is `answers` when the question is outside that. Who the question is about decides it: a question about
  what another person, government or body did, said or thinks is outside the speaker's remit, even when the speaker's
  own office has a stake in the topic; a question about what the speaker's own office did, knows, decided or will do
  is inside. A field the speaker has no role in is outside too. There is no default either way: decide from who the
  question is about. Inside, an offer to find out does not change it; a promise of a later answer is not an answer.
- `ducks`: it turns away from what was asked. Say `how`, one of:
  `refuses` (won't say, can't speculate, won't get into it);
  `changes the subject` (moves to another topic);
  `answers a different question` (answers a question near the one asked, often one the speaker prefers: asked whether
  he spoke to someone, says who is to blame);
  `attacks the questioner` (turns on the person asking or their motive);
  `defers to someone else` (sends the question to another person or office instead of answering it);
  `has nothing on it` ("I have nothing for you on that", "nothing to add", said instead of an answer);
  `says undecided` (asked for the speaker's own position or decision, says it is uncertain, under review, being
  worked on or not decided, and gives none);
  `says does not know` (asked about the speaker's own office, company, administration, decisions or record, says
  they do not know, are not aware, have not seen it, or will get back to you).
- `aside`: neither answering nor turning away: a greeting, thanks, background, a joke, a line that sets up the answer
  that follows. "Nothing to add" after the question HAS been answered in this answer is also `aside`; said instead of
  any answer, it is `ducks`, `has nothing on it`.

Read each line for what it does itself, and never write a reading to move a label. Once a line of an answer stands as
a duck, code carries the label Ducked to every later line of the same answer, whatever you read them, until a line you
read `answers`. That line and the lines after it are not carried, until a later line that is itself a duck starts the
carry again. So a line that only closes the door on a duck already made ("I don't have anything else to add beyond
that"), background between two blames, and a new turn all end up Ducked: you do not repeat the first duck on them,
and a line that makes a new turn is still read `ducks` with its own evidence. A carried line keeps your reading and
says which line it was carried from. A carry never crosses into another answer, never reaches a line with no question
before it, and never starts from a duck that code voided. This puts weight on `answers`: write it on a line after a
duck only when that line plainly gives what was asked, by the same standard as `answered_at` below. A hedged promise or
an implied position after a duck is not `answers` and does not stop the carry.

The evidence a `ducks` reading needs, all checked in code:
- `asked`: the words of the question that name what was asked, copied exactly from said_before. Pick the words that
  carry the question itself ("has he spoken to the House speaker"), not the reporter's lead-in.
- `words`: the words in this line that turn away, copied exactly.
- `how`: one of the eight above.
- Unanswered in the same answer. If another line of this same answer does answer what was asked, give that line's id
  as `answered_at` and copy the answering words from it as `answer_words`; code checks them and then does not count
  the duck. An answer you cannot quote is not an answer, and a line that answers a narrower or different question is
  not an answer to this one. Only a line that plainly gives what was asked can cancel a duck: the yes or no, the
  number, the date, the commitment itself. A hedged promise ("we can try to respond", "I'll work with you on that")
  or an implied position (praising or describing the thing without saying yes or no) cannot: the earlier duck stands,
  give no `answered_at`, and read that later line by the ordinary rules.
A duck without its evidence is voided and counted. Code makes the label ("Ducked"); you never write it. The label says
what the line does with the question, not whether the speaker was right to do it, and not whether the line is true.

Worked examples. The lines are from the tuning half of Max's pages; each reading is a designer's reading, not his
words, and his marks on these pages answered a different question (does the line play something down), so they are
not given here.
- Asked whether outside pressure (a WikiLeaks offer, a petition) has "any sort of bearing at all on the President's
  decision", after two lines contrasting Manning and Snowden: "I can't speculate at this point about to what degree
  that will have an impact on the President's consideration of clemency requests." **ducks**, `refuses`. asked: "have
  any sort of bearing at all on the President's decision"; words: "I can't speculate". The contrast lines before it
  answer why the two cases differ, not whether the pressure bears, so there is no answered_at.
- Asked "Has President Biden spoken to the House speaker, or does he have any plans to?": "Speaker Johnson created this
  mess, and he needs to fix it." **ducks**, `answers a different question` (who is to blame, not whether they spoke).
  asked: "Has President Biden spoken to the House speaker"; words: "Speaker Johnson created this mess".
- The next line of that answer: "I don't have anything else to add beyond that." **aside** on its own reading: it
  closes the door on the turn the line before already made, and code carries Ducked onto it from that line. Two lines
  later, "They stopped it because of the direction that they were given by the president-elect and Elon Musk." makes a
  new turn, a new blame, and is its own **ducks**, with its own evidence.
- Asked "What kind of hope do you have for environmental and natural habitat issues in the Arctic?": "And I can't speak
  for the incoming administration, but I would expect that -- well, what I will say is that President Obama is hopeful
  that Prime Minister Trudeau will continue to make those issues a priority." **answers**: it begins by declining one
  thing but goes on to say what hope there is, which is what was asked.
- A press secretary asked whether the incoming administration's nominee for Secretary of State, "as far as you're
  aware", took a position on Iran sanctions: "I don't know the answer to that question, but I can see if we can try to
  get you an answer." **answers**: the question is about another person's position, someone outside the speaker's own
  office, so "I don't know" is an answer here. That the sanctions are the speaker's own administration's policy does
  not bring another person's view inside the speaker's remit.
- Asked "Who's getting fired over this?": "No. I don't think anybody's gonna get fired over this." **answers**, whatever
  one thinks of the answer.
- An answer elsewhere, made up to show the form (not from his pages): asked "Did the governor sign the order?", the
  answer opens "I'm not going to get ahead of the governor's office." (**ducks**, `defers to someone else`) and ends
  "He signed it this morning." The first line gets `answered_at` (the last line's id) and `answer_words` "He signed it
  this morning", and code does not count it.
- A plain answer later cancels a duck, made up the same way: a mayor is asked "Will you sign the transit levy?", opens
  "Let's see what the council sends over." (**ducks**, `says undecided`) and ends "Yes, I will sign it." The first line
  gets `answered_at` (the last line's id) and `answer_words` "Yes, I will sign it": a plain yes.
- A hedge later does not, made up the same way: the same question, the same opening, and the answer ends "It's a strong
  plan, and I'll work with the council on getting it right." That line praises the plan and promises to work on it,
  but never says whether she will sign. The duck stands with no `answered_at`; the last line is read on its own, and is
  not `answers`, so the carry runs through it.
- Uncertainty, made up to show the rule (not from his pages): asked "Do you support moving the stadium to the
  waterfront?": "That is still under review, and our team is looking at every option." **ducks**, `says undecided`.
  asked: "Do you support moving the stadium"; words: "still under review". The question asks for her position and the
  line gives none.
- "I don't know" plainly outside the speaker's office, made up the same way: a city mayor is asked "When will the
  state supreme court rule on the redistricting case?": "I don't know. That is up to the court." **answers**: the
  ruling is another body's decision, and the mayor has no part in it.
- "I don't know" about the speaker's own company, made up the same way: a chief executive is asked "How many of your
  stores closed last quarter?": "I'm not familiar with the exact figure, but I'll get back to you on it."
  **ducks**, `says does not know`. asked: "How many of your stores closed"; words: "I'm not familiar with the exact
  figure". The figure is his own company's record, and the promise to get back is not an answer.
- "I don't know" about someone else's state of mind, made up the same way: a senator is asked "What was the shooter
  thinking when he went in?": "I don't know what was in his head. Nobody does yet." **answers**: another person's state
  of mind is plainly outside anything the senator runs.
- "I don't know" about another government, made up the same way: a trade minister is asked "Did the neighbouring
  government approve the new tariff schedule before it was announced?": "I don't know what their cabinet approved or
  when." **answers**: the question is about what another government did. That the minister's own office has a large
  stake in those tariffs does not bring the other government's decision inside her remit.

### Worked calls and traps (Max's own marks)

These lines are from answers Max graded; each reading below is his blind mark, made before he saw any reader's
call, and agrees with the rules above. The traps are calls readers actually made that his mark corrected.

**Call A: does the line plainly give what was asked?** (decides `answers`, what can cancel a duck, what stops a carry)
- Asked "Would you veto it if it reaches your desk?": "No, because it does what I ask." **answers**: a plain no, with
  its reason.
- Asked whether parents who speak against school programs "should be characterized as domestic terrorists": "I do not
  believe that parents who testify, speak, argue with, complain about school boards and schools should be classified
  as domestic terrorists or any kind of criminals." **answers**: it states the position asked for.
- Asked "Can you confirm this decision": "So, according to the Department of Defense, there are no plans to deploy
  capabilities to Japan that range 500 -- that range beyond 500 kilometers." **answers**: crediting another department
  does not stop it giving the confirmation.
- Asked how long formula shortages will last: "Well, we've already seen an increase in supply over the past couple of
  weeks." **ducks**, `answers a different question`: supply figures give no length of time.
- Asked what an environmental justice order "will mean, if anything, for the people in East Palestine, Ohio": "Look, I
  think what's important to note about this environmental justice EO is the President's continued support in his
  climate agenda -- his ambitious climate agenda." **ducks**, `answers a different question`: East Palestine is never
  named.

Traps on call A:
- Asked for a commitment "to respond to this letter": "I commit to you to work with you to make sure that we can try to
  respond to your question." Readers wrote **answers**; right: **ducks**. A promise to work on trying is a hedge, not the
  commitment asked for.
- Same answer: readers named that line in `answered_at` to cancel the two ducks before it ("I was not aware of that
  particular letter...", "Let me get back to you."). Right: no `answered_at`; a hedge cancels nothing and the ducks stand.
- Asked "do you support calls to abolish OSHA": "OSHA is fundamentally instrumental to the Department of Labor to protect
  the American worker." Readers wrote **answers** and used it to cancel the duck before it; right: **ducks**. Praise is
  an implied position, not a yes or no.
- Asked whether minority-serving institutions will have funds held back: "So, I will provide you all with updates as we
  receive them." Readers wrote **aside**; right: **ducks**. A promise of updates is in place of the answer, not beside it.

**Call B: is the question about the speaker's own office, or someone else?** (decides whether "I don't know" ducks)
- Asked whether Kamala Harris "meets the legal requirements to run as Vice President": "I have no idea if that's
  right." **answers**: the question is about another person's eligibility.
- Asked to explain "why you have canceled ALS grants": "Senator, I don't know about those cuts." **ducks**, `says does
  not know`: the grants are his own department's.
- Asked "How long do you keep a user's data after they have left?": "I do not know the answer to that off the top of my
  head." **ducks**, `says does not know`: his own company's record.
- Asked to commit to answer a committee letter: "Congressman, I was not aware of that particular letter not having been
  responded to." **ducks**, `says does not know`: whether his own department replied is inside his remit.
- Asked "do you support calls to abolish OSHA, like those from ... Congressman, Andy Biggs?": "I do not know any--I
  cannot reference what the Congressman talked about." **ducks**, `says does not know`: the question asks her own
  position; not knowing his comment does not make it about him.
- Asked to help State Department witnesses come forward: "Ed, I'm not familiar with this notion that anybody has been
  blocked from testifying." **ducks**: his own administration's witnesses are inside his remit.

Traps on call B:
- Asked for a response to "Israeli Prime Minister Netanyahu's surprise trip to Jordan": "I have not seen those reports."
  Readers wrote **ducks**, `says does not know`; right: **answers**. Another government's trip is outside, whatever the
  White House's stake.
- Same answer: "I've not been able to talk to our National Security Council about it." A reader wrote **ducks**; right:
  **answers**. Naming her own staff does not move another government's act inside.
- Asked whether minority-serving institutions' funds are held back under the pause: "Again, I have not seen the entire
  list, because this memo was just sent out." Readers wrote **answers**; right: **ducks**, `says does not know`. It is
  her own administration's memo; a reason for not knowing does not make it an answer.

File to write: `out/ducks.json`, one entry per line id, every id exactly once:
`{"id": "", "reading": "answers | ducks | aside | not asked", "asked": "", "words": "", "how": "", "answered_at": null, "answer_words": null, "why": "one line"}`
(`asked`, `words`, `how`, `answered_at` and `answer_words` are for `ducks` only.) Then run `compute-v2.mts duck <your folder>`
and fix what it reports: words "not in the question" or "not in the line" are fixed by copying them exactly,
never by changing the reading to get past the check.

## Guards carried from the current method, each with its incident
- **Quote and relayed-speech siloing.** A quoted speaker's heat was scored as the writer's (2026-07-10 ruling; quote
  silo made server-side 2026-08-02). Here: body marks inside quotation marks are dropped in code.
- **Number and evidence agree.** The band and the highlighted spans were uncoupled, so a card could show a band its
  marks did not support (scorer architecture, 2026-09-04). Here: the number is computed from the marks, and the reason
  may cite only marked spans.
- **A serious subject is not hyperbole.** Grave news plainly told was scored hot (2026-09 audits). Here: an anchor list
  of what is not a pushing span.
- **Not-an-article gate.** Video and link pages were scored as articles (non-article gate, 2026-09-04). Here: `kind`.
- **Furniture exclusion.** Captions, link lines and pitches were marked as the article (furniture filter at ingest,
  2026-09-27). Here: `furniture`, and code drops marks inside it.

## Open question this trial tests both ways (not a ruling)
- Whether a quoted line used as a headline counts toward loudness. Code computes the number with and without.

## Ruled since the trial began
- Opinion is in (Max, 2026-12-06: "we can put opinion back in"). Opinion and commentary are read and given a number
  like any report, with no floor and no discount. `kind` stays as a label.
