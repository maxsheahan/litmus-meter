# Scout: good one-shots (exchanges that became published LITMUS videos)

Mined 2026-12-03 from the record; nothing here is invented. Every example is an exchange that was published. "Max:" marks words he typed. "Relayed" means another session reported his words and this record did not hear them. "Assistant" means a session's own reasoning, never his.

Abbreviations: HUB = `/Users/maxsheahan/Second Brain V2/Projects/LITMUS/LITMUS.md`; W = `~/litmus-shorts-work`; transcripts are `~/.claude/projects/-Users-maxsheahan-LITMUS2/<session>*.jsonl:<line>`.

## Fields every Scout pitch must carry

Taken from what the five published examples needed before they could be built. The source of each field is in brackets.

1. **Story and why it is news today.** Max, 2026-11-18: "these need to be from today or yestradyas news when they post" (HUB:449). Huang was posted the day of the hearing; Hassett the day after the broadcast.
2. **Official source URL and the exact window.** Give hearing or broadcast seconds for in and out, measured, not read off captions (W/WORKFLOW-shorts.md:63-67). Name the source type: official government archive, network's own stream, or third-party archive.
3. **The asker's full question, including the lead-in.** The count moved from 2 of 6 to 6 of 6 depending on whether the lead-in was supplied (HUB:284). If the lead-in sits outside the clip, give its window too (W/huang/PIPELINE.md:92).
4. **The speaker's answer lines, word for word, from the named transcript.** Say which transcriber produced them ("Whisper small.en machine transcript"), never "the Senate record" (W/WORKFLOW-shorts.md:72, 335).
5. **The single most damning line in the speaker's own words.** Max: "what is the most daming line from this?" (transcript adac2798:2165). This becomes the opening card.
6. **The charge on the table, in the asker's terms.** The meter judges the answer against the question; the Short counts claims that make the charge smaller.
7. **Both speakers' names, titles, party and state**, checked against senate.gov or the program's own page (W/WORKFLOW-shorts.md:260).
8. **Length estimate** under 180 s for the Short (W/WORKFLOW-shorts.md:159).
9. **Known traps:** disputed facts, two similar threads that could blur, interruptions, crosstalk (W/huang-long/BRIEF.md:21-24).

---

## G1. Hassett on inflation, Face the Nation (first published meter Short)

- **Public:** youtube.com/shorts/B1qxiY6R1ME, public 2026-11-30 (HUB:229, HUB:317).
- **Story:** Kevin Hassett defends tariffs and inflation on CBS Face the Nation, 2026-11-29. Scored the next day.
- **Source:** CBS News Face the Nation, 2026-11-29. Full episode taken from CBS's own stream (the page `https://www.cbsnews.com/news/face-the-nation-full-transcript-11-29-2026/` carries the HLS `og:video:url`; W/hassett/ftn-2026-11-29.html:57, 83). Not public domain: network footage.
- **Window:** broadcast 00:17:17.5 to 00:18:27 (W/huang/PIPELINE.md:18); voice in the clip 18.08 to 68.66 s (W/hassett/spec-v14.json `voice`).
- **Question (spoken, from the meter's Deepgram transcript):** Nancy Cordes: "Aren't these tariffs gonna contribute to the high inflation we're already seeing at least in the short term?" Then on camera: "Wait. Inflation has come way down?" ... "It actually rose. It's 3.8%." (W/hassett/spec-v14.json `lines`). Pinned on screen as the shorter "Aren't these tariffs going to add to inflation, at least in the short term?" (spec `asked`).
- **Answer, first line:** "Well well, first, inflation has come way down."
- **Result:** 10 of 10 claims played it down; style "Selective data and pivot to growth"; heat 3.0 Mixed Signals; Cherry-picking and Red herring named (spec-v14 `report`; HUB:226).
- **Why it was picked (assistant's pitch, not Max's words):** "Cordes pushes back on camera, so viewers see the charge, the answer, and the meter together. The meter scores words, not truth, and her own pushback supplies the check, which is cleaner than the meter appearing to fact-check him." (transcript 9bfbeafa:576).
- **Max's words around the pick:** "we need new primary source for new video" (9bfbeafa:448; HUB:217); asked which source: "today is november 30th. find new stories and interviews" (9bfbeafa:507); after the pitch: "wtf. find a video and run it on the video like we did in the past" (9bfbeafa:603). Final: picked "Yes, v14 is final" (HUB:338). Title he picked: "Inflation is 3.8%. We scored how Hassett played it down" (HUB:229); his title brief: "concise title that shows value of litmus and has a trending topic in it" (9bfbeafa:2556).
- **What it teaches:** an interviewer who states the counter-fact on camera makes the minimizing visible without LITMUS asserting the fact itself.
- **Measured audience (small sample):** 31 views, average view 0:40 of 1:16; about 43% still watching when the report card starts, about 8% at the end card (HUB:284).
- **Not picked from the same episode** (see scout-bad.md B5): McCaul charge, reinstating a CEO, code of conduct.

## G2. Huang on chip smuggling, Senate Banking, Scott's question (standalone Short)

- **Public:** youtube.com/shorts/Qv4A-h9xdBw, made public by Max himself 2026-12-03 ("it's public", transcript 9b5d5e16:2578; HUB:259).
- **Story:** Nvidia CEO Jensen Huang testifies under oath to the Senate Banking Committee, 2026-12-03, on chips reaching China and Alice Huang/Megaspeed. Posted the same day.
- **Source:** official Senate Banking archive, ISVP filename banking120326, 720p: `yt-dlp -f 712 "https://www.senate.gov/isvp/?comm=banking&type=arch&filename=banking120326"` (pasted brief, transcript adac2798:27; W/huang/candidate-clips.md:3). U.S. government footage.
- **Window:** hearing 38:20 to 39:30 first cut (70 s); re-cut 2296 to 2382 s then trimmed 4 to 82 s so the close was inside (W/huang/PIPELINE.md:89-90); final footage ends at clip 68.53 s after "...comply with export control laws." (W/huang/spec-v10c.json `voice.cut_note`). Lead-in 38:00 to 38:20 is outside the clip and was transcribed separately and joined to the question (W/huang/PIPELINE.md:92).
- **Question:** Tim Scott: "Do you believe, rather as Megaspeed or someone else, that chips smuggling is taking place?" (Whisper base, W/huang/candidate-clips.md:64); pinned as "Do you believe chip smuggling is taking place, by Megaspeed or someone else?" (spec-v10c `asked`).
- **Most damning line (opening card):** "Regretfully, I do believe that computers are being smuggled with our chips in it." (HUB:238).
- **Result:** 6 of 6 claims (Short rule, one run, repeated three times identically, HUB:284); made smaller "NVIDIA's responsibility for its chips smuggled to China" (Opus label, HUB:232); style "Concedes, then pivots to complexity"; heat 1.9 Grounded; Selective answer x2.
- **Max's words on why the answer reads as played down:** "the computer line is not straight because it is shifting the blame from nvidia to the makers and distributers of computers" (adac2798:361; HUB:230). And: "is it his disbelief he is making smaller or his and his company's actions?" (adac2798:739).
- **Max's words on the hook:** "neither of these are engaging and viral sounding. to be fair we are litmus and cant lean on explosive language. what is the most daming line from this?" (adac2798:2165); picked "B", the admission quote (9b5d5e16:1753; HUB:238).
- **Who picked the exchange:** the pasted build brief says "Max picked this exchange and picked 'Short, settled format'" (adac2798:27). That brief was drafted by another session; no typed word of Max's choosing it was found in the transcripts searched. Treat as unverified.
- **What it teaches:** an admission followed by a pivot is the strongest shape; the hook is the speaker's own words, so LITMUS adds no loaded language.

## G3. Warren "was that a lie?" (cutdown Short from the long-form)

- **Public:** youtube.com/shorts/vTDqGR6vf5A, 2026-12-03 18:29 PST (HUB:253).
- **Source:** same Senate archive file. **Window:** hearing 2819.58 to 2887.0 s plus 2890.6 to 2917.1 s (one crosstalk trim kept from the long-form), +1.2 s frozen frame (W/warren/spec-v2c.json `voice.cut_note`); 0:46:59.6 to 0:48:37.4 (W/huang-long/cutdowns-v1-DRAFT.md:36).
- **Question:** Elizabeth Warren: "So what I want to know now is, when you made that statement two months ago, was that a lie?" then "Was that a true statement? There's just an easy yes or no here." (spec-v2c `lines`).
- **Answer lines:** "It was not a lie." / "It is my belief that Megaspeed had not diverted chips to China." / "I made truths, I made statements that were truthful." / "In the context of your question, statement I'm making is truthful."
- **Result:** 2 of 4 made smaller (strict rule); style "Restates belief, declines yes or no"; heat 1.3 Proportionate; Selective answer x1.
- **Max's words:** "his interactions with warren and kennedy" (30912ac5:15); "we need warren, kennedy, scott" (30912ac5:2449); "when long form video is done we need to chop it to a streamlined 5 minute video and shorts for warren and kennedy" (f28bf665:15).
- **What it teaches:** a yes-or-no question the witness will not answer yes or no is a clean Short even when most lines score straight. A mixed count (2 of 4) shows the meter does not always pin.

## G4. Kennedy red flags (cutdown Short from the long-form)

- **Public:** youtube.com/shorts/35U5f_Zztnk, 2026-12-03 18:35 PST (HUB:252).
- **Source:** same Senate archive file. **Window:** hearing 5724.40 to 5805.95 s and 5861.30 to 5920.02 s, one jump cut at clip 81.55 s (W/kennedy/RENDER-v1.md:6-9; W/kennedy/spec-v6.json `voice.cut_note`). 2:51 with narration, under the 180 s ceiling.
- **Question:** John Kennedy's setup ("We have an attractive Chinese businesswoman, 20 years your junior, who's buying billions of dollars worth of NVIDIA chips ... and on top of that she wants to have sex with you. That didn't raise any red flags?") and "None of this raised a red flag? Did you have your security services vet her?" (spec-v6 `lines`, `asked`).
- **Answer lines:** "No red flags from our work with Megaspeed was ever raised to me, sir." / "I have learned about the MSS." / "I did not believe she was a spy." / "Clearly, I should have been more careful." / "I don't know if anybody vetted her, sir." / "When I started going to China 25 years ago and NVIDIA was building video game chips, my habits did not change."
- **Result:** 2 of 7 made smaller (strict rule); made smaller "the question of why he saw no red flags"; style "Concedes, then gives background"; heat 1.1 Proportionate.
- **Max's words:** "is kennedy in this video??? his is the most engaging part." (HUB:255; memory longform-notes-next.md:13). He picked "Red flags" over "Does this amuse you?" in a question dialog (W/huang-long/cutdowns-v1-DRAFT.md:45-47).
- **Why red flags over the alternative (assistant's reasoning):** "it is the Alice Huang thread the story is about; the senior-employee exchange rests on a fact the record leaves disputed (still employed or not), which a Short cannot carry fairly" (W/huang-long/cutdowns-v1-DRAFT.md:43).
- **What it teaches:** the asker's vivid, specific setup is the engagement; Max ranks the senator's grilling as the draw.

## G5. The whole Huang hearing (long-form, for scale)

- **Public:** youtu.be/ng4ddwjv8cY, 24:27, eight exchanges (HUB:254).
- **Max's words on what makes an exchange worth showing:** "half the appeal is seeing these senators rip into him and we dont get the minimizing without the questions. happy to push the time linger to fit this" (HUB:273; W/huang-long/BRIEF.md:11). "this is a wtergate level story and i want to capture as many angles of it as posible" (BRIEF.md:9). "affair leads to chips to china, his downplaying the affair (i was not in love, legal counsel told me not to report) are jsut as relevant." (BRIEF.md:10).
- **Exchanges kept (eight):** Scott smuggling, Warren assurances, Van Hollen, Kennedy red flags, Ricketts, Cortez Masto, Gallego, Cramer (HUB:261). Max: "ok i agreee with everything" to the cut recommendations.
- **Unused candidate from the same hearing:** D, Cortez Masto on the clearance (W/huang/candidate-clips.md:115-131). It is in the long-form, not a Short. Not rejected; no Short was asked for.

## Count

Five published exchanges or sets (G1 to G4 are Shorts; G5 is the long-form). Two distinct stories (Hassett inflation; Huang hearing). Four of the five come from one hearing on one day.
