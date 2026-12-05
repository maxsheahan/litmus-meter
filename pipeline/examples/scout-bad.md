# Scout: bad examples (rejected, dropped, or trouble-causing exchanges and picks)

Mined 2026-12-03 from the record. "Max:" marks words he typed. "Relayed" means another session reported them. Anything not in his words is labeled "inferred by the record" or "assistant's reasoning", with its citation.

Abbreviations: HUB = `/Users/maxsheahan/Second Brain V2/Projects/LITMUS/LITMUS.md`; W = `~/litmus-shorts-work`; transcripts are `~/.claude/projects/-Users-maxsheahan-LITMUS2/<session>*.jsonl:<line>`.

## Part 1. Exchanges that were rejected or never posted

### B1. Thompson and Mullin, House Homeland Security, 2026-11-18 (rendered, never posted)
- **What:** Rep. Thompson's charge and Sec. Mullin's reply on the FAA ground stop, C-SPAN3 via the Internet Archive (HUB:449, HUB:448).
- **Why it failed, Max's words:** "i also dont agree with the scoring"; "mulwyayne is doing the trumpy thing where nothing is wrong and everythig is a great success"; "i thought thompson was grounded too and am questioning our scoringmehanism" (HUB:448). Outcome in the hub: "Do NOT post a short on these scores." (HUB:105).
- **Also, Max:** "dude i thought i was clear that these need the actual ideo baked in" / "not just lines ad audio" (HUB:448). A pitch must have downloadable footage, not audio only.
- **Lesson for the Scout (inferred by the record):** if the obvious reading of an exchange and the meter's reading disagree, the exchange is not ready to publish. Calm self-congratulation over a failure scored as proportionate; plain accusation scored as heat (HUB:448).
- **Source quality:** Internet Archive footage was 640x360 and "soft at 960 wide" (HUB:448).

### B2. Four of the six clips first named on 2026-11-18 (stale)
- **What:** Mullin on Fox Nov 15, Van Hollen on MS NOW Nov 12, O'Donnell on MS NOW Nov 3, Hannity on Fox Nov 4 (HUB:449).
- **Why, Max's rule:** "these need to be from today or yestradyas news when they post" (HUB:449). All four "fail the freshness ruling".
- **Also Max, same session:** "i want a a pebulican or something on the faa grounding or everything being shut down or breaking" (HUB:449). The Scout should look where the breaking story is.

### B3. Trump on Putin, "friend to America", press conference 2026-11-20 (several drafts, never posted)
- **Why dropped, Max's words:** "we need new primary source for new video" (HUB:217; transcript 9bfbeafa:448).
- **Trouble it caused (inferred by the record):** a mishearing ("Rewind the election" for "Re-win the election") until Max's ear settled it (HUB:414); three meter calls differed from his grades (HUB:421); heat and direction disagreed (4.0 Running Hot while 10 of 18 played it down) and Max asked to "reconcile running hot with downplaying" (HUB:400). An earlier pick, "tapping", rested on a wrong count of 1 of 18 (HUB:216).

### B4. Kennedy, "Does this amuse you?" (1:32:41 to 1:34:51, Huang hearing)
- **Status:** passed over for the red-flags exchange. Max picked "Red flags" in a question dialog (W/huang-long/cutdowns-v1-DRAFT.md:45-47).
- **Reason (assistant's reasoning, not Max's):** "the senior-employee exchange rests on a fact the record leaves disputed (still employed or not), which a Short cannot carry fairly" (cutdowns-v1-DRAFT.md:43).
- **Lesson:** an exchange whose meaning depends on a disputed fact needs context a Short cannot give.

### B5. Hassett's other three Face the Nation exchanges (not picked)
- **What:** McCaul's "profit over national security" charge (7 of 7), reinstating a CEO whose chips were smuggled (3 of 3), code of conduct and the affair (2 of 4) (transcript 9bfbeafa:576).
- **Why (assistant's caveat, not Max's words):** "The sweep counts are suspicious. 7 of 7 and 3 of 3 come from the newly wired second reading"; the code-of-conduct group had the next question's answer attached to it by a script error (9bfbeafa:576).
- **Lesson:** a perfect count on a short answer is a reason to check, not a reason to pick. A group that swallows the next answer is a segmentation bug.

### B6. Kennedy left out of an early long-form cut
- **Max:** "is kennedy in this video??? his is the most engaging part." (HUB:255).
- **Lesson:** before pitching, rank by what engages (the asker's grilling), not only by the count. Check the pitch against the strongest material in the event.

### B7. Opening-card drafts that were not engaging
- **Max:** "neither of these are engaging and viral sounding. to be fair we are litmus and cant lean on explosive language. what is the most daming line from this?" (adac2798:2165; HUB:238). Passed over: "6 of 6 claims played it down" and "He admits it. Then watch where the blame goes." (HUB:239, HUB:240).
- **Lesson for the pitch:** carry the speaker's own most damning line; the count is not a hook.

## Part 2. Process failures a Scout must avoid

Each with the record's words.

1. **The lead-in changes the count.** With only Scott's question and no lead-in, Huang reads 2 of 6; with the lead-in, 6 of 6 (HUB:284). The pitch must give the full question and its lead-in window.
2. **Cut points planned from caption times fall mid-word.** Kennedy's planned out-point "was mid-word ('MSS' ends ~5805.75)"; moved +0.55 s, and a second point moved +2.62 s (W/kennedy/RENDER-v1.md:7-8; W/WORKFLOW-shorts.md:67, 334). Pitch windows are approximate; the Producer measures silence.
3. **A first clip ended before the close it needed.** The 70 s Huang clip "ended before Scott's 'Thank you very much.'" and had to be re-cut (W/huang/PIPELINE.md:89). Pitch with handles on both sides.
4. **Wrong source label.** "A machine transcript was called 'the Senate record.'" (W/WORKFLOW-shorts.md:72, 335). Whisper is a machine transcript; say so. The Huang close caption came from Whisper ("Thank you very much.") versus the meter's Deepgram ("Very much."), "not an official Senate record" (HUB:237).
5. **Misheard names in machine transcripts.** "Miss Wong" for "Mr. Huang", "mega speed" for "Megaspeed" (W/huang/PIPELINE.md:94); "make a speed" (W/huang/candidate-clips.md:12); Van Hollen spelled "Vihal" by Whisper (HUB:272); "Mullen" for "Mullin" (HUB:449). Every name in a pitch is checked against an official page.
6. **The same question transcribed two ways in two runs.** "rather it's mega speed" / "that there's mega speed" (W/huang/10x-session-1.md:24-25). The garbled form reached the screen: "Do you believe that there's Megaspeed or someone else that chip smuggling is taking place?" (W/huang/10x-session-1.md:34-35; first line of W/huang/spec-v10c.json).
7. **Unidentified asker.** The 1:54:38 asker was unnamed until Max: "find the unnamed senator. you can do it", then identified as Warnock by attributable source, "not face or plate" (HUB:269), and by Max from frames: "that is warnock" (HUB:266). A pitch never ships with an unnamed speaker.
8. **Speaker names carried forward.** "a 'keep the last named speaker' rule put Kennedy's 'What was the first clue, Sherlock?' under HUANG on screen. Never carry a name forward." (W/WORKFLOW-longform.md:98).
9. **Blurring two threads.** "Two affairs are in the record ... Never blur them." "Two sets of forms ... Never blur them." "The legal advice came AFTER the recent article" (W/huang-long/BRIEF.md:22-24).
10. **A label or window drawn from outside the clip.** Warren's "Made smaller" came "from a line that is not in the Short" (W/out/shorts-audit-v1.md:12). The pitch's charge must be stated inside the window.
11. **A party label wrong.** The builders drifted on "Sen. John Kennedy (R-La.)" (W/WORKFLOW-shorts.md:104, 131); labels are checked against senate.gov (W/out/shorts-audit-v1.md:77-78).
12. **Story address and counts moved within the hour.** The Huang story page moved and its counts changed twice on 12-03 (W/WORKFLOW-shorts.md:288-291, 346). The pitch links the permanent address and quotes none of the page's counts.

## Part 3. Sources to prefer, flag or avoid

- **Official government archives are the proven source** (senate.gov ISVP for the Huang hearing; W/huang/candidate-clips.md:3). The pasted Huang brief called this "Public-domain government footage" (transcript adac2798:27, a drafted brief, not Max's words).
- **Network footage** (CBS for Hassett) was used and published; its rights were not discussed anywhere in the record found. Flag it in the pitch.
- **Internet Archive TV news** was used once (B1) and flagged: "LITMUS removed its Internet Archive article fallback on 2026-09-13; this is broadcast audio for shorts, a different use, flagged to Max" (HUB:449). Low resolution (640x360).
- **Paywalled text is out.** Project memory archive-fallback-removed (MEMORY.md index) records that WSJ-class text needs a license, not a workaround (paraphrased; that file's own spelling differs).

## Part 4. Assistant recommendations a Scout may weigh (NOT Max's rulings)

From W/huang/10x-session-1.md (written by a session, never ruled):
- "The meter has never been seen to say anything but 'played down.' Hassett read 10 of 10, Huang reads 6 of 6." (lines 18-21). It recommends exchanges "where the count is mixed" (line 69). Warren 2 of 4 and Kennedy 2 of 7 later showed mixed counts.
- "Only the witness is scored" (lines 26-28). Whether the questioner is scored is listed as Max's call (line 119), unruled.

## Count

Part 1: 7 rejected or trouble exchanges and picks (B1 to B7). Part 2: 12 process failures. Part 3: 4 source notes. Part 4: 2 unruled recommendations.
