# "What TikTok left out": one story, the 10 most-viewed TikToks on it, the one fact none of them gave

Made only when Max asks for one (Max 2026-12-23: "I like the what did TikTok cover video"). He posts it by hand; nothing here
uploads or posts. Worked example: `pipeline/runs/tiktok-gap-trumpaccounts-20261223` on branch `claude/project-thread-drxikq`.

1. **The 10 come from TikTok's own search, in Max's signed-in Chrome** (ask for it first; never open a window on his Mac
   unasked, Max 12-23: "stop taking over my coputer"). A list built from known accounts is a first draft: on 12-23 it missed 4
   of the real top 10. No Chrome: say the count is not final, and do not call it "the 10 most-viewed".
2. **Read all 10 in full**, captions and on-screen text, and the next few below the line. If No. 11 gives the fact, the video says so.
3. **The missing fact comes from the primary source**, with its condition on screen ("if your family adds nothing"). Never call
   the speaker wrong for a different time span than the one he named.
4. **Script to Max before the render.** Anchor voice, TikTok AI label ON.
5. **The cover says what was left out** (Max 12-23: "The cover doesn't say what TikTok left out. Is that okay?"): the series
   tag, the quote, and the missing fact. `python3 pipeline/tools/tiktok_cover.py render cover.json tiktok-cover.jpg`, then
   `check`; it refuses the tag without the fact (`pipeline/examples/tiktok-cover.md`).

Claude's read, not a ruling: the 12-22 one opened on a building and took 12 s to reach the fact, and stopped at 126 views;
open on a face and give the fact in the first 3 s.
