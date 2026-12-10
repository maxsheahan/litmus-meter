# warsh-email-20261210: v3 (2026-12-10, session thread "Build today's Short with new intro")

**Result: UPLOADED UNLISTED** on Max's OK (decision card, 18:56Z): video 8mllyfjqISw, https://youtube.com/shorts/8mllyfjqISw. publish_due.py makes it public at 6 PM PT. final.mp4 replaced with v3 (md5 aab5045bf5d02fe2806bef11e9c06e73, 1080x1920, 125.4 s, 19.4 MB).

What changed from v2 (held at the audit gate this morning):
- Template: `template-meter67.html` = v66 (PR #13, branch claude/daily-runs-cloudflare-token-rmff34: live call badge, page 2 headline = page 1 count, CALM/HOT unclipped) + v67: in a single answer clip the duck chip, the gray "Ducked" box and the gray gauge are live, shown only while the claim scored last is ducked; every ducked line (captions c2 to c7 = plan rugaber-3 to -8) carries its duck chip. Clears audit v2 items A and G.
- Opening: the 2.5 s static card is replaced by the 4.4 s animated "Did they answer?" intro (v3/intro-warsh.html, adapted from the intros thread's preview intro-dta-v1; background is a blurred frame of this footage; the question is the reporter's own words "So I just have to ask about the president's email to governors over the weekend."). Rendered with v3/rec_intro.mjs and prepended by ffmpeg; render23 renders spec-v3.json without it. The long stamp "change the subject?" is set at 44 px so it stays inside its box (audit v3 item 7).
- Underlines (add_marks.py, new step 5a from PR #13): 32 of 164 answer words (20%), picks.json; four marks retimed to the measured onsets after check_short items 5/6.
- Footage re-pulled from the Fed's Brightcove player (same section, same cut: onset src 23.20 confirmed), re-timed to 30 fps.
- Narration: vo-v1 reused unchanged (no ElevenLabs spend), starts +1.9 s: 93.1 98.1 103.5 109.0 112.9 121.0. Same mix (Straight bed -34, Downplaying variant, limiter 0.76).
- package.json: "checked against news reports' quotes of the answer where reports quoted them" (audit v2 F).

Gates on v3:
| Gate | Result |
|---|---|
| add_marks.py | exit 0, 20% |
| end_tail.py | PASS, tail 1.485 s, music -18.8 dBFS |
| Loudness | -14.7 LUFS, -2.1 dBTP |
| social_text.py | exit 0 |
| check_short full (full-check-v3/) | 0 FAIL, 7 NOT-MEASURED (stems, social file, RULINGS.md): INCOMPLETE, exit 3, the class earlier accepted runs carry |
| Independent audit v3 (audit-v3.md) | all PASS except item 7 (intro stamp overflow, ~0.1 s), fixed after; both v2 FAILs confirmed fixed |

Still open, not blocking: the three disputed machine-transcript words from v2 (transcript-fixes.md); c11 scores 0.1 s after the close fade starts; "Selective answer x4" beside "3 answered narrower" (different counts, both correct).

## v4 (19:18Z, Max's OK on the decision card): uploaded UNLISTED gZdQyzxEc7c
- New end screens (v4/endscreen-warsh.html = shorts-endscreen/endscreen-v1.html copy: blurred last footage frame as backdrop, D.sub override; data v4/d-warsh.json), crossfaded in at body 88.0-88.3, replacing the old card pages and end card.
- Narration vo-v1 reused and re-ordered to the beats (no spend): starts by take 1-6 = v4/starts.txt (94.1 99.2 115.4 104.2 107.7 121.3); end_tail PASS 1.52 s; -14.8 LUFS, -2.2 dBTP.
- Intro lengthened to 5.4 s (v4/intro-warsh-5.4s.html). Title names the people. The first upload 8mllyfjqISw (v3) is superseded: Max to delete or privatize it in Studio (our key cannot).
- check_short was not re-run on v4 (its spec model has no new end screen); frames and narration order checked by eye and Whisper.

## v4b (19:25Z): Max "Revoice" (14 s after tapping Upload): uploaded UNLISTED KyJLjYeFB9c, the Short of record
- Narration line 3 re-voiced as "Made smaller: the concern that Trump's email undercuts his authority." (vo-v2/03, ElevenLabs, header-reported billed 30). Other five lines are the vo-v1 takes. Description finding line says "Trump's email" too.
- Same picture as v4; same starts; end_tail PASS 1.52 s; -14.8 LUFS, -2.2 dBTP. Whisper on the narration confirms the order and the new wording.
- Superseded uploads, both unlisted, for Max to delete or privatize in Studio: 8mllyfjqISw (v3), gZdQyzxEc7c (v4 before the re-voice).
