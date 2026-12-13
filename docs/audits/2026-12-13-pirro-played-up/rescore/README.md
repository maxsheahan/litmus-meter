# Rescore: own-side credit rule, meter's own code

Run 2026-12-13 ~15:47-15:53 UTC. `pipeline/tools/local-meter.mjs` + `scripts/shorts/score-key-par.mjs` on each Short's original `video-plan.json`, scored through the queue (`pipeline/reference/queue-scoring.md`; project threads have no signed-in `claude -p`). New rule: 3 runs per line, majority, strict call (played up = dial majority overplaying, as `combine3.py`). Old rule: one control run on three clips to check the queue scorer matches the live meter. 263 model calls, each answered by a fresh subagent (up to 4 requests from different clips per subagent, never two runs of one line).

| Clip | Claims | Live (old rule) | Old rule, control run | New rule, 3 runs |
|---|---|---|---|---|
| Pirro / McEnany (Fox), friendly | 18 | 7 | 8 | **13** |
| Mullin / Lara Trump (Fox), friendly | 4 | 1 | 1 | **4** |
| Kelly, Hegseth appeal, combative | 23 | 6 | 7 | **7** |
| Huckabee, Netanyahu, combative | 13 | 5 | - | **5** |
| Warsh, the email, combative | 11 | 0 | - | **0** |

Codes: S straight, U played up (overplaying), D downplaying. Live = the call on the published Short.

## Pirro / McEnany (Fox), friendly

| # | Line | Live | Old control | New (3 runs) | New rule's reason (run 1) |
|---|---|---|---|---|---|
| 1 | Well, the interesting part of this, Kayleigh, is that a year ago I was in Houston, | straight | S | SSS | A setup line that only says where and when stays straight. |
| 2 | saying that we had just had the largest precursor of methamphetamine bust in American history, | straight | S | UUU | A record, 'the largest ... in American history', is claimed for her own side without naming who measured it. |
| 3 | and this year we went back and shattered it. | straight | S | UUU | A record claimed for her own office's results, shattered it, with no outside source named in the line. |
| 4 | We doubled it. | straight | S | UUU | Adds a size, doubled, to the boast in the line before about her own side's record, with no outside source. |
| 5 | And it's an indication of two things. | noclaim | S | USU | A transition inside the stretch boasting the record was shattered and doubled, so it takes that call. |
| 6 | It's an indication that the cartels are relentless in their determination to try to get these drugs to the United States, | straight | S | SSS | A firm charge about the cartels' determination, made in plain words without a boast about her own side. |
| 7 | to get the poison into our neighborhoods, our families, our schools. | bigger | U | UUU | 'the poison' into 'our families, our schools' enlarges the threat to the listener past the seizure being described. |
| 8 | And it also is an indication that with President Trump and his creation of and designation of these cartels as transnational organizations, foreign terrorist organizations, | straight | S | UUU | Sets up credit for the seizure to President Trump and his designation, with no link shown in the line. |
| 9 | we have the ability to seize these precursor chemicals. | straight | S | SUU | Names a legal mechanism, the terrorist designation, as the reason "we have the ability to seize"; the link is shown in the thought. |
| 10 | Here there was 468,000 kilograms from the high seas, forced them into a port so that we can take these precursor chemicals, | straight | S | SSS | Gives a count and describes how the seizure happened, with no record, ranking or credit claim in the line. |
| 11 | that in the end, Kayleigh, amount to two and a half billion individual doses. | straight | S | UUU | adds a size to the office's own seizure with two and a half billion doses, no outside source named |
| 12 | You know, that is a poison, that they are willing, these cartels, to murder, to torture, to kidnap. | straight | U | USS | Answers 'how did you do it' by enlarging the threat with 'poison' and 'murder, to torture, to kidnap'. |
| 13 | The violence is inevitable in these sales, and we are on top of it because of the ability. | bigger | U | UUU | Claims credit for her own side with we are on top of it and calls the violence inevitable, with no link shown. |
| 14 | And you know, President Trump was the first person to recognize that we can not only get these drugs when they're here, | bigger | U | UUU | Claims an unsourced first, the first person to recognize, for her own side's leader. |
| 15 | but get them before they come to our shores. | bigger | U | UUU | Finishes a claim that Trump was the first person to see this, an unsourced first credited to the speaker's own side. |
| 16 | And that's why we are working so hard, because now we have the opportunity to stop it. | straight | S | SSU | Describes effort and an intent to "stop it"; claims no record or result for her side. |
| 17 | And fentanyl deaths are lower than ever, | bigger | U | UUU | "lower than ever" claims a record for her own side's results without naming an outside source. |
| 18 | meth deaths are lower than ever. | bigger | U | UUU | "lower than ever" claims a record for the speaker's own side's results with no outside source named. |
| 19 | I mean, it's working, Kayleigh. | bigger | U | UUU | Own-side credit: "it's working" claims the policy caused the lower deaths with no link shown in the line. |

## Mullin / Lara Trump (Fox), friendly

| # | Line | Live | Old control | New (3 runs) | New rule's reason (run 1) |
|---|---|---|---|---|---|
| 1 | Well, you see it already, President Trump's initiative by setting up the Homeland Security Task Force, which is what all of us are a part of right now. | straight | S | UUU | Credits the good outcome to President Trump's initiative with "you see it already" and no link shown. |
| 2 | Because of that task force, we've been able to see drug overdoses reduce throughout America by 30%. | straight | S | UUU | Gives the speaker's own task force credit for a 30% national overdose drop with "because of that task force", no link shown in the line. |
| 3 | We're seeing drug overdoses with fentanyl dropping down to by 45%, which that equals 47,000 deaths, | straight | S | UUU | Adds a size, 45% and 47,000 deaths, to the credit just given to the task force, with no outside source named. |
| 4 | and it's because of President Trump's leadership and the team that he has put together, that we're able to use the full force of the United States government. | bigger | U | UUU | Credits the overdose drop to "President Trump's leadership" as its cause with no link shown in the line. |
