# Deep-dive video, 2026-12-13: Vance at the G20

- Source: the paper's hand-off `Resources/litmus-deep-dive/2026-12-13.json` (vault), found 02:37 PT.
- Portraits: none (portraits.py: Vance, Mamdani, Trump are not current members of Congress); cards show names only.
- Voice: story_vo.py, 1,097 characters in lines.json (guard 1,100), ElevenLabs reported 484 billed characters.
- Gates: story_data ok (6 outlets, played-down read present); story_video --stills exit 0, stills looked at (stills-sheet.jpg); story_mix -14.8 LUFS, -2.0 dBTP; end_tail PASS (tail music -20.2 dBFS); social_text exit 0; page_match PASS.
- Thumbnail: thumb_card.mjs deepdive layout needs at least one photo panel, none available, so per the recipe the thumbnail is a frame 1 s into the first fact (thumb.jpg). thumb.json is kept for page_match. Upload reported thumbnail "failed HTTP 403"; set_thumbnail.py retry returned "set".
- Upload: G-fcjEN4VUE, unlisted, 90.9 s, 02:42 PT. upload.json holds the uploader's first line (thumbnail failed); the retry set it.
- No paper Short today: no filmed question-and-answer about the lead or either brief existed in the last 24 hours on a source the cloud can pull (the speech had no Q&A; Trump's South Lawn gaggle did not touch it). No pitch issue opened. No host was refused by the proxy.
