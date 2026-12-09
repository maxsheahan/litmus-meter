# Producer run carter-funding-20261209: REPORT (daily exchange Short, cloud scheduled task)

- **Mode:** FULL. **Pitch:** maxsheahan/litmus-meter#8. **Private video: `B_OWnYJCxkA`** (https://youtube.com/shorts/B_OWnYJCxkA), privacy `private`, thumbnail = opening card (set). No other video was touched. Final build = **v2**.
- **Exchange:** Rep. Troy Carter (D-La.), chair-elect of the Congressional Black Caucus, asked by Kelly O'Donnell on NBC News' Meet the Press NOW, 2026-12-08, whether there is a hard position on a yes vote if the funding bill keeps funding the Iran war. Format: `did-they-answer`.
- **Source:** NBC's own player, https://www.nbcnews.com/meet-the-press/video/congressional-black-caucus-chair-elect-on-dems-new-majority-it-s-a-mandate-now-to-govern-274897989634 (1080p HLS, selected by height; one 180 s pull, source 35-215 s). **Network footage, not public domain.** Window: source 143.30 to 208.30 s (clip.mp4 0.30 to 65.30; clip time 0 = source 143.0). Cut points measured with rms.py: in at a -43 to -50 dB gap before "Here" (onset 0.47), out in the 64.80-65.80 gap after "analysis", 0.5 s before "Let me ask".
- **Base branch:** `claude/yosemite-video-pipeline-bgzso3` at 7c52ed6. `feat/shorts-scorer-and-render19` is still at aea7a94 (has not moved).

## The reading: **0 of 6 claims played it up or down. Heat 1.1 Proportionate.**
- Style: "Defers commitment until final text" (3 of 3 verdict runs in v2). Verdict runs 1.1 / 1.1 / 1.1. Dims 1.2 / 1.1 / 1 / 1 / 1.1. No fallacies, no move tags. Seven lines scored, one no-claim ("The parts are moving."), six claims, all straight by the strict three-run rule.
- **Read this before making it public (scout-bad B1).** The obvious reading is that the question was not answered; the meter reads every line as plain and straight ("not committing to a position is not, by itself, downplaying") and names the deferral only in the style title. This is the first Short where the meter says straight. The card reads "0 of 6 played up or down: straight".
- **One dissenting run:** in the v2 re-score, dial run 3 called line 4 ("We know that even as we speak...") downplaying with a selective-answer move. Runs 1 and 2 and all three second readings say straight, so the strict rule keeps 0 of 6. calls-3run.json records it.
- **Attack-only lines counted as made smaller:** none (nothing was counted as made smaller).

## Narration (vo-v1, six lines, 136 billed ElevenLabs characters, one take each)
1. Troy Carter deferred a commitment until the final text.
2. Six claims. None played it up or down.
3. Nothing made smaller. Nothing made bigger.
4. The meter tagged no move. All six were plain statements.
5. The language stayed cool, one point one out of five. Straight is not the same as answered.
6. LITMUS. Litmustimes dot com.
- **Deviation from the six-line pattern, for Max to rule on:** line 5 normally closes "Calm is not the same as straight." With a card that reads straight, that line would contradict the card, so the Producer wrote "Straight is not the same as answered." Lines 3 and 4 have no made-smaller target and no move to name, so they say so. None of this wording has been ruled by Max.
- Narration avoids pronouns for Carter. The template's fixed labels ("How he framed it", "What he leaned on") are unchanged.
- The audio (mp3 and wav) is committed, so a re-cut costs nothing.

## End card
- The file is 96.67 s. The end card was held 1.25 s longer (last frame cloned) so the tail fits. **end_tail.py: `{"verdict": "PASS", "last_line_end_s": 95.139, "file_end_s": 96.667, "tail_s": 1.528, "tail_music_rms_dbfs": -19.1, "problems": []}`**
- Music: Straight bed bd9a4700 throughout, and the Straight take again as the card variant (neither side is larger), BED -32. Narration starts at 68.6 / 72.1 / 75.75 / 78.6 / 83.3 / 92.3; close 68.2; end card 92.2.

## Gates (final = v2)
| Gate | Result |
|---|---|
| spec_diff v1, v2 | exit 0, no deviations |
| precheck v1 (first try) | FAIL: the 5-line last caption overlapped the header at 55 s. Fixed inside the content: the line was split into two scored lines and all lines re-scored (runs-a-unsplit/ holds the first runs) |
| precheck v1, v2 | exit 1, only "CARD TOO DENSE" (63 words, 0.2 s short of the reading time; accepted by producer.md) |
| precheck-worst v1, v2 | exit 0 |
| open_card | exit 0, all text inside the safe box |
| social_text | exit 0 |
| Final file | 1080x1920, 96.67 s, **-14.5 LUFS, -1.7 dBTP** (the GAIN=0 mix measured -1.5, so the 4x-oversampled limiter pass was added), 11.0 MB |
| end_tail.py | PASS, tail 1.528 s, music -19.1 dBFS |
| Audit v1 (independent) | **FAIL** on 2 items: caption 11 dropped a word ("but also understand" for "but I also understand"); the opening card's turn line dropped the question's "if" |
| Audit v2 (independent, a second auditor) | **PASS**, all items (`audit-v2.md`) |

**v2 fixes:** caption 11 corrected everywhere, all seven lines re-scored three times on the shown text (same count, heat and style; runs-v1/ holds the v1 runs), turn line now "Asked for a hard position if the funding bill keeps paying for the Iran war.", the text source for the interviewer's name added (host-source-nbc-captions.txt), re-rendered and re-mixed with the same narration audio. One fix-and-rebuild used, of the two allowed.

## A human should listen to
1. Final 53.9-60.9: "but I also understand". NBC's captions have the "I"; Whisper passes split (v1 auditor 7 of 8 hear it, v2 auditor 2 of 6).
2. "I've given you top line hard items" (NBC captions and one Whisper pass) against "giving you" (another Whisper pass). The caption follows NBC.
3. Whether the Short earns its place with a straight reading, and whether line 5's new close is the wording Max wants.

## Not done / notes
- **setup.sh fails in this environment:** `npx playwright install --with-deps chromium` is refused by the proxy (`403 ... no rule or allowlist entry allows host "playwright.download.prss.microsoft.com"`). The run finished setup by hand with the pre-installed Chromium (`PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers`, build 1148 matches Playwright 1.49.1). setup.sh was not edited; it needs that one line or the host allowed.
- **spec_diff's window check** assumes voice.start is near 0 (it compares caption times with end minus start), so the clip was re-cut to start 0.3 s before the footage in-point. Tool not edited.
- The interviewer's exact NBC title was not confirmed on an NBC page; the Short shows the name only.
- The CNN exchanges passed over by the Scout (Speaker Johnson on the TikTok settlement money; Arkansas Secretary of State Cole Jester on proof of citizenship) had no CNN clip page to test. A lookup through CNN's site-search API was refused by this session's permission rules and was not retried.
- No PR opened. Nothing pushed to main, feat/shorts-scorer-and-render19 or claude/yosemite-video-pipeline-bgzso3.
