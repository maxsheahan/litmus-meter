# BRIEF v4: fix pass for render 2 (Max watched render 1, 2026-12-07 ~17:40 PST)

Written by the lead. Everything in BRIEF-v1..v3 holds except what this changes. DO NOT RENDER (Max: "Don't render anything yet"). Build, gates, stills, then STOP; the render go comes as BRIEF-v5.

Do now (all ruled by Max, RULINGS.md):
1. Sync: use tools/render23w4.mjs (the parallel renderer; read tools/RENDER23W4-NOTES.md). Its edit 8 converts every page PNG to RGBA so ffmpeg never rebuilds its graph; that is the root cause of render 1's 2-frame footage lag (item 1). Before trusting it for render 2: a short --from/--to window (about 20 s across a slate) with 23w4 must show tape frame N at 5 measured points, as the notes say. Max has not yet given the word to render the full video; short test windows for the gates are fine.
2. "Leaned on: Reasoning" becomes "Leaned on: Facts and process" (Max: "Facts and process (Recommended)"). Trust and Emotion unchanged. Check the label still fits its box at >= 33 px.
3. Chips: the call chip and the fallacy or device chip move down to sit just above the band, beside the caption panel (Max: "Move them by the caption (Recommended)"). The notes stay top right. Show stills of all five segments with chips.
4. "2,500 people" note: 0.12 s late fix (item 5).
5. Ending: replace the six-panel report card with a five-row SCOREBOARD (Max: "Do the scoreboard"): one row per number, top to bottom 5, 4, 3, 2, 1: the number, the name (Donald Trump, Matthew Zandi, Mike Johnson, Jensen Huang, Donald Trump), and the call in its color (Played it up, Ducked, Played it up, Played it down, Ducked). No quotes, no hottest line, no leaned on, no faulty reasoning. A header "The week's top 5 non-answers" with LITMUS. It sits under the closing narration (a new take 12 is coming; leave its slot at the current length plus 1 s and let the take set it).
6. After the scoreboard and before the 20 s end slate: a BONUS segment slot (Markwayne Mullin, DHS press conference, Dec. 3; footage being sourced into ../src/6-mullin-bonus/). Build its number-card equivalent as a "Bonus" card (same type as the number cards, "BONUS" where the number sits) and a footage slot with the full meter. Fill it when EXCHANGE.md and the scored lines exist; a new narration take for its opening line will come. Until then, leave a placeholder and mark it in STATUS.
7. Package fixes (items 22 and 30): remove the line in PACKAGE that names the banned words; name the video file. Write to a new PACKAGE-long-v3.md in ../package/.

Wait for (do not build yet): the new narration takes (opening lines for 5, 4, 3, 2, 1, the No. 1 after-tape line, take 12, the bonus line). Script draft 6 is with Max.

Then: gates on the whole spec with the placeholder marked, stills contact sheet, STATUS, STOP. Put the expected finish time in every STATUS line.
