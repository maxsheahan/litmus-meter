# Narration: bad examples (rejected or corrected lines) and the copy rules that bind narration

Mined 2026-12-03 from the record. Old lines are verbatim from the `lines.md` or script file that held them. "Max:" marks words he typed; "relayed" means another session reported them; "inferred by the record" means no words of his exist for that change.

Abbreviations: HUB = `/Users/maxsheahan/Second Brain V2/Projects/LITMUS/LITMUS.md`; W = `~/litmus-shorts-work`; transcripts are `~/.claude/projects/-Users-maxsheahan-LITMUS2/<session>*.jsonl:<line>`.

## Part 1. Rejected or corrected lines

### R1. Ending on heat alone (Huang, line 5)
- **Bad:** "The language stayed cool. One point nine out of five." (W/huang/vo-v2/lines.md:6; also vo-v3/lines.md:8)
- **Max:** "good draft. i am not certain if the language stayed cool is the best ending. it stayed cool but... ; what would you recommend?" (transcript 9b5d5e16:794; HUB:275)
- **Good:** "The language stayed cool, one point nine out of five. Calm is not the same as straight." (W/huang/vo-v4/lines.md:8)
- **Why:** a calm heat number heard last reads as the verdict when the count says the opposite.

### R2. Naming the wrong thing as "made smaller" (Huang, line 3)
- **Bad, voiced:** "Made smaller: the charge that Mega Speed diverted chips to China." (W/huang/vo-v1/lines.md:5; vo-v2/lines.md:5)
- **Bad, on screen for claims 1 and 2:** "his previous disbelief in chip diversion" (HUB:230, HUB:26).
- **Max:** "is it his disbelief he is making smaller or his and his company's actions?" (transcript adac2798:739); then "hold it until the label key exists." (adac2798:1198; HUB:230). Then "opus lable" (9b5d5e16:500; HUB:232).
- **Good:** "Made smaller: NVIDIA's responsibility for its chips smuggled to China." (vo-v4/lines.md:6)
- **Why:** the target is what the speaker's own answer shrinks, judged with who is speaking; Huang's reading was about his company's responsibility, not a customer.

### R3. Count first, style second (Huang v1 order)
- **Bad order:** "Jensen Huang made six claims. All six played it down." then "He conceded, then pivoted to complexity." (W/huang/vo-v1/lines.md:3-4)
- **Changed to:** style first, then count, "order follows the card" (vo-v2/lines.md:1). Inferred by the record: a session change to match the card, not a Max ruling.

### R4. A long sign-off over a short end card
- **Bad:** "LITMUS. Read the method at litmustimes dot com." (vo-v1/lines.md:7)
- **Changed to:** "LITMUS. Litmustimes dot com." because the "close shortened to fit the 3.2 s end card" (vo-v2/lines.md:1; inferred by the record).
- **Related, Max:** "render video with litmustimes.com ; they will not be able to remember a long url for the story" (9b5d5e16:2234; HUB:233). Never speak or show a long address.

### R5. Warren draft lines that were replaced before voicing
- **Bad:** "Jensen Huang restated his belief and declined a yes or no." / "Made smaller: the charge that his no-diversion statements were false." / "Twice, he answered that his statements were truthful." (W/warren/VO-SCRIPT.md:7-10)
- **Why (inferred by the record):** the "Made smaller" target came from a line outside the Short's window, an audit FAIL (W/out/shorts-audit-v1.md:12); line 4 invented a move: the long-form tags exactly one Selective answer in the window and the builder had "hard-coded `moves: []`", wrongly saying "the long-form shows no move tags" (shorts-audit-v1.md:13). The draft also restated an answer instead of naming a move.
- **Voiced instead:** "Made smaller: the charge that his earlier statements about chip diversion were lies." / "Once, he answered a narrower question." (W/warren/vo-v1/lines.md:6-7)
- **Max on the cause:** "jesus thes are amateur mistakes" (transcript f28bf665:989; W/WORKFLOW-shorts.md:103).

### R6. Narration that names the style but never the move (long-form)
- **Bad:** each long-form report card spoke one style sentence, e.g. "The reading. Proportionate, one point one. He concedes, then gives background. Four of thirteen claims made the charge smaller." (W/huang-long/vo-long-v1/lines.md:28)
- **Max:** "narrator in long form does not say his moves" (HUB:255; memory longform-notes-next.md:10).
- **Rule going forward:** "Each report card's narration names the move, not just the style sentence." (W/WORKFLOW-longform.md:224).

### R7. Ad wording that a later reading contradicted
- **Bad:** "Four told it straight." (W/ad/script-AD-v5.md and v6)
- **Why (inferred by the record):** PR #21 put played down live on the Iowa story's BBC News and The Hill reports, "contradicting 'Four told it straight'" (memory litmus-ad-voice.md:16).
- **Changed to:** "Four kept it calm." (script-AD-v9.md, v10.md). Lesson: say only what the reading measured (heat is calm), never a broader verdict (straight).

### R8. Ad wording that implied LITMUS ignores lean
- **Bad:** "LITMUS reads the coverage, outlet by outlet, and scores the language, not the side." (script-AD-v5.md:12)
- **Max:** "we do mesaure the lean. so we score the words, not just the lean/side?" then "go with your rec" (HUB:244).
- **Good:** "... scores the language, whatever the side." (script-AD-v6.md:12). Reason given to him: "not the side" next to the Left/Center/Right chart "reads as 'we ignore lean'" (HUB:244). Scope: the ad. The Shorts package template still says "LITMUS scores the language, not the side." (W/WORKFLOW-shorts.md:273); see Part 3.

### R9. Ad whisper lines rewritten, then restored
- **Bad:** "But calm is not always straight." / "Two of the calm ones were built on the Army's case. LITMUS flags that too." (W/ad/script-AD-v9.md)
- **Max:** "i liked our previous script's method" (script-AD-v10.md:1).
- **Good:** "But the news doesn't only shout. Sometimes it whispers." / "A report passes along "nothing to see here." LITMUS flags that too." (script-AD-v10.md:8-9)

### R10. Lines cut for length (ad)
- **Cut:** "Proportionate at one end. Hyperbolic at the other." and "A report passes along "nothing to see here," without the facts that say otherwise. LITMUS flags that too." shortened (script-AD-v3.md vs v4.md).
- **Max:** picked "Trim two lines (Recommended)" after v3 measured 42.2 s against the 35 s cap (HUB:244). Lesson: a line the screen already shows is the first to cut.

### R11. Words that read broader than the answer
- **Bad (on the long-form scorecard, same rule for narration):** "HE ADMITTED: Nvidia chips are being smuggled into China" reads broader than his concession to Scott (W/WORKFLOW-longform.md:218; HUB:254). His words were "computers are being smuggled with our chips in it".
- **Bad (Short description, v9):** "every claim that follows makes it smaller" is loose: "the admission is one of the six, and 'it' is unclear" (HUB:274).
- **Rule:** "Word admissions as narrowly as the answer that made them" (WORKFLOW-longform.md:218).

### R12. Pronunciation
- **Written for the voice:** "Mega Speed" as two words "for pronunciation only" (W/huang/vo-v1/lines.md:2). NVIDIA must sound "en-vidia" (Max, 9b5d5e16:1938). Write the line so the voice says it right, and have it heard once.

## Part 2. Public-copy rules that bind narration

1. **Scoring claims.** Max, 2026-10-08: "scoring for litmus is better, not unproven, but not perfect." Never call scoring accurate or calibrated, never unproven (HUB:184). Shorts copy form: "The scoring is better than it was, but not perfect." (W/WORKFLOW-shorts.md:273). Long-form narration said "LITMUS scoring is imperfect." (vo-long-v1/lines.md:12).
2. **Tone judges the writer's framing, never quoted speakers** (HUB:182, standing since 2026-07-10). On the meter this is a live speaker's own words; the Short scores the speaker, never the asker (no ruling yet on scoring the asker; W/huang/10x-session-1.md:119).
3. **Heat and played down are separate.** Heat is how loud the wording is; played down is what the answer did to the question (HUB:221). Never let a heat word stand in for the count (R1).
4. **Allegations are the asker's charge, never fact.** "Assert no knowledge, espionage, cover-up or causation. Never call Alice Huang a spy." "Allegations are worded as the senator's charge, never as fact." (W/WORKFLOW-longform.md:27-30; W/huang-long/BRIEF.md:21).
5. **A reading is not a verdict on the facts.** "A reading scores the language of an answer. It does not prove what he knew." (vo-long-v1/lines.md:16).
6. **Counts say what they count.** The Short's count (claims) and the story page's count (reports) are different numbers; never word one so it reads as the other, and do not quote the story page's counts (W/WORKFLOW-shorts.md:285-288; HUB:258).
7. **American spelling** (W/WORKFLOW-longform.md:29).
8. **No contradictions with the card.** Every narrated fact comes from the spec (W/WORKFLOW-shorts.md:201). Before claiming a narration-vs-card mismatch, check the data file, not the tile (W/WORKFLOW-shorts.md:347).

## Part 3. Conflicts in the record (flag to Max, do not resolve silently)

- **"Played it down" vs "made smaller".** W/WORKFLOW-longform.md:28 says: 'Never "played it down"; on screen say "made smaller".' No typed word of Max's was found as the source. The published Shorts narrate "Six claims. All six played it down." and Max said "i want to keep all narration" (HUB:235). The long-form narration uses "made the charge smaller".
- **"not the side" vs "whatever the side".** Ruled for the ad only (R8); the Shorts package template still uses "not the side".

## Count

Part 1: 12 rejected or corrected items (R1 to R12). Nine carry Max's own words (R1, R2, R4, R5, R6, R8, R9, R10, R12); two are inferred by the record (R3, R7); one comes from a builder's flag recorded in the hub (R11). Only R1, R2 and R6 are narration lines Max himself objected to; the rest are ad lines, draft lines or causes. Part 2: 8 binding rules. Part 3: 2 open conflicts.
