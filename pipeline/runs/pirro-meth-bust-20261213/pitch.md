# Pitch (slot 2): Jeanine Pirro on the record meth-chemical seizure (2026-12-12)

**Format:** `friendly` ("Did anyone push back?"). Kayleigh McEnany, a Fox News host and former Trump White House press secretary, asks U.S. Attorney Jeanine Pirro "How did you do it?" Pirro answers with five checkable claims (a record doubled, 468,000 kilograms, 2.5 billion doses, President Trump "the first person to recognize" it, fentanyl and meth deaths "lower than ever"). McEnany's next words are "It is ... It's an incredible accomplishment", then a new subject. Nobody on camera tests a number.

**Heat guess:** `warm`. The lines that carry it, in her own voice: "to get the poison into our neighborhoods, our families, our schools" / "they are willing, these cartels, to murder, to torture, to kidnap. The violence is inevitable in these sales" / "fentanyl deaths are lower than ever, meth deaths are lower than ever. I mean, it's working".

**Topic strength (scout.md):** meets (2) a household name (Pirro, the former Fox host, now U.S. Attorney for the District of Columbia), (3) lines the meter can pin (a superlative twice, "lower than ever"; credit, "President Trump was the first person"; numbers), and (4) not the speaker of any Short in the last three days. It does not meet (1): the seizure is a Justice Department story from this week, not the day's lead (the leads on Dec. 12 were the G20 in Miami, the Fed and the Jacky Liang killing). Saturday had no hearing and no briefing, and the Sunday shows had not aired when this ran.

**Friendly rules:** (a) five checkable claims, the host's question word for word, `host_next` quoted, all below. (b) Sides: no pitch issue so far is `friendly` (the grep in scout.md returns nothing), so this is the first in the rotation, `host_lean: right`. The unposted sample of Dec. 13 (Lara Trump asks Mullin, branch `claude/producer-lara-trump-mullin-20261213`, never uploaded) was also a right-leaning host on Fox, so **the next friendly pitch must come from a left-leaning host**. The left side was checked today and had nothing: CNN's politics video sitemap has no clip dated Dec. 12 or 13; the one CNN interview from Dec. 12 (Michael Smerconish with Rep. Bryan Steil on the stock-trading ban) is a "devil's advocate" interview of a Republican, not a friendly one; ms.now is refused at its edge (scout.md) and was not tried. (c) The last two pitches (#27 pivot, #26 did-they-answer) were combative.

## 1. Story and why it is news today
The Justice Department this week announced what it calls the largest seizure of methamphetamine precursor chemicals in U.S. history: more than 468,000 kilograms, shipped from China and bound for Mexican cartels, taken from commercial vessels between February and June under terrorism forfeiture law after the Sinaloa and Jalisco cartels were designated foreign terrorist organizations. Pirro, whose office got the warrants, sat down with McEnany in Washington; Fox aired it on "Saturday in America" and published the clip on 2026-12-12 at 17:55 UTC. Aired yesterday.

**Channel check (step 2b):** no earlier pitch or Short has Pirro as the speaker. The unposted sample (above) was cut from a different Dec. 12 Fox clip (My View with Lara Trump; Mullin answering, Pirro on the panel) about the same week's drug numbers; it was never uploaded, so nothing on the channel covers this. A different event from every earlier pitch (#4 to #27). There is no first-slot pitch dated today to collide with.

## 2. Official source and window
- **Source:** Fox News's own clip page, "Cartels are 'relentless' in their efforts to get drugs into US, Jeanine Pirro says" (7:26): `https://www.foxnews.com/video/6409620324112`. Source type: the network's own player (HLS). **Network footage, owned by Fox News; not public domain.**
- **Tested from this cloud box (2026-12-13):** `yt-dlp -F "https://www.foxnews.com/video/6409620324112"` lists HLS formats up to hls-1554 (1280x720) plus hls-audio-0-en__Main_; `yt-dlp -f "hls-1554+hls-audio-0-en__Main_" --download-sections "*60-80"` returned 20.06 s of 1280x720 h264 / aac; then `--download-sections "*45-200"` returned 155.2 s. Only that window was downloaded. `python3 pipeline/tools/source_check.py` on this body prints `"ok": true`.
- **Window (source seconds, from the audio by Whisper small.en; approximate, the Producer measures silence):** in about 72.8 (McEnany's "You have been quite busy lately" starts about 73), out about 181.4 (after McEnany's "It's an incredible accomplishment."; her next sentence, "Something else that I am very interested in", follows at once, so the out-point is tight). About 108 s, one continuous take.
- **Lead-in:** none needed; the question carries its own setup inside the window.
- Fox's own closed captions for the clip (`yt-dlp --skip-download --write-subs`) were pulled as the second reading; they agree with Whisper except as listed in Traps.

## 3. The question, in full (Whisper small.en, agreeing with Fox's captions)
Kayleigh McEnany: "You have been quite busy lately. We learned this week about the largest meth precursor bust in United States history. How did you do it?"

## 4. The answer, word for word (machine transcript, Whisper small.en, checked against Fox's captions)
Jeanine Pirro:
1. "Well, the interesting part of this, Kayleigh, is that a year ago I was in Houston saying that we had just had the largest precursor of methamphetamine bust in American history, and this year we went back and shattered it."
2. "We doubled it."
3. "And it's an indication of two things."
4. "It's an indication that the cartels are relentless in their determination to try to get these drugs to the United States, to get the poison into our neighborhoods, our families, our schools."
5. "And it also is an indication that with President Trump and his creation of and designation of these cartels as transnational organizations, foreign terrorist organizations, we have the ability to seize these precursor chemicals."
6. "Here there was 468,000 kilograms from the high seas, force them into a port so that we can take these precursor chemicals that in the end, Kayleigh, amount to 2.5 billion individual doses."
7. "You know, that is a poison that they are willing, these cartels, to murder, to torture, to kidnap."
8. "The violence is inevitable in these sales, and we are on top of it because of the ability."
9. "And, you know, President Trump was the first person to recognize that we can not only get these drugs when they're here, but get them before they come to our shores."
10. "And that's why we are working so hard, because now we have the opportunity to stop it."
11. "And fentanyl deaths are lower than ever, meth deaths are lower than ever."
12. "I mean, it's working, Kayleigh."

**The host's next words (`host_next`):** "It is, and that FTO designation of a terrorist organization enabled this to happen. It's an incredible accomplishment. Something else that I am very interested in is the Scam Center Strike Force."

## 5. Most damning line
"Fentanyl deaths are lower than ever, meth deaths are lower than ever. I mean, it's working."

## 6. The charge, in the asker's terms
There is no charge: the question is "How did you do it?" That is the format. What stands unchecked is the answer's own claims: the record "doubled", 2.5 billion doses, President Trump "the first person to recognize" drugs can be stopped before they reach U.S. shores, and deaths "lower than ever". LITMUS reads the words and the follow-up, never whether the numbers are true.

## 7. Speakers
- **Jeanine Pirro**, U.S. Attorney for the District of Columbia (Fox's own page for this clip: "U.S. Attorney for D.C. Jeanine Pirro"; McEnany on air: "the United States Attorney for the District of Columbia"). An appointed official: no party label on screen. The Justice Department's own page (justice.gov/usao-dc/meet-us-attorney) answered this cloud box with a browser challenge and was not worked around.
- **Kayleigh McEnany**, host of "Saturday in America with Kayleigh McEnany" and co-host of "Outnumbered", Fox News (foxnews.com/person/m/kayleigh-mcenany and foxnews.com/shows/saturday-in-america).

## 8. Length
About 108 s of footage; with the on-beat intro (about 5 s) and the friendly end screen about 135 s. Under 180 s.

## 9. Known traps
- **Names:** Whisper writes "Janine Pirro" and "Kaylee"; Fox's captions write "Kayla", "Kaylee" and "Kelly". Correct: Jeanine Pirro, Kayleigh.
- **Line 1:** Whisper hears "we went back and shattered it"; Fox's captions have "we won back in Saturday". The audio supports "shattered it"; listen again before it goes on screen.
- **Line 6 is ungrammatical as spoken** ("force them into a port"); caption it as said.
- **468,000 kilograms** is also in Fox's own introduction before the window; it is the one number the network itself reports. The other figures (doubled, 2.5 billion doses, lower than ever) are Pirro's alone.
- **"Lower than ever"** is a superlative about national death counts; LITMUS does not check it and must not say it is false. The reading is only that the host let it stand ("It is").
- **Tight out-point:** McEnany goes straight on to the scam-center question. Cut in the silence after "accomplishment"; if there is none, end after "I mean, it's working, Kayleigh." and "It is" and quote the rest as host_next.
- **The host agrees in words** ("It is ... It's an incredible accomplishment"): that is agreement, not a check; host_next must be shown as said.
- **Not a hearing:** a seated two-camera interview with Fox's lower-third banner on screen; keep faces clear of it in the thumbnail.

Resembles: **G1** (a network interview from the network's own stream) and the ruled sample "Lara Trump asks Mullin" for the format. Checked against: **B1** (calm self-congratulation that the obvious reading and the meter may read differently: here the format counts what was left standing rather than relying on a played-down count), **B5** (a perfect count on a short answer is a reason to check), Part 2 items 2 (cut points), 5 (misheard names), 10 (everything quoted is inside the window), and Part 3 "Network footage" (rights flagged).

```json
{
  "format": "friendly",
  "heat_guess": "warm",
  "host_lean": "right",
  "host_next": "It is, and that FTO designation of a terrorist organization enabled this to happen. It's an incredible accomplishment. Something else that I am very interested in is the Scam Center Strike Force.",
  "source_url": "https://www.foxnews.com/video/6409620324112",
  "start_s": 72.8,
  "end_s": 181.4,
  "leadin_start_s": null,
  "leadin_end_s": null,
  "speaker": "Jeanine Pirro",
  "speaker_title": "U.S. Attorney for the District of Columbia",
  "asker": "Kayleigh McEnany",
  "asker_title": "Host, Saturday in America, Fox News",
  "question": "You have been quite busy lately. We learned this week about the largest meth precursor bust in United States history. How did you do it?",
  "damning_line": "Fentanyl deaths are lower than ever, meth deaths are lower than ever. I mean, it's working.",
  "charge": "No charge: a friendly question. Left unchecked: the record doubled, 2.5 billion doses, President Trump the first to recognize it, deaths lower than ever.",
  "est_length_s": 135,
  "resembles": "G1",
  "checked_against": "B1, B5, Part 2 items 2, 5, 10, Part 3 network footage"
}
```
