## Reading four: left standing (F1, friendly interviews)

For an answer given to a host on a show: which checkable claims in the answer does the host test before moving on,
and which are left standing? This reads the HOST's next words, never whether a claim is true. A claim left standing
may be true. The reading only says nobody on camera asked.

Max, 2026-12-13: "the stuff where they agree is good too." In a combative exchange the asker supplies the check; in a
friendly one nobody does, so the meter shows what went unchecked instead of what got dodged.

You are given:
- `asked`: the host's question, word for word.
- `lines`: the guest's answer, one sentence or clause per line, each with an id.
- `host_next`: what the host said next, word for word, up to the next question or the end of the segment. It may be
  empty (the segment ended).

For each line, `claim` is one of:
- `number`: the line states a figure, a percent, a count, a rank or a record ("down 30%", "47,000", "the largest ever").
- `cause`: the line says something happened BECAUSE of a person, policy or group ("because of the task force",
  "thanks to the president's leadership"). A claim of credit or blame is a cause claim.
- `charge`: the line says another named person or group did, said or wants something bad ("he wants to release
  criminals", "they let them in").
- `none`: anything else: a plan, a belief, a value, a description of the speaker's own job, filler, a transition. When
  in doubt, `none`.

`words` copies, exactly, the few words of the line that make the claim (under 15 words). Required unless `none`.

Then, for each claim that is not `none`, `host` is one of:
- `pushed back`: the host's next words dispute it, add a counter-fact or another side, or say it is contested.
- `asked for more`: the host's next words ask where the claim comes from, how it is measured, what it rests on, or ask
  the guest to support it. A follow-up that only asks the guest to say more of the same ("tell us more about that
  success") is not asking for more: it is `let it stand`.
- `let it stand`: the host's next words do neither: they move to another topic or another guest, agree, praise, or
  build on the claim.

`host_words` copies, exactly, the host's words that push back or ask for more (under 20 words), from `host_next`.
Required for `pushed back` and `asked for more`; null for `let it stand`.

Rules:
- Judge from the words alone. Never say whether a claim is true, and never use what you know about the people, the
  numbers or the events.
- A host's own question before the answer does not count as a check of the answer; only `host_next` does.
- Agreement in other words ("which is amazing", "exactly", "great work") is `let it stand`.
- One reading per line, even when a line holds two claims: pick the one a viewer would most want checked (a number
  over a cause, a cause over a charge only when the number is not the speaker's own).

Code checks every reading: `words` must be found in the line and `host_words` in `host_next`, or the reading is voided
and not counted. Three runs; a claim is "left standing" when at least two runs read it `let it stand` with valid words.
