> SUPERSEDED as the one-shot by `pipeline/examples/dd30-good.md` (the house-style render, 34.7 s, title read aloud).
> This file is the PIL-drawn `tiktok-30s-final` cut, kept as the record behind anti-patterns D3 and D7 in
> `pipeline/examples/dd30-bad.md`. Its beats and words still match; its look and its silent title do not.

# Deep Dive 30-second cut, 2026-12-21 (Trump and Cuba) — final, held, 32.8 s

Beat order (Max's agreed sheet): cold open, title, framing, heat cards, left out, reveal, payoff, close. One music bed (litmus-reading-take3-straight) from the title on; 2-line word-by-word captions (y 1330-1490); anchor voice (voice.py tts, atempo 1.07).

| t (s) | Beat | On screen | Voice |
|---|---|---|---|
| 0.0-2.9 | Cold open 1 | Trump footage (Fox News vod main.mp4 25.7-28.6), quote box "there are some that are going to topple", lower third "Donald Trump, Dec. 18 / Footage: Fox News" | Trump: "but there's some that are going to topple them" |
| 2.9-6.7 | Cold open 2 | Díaz-Canel footage (Cuban state TV via X @agusantonetti 2134392677181313080, 13.1-16.9), quote box "hell on earth for any invader", lower third "Miguel Díaz-Canel, Dec. 19 / Cuba's parliament · Cuban state TV" | Díaz-Canel (Spanish, state TV subtitles): "el infierno en la tierra para cualquier invasor" |
| 6.7-8.05 | Title | TRUMP AND CUBA: WAR, OR A DEAL? (music alone, 2 beats) | — |
| 8.05-10.7 | Framing | "HOW HOT IT RAN" + heat strip "29 of 30 reports scored, 1.0 to 3.5: 9 Calm, 12 Grounded, 5 Mixed, 3 Hot" | "Litmus read 30 reports on this story." |
| 10.7-15.3 | Heat cards | ZeroHedge 3.5 RUNNING HOT ("Sweats" underlined), Truthout 3.5 RUNNING HOT ("High-Level" underlined), The Hill 1.0 CALM, each landing on its name; heat strip stays | "ZeroHedge ran hot. Truthout too. The Hill stayed calm." |
| 15.3-19.2 | Left out | WHAT THE COVERAGE OBSCURED: "Cuba pardoned 709 prisoners, and Pope Leo welcomed it Dec. 20." | "The same week, Cuba pardoned 709 prisoners." |
| 19.2-21.9 | Reveal | 3 OF 30 mention the release of the prisoners · Truthout · New York Post · Newsweek | "Only three of thirty mention the release." |
| 21.9-27.8 | Payoff | MOST REPORTS: INVASION. then NEWSWEEK: U.S. + VATICAN DEAL. (orange) | "Most reports: invasion. Newsweek: a deal brokered by the U.S. and the Vatican." |
| 27.8-32.8 | Close | WAR, OR A DEAL? + litmusreport.com | "So is this war, or a deal? litmusreport.com" |

Page: litmus-private PR 298 (data/2026-12-21.json sha256 e3e809ef...). Counts: 3 of 30 (page "Only 3 of 30 mention the release of the prisoners"), 29 scored 1.0-3.5 (page heat section). Max rulings this session: payoff = the U.S. and the Vatican brokered it ("the key detail"); narrator frames what Litmus did before the heat cards; drawn cards OK if they look good; follow the agreed sheet, no improvising.
Build: throwaway PIL frames + ffmpeg concat (scripts not committed); frames and voice in /tmp on the build box. Full video run folder: litmus-meter branch claude/producer-deepdive-20261221, pipeline/runs/deepdive-cuba-20261221.
