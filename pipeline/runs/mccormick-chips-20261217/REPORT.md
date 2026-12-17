# mccormick-chips-20261217: REPORT

**Mode: FULL. Result: UPLOADED, UNLISTED at 03:06 Pacific.** Video id `wOm4awxkdl0` (https://youtube.com/shorts/wOm4awxkdl0), 63.3 s, 1080x1920, 9.2 MB, md5 04b91ed7ef7eaf9dbd999b2c5d2746c7. Nothing is public. No ElevenLabs call (narration off).

dash2: yes (direct, 3 model calls per analysis run, three analysis runs, dash-qa failures 0)

- **Slot:** paper. **Tied to:** brief 1, "Commerce Secretary Lutnick heads into a Senate grilling over Nvidia chip exports to China". The lead (Trump's veto of the second Epstein files bill) had no question-and-answer exchange on a source's own player in the last 24 hours; pitch.md lists what was checked.
- **Pitch:** issue #82, `pitch (paper): Dave McCormick on whether Trump promised China more chips (2026-12-16)`. **Format:** `did-they-answer`.
- **Exchange:** Fox News, "The Story with Martha MacCallum", live Dec. 16, 2026. Martha MacCallum: "There's reporting from Chinese media that President Trump in their meetings at the G20 promised more chips to China. That has not been substantiated on the White House side. You know, do you have anything to share with us on that? What do you think about that report? Do you think it's true?" Sen. Dave McCormick (R-Pa.): "Well, there's two things we need to do to win the AI race." through "And so I won't respond to any unverified reports." One take, no cut inside; hard cut after "reports", then the last frame is frozen in silence for 1.2 s.
- **Source:** Fox News's own video page and HLS stream (1280x720), https://www.foxnews.com/video/6409810908112, video seconds 235.2 to 283.58 (only 120 to 300 was downloaded). Network footage, owned by Fox News. source_check.py: `"ok": true`.
- **Dashboard gate:** pass (template-meter66.html and render23.mjs exist and are named in producer.md; duck reading and check_short named; intro_render.mjs, focus_end_render.mjs, mix_spotlight.py exist and are named).
- **Scoring:** the meter's own code through `claude -p` (signed in; no queue), three runs, $0.

## Reading (three runs, McCormick's reply)
- 6 lines, 6 claims. **1 played it down, 0 played it up, 5 straight** (calls-3run.json, strict rule). The one: line 4, "And the president's been very clear, and I think wisely, that lagging chips ... are chips that we can share more broadly." What got smaller: "the report that Trump promised China more chips".
- **Heat 1.9, Grounded** (verdict runs 1.8, 1.9, 1.9). Style: "Restates policy, declines the report". No fallacy. Move: Raising the stakes x1 ("which we really must win").
- **Duck reading: 6 Ducked of 6 lines** (lines 1, 4 and 6 read "ducks"; lines 2, 3 and 5 carry). "6 of 6" counts lines of his reply; one compound question was asked.
- Attack-only lines counted as made smaller: none.

## Intro and end
- Intro (did-they-answer, 5.3 s, on the Straight bed's beat): "They asked: Reporting from Chinese media that President Trump promised more chips to China. Do you think it's true? / Did McCormick answer?" The question is MacCallum's own words, shortened.
- Spotlight end (8.4 s, Downplaying variant): pick_focus lead "Ducked the question" (6 of 6), no second beat, calm pairing; beats B ("Did McCormick answer? Ducked it. Ducked 6 of 6. Sounded calm 1.9 of 5 heat", the question on screen) then E (end card, "Read the full story / litmusreport.com").

## Gates
| Gate | Result |
|---|---|
| source_check.py | exit 0 |
| spec_diff | exit 0 (17 justified) |
| add_marks.py | exit 0 (10% underlined) |
| ruling_lint.py | PASS (first pass refused litmustimes.com on the end card, which the reference spec still carries; the end card now reads litmusreport.com) |
| dash-qa.mjs | failures 0 |
| check_short --stills, precheck (5b, 6) | not run: they read the meter66 layout and the body is dash2 (producer.md 5-dash2 item 5) |
| intro_render.mjs | exit 0 |
| focus_end_render.mjs | exit 0 |
| thumb_card.mjs | exit 0 (one-face card, a frame of McCormick from the source footage) |
| check_spotlight.py | PASS, S1 to S7 (first mix failed S5, 6 of 10 hits: CLOSE was taken from the container length, 11 ms off; fixed by counting frames) |
| end_tail.py | `{"verdict": "PASS", "narration": "none", "file_end_s": 63.267, "tail_music_rms_dbfs": -34.8, "problems": []}` |
| Loudness | -14.3 LUFS, -2.2 dBTP |
| upload_youtube.py --preflight | ok |
| social_text.py | exit 0 |
| thumb_open.py | exit 0 after the audio was padded 0.08 s to the picture's length (the tool refuses when the mix's audio is shorter than the picture; same fault as the 12-16 runs; the tool needs a fix on main) |
| check_short on the body (10b, full) | CRASHED: dom_timeline fails in the meter66 template (`pageCol`) after four path fixes (scipy, fonts, whisper model, template, node path were all missing from its defaults). Not measured. The body is dash2, which this checker does not model |
| producer.md 7b (`--video body.mp4 --gates`) | not run (dash2 body) |
| Audit v1 (`audit-v1.md`, an agent that did not build it) | **FAIL items 3, 5, 7.** 3: three caption words up to 0.25 s early (Whisper word starts inside the silence before the word). 5: the body ended on "ANSWER SO FAR: INDIRECT" and the end screen said "Ducked it" (the final "REFUSED" state was timed 0.02 s before the close). 7: end-screen design (below) |
| Audit v2 (`audit-v2.md`, a second agent, items 3, 4, 5a, 2b, 6) | **FAIL items 3, 4.** 3: v1's words fixed; "must" 0.35 s early, "And the" 0.28 s late, "win." 0.20 s early, "are" 0.18 s late. 4: the picture ran on silently for 0.9 s after the out point (my freeze was cut wrong). 5a PASS: the body now ends on "REFUSED" |
| v3 (uploaded) | Both v2 failures fixed and measured by the builder, not re-audited by an agent (two rebuilds used): the picture is still from 53.72 s to the end screen (max pixel difference 2); "And the", "are", "must", "win." and "reports." each appear within 0.05 s of their speech onset (frames in w-sheet.jpg) |
| upload.json | `"privacy": "unlisted"`, `"thumbnail": "set after processing"` |
| watch_privacy.py | 30 reads over 15 minutes, unlisted throughout, no change (privacy-watch.json) |
| crosspost_record.py | exit 2: ALERT: cross-post keys missing for facebook (FB_PAGE_TOKEN, or FB_CROSSPOST=1 where the proxy holds the Page token); x (X_API_KEY, X_API_SECRET, X_ACCESS_TOKEN, X_ACCESS_SECRET). wOm4awxkdl0 is recorded and will NOT reach X or Facebook until Max adds them; TikTok is by hand. |

## Needs Max's eye
- **End-screen design (audit v1 item 7, not fixed: the card is not edited in a run, and focus_end_render's own safe-box gate passes).** "MCCORMICK" in "Did McCormick answer?" runs to about x 1060 of 1080; the "DUCKED IT" stamp covers the lower half of "ANSWER?"; the "THE STORY" tag sits at x 740 to 1020. A nine-letter name is too wide for cards/focus-end.html's headline.
- **"Ducked 6 of 6" has no unit on screen.** It counts lines of his reply; one question was asked. The description says "6 of 6 lines".
- **Two readings on one Short.** The dash2 body's emphasis gauge ends toward "Overplay: advantage from advanced chips" while the meter's count (end screen, description) is 1 played down, 0 played up. The body's answer state ends "REFUSED"; the end screen says "Ducked it".
- **The cut ends mid-sentence**, on "And so I won't respond to any unverified reports" (the punchline rule). He went on: "but I do think the President's made clear that those most advanced chips cannot fall in the hands of the Chinese, and I think from the reports we're seeing ... those Blackwell chips have gotten into the hands of the Chinese, and in many cases". The download ends there (video 300 s), so the rest of his answer was not read. The description quotes the next clause. The body carries the dashboard's "UNEDITED" badge.
- The report MacCallum cites is, in her words, not substantiated by the White House. Her caveat is spoken and captioned in the body but is not on the intro's shortened question card.
- Captions: "You know," "And the", "But the" and "And so I" are majority readings across Whisper passes (the whole-file passes drop the conjunctions); audit v1 item 2 agrees. A possible "um" before "You know" is not captioned.
- Fox's own chyrons are burned into the footage; one labels McCormick "Senate Foreign Relations Committee", an earlier one "Senate Banking Committee". The Short labels him "Senator, R-Pa." only.
- Thumbnail: "CHIP PROMISE?" is set tight.

## Rebuilds (three body renders, one upload)
1. v1: audited, FAIL 3, 5, 7.
2. v2: word starts moved to RMS onsets; a 1.2 s frozen hold so the final answer state shows. Audited, FAIL 3, 4.
3. v3: second batch of word starts; picture frozen at the true out point. Uploaded.

## Could not do
- Listen. Every word decision is from machine transcripts.
- Run check_short on the body (it crashed) or a third agent audit.
- Check the numbers against the paper page (step 13): this box cannot see the built site. The Short's numbers are its own reading of this exchange.
- Read the rest of McCormick's answer past video second 300.
