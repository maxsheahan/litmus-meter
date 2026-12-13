# FACTS: No. 2, Banks and Huang

Line numbers refer to the transcript table in `EXCHANGE.md`. "In the hearing" means the words are on the tape in this folder. Anything else is marked.

## Content rules for this hearing

Word every allegation as the senator's charge, never as fact. Assert no knowledge, espionage, cover-up or causation. LITMUS reads how Huang answered.

## People

| who | what | basis |
|---|---|---|
| Jim Banks | U.S. senator; asks the questions in this round | In the hearing: the chair's call "Next will be Senator Banks" (line 5); nameplate MR. BANKS. **Party and state (Republican, Indiana) are not stated in the hearing**; they are general knowledge, not checked against a source in this task. |
| Jensen Huang | Nvidia CEO; the witness | In the hearing: addressed as "Mr. Huang" throughout (lines 6, 21, 33, 45, 60, 74, 86); witness nameplate in frame. That he is CEO is stated elsewhere in the hearing (the next senator, line 101: "regarding getting your job back"; the huang-long brief and the Short's spec carry "Nvidia CEO"). Not stated inside Banks's round. |
| "your general counsel" | Nvidia's general counsel; not named in this round | Line 6. Named "Mr. Teter" by another senator earlier in the hearing (whisper base, `huang-long/verify-c8/tx/full-hearing.base.txt` line 1095, hearing 2:13:21: "Mr. Teter yesterday reportedly testified"). The Short's fact sheet gives Tim Teter. |
| The chair at this point | Not identified | Off camera at lines 4-5 and 96-99. Says "On behalf of the Chairman" (line 96), so it is someone presiding in the chairman's place. The committee chairman is addressed as "Chairman Scott" and the ranking member as "Ranking Member Warren" elsewhere in the hearing (full-hearing.base.txt lines 153-154). |
| Lisa Blunt Rochester, Angela Alsobrooks | Senators before and after Banks | Caption labels "SEN. BLUNT ROCHESTER", "SEN. ALSOBROOKS"; nameplates; the chair's call "Senator Alsobrooks" (line 99). First names are general knowledge. Not needed for either cut. |

## The hearing

| fact | basis |
|---|---|
| Senate Committee on Banking, Housing, and Urban Affairs | The archive file is the Senate player's `comm=banking`, `filename=banking120326`: `https://www.senate.gov/isvp/?comm=banking&type=arch&filename=banking120326` |
| Date: December 3, 2026 | The archive filename (120326); the huang-long brief. |
| Hearing title | **Not verified.** It is not said in this round, and I did not find the hearing's page on banking.senate.gov. The Short calls it "Senate Banking · Dec. 3". |
| This round: hearing 2:41:41.9 (chair's call) to 2:48:51.9 (chair calls the next senator) | Lines 5 and 99. About 7 min 10 s. |

## What the "non-public agreement" refers to, as the hearing itself states it

Everything the round says about it is in six lines. Nothing else in the whole-hearing transcript mentions Mellanox or the agreement (searched `full-hearing.base.txt` for mellanox/melanox, "secret agree", "non-public", "onshore", "condition of").

| # | who | words | what it gives |
|---|---|---|---|
| 6 | Banks | "Mr. Huang, yesterday your general counsel, who you just defended moments ago," | Banks's source: something Nvidia's general counsel said the day before (December 2). Where he said it is not stated in this round. |
| 7 | Banks | "revealed that Nvidia made a secret agreement with the Chinese Communist Party" | Banks's charge: an agreement, secret, with the Chinese Communist Party. |
| 8 | Banks | "not to onshore critical technology to the United States as a condition of its acquisition of Mellanox." | Banks's charge: its content (not bringing critical technology to the United States) and its occasion (a condition of Nvidia buying Mellanox). |
| 10 | Huang | "It wasn't a secret, it was a non-public agreement." | Huang accepts that there was an agreement and that it was not public. He rejects the word "secret". |
| 11-12 | Huang | "The Mellanox is a company based in Israel, and their engineers were based in Israel. We wanted, when we purchased Mellanox, we wanted to keep the engineers in Israel." | Huang's account: Nvidia wanted the Mellanox engineers to stay in Israel. He does not name the other party or the terms. |
| 17-19 | Banks, then Huang | "Not a secret agreement, but what you're calling a non-public agreement with the Chinese Communist Party? That's how you assess it?" / "That's the way they describe it." | Asked to confirm it was with the Chinese Communist Party, Huang does not say yes or no. Who "they" are is not stated. |

Safe wording: "Sen. Banks said Nvidia's general counsel had revealed a secret agreement with the Chinese Communist Party, a condition of the Mellanox purchase. Huang said it was not secret; it was 'non-public'." Not safe: that the agreement was with the Chinese Communist Party, what it required, or that it was secret, stated as fact. The hearing gives those only as Banks's charge.

## Outside the hearing (not re-checked here)

The Short's checked fact sheet, `~/litmus-shorts-work/funniest-week-2026-12-07/build/readings-v11/sheets-build/out/s2-huang-banks.checked.json`, carries sourced outside facts: the "secret agreement" wording is Rep. John Moolenaar's account of the general counsel's December 2 interview with House committees (standing: alleged); China's regulator attached seven conditions to the Mellanox approval in April 2020 and kept two confidential (standing: established, The Next Web citing Reuters). I read the sheet; I did not open its links.

## Other charges in the round (for WIDE and beyond)

All are Banks's words and must stay his:

- Line 22-23: the CNBC headline as Banks reads it, "Nvidia's chips helped train a Chinese satellite's AI. Then Iran used it to attack the United States and our troops." The article was not looked up. Huang's reply does not confirm it: "I don't know exactly how that happened, but we'll look into it."
- Line 45-47: that Nvidia "reportedly" spent $5 million and hired dozens of lobbyists against his GAIN AI bill.
- Line 53: that Huang called the bill "detrimental to the United States". Huang: "I don't recall making that comment."
- Line 58: "Your recklessness led to your chips ending up in the hands of our biggest adversary."
- Lines 86-89: that Huang called him and other China hawks unpatriotic, a "disgrace", "a badge of shame".
