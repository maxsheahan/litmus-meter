# "What your feed left out": Red Cross TikTok count (2026-12-22), HELD draft

Max's idea 12-22 1:18 PM PT: count what the 10 most-viewed TikToks on one story left out. Nothing uploaded or posted.

- COUNT.md: the count (spoken captions + on-screen OCR of all 10), links, findings. Price gap 9 of 10; the agency's appraisal claim and "Red Cross can stay" 1 of 10 (Philip DeFranco).
- SCRIPT-v2.md: the words (v1 kept; v2 removed overclaims). Video draft-v3 = cut-720.mp4 here (31.1 s, anchor voice, -15 LUFS); 1080 version in the claude.ai project files (tiktok-gap/2026-12-22-red-cross/draft-v3/).
- Cover: tiktok-cover.jpg from tools/tiktok_cover.py, quote layout (cover2.json), check_for_cut passes.
- Max's notes on draft-v1 (1:43 PM PT): caption box showed a sliver of the line above (fixed in v2+), ending abrupt (v3 holds the end card ~2.8 s), wants real pictures and names (v3: building photo behind beats 1-2 and 5-6, Trump + Eric Trump as the buyer, GSA seal beside the GSA claims).
- Audio (draft-v4, Max 1:48 PM "sometimes he sounds clipped"): mix.sh used one-pass loudnorm, which ran in dynamic mode and pumped the voice. mix2.py: 30/60 ms fades on each line, gentle voice compressor, softer duck, lookahead limiter, then two-pass LINEAR loudnorm (-14.5 LUFS, -2.6 dBTP). cut-720.mp4 is v4.
- tools/: vo.py (ElevenLabs anchor voice hbl1ApCfXrFbjNowsAUZ, eleven_v4, with-timestamps), stage.html + render.js (Playwright frames at 30 fps; image and font paths are absolute /tmp and longform fonts paths, edit before re-running), mix.sh (Straight bed ducked under the voice, loudnorm -14.5/-1.5), ocr.py (yt-dlp downloads + rapidocr). Photos: ../deepdive-redcross-20261222/ (American-Red-Cross.jpg, donald-trump.jpg, Eric-Trump.jpg, GSA-seal.jpg); credits in caption.txt.
- Open for Max: OK the words and picture, or say what changes. Suggested (not applied): name Trump in the first spoken line, since our only TikTok breakout came 82% from Search.
