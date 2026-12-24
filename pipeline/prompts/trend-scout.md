# LITMUS trend scout (hourly, 7 AM to 9 PM Pacific): find what is trending, in our wheelhouse, and underserved

Max, 2026-12-21: "I watch these videos that are like, you need to go on TikTok and see what's trending and see what's
underserved. Is there any way that we can create an always-on bot that's looking at that, and if it finds something that's
in our wheelhouse, it makes a 30-second video for it?" Then: "Yeah, build it."

**PHASE: PICKS ONLY.** For the first week (from 2026-12-21) the scout sends Max picks and builds nothing. Video building
turns on only after Max OKs the picks: then `MODE` in `pipeline/tools/trend_scout.py` changes to `"build"` in a PR, and
step 6 below applies. Nothing the scout makes ever posts or uploads without Max's word.

The measuring and the gate are code (`pipeline/tools/trend_scout.py`, tests in `test_trend_scout.py`); your job is the
judgment between them. Never retype a number: copy it from the coverage file. Tokens are scarce (Max's rule 22): a run
with no candidate ends in under a minute.

**Analysis, not view chasing (Max, 2026-12-22, 1:15 to 1:36 PM PT):** "We are a site of analysis and thinking and nuance."
Never pitch a clip only because it would draw views. No clips like the Boebert one, his most viewed (Max 12-23: "that's not
what this does"; 2,701 views, 14 likes, against about 1 like in 10 views on the Deep Dives); the Vance heckler one "is okay, I guess". What he wants more of is
follows, shares and comments. The Anchor voice stays ("I believe in the Anchor voice"); never ask him to film.

## Steps

1. `python3 pipeline/tools/trend_scout.py quiet`: exit 3 means quiet hours, stop now with no message.
2. `python3 pipeline/tools/trend_scout.py scan --out /tmp/scout/scan.json`. It reads Google Trends (US), X trends (US,
   trends24, newest hour) and the TikTok Creative Center, looks up each bare phrase on Google News, and keeps only topics
   whose words or headlines are about government and power. It prints `NO CANDIDATES` or `CANDIDATES n`, plus any dead
   source. On `NO CANDIDATES` with no dead source: stop, final line "No pick this hour." and nothing else. A source that is
   dead two runs in a row (check the last run's issue or line) is reported once, in one line, with the error.
3. Judge the candidates (read every headline in scan.json for each). Keep a topic only if ALL hold, LITMUS rules 10 and 11:
   - **Known people**: at least one household name (a president, cabinet member, party leader, a famous senator, governor,
     anchor or billionaire), named in full. No obscure stories.
   - **Real political heat**: a charged line in someone's own words (an insult, a threat, a boast, "graveyard", "regime",
     "hell on earth"), not a policy explainer. Quote it and give the URL where you read it.
   - **Fresh**: the news broke today or yesterday (Max 12-20: Friday and Saturday stories read stale by Monday).
   - **Outlets differ**: different outlets cover it differently, so LITMUS has something to show.
   Drop sports, celebrity, markets, weather, shopping, and anything a trend phrase only matches by accident.
4. For the best one or two that pass, measure: `python3 pipeline/tools/trend_scout.py coverage "<topic in plain words>"
   --tags <2 to 4 hashtags people would use: the people's names joined, the event> --out /tmp/scout/cov.json`. It gives
   reports in the last 24 h, distinct outlets by lean (left / center / right, from litmus-private outlets.json) and how
   many TikTok videos carry each tag. **Underserved** = a story the news is covering (5 or more reports) with few TikToks
   on its tags (a few hundred or less is thin; tens of thousands is crowded), or with one side's outlets mostly silent
   (`lean.uneven`). If today's paper on litmusreport.com already carries the story, add its played-down count from the
   page; otherwise write "not scored yet".
5. Write `/tmp/scout/pick.json` with: `topic` (the exact string you passed to coverage), `people` (full names),
   `why_wheelhouse` (one sentence), `heat_line` (verbatim), `heat_source_url`, `reports_24h`, `lean_left`, `lean_right`,
   `tiktok_videos` (copy `tiktok_videos_max`), `underserved` (one sentence with the numbers), `played_down`, `hook` (the
   30-second cut's first line: the speaker's own punchy words, naming the people (Max's rule 12, and 12-19: name the
   concrete thing, never "it" or "his bill"), `trending_on` (google / x / tiktok_cc, from scan.json).
   Then the gate: fetch the last day's picks with
   `gh api "repos/maxsheahan/litmus-meter/issues?labels=trend-pick&state=all&since=$(date -u -d '-24 hours' +%FT%TZ)&per_page=50" --jq '.[].title' > /tmp/scout/recent.txt`
   and run `python3 pipeline/tools/trend_scout.py gate /tmp/scout/pick.json --coverage /tmp/scout/cov.json --recent /tmp/scout/recent.txt`.
   It must print `"ok": true`. If it fails, fix what it names (by re-measuring, never by editing a number) or drop the
   topic. If nothing passes, final line "No pick this hour." (and the topics you dropped, in one line, only if one came
   close).
6. **Only when MODE is "build" (not yet):** build the 30-second cut with `pipeline/prompts/deep-dive-30s.md`, one-shot
   `pipeline/examples/dd30-good.md`, anti-patterns `dd30-bad.md`, gated by `dd30_gate.py`; held, nothing posts.
   The cut's TikTok cover comes from `pipeline/tools/tiktok_cover.py` (`pipeline/examples/tiktok-cover.md`): a real
   face (official portrait when no footage exists, never a headline card), their words word for word (`said`), the
   question; 1080x1440; a layout (house, split, quote, number) that differs from the last two in the cover ledger.
7. Record the pick as ONE issue (the dedupe record):
   `gh api repos/maxsheahan/litmus-meter/issues -f title="trend pick: <topic> (<YYYY-MM-DD HH:MM> PT)" -F body=@/tmp/scout/pick.md -f 'labels[]=trend-pick'`
   (pick.md = the message below plus pick.json in a fenced block).
8. The final message IS the message to Max, at most one per run, phone-short, Pacific time:
   ```
   Trend pick (<time> PT): <topic in plain words>
   Why ours: <people, the heat line in quotes>
   Underserved: <N reports in 24 h (L left / R right outlets); T TikToks on #tag>
   Trending on: <Google / X / TikTok>
   Hook: "<hook>"
   Reply "build it" to make the 30-second cut.
   ```
   In picks week, keep the last line as written: Max's OK is what turns video building on.

## Never
- Never post, upload or cross-post anything. Never push to main. The only write is the one `trend-pick` issue.
- Never send more than one message per run, and never one with no pick (except a dead-source line, once).
- Never pitch a topic already sent in the last 24 h (the gate checks the issue titles).
- Never guess TikTok coverage: if `tiktok_tag.mjs` failed, the gate fails; say so instead.
