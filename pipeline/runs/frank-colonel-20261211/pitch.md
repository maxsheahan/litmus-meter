# Pitch (slot 2): Patrick Frank on why a colonel ran the Kuwait strike investigation (2026-12-10)

**Format:** `did-they-answer`. A yes-or-no question (is it unusual to have a colonel, not a higher rank, run this investigation?) put three times by the committee chairman, who then says on camera "you've dodged it now three times". No `pivot` qualified: the general does not turn the question into a talking point, he repeats a description of the colonel and then gives a reason, so this is the did-they-answer shape (closest to G3, Warren's yes-or-no).

**Heat guess:** `cool`. The general's lines carry none: "Senator, the colonel was a disinterested officer." / "the general officers were engaged in combat operations at the time." The heat in the room is the chairman's ("you've dodged it now three times"). The last pitch with a heat_guess (#19) was `cool` and #12 names none, so a hotter candidate was looked for first: one search for combative TV interviews of Dec. 10 returned nothing in politics, and the hot remarks of the day (Rep. Fallon after the House Intelligence hearing) belong to the same event as today's first-slot pitch #19 and were already found to have no question on camera. Nothing hotter cleared the rules.

## 1. Story and why it is news today
On Thursday 2026-12-10 the Senate Armed Services Committee held the confirmation hearing of Lt. Gen. Patrick D. Frank to lead U.S. Northern Command and NORAD. Frank led Army operations in the Middle East when an Iranian drone killed six Army Reserve soldiers at the Port of Shuaiba, Kuwait, on March 1, and he ordered the Army's review of it (an "AR 15-6" investigation), released heavily redacted this week. Senators of both parties pressed him; AP ("Lawmakers grill Army general over review into deadly Iranian drone strike in Kuwait", carried by ABC News and others), NPR, Task & Purpose and Air & Space Forces Magazine all covered it on Dec. 10, and AP quotes the chairman's line in this exchange. Filmed Dec. 10, inside the last 24 hours.

A different event from today's first-slot pitch (#19, Trump on the South Lawn about Jensen Huang) and from every earlier pitch (#4, #7, #8, #11, #12).

## 2. Official source and window
- **Source:** the Senate's own archive, linked from the committee's hearing page (armed-services.senate.gov, "To consider the nominations of: Lieutenant General Patrick D. Frank, USA ...", Thursday, December 10, 2026): `https://www.senate.gov/isvp/?comm=armed&type=arch&filename=armedA121026`. Source type: official government archive. **U.S. government footage.**
- **Tested from this cloud box (2026-12-11):** `yt-dlp -F "<url>"` lists format 712 (1280x720, 30 fps); `yt-dlp -f 712 --download-sections "*5445-5610" --force-keyframes-at-cuts "<url>"` returned 165.0 s of 1280x720 h264 / aac. `python3 pipeline/tools/source_check.py` on this body prints `"ok": true`.
- **Window (hearing seconds, from Whisper word times on that pull; approximate, the Producer measures silence):** in about 5531.8 (the chairman's "But do answer the senator's question" starts 5531.8; Sen. Kaine's "Thank you, Mr. Chair." ends about 5531.8, so the in-point is tight, and starting at "is that unusual" 5536.2 is the fallback); the general's last word ("officer.") ends about 5592.5; the chairman's "Senator Moody." starts about 5593.5. Out about 5593.0. Handles: 5445 to 5610. About 61 s of footage.
- **Lead-in (outside the clip):** Sen. Tim Kaine's question that the chairman tells him to answer, hearing 5458 to 5500 (two tellings, about 5458.0 to 5467.5 and 5490.0 to 5500.5), and Frank's first non-answer 5500.5 to 5528.8.
- The Senate's own captions were pulled from the same player (`--write-subs --sub-langs eng`) as the second reading; they run about 9 s behind the audio and agree with the Whisper text below except as noted in Traps.

## 3. The question, in full (machine transcript, Whisper small.en; second reading the Senate's captions)
Lead-in, Sen. Tim Kaine (outside the clip): "So is that, I mean, am I wrong to think that asking a colonel to do an investigation like this when there's been six deaths and dozens of injuries is a little bit unusual?" ... "it just seemed odd to us, having seen other 15-6s, that this report was directed to, the investigation was directed to be done by a colonel. Am I wrong? Is that unusual?"

In the clip, Chairman Roger Wicker:
- "But do answer the senator's question. Is that unusual to have someone of the rank of colonel rather than someone of a higher rank? That's unusual, is it not?"
- (after the first answer) "You've already said that. No, but it's unusual."
- (after the second answer) "How typical is it for it to be someone of... I just, I think you should answer the question because you've dodged it now three times. It's unusual."

## 4. The answer, word for word (machine transcript, Whisper small.en)
Lt. Gen. Patrick Frank:
1. "Senator, the colonel was a disinterested officer."
2. "Senator, it could be a general officer or it could be a O-6 colonel."
3. "Chairman, the general officers were engaged in combat operations at the time."
4. "The colonel, also a very seasoned operational officer, was prepared to conduct the investigation"
5. "and I directed this officer to be our 15-6 officer."

## 5. Most damning line (opening card)
"The general officers were engaged in combat operations at the time." (Alternative: "The colonel was a disinterested officer.")

## 6. The charge, in the asker's terms
It is unusual to have a colonel, rather than someone of higher rank, investigate a strike that killed six soldiers and injured dozens, and the general has dodged that question three times. Stated inside the window (the chairman's words); the deaths and injuries are in Kaine's lead-in, outside it.

## 7. Speakers
- **Lt. Gen. Patrick D. Frank**, U.S. Army; nominee to be general and Commander, U.S. Northern Command / Commander, North American Aerospace Defense Command (the committee's hearing page, armed-services.senate.gov, lists him so). A serving officer: no party or state.
- **Sen. Roger Wicker** (R-Miss.), Chairman, Senate Armed Services Committee (the Senate's captions label him "CHAIR WICKER"; the Producer's audit re-checks party and state on senate.gov).
- **Sen. Tim Kaine** (D-Va.), lead-in only, not on screen in the clip (captions: "SEN. KAINE").

## 8. Length
About 61 s of footage; with the opening card, report card and narration about 95 to 105 s. Under 180 s.

## 9. Known traps
- **Frank calls the chairman "Senator" twice, then "Chairman".** Do not relabel.
- **Whisper misreads:** "O-6 colonel" comes out as "06 colonel" (the captions also print "06"); the rank is O-6. "15-6" is the Army regulation (AR 15-6) and is read correctly. Earlier, outside the clip, Whisper wrote "Portage Way bump" for "Port of Shuaiba" and "Arcent" for "ARCENT"; none of that is in the window.
- **Crosstalk:** the chairman cuts in on answers 1 and 2 ("You've already said that" lands on the tail of "disinterested officer"; "How typical is it" lands on "O-6 colonel"). The Senate's captions drop the end of answer 2. Captions on screen must not put a Frank caption over Wicker's words.
- **The count may be small and perfect** (five short lines; see scout-bad B5: a perfect count on a short answer is a reason to check). Line 2 is arguably a straight statement of the rule.
- **Tight in-point:** Kaine's "Thank you, Mr. Chair." runs straight into Wicker's "But". If no silence is found, start at "Is that unusual" and say so.
- **The question's premise (dozens injured) is outside the clip**, and the official wounded count is redacted; put no number of wounded on screen. Six killed is in the record of the hearing (Kaine's words).
- **Two threads in the same hearing:** the colonel's rank (this exchange) and the redacted wounded count (Sen. King, later). Do not blur them.

Resembles: **G3** (Warren, a yes-or-no question the witness will not answer yes or no). Checked against: **B5** (perfect count on a short answer), **B1** (calm answers the meter may read as straight; here the asker states the dodge on camera, so the Short does not rest on the count alone), Part 2 items 1 (lead-in), 5 (misheard names) and 10 (charge inside the window).

```json
{
  "format": "did-they-answer",
  "heat_guess": "cool",
  "source_url": "https://www.senate.gov/isvp/?comm=armed&type=arch&filename=armedA121026",
  "start_s": 5531.8,
  "end_s": 5593.0,
  "leadin_start_s": 5458.0,
  "leadin_end_s": 5500.5,
  "speaker": "Patrick D. Frank",
  "speaker_title": "Lieutenant General, U.S. Army; nominee to command U.S. Northern Command and NORAD",
  "asker": "Roger Wicker",
  "asker_title": "U.S. Senator (R-Miss.), Chairman, Senate Armed Services Committee",
  "question": "Is that unusual to have someone of the rank of colonel rather than someone of a higher rank? That's unusual, is it not?",
  "damning_line": "The general officers were engaged in combat operations at the time.",
  "charge": "It is unusual to have a colonel, not a higher-ranking officer, investigate a strike that killed six soldiers, and the general dodged the question three times.",
  "est_length_s": 100,
  "resembles": "G3",
  "checked_against": "B5, B1, Part 2 items 1, 5, 10"
}
```
