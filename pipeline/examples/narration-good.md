# Narration: good one-shots (scripts that were voiced and published)

Mined 2026-12-03 from the record. Lines are copied verbatim from the `lines.md` the voice was generated from. "Max:" marks words he typed; "relayed" means another session reported them. Each script says how far Max approved it: some wording was approved line by line, some was only approved as a format.

Abbreviations: HUB = `/Users/maxsheahan/Second Brain V2/Projects/LITMUS/LITMUS.md`; W = `~/litmus-shorts-work`; transcripts are `~/.claude/projects/-Users-maxsheahan-LITMUS2/<session>*.jsonl:<line>`.

Voice for every script below: LITMUS Anchorman (R2 V3), hbl1ApCfXrFbjNowsAUZ, eleven_v4, stability 0.5, similarity 0.8, style 0 (W/WORKFLOW-shorts.md:204-205). Shorts chain `previous_text`; long-form lines do not, because they play minutes apart (W/huang-long/vo-long-v1/lines.md:2).

## The Short pattern: six lines, card order

From W/WORKFLOW-shorts.md:194-201 and W/huang/vo-v4/lines.md:

1. Style: "<Speaker> <style, as a verb phrase>."
2. Count: "<N> claims. <M> played it down." (or "All <N> played it down.")
3. Made smaller: "Made smaller: <target>."
4. His move: "<Once/Twice>, he answered a narrower question."
5. Heat: "The language stayed <cool/calm>, <heat in words> out of five. Calm is not the same as straight."
6. Sign-off: "LITMUS. Litmustimes dot com."

Every fact comes from the spec (W/WORKFLOW-shorts.md:201). Max: "i want to keep all narration" (relayed, HUB:235); never drop a line to save time.

---

## N1. Huang, Scott's smuggling question (public Short Qv4A-h9xdBw). Wording approved by Max.

Source: W/huang/vo-v4/lines.md:4-9.

```
Jensen Huang conceded, then pivoted to complexity.
Six claims. All six played it down.
Made smaller: NVIDIA's responsibility for its chips smuggled to China.
Twice, he answered a narrower question.
The language stayed cool, one point nine out of five. Calm is not the same as straight.
LITMUS. Litmustimes dot com.
```

Max's approval, in order:
- Voiced over silent: "i prefer the voiced one." (transcript adac2798:572; HUB:230).
- Line 5's ending: "good draft. i am not certain if the language stayed cool is the best ending. it stayed cool but... ; what would you recommend?" then "build it" to the recommended wording (transcript 9b5d5e16:794, 815; HUB:275).
- Pronunciation of NVIDIA, line 3: "i am just telling you how it is pronounced. en-vidia" then, after listening, "it sounds right" (9b5d5e16:1938, 1954; HUB:237).
- All six lines: "i want to keep all narration" (relayed through litmus2-ae and litmus2-5f, HUB:235). This settled line 4, which had been the session's wording, unruled.

Known mismatch kept on purpose: "the dial marked 3 claims as answering a narrower question while the card's 'His moves' tile and line 4 both say 2 (the two tagged Selective answers)" (HUB:235).

Why line 5 ends the way it does (assistant's reasoning, given to Max before his "build it"): "The words were mild, heat 1.9 and 'Grounded', yet all six claims played the charge down. Ending on 'stayed cool' leaves a viewer thinking that's the verdict." (9b5d5e16:808).

## N2. Warren, "was that a lie?" (public Short vTDqGR6vf5A). Format approved; wording not approved line by line.

Source: W/warren/vo-v1/lines.md:4-9.

```
Jensen Huang restated his belief, then declined a yes or no.
Four claims. Two played it down.
Made smaller: the charge that his earlier statements about chip diversion were lies.
Once, he answered a narrower question.
The language stayed cool, one point three out of five. Calm is not the same as straight.
LITMUS. Litmustimes dot com.
```

Approval: Max, "i want them to match the other short formats" (transcript f28bf665:557), recorded in the file header as "narration authorized because the public format is voiced" (W/warren/vo-v1/lines.md:1). Publication: Max answered "yes" to Warren and Kennedy going public as each passed audit (HUB:253). No record shows him reading these lines before they were voiced.

Facts traced: count 2 of 4 from `calls-3run.json` inside the window; "Made smaller" from line 4 of the window, not from the out-of-window line the audit rejected (W/warren/spec-v2c.json `target.source`); "Once" from the one Selective answer the long-form tags (W/out/shorts-audit-v1.md:13).

## N3. Kennedy, red flags (public Short 35U5f_Zztnk). Format approved; wording not approved line by line.

Source: W/kennedy/vo-v1/lines.md:4-9.

```
Jensen Huang conceded, then gave background.
Seven claims. Two played it down.
Made smaller: the question of why he saw no red flags.
Twice, he answered a narrower question.
The language stayed calm, one point one out of five. Calm is not the same as straight.
LITMUS. Litmustimes dot com.
```

Approval: same as N2 ("i want them to match the other short formats"; publication "yes", HUB:252-253).

Open note from the builder, never answered by Max: "Line 5's 'calm is not the same as straight' is the Huang Short's line, reused; with five of seven claims straight here it reads harder than it did there. Max's call whether to keep it." (W/kennedy/VO-SCRIPT.md:14).

## N4. Huang long-form report-card lines (public ng4ddwjv8cY). Generation approved; published as "good enough".

Source: W/huang-long/vo-long-v1/lines.md:25-33. Max: "yes to generate narration" (HUB:264); on publishing: "let's publish this one. it's good enough" (HUB:254).

```
The reading. Proportionate, one point two. He concedes, then explains the supply chain. Six of his seven claims made the charge smaller.
The reading. Proportionate, one point three. He restates his belief and declines a yes or no. Four of six claims made the charge smaller.
The reading. Proportionate, one point one. He concedes, then gives background. Four of thirteen claims made the charge smaller.
The reading. Proportionate, one point zero. He concedes, then cites his lawyers' advice. Three of six claims made the charge smaller.
Across eight exchanges, LITMUS counted sixty-three claims. Twenty-nine made a charge smaller. His wording never ran hot. Calm is not the same as straight.
```

(Four of eight rc-* lines plus tally-v2 shown; the other four follow the same pattern.) Caveat: Max later said "narrator in long form does not say his moves" (HUB:255). These lines name the style but not the move; see narration-bad.md R6.

Long-form framing lines from the APPROVED script (Max: "keep warnmock, script approved. render when ready", HUB:268), W/huang-long/vo-long-v1/lines.md:16, 12:

```
On December third, Nvidia's Jensen Huang testified under oath to the Senate Banking Committee. ... LITMUS read how he answered. A reading scores the language of an answer. It does not prove what he knew.
```
```
... What he knew about diversion, and when, remains disputed. LITMUS scoring is imperfect. It reads how a question was answered. Judge the answers yourself.
```

Note: the setup line was "Added after scoring ... not in the approved script" (lines.md:15); the finale was in the approved script.

## N5. LITMUS ad, v10 script (v14 upload package: 16:9 public, Short private). Approved: "Approve, upload".

Source: W/ad/script-AD-v10.md:2-12 (spoken lines only). Approval: W/ad/package-v14.md:1, "Approved by Max ('Approve, upload')".

```
Good evening.
Tonight, a story told by five outlets.
Four kept it calm.
One called it a poison bomb.
LITMUS reads the coverage, outlet by outlet, and scores the language, whatever the side.
Every outlet on one chart, so you can see who kept their head.
But the news doesn't only shout. Sometimes it whispers.
A report passes along "nothing to see here." LITMUS flags that too.
Loud or quiet, see what a headline is doing to you before it gets to you.
LITMUS. Litmustimes dot com.
```

Max on the whisper lines, restoring them after a rewrite: "i liked our previous script's method" (script-AD-v10.md:1). This is an ad, not a scored Short; use it for tone and the sign-off, not for the six-line pattern.

## Not counted as good (not published)

Mid cut, W/midcut/vo/lines.md:2-3 ("setup-mid", "rc-warren-mid"): voiced on Max's "go, new narration is ok" (HUB:250), but the record shows no upload; he was to watch it first (HUB:251).

## Count

Five published scripts: three Shorts (N1 to N3), one long-form set (N4), one ad (N5). Only N1's wording was approved by Max line by line.
