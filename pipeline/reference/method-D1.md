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

Blame is a duck (Max, 2026-12-18; enforced by `pipeline/tools/blame_gate.py`, not by this reading). Asked about the speaker's own
department, record or conduct ("if your department has done such a swell job ... how did China get the chips?"), a line that
answers by pointing at a predecessor or another party ("the Biden administration approved an H-800 chip") turns away from the
question: `ducks`, `answers a different question`. Describing what the other party did is not an account of what the speaker's own
office did. The blame run ends at the first line that speaks for the speaker's own office. A line the size reading calls played
down or played up keeps that call as well.
