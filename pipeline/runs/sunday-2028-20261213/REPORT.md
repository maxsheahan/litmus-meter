# sunday-2028-20261213: Sunday shows, "Are you running for president in 2028?" (same-question) — DROPPED

Max picked "Drop it" on 2026-12-15 (the build stalled Sunday 10:55 AM PT when usage ran out; restarted Tuesday). Nothing uploaded.

- Order (Max 12-13 "Okay, go."): Sherrill (CNN SOTU), Emanuel (NBC MTP), Raskin (ABC This Week), Raimondo (ABC This Week). All Democrats; no Republican was asked that day.
- Scoring through the queue (claude -p not signed in): 78 meter calls + 4 duck reads, one opus subagent each. Scorers timed out on undici's 300 s header timeout; the stored answers were replayed one-to-one (claude-replay shim) so no call was re-answered. duck-read.mjs needs video-plan-ids.json ({id,text} lines); plain string lines send "undefined: undefined".
- Calls: Sherrill answered (0 ducked); Emanuel ducked 1 of 3, "nowhere else to go but up" played down 3 of 3; Raskin ducked 3 of 5 (all on the Pelosi question), answered the run follow-up; Raimondo ducked 3 of 3.
- Built: out/final.mp4 131.4 s, -14.0 LUFS, -1.5 dBTP, end_card_music PASS; thumb/thumb.jpg.
- Independent audit: out/AUDIT.md, FAIL 6 of 11. Main findings worth keeping: the DUCKED box / chip / heat readout lag one line on template-meter66k in this multi-turn format; segment 3's overlay leaks 0.4 s over segment 4; a one-word "Ducked" stamp is unfair to Raskin (ducked Pelosi, answered on a run); compile_spec allows "Answered" only with zero ducks; the intro listed 3 of 4 people; fragments at Raskin's start and internal cut and Raimondo's end; Raskin's cut dropped his own "my head is in the Judiciary Committee" lean.
