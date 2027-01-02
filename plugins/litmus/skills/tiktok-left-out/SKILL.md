---
name: tiktok-left-out
description: Build a "What TikTok left out" video (what the 10 most-viewed TikToks on one trending story did not tell you). Use when Max asks for one, or asks what his feed or TikTok is not covering. Counts from the cloud, builds in one command, never posts.
---

# "What TikTok left out": one story, the 10 most-viewed TikToks on it, the one fact they skipped

Max 2026-12-23: "I like the what did TikTok cover video." 2026-12-26, on the Trump Accounts one: "I liked our latest video
where it's like, what does your feed not cover ... Can we get a workflow to build those, add it to our current plugin suite."
He posts it by hand, with TikTok's AI label ON. Nothing here uploads or posts. The nightly run (Max 2026-12-29) follows this skill plus
`pipeline/prompts/tiktok-left-out.md`, which says what changes when no one reads the script first.

Claude picks the story, reads the ten texts and writes one file, `gap.json`. Scripts in `pipeline/tiktok_gap/` do the rest
and stop the run when something is wrong. Fix `gap.json`, never a check.

Setup once per box: `bash pipeline/setup.sh`, `source ~/shorts-env/env.sh`, then the on-screen text reader (`--no-deps`, or it
swaps out the OpenCV that finds faces for the cover):
`pip install onnxruntime pyclipper shapely pyyaml six tqdm && pip install --no-deps rapidocr-onnxruntime`.
`R` below is the run folder, `pipeline/runs/tiktok-gap-<slug>-<yyyymmdd>`.

## 1. Pick the story and the fact (your judgment)
Take a story that is on TikTok now and that Litmus has already checked: today's paper on litmusreport.com first, then
`python3 pipeline/tools/trend_scout.py scan`. It needs all four:
- a known person **on camera** making a claim about it (that clip opens the video);
- a fact that changes how the claim sounds, from a **primary source** (a government paper, a filing, a transcript), with the
  condition that makes it true;
- at least 10 TikToks on it from the last 7 days, most of them about the claim itself and not only the wider story;
- not a story we have posted twice already that day (Red Cross was our third in five hours).

Analysis, not view chasing (Max 12-22). No story that passes: say so and stop. A thin one is worse than none.

## 2. Count (about 1 minute, no Chrome)
```
python3 pipeline/tiktok_gap/tiktok_count.py find $R --topic "Trump Accounts" --terms "trump account,cuentas trump" \
        --slugs trump-accounts,trump-account-app,trump-accounts-explained
```
`--terms` are words a post on this story has in its description, Spanish too. `--slugs` are 3 to 6 TikTok topic pages
(tiktok.com/discover/<slug>); one with 0 videos does not exist, so try another. Then:
- A popular post whose description names nothing ("12/28") is settled by its captions: `*` in the list means they say one of `--terms`, so give
  `--terms` the words people say as well as write.
- Read "CHECK BY HAND": popular posts whose description never names the story. `keep $R <id>` the ones that are about it
  (12-23: No. 4 was one), `"why_out"` in count.json for the rest.
- Read the ranked list. `keep $R --drop <id> --why "<reason>"` anything that only shares a word with the story.
- "NOT READ" lists accounts TikTok would not show. If a big one is there, run `find` again.

How good it is, measured 12-26 against the two counts made with TikTok's own search in Max's Chrome: Trump Accounts, all 11 of
11 (one through "CHECK BY HAND"); Red Cross, 9 of 10, missing a creator with 44,400 views. Some accounts were added to
accounts.txt because of those two counts, so a new story can do worse, most likely on creators. So the words are always **"the ten most-viewed TikToks we found"**. If Max offers his Chrome or
sends links, put them in a file and add `--links file`. Never open a window on his Mac for this (Max 12-23: "stop taking over
my coputer").

## 3. Read all of them (about 4 minutes, then you)
`tiktok_count.py read $R --fact "5,800;fifty-eight hundred;5.800"` saves what is said and what is on screen in the first 14.
Give the command 10 minutes: a 10-minute broadcast alone takes about 4. Cut short, run it again and it carries on.
**Read every file in `$R/texts/` in full**, then fill in each row of count.json: `"says": true` with their words in `"quote"`,
or `"says": false`. `hit` is only a word search: no hit does not mean no, and a hit you call no needs `"why_not"`.
Then say what each of the first 10 is about. In count.json, `"claim"` names the exact thing the clip's claim is about ("Trump's
food stamp fraud order"). Each row gets `"on_claim": true` with its own words in `"claim_quote"`, or `"on_claim": false` with
`"about": "<what it is about>"`. If any is false, `"covers"` says what all ten cover ("the farm bill and food stamps"), and the
tally line and the caption must use those words, never "on this". 12-26: a script said "on this" and one of its ten was about the order.
None of the ten on the claim: pick another. Few of them: tell Max how many when you send the script.
More than 3 of 10 gave the fact: it was not left out. Pick another. Then `tiktok_count.py report $R` writes COUNT.md.

## 4. Write gap.json
Copy `pipeline/tiktok_gap/examples/2026-12-23-trump-accounts/gap.json`, the video Max liked, and change the words:
- `clip`: `file` (a TikTok page, an https video, or a file beside gap.json), `start`, `secs`, `speaker`, `source`, `said` (the
  whole sentence, word for word). `focus` 0 to 1 picks the part of a wide shot; `y` moves the picture down under the words.
- `missing`: `fact`, `condition`, `source`, `url`, `quote` (the source's own words).
- `hook`: on screen from the first frame over the speaker's face. `big` is the fact, and the condition is in `side` or `below`.
- `scenes`, in order: `number` (the fact, its source shown), others as needed, one `tally`, then `ask`.
  - `number`: `label`, `before`, `big`, `after`, `note`, `source`, `color: "teal"` for the other side of the comparison,
    `doc` (`quote` plus `pdf` or `url`: the source's page with those words marked; or `card: true` for the words alone when the
    page cannot be photographed), `big_at` / `mark_at` (the first letters of the spoken word they land on; `big_at` only on one of the first words, or the headline stands empty until then; the build prints LOOK).
  - `tally`: `text` only. The tiles, the count and the small print come from count.json. Small creators show as "Creator".
  - `card`: `label`, `top`, `big`, `body`, `source`: who it applies to.
  - `ask`: "Did your feed tell you that?"
- Each scene's `line` is what the anchor reads, 78 words at most in all. `say` maps a word to how it is said.
- `caption`, `cover` (`pipeline/examples/tiktok-cover.md`; the photo is a frame of the clip; `"ground"`: `ink`, `orange` or `teal`, never cream).

Fair: never call the speaker wrong for a different time span or claim than the one they made. If a later row gave the fact, the
small print says so by itself; add its figure in `later_said`.

## 5. Script to Max, then build (about 1 minute)
```
python3 pipeline/tiktok_gap/gap_build.py script $R/gap.json          # send him this and wait
python3 pipeline/tiktok_gap/gap_build.py run $R/gap.json --out $R/out --stills    # look at every still
python3 pipeline/tiktok_gap/gap_build.py run $R/gap.json --out $R/out
```
Put his words in `"script_ok"`; the render refuses without it. (`"held": true` is only for the nightly run.)
Then watch it: look at `out/stills`, and check `numbers_heard` and `listen_for` in checks.json against the script, and listen there. On 12-23 "the free thousand" came out
sounding like "three thousand", and only a listen caught it.

## 6. Hand it over
Copy `out/` and COUNT.md to `/mnt/project-files/tiktok-gap/<date>-<slug>/`, put it on the day's videos page
(`pipeline/tools/videos_page.py stage`), record the cover (`tiktok_cover.py record`). Tell Max: the count, the length, "TikTok AI
label ON", not posted. Commit the run folder without `videos/`, `texts/` and mp4s: this repository is public, and those are other
people's videos and words.

## What the scripts refuse
| Refused | Why |
|---|---|
| a row not read, a "yes" without their words, a word hit called "no" without a reason | the count is the whole claim |
| a popular untagged post left undecided | 12-23, No. 4 |
| "on this", or a tally or caption that does not say what the ten cover, when some are only on the wider story | 12-26, food stamps: one of ten was about the order |
| the fact missing from the first frame, or shown without its condition | 12-22 took 12 s to reach it and stopped at 133 views |
| "nobody", "no one", "most feeds" | ten TikToks cannot show that |
| nightly only: fewer than 6 of the ten on the claim, a story made in the last 14 days, a second video the same night | no one reads the script before it renders |
| a source that is TikTok or our own page; quoted words not in the source or the clip | |
| over 35 s, text outside TikTok's safe area, a picture still for 4 s, loudness off, script not heard in the file | |
| a cover without the missing fact | Max 12-23 |
| a cover too close to one of the last 14 days, already at `--stills` | 2027-01-01: refused only after the render |
| the speaker's opening words not clear in the finished file, music included | 2027-01-01: 7 of 10 words heard, and it had passed |

## How the series has done (public counts, read 2026-12-26)
Red Cross, posted 12-22: 133 views. Opened on a building; the fact came at 12 s. Trump Accounts, posted 12-23: 890 views, 30
likes, 9 comments, third most-viewed of our last 40 posts. Opened on Trump's face with the fact on screen. Two videos are not proof, but keep that
opening. Add each new one here at 48 hours:
`yt-dlp --flat-playlist --print "%(view_count)s %(title)s" https://www.tiktok.com/@litmusreport`.
