# Pitch (paper): Mark Kelly on Hegseth's Supreme Court appeal (2026-12-11)

**Tied to the paper's LEAD for 2026-12-12:** "Federal appeals court rules the Pentagon cannot punish Sen. Mark Kelly for his video telling troops they can refuse illegal orders, and Hegseth vows a Supreme Court appeal". The lead qualified, so neither brief was tried.

**Format:** `did-they-answer`. The anchor puts Hegseth's reply to him ("See you in the Supreme Court") and Kelly answers at length: first principles and grievances for about 50 seconds, then the direct reply ("whether it goes to the Supreme Court, I am not going away on this issue"). Not `pivot`: he comes back to what was put to him rather than turning it into a different subject.

**Heat guess:** `warm`. The lines that carry it, in his own voice: "He said I should be hanged. Then they tried to indict us and throw us in jail." / "They tried to take away my pension and my rank." / "I never thought for a second that I would have to defend the Constitution from the Secretary of Defense and the president." The last two pitches with a heat_guess (#20, #19) were both `cool`, so the heat rule asks for a warm or hot pick; this one is also the lead's own exchange.

## 1. Story and why it is news today
On Friday 2026-12-11 a divided D.C. Circuit panel (2 to 1) upheld the order that stops Defense Secretary Pete Hegseth and the Pentagon from punishing Sen. Mark Kelly, a retired Navy captain, for the 2025 video telling troops they can refuse illegal orders. Hegseth answered on X that evening: "Of course we will appeal. See you at the Supreme Court. Sedition is sedition." Covered Dec. 11 by CNN, NBC News, ABC News, the Washington Post, AP (OPB, Boston.com), UPI, Stars and Stripes, The Hill and Fox News. Kelly went on CNN's The Lead minutes after Hegseth's post; CNN's own story quotes this exchange. Filmed Dec. 11, inside the last 24 hours.

A different event from every earlier pitch (#4, #7, #8, #11, #12, #19, #20).

## 2. Official source and window
- **Source:** CNN's own video page, "Dem Sen. Kelly on Trump admin: 'They don't like people speaking out against them'" (The Lead with Jake Tapper, published 2026-12-11 23:28 UTC, 1:56): `https://edition.cnn.com/2026/12/11/us/video/dem-sen-kelly-on-trump-admin-they-dont-like-people-speaking-out-against-them-the-lead-jake-tapper`. Source type: the network's own player. **Network footage, owned by CNN (Warner Bros. Discovery); not public domain.**
- **Tested from this cloud box (2026-12-12):** `yt-dlp -F "<url>"` lists HLS formats up to hls-8236 (1920x1080, 30 fps) and `direct` (the page's own mp4 on clips-media-aka.warnermediacdn.com); `ffmpeg -ss 0 -t 20 -i "<direct mp4>" -c copy` returned 20.05 s of 1920x1080 h264 / aac, and the whole 116.35 s clip then downloaded. `python3 pipeline/tools/source_check.py` on this body prints `"ok": true`.
- **Window (clip seconds; approximate, the Producer measures silence):** in about 0.1 (CNN's clip opens on the question: audio starts at 0.05 and Tapper's "Secretary" at about 0.2; corrected 2026-12-12 after the first version of this pitch read the in-point off CNN's captions, which run about 6 s behind the audio), out about 116.3 (Kelly's last word "Defense." ends about 116.2; the clip itself ends at 116.35, so there is almost no handle after the last word). About 110 s of footage, one continuous take, no cut needed.
- **Lead-in:** none in CNN's clip. The captions' first six seconds ("... the word lied, but they said misrepresented what you actually had said, and firmly stood by you.") are the tail of Tapper's previous sentence about the court's opinion, said before the clip begins and not heard in it.
- CNN's own closed captions for this clip (the `.srt` in the page's video object) were pulled as the second reading; they run about 6 s behind the audio. They agree with the Whisper text below except as listed in Traps.

## 3. The question, in full (CNN's captions; Whisper small.en garbles it, see Traps)
The question as put, Jake Tapper: "Secretary Hegseth just announced that they are going to appeal it. 'See you in the Supreme Court,' he said."

## 4. The answer, word for word (machine transcript, Whisper small.en, corrected against CNN's captions where marked)
Sen. Mark Kelly:
1. "Yeah, five minutes ago."
2. "So the First Amendment is the foundation of our constitutional rights and freedoms."
3. "And we want service members especially, you know, to have a role in our public discourse, especially when it comes to military issues and national security issues."
4. "I'm on the Senate Armed Services Committee. It's my job."
5. "I was elected to be the side of accountability, on the side of Congress, on the side of the people."
6. "They don't like that. They don't like people speaking out against them."
7. "I said something the president didn't like." [captions; Whisper: "I said something, the president, and then like"]
8. "He said I should be hanged."
9. "Then they tried to indict us and throw us in jail." [captions; Whisper: "Then they try to through, I indict us"]
10. "And then because I served 25 years in the Navy, that's why they were able to go out after me, because I had this long service and I'm retired."
11. "They tried to take away my pension and my rank." [captions and Whisper both print "try"; the Producer settles it from the audio]
12. "But I'm not backing down from these guys, no matter what, because the First Amendment rights of 2 million people are on the line."
13. "So whether it goes to the Supreme Court, I am not going away on this issue."
14. "And Jake, it's really not about me. It's about those 2 million other service members that they don't want to be able to speak out."
15. "And it's kind of sad to say this, but it does work to some extent."
16. "I've heard from admirals and generals who said they've changed. Scares people, scares them away."
17. "But I'm not going anywhere. And I'm going to keep fighting this all the way to the end, because it's the right thing to do."
18. "I never thought for a second that I would have to defend the Constitution from the Secretary of Defense and the president."
19. "When I swore an oath, I was 22 years old. You swear an oath to defend and protect the Constitution. I'm having to defend it from the Secretary of Defense."

## 5. Most damning line (opening card)
"I never thought for a second that I would have to defend the Constitution from the Secretary of Defense and the president."

## 6. The charge, in the asker's terms
Hegseth is not accepting the ruling: he has just announced an appeal and told Kelly "See you in the Supreme Court." Stated inside the window, in Tapper's words. (Hegseth's "Sedition is sedition" is in his post and in the paper's lead, but Tapper does not say it in this clip; do not put it on screen as part of the question.)

## 7. Speakers
- **Sen. Mark Kelly** (D-Ariz.), U.S. Senator for Arizona; member, Senate Armed Services Committee; retired Navy captain (kelly.senate.gov "About Mark": "U.S. Navy combat pilot, a NASA astronaut, and now ... U.S. Senator for Arizona"; CNN's on-screen label: "Sen. Mark Kelly | (D) Arizona").
- **Jake Tapper**, CNN anchor and chief Washington correspondent, anchor of The Lead with Jake Tapper (CNN's own profile page, cnn.com/profiles/jake-tapper-profile).

## 8. Length
About 110 s of footage; with the on-beat intro (about 5 s) and the spotlight end screen (about 35 s) about 150 s. Under 180 s. If the Producer must shorten, the fair out-point is after line 17 ("because it's the right thing to do", about clip 97); never cut inside lines 7 to 13.

## 9. Known traps
- **CNN's frame is a split screen about a different story.** The interview sits in a small box (about x 1145 to 1868, y 247 to 653 of 1920x1080) beside live pictures of a Milwaukee shooting scene, over a banner reading "ONE KILLED, ONE INJURED IN MILWAUKEE ISLAMIC CENTER ATTACK". Shown whole, the Short would carry an unrelated breaking-news banner under Kelly's words. Crop to the interview box (16:9, about 722x406, scaled up about 1.8x to 1280x720; soft but honest) and say so in the report. Tapper and Kelly share that one box in turn.
- **Whisper garbles the question** ("appeal at CU in the Supreme Court" for "appeal it. 'See you in the Supreme Court'") and lines 7 and 9; Correction 2026-12-12: Whisper's times are right and the captions are late; the question starts the clip. Line 7 is heard by Whisper (small.en and large-v3-turbo, at several speeds) as "I said something, the president, and then, like, he said I should be hanged", where CNN's captions tidy it to "I said something the president didn't like. He said I should be hanged." Tapper is heard saying "Sure, it scares people" under line 16. Measure from the audio.
- **"25 years in the Navy" and "2 million" retired service members** are Kelly's own figures; put no number on screen as LITMUS's own. "He said I should be hanged" is Kelly's account of the president's 2025 post; the Short scores his words and does not assert it.
- **"us" in line 9** refers to the six lawmakers in the video; do not narrow it to Kelly.
- **Attack-only lines:** lines 6, 8, 9 and 11 describe what the other side did; if the meter counts them as playing the charge down, list them (the known flaw in producer.md step 4).
- **The question is a statement, not an interrogative.** The intro shows it word for word as put; do not rewrite it into a question.
- **Two threads:** the appeals ruling (this exchange) and the earlier grand jury effort to indict the six lawmakers (line 9). Do not blur them.
- **No handle after the last word:** CNN's clip ends 0.15 s after "Defense." Hold the last frame if the close needs room.

Resembles: **G1** (Hassett on Face the Nation: a network interview from the network's own stream, the anchor states the other side's position on camera). Checked against: **B3** (a hot speaker where heat and direction may disagree; here every line is in the pitch so the reading can be checked), **B1** (needs the video baked in: it is, from CNN's own file), Part 2 items 2 (cut points from caption times), 5 (misheard words) and 10 (charge inside the window), and Part 3 "Network footage" (rights flagged).

```json
{
  "format": "did-they-answer",
  "heat_guess": "warm",
  "source_url": "https://edition.cnn.com/2026/12/11/us/video/dem-sen-kelly-on-trump-admin-they-dont-like-people-speaking-out-against-them-the-lead-jake-tapper",
  "start_s": 0.1,
  "end_s": 116.3,
  "leadin_start_s": null,
  "leadin_end_s": null,
  "speaker": "Mark Kelly",
  "speaker_title": "U.S. Senator (D-Ariz.), member of the Senate Armed Services Committee, retired Navy captain",
  "asker": "Jake Tapper",
  "asker_title": "CNN anchor, The Lead with Jake Tapper",
  "question": "Secretary Hegseth just announced that they are going to appeal it. 'See you in the Supreme Court,' he said.",
  "damning_line": "I never thought for a second that I would have to defend the Constitution from the Secretary of Defense and the president.",
  "charge": "Hegseth is not accepting the ruling: he announced an appeal and told Kelly 'See you in the Supreme Court.'",
  "est_length_s": 150,
  "resembles": "G1",
  "checked_against": "B3, B1, Part 2 items 2, 5, 10, Part 3 network footage"
}
```
