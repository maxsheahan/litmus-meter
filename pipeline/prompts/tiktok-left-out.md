# "What TikTok left out"

The recipe is the skill: `plugins/litmus/skills/tiktok-left-out/SKILL.md`. The scripts are in `pipeline/tiktok_gap/`.
Made two ways: when Max asks for one (the skill as written: he reads the script before the render), and nightly (below).
Nothing uploads or posts either way: Max posts from his phone, TikTok's AI label ON.

## The nightly run (4:17 PM Pacific)
Max, 2026-12-29: "We need top TikTok format we've done a couple times added to nightly automations." The plan he was shown on
12-26 for every evening: "It starts daily at 4:30 PM and holds a finished video for you. It skips days with no good story. You post."

Follow the skill start to finish, with these differences:
1. **Setup first, in the background**, while you pick the story. Set `R` to `pipeline/runs/tiktok-gap-<slug>-<yyyymmdd>`.
2. **At most three stories, and stop by 6:00 PM (a run that starts later: 1 hour 45 minutes after it starts).** Look at `ls /mnt/project-files/tiktok-gap/` first: a story made in the last 14
   days is refused. Run `find` on a story before you research its fact: under 10 TikToks, or under 6 of the ten on the claim itself, drops it in
   a minute. A thin story is worse than no video.
3. **No OK on the script.** In gap.json put `"held": true`, `"date": "<today, YYYY-MM-DD>"` and `"slug": "<slug>"`, and leave
   `script_ok` out. Never write words Max did not say into `script_ok`. The gate is stricter on a held video: at least 6 of the ten on the
   claim, no story, claim or source quote used in the last 14 days, one video a night. Since he has not read the script, open the primary source yourself and read
   the lines around the quote before the render: it must mean what the script says it means.
   Every quote on screen, in the caption and on the cover must make sense to someone who sees only that quote: who, about what, in short plain
   words. Max, 12-29, on a half-sentence quote: "Economy of language...that's super opaque." An unclear one is cut, not explained. A quote he turns down goes
   into `pipeline/tiktok_gap/rejected_quotes.txt`, which the gate reads.
4. Run `--stills`, look at every still, then render, look again, and check `numbers_heard` and `listen_for` in checks.json. `--stills` also refuses a
   cover staging would refuse: change it then, not after the render (2027-01-01). The render fails when the speaker's own opening words cannot be made out in the
   finished file (`opener_heard`; 2027-01-01: the video was handed over with "listen to the first 6 seconds"): find a cleaner recording of the same words, or start the
   clip on the clear part and cut `said` and the quote to match. Never hand Max a doubt a second recording could settle. A gate that refuses twice
   on the same story: drop the story, never the gate.
5. **Hand it over.** Copy `out/`, gap.json, count.json and COUNT.md (not `videos/` or `texts/`) to
   `/mnt/project-files/tiktok-gap/<date>-<slug>/`. Then
   `python3 pipeline/tools/videos_page.py stage --id tiktok-gap-<slug>-<yyyymmdd> --title "What TikTok left out: <story>" --video $R/out/cut-1080.mp4 --cover $R/out/tiktok-cover.jpg --caption-file $R/out/caption.txt --run-dir $R/out --series "What TikTok left out"`,
   `build --out /mnt/project-files/tiktok-gap/<date>-<slug>/videos-page`, `verify` the same folder, and
   `python3 pipeline/tools/tiktok_cover.py check $R/out/tiktok-cover.jpg --ledger` (it names the `"ground"` to use when it refuses), then `record $R/out/tiktok-cover.jpg --id tiktok-gap-<slug>-<yyyymmdd> --day <date>`. Attach the mp4 and the cover to your message in the thread, with the caption
   in it, and ask the coordinator to publish the `videos-page` folder with the downloads capability declared.
6. **Record it.** One PR from `claude/tiktok-left-out-<yyyymmdd>` with only the two files in `pipeline/ledger/` that changed (body: the
   `Vault-read:` line from `python scripts/vault_receipt.py print`, and the accepted list it updates). The PR sweep merges it. Never commit `R`: this repository is public.

No video tonight is a normal result: say which stories you tried and what stopped each, in one line each. A broken step (a count that
cannot read TikTok, a voice or render failure) is an ALERT, never "no good story".
