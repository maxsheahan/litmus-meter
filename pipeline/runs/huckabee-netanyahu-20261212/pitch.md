# Pitch (slot 2): Mike Huckabee on Netanyahu's vow to bring down Eisenkot (2026-12-11)

**Format:** `pivot`. Asked what he would tell Benjamin Netanyahu, who has promised to bring down the new prime minister, Huckabee gives two sentences on Netanyahu, then turns to President Trump's court cases, "Trump derangement syndrome" and a joke about the Washington Post. The turn is at about source 341.3 s ("President Trump has experienced very much the same thing in America").

**Heat guess:** `warm`. The lines that carry it, in his own voice: "the lawfare that he has experienced" / "what we call in America Trump derangement syndrome, where people can't see anything good that President Trump does, no matter what it is" / "the headlines in the Washington Post would read, President Trump can't swim."

## 1. Story and why it is news today
Israel has a new prime minister, Gadi Eisenkot; Benjamin Netanyahu, ousted, vowed on Dec. 10 to bring the new government down "sooner than you think". President Trump called Eisenkot on the night of Dec. 10, invited him to the White House and told Axios it was time for Netanyahu's departure (CBS News, CNN, NBC News, all Dec. 11). U.S. Ambassador Mike Huckabee, a friend of Netanyahu's for 30 years, sat down with CBS News on Dec. 11 (CBS published the interview 2026-12-11 15:44 ET; the first question refers to the call "last night"). Filmed and published yesterday.

A different event from every earlier pitch (#4, #7, #8, #11, #12, #19, #20) and from today's first-slot pitch (#26, Mark Kelly on CNN about the appeals ruling).

## 2. Official source and window
- **Source:** CBS News's own video page, "Extended interview: Mike Huckabee on Eisenkot's call with Trump, what's next for Netanyahu" (23:17): `https://www.cbsnews.com/video/extended-interview-mike-huckabee-on-gadi-eisenkots-call-with-trump-whats-next-for-netanyahu/`. Source type: the network's own player (HLS in the page's `og:video:url`). **Network footage, owned by CBS News (Paramount); not public domain.**
- **Tested from this cloud box (2026-12-12):** `yt-dlp -F "<url>"` lists HLS formats up to hls-3175 (1920x1080, 30 fps) plus hls-audio_aac-English; `yt-dlp -f "hls-3175+hls-audio_aac-English" --download-sections "*275-420" --force-keyframes-at-cuts` returned 145.0 s of 1920x1080 h264 / aac. Only that window was downloaded. `python3 pipeline/tools/source_check.py` on this body prints `"ok": true`.
- **Window (source seconds, from the audio by Whisper small.en; approximate, the Producer measures silence):** in about 295.0 (Phillips's "The outgoing prime minister" starts about 295.3, after about 3 s of quiet following laughter), out about 398.6 (Huckabee's "...as a nation and as a people" ends about 398.2; Phillips's next line "You sound almost sympathetic to Mr. Netanyahu" starts within about a second, so the out-point is tight). About 103 s, one continuous take, no cut needed.
- **Lead-in:** none needed; the question carries its own setup inside the window.
- **Pivot:** about source 341.3 s (about 46 s into the clip).
- CBS's own closed captions for the video (the `captions` .adb_xml in the page's video object) were pulled as the second reading; they agree with Whisper except as listed in Traps.

## 3. The question, in full (CBS's captions, agreeing with Whisper except the name)
Trevor Phillips: "The outgoing prime minister has promised to do all he can to bring down Mr. Eisenkot. Said yesterday in terms, sooner than you think. If you had a message for him, what would it be?"

## 4. The answer, word for word (machine transcript, Whisper small.en, checked against CBS's captions)
Mike Huckabee:
1. "I don't know that I would have a message for him because he's been at this longer than most of us."
2. "He didn't get to be the longest-serving prime minister in Israel's history by not understanding how the game is played."
3. "But I also think that if you look at how he has been dealt with and the accusations thrown at him, the lawfare that he has experienced, are there some raw feelings? Of course there are."
4. "President Trump has experienced very much the same thing in America: court cases filed, usually dropped, often dismissed out of hand as ridiculous."
5. "But it still is extraordinary pressure, what we call in America Trump derangement syndrome, where people can't see anything good that President Trump does, no matter what it is."
6. "I've often said if President Trump walked across the surface of the Potomac River, the headlines in the Washington Post would read, President Trump can't swim."
7. "So that's the world we live in. It is just the way it is."
8. "Look, it's something we all hope will result, ultimately, in a stronger Israel, a stronger U.S.-Israel relationship, and a more objective and undistorted picture of Israel as a nation and as a people."

## 5. Most damning line (opening card)
"I don't know that I would have a message for him."

## 6. The charge, in the asker's terms
The ousted prime minister has promised to do all he can to bring down the new prime minister, "sooner than you think"; what does the U.S. ambassador say to him? Stated inside the window, in Phillips's words.

## 7. Speakers
- **Mike Huckabee**, U.S. Ambassador to Israel (CBS News's own page for this interview: "Mike Huckabee, the U.S. ambassador to Israel"). Former Republican governor of Arkansas; an appointed official, so no party label on screen. The embassy's own page (il.usembassy.gov) answered this cloud box 403 and was not worked around.
- **Trevor Phillips**, CBS News (CBS's page: "told CBS News' Trevor Phillips"). CBS has no profile page for him that this box could find (cbsnews.com/team/trevor-phillips/ is 404); label him "Trevor Phillips, CBS News" and nothing more.

## 8. Length
About 103 s of footage; with the on-beat intro (about 5 s) and the spotlight end screen (about 35 s) about 143 s. Under 180 s.

## 9. Known traps
- **Whisper mishears the names:** "Mr. Eisenhower" for "Mr. Eisenkot" (question) and "no, then Yahoo" for "Netanyahu" (the next question, outside the window). CBS's captions give Eisenkot.
- **"Said yesterday in terms, sooner than you think"** is Phillips quoting Netanyahu; no quotation is checked here beyond CBS's captions. Show the question word for word.
- **Tight out-point:** Phillips starts his next question about a second after "as a people". Cut in the silence; if there is none, hold the last frame.
- **Line 3 is a question he answers himself** ("are there some raw feelings? Of course there are"); keep it as one caption group.
- **Line 4's "usually dropped, often dismissed"** is Huckabee's account of the Trump cases; LITMUS scores the words and asserts nothing about the cases.
- **Attack-only lines:** lines 5 and 6 are about Trump's critics and the Washington Post; if the meter counts them as playing the charge down, list them (producer.md step 4).
- **Two men, two countries:** "he" in lines 1 to 3 is Netanyahu; from line 4 it is Trump. Do not blur them on screen.
- **Not a hearing:** a seated two-camera interview; the camera is on Phillips for the question and on Huckabee for the answer. No banner, no split screen (frames checked at clip 22, 40, 70, 100, 122 s).

Resembles: **G1** (Hassett on Face the Nation: a CBS interview from CBS's own stream) and **G2** for shape (a short direct answer, then a turn). Checked against: **B3** (a warm speaker where heat and direction may disagree; every line is in the pitch), **B1** (video baked in: it is, from CBS's own stream), Part 2 items 2 (cut points), 5 (misheard names), 10 (charge inside the window), and Part 3 "Network footage" (rights flagged).

```json
{
  "format": "pivot",
  "heat_guess": "warm",
  "source_url": "https://www.cbsnews.com/video/extended-interview-mike-huckabee-on-gadi-eisenkots-call-with-trump-whats-next-for-netanyahu/",
  "start_s": 295.0,
  "end_s": 398.6,
  "pivot_s": 341.3,
  "leadin_start_s": null,
  "leadin_end_s": null,
  "speaker": "Mike Huckabee",
  "speaker_title": "U.S. Ambassador to Israel",
  "asker": "Trevor Phillips",
  "asker_title": "CBS News",
  "question": "The outgoing prime minister has promised to do all he can to bring down Mr. Eisenkot. Said yesterday in terms, sooner than you think. If you had a message for him, what would it be?",
  "damning_line": "I don't know that I would have a message for him.",
  "charge": "Netanyahu has promised to do all he can to bring down the new prime minister; what is the U.S. ambassador's message to him?",
  "est_length_s": 143,
  "resembles": "G1",
  "checked_against": "B3, B1, Part 2 items 2, 5, 10, Part 3 network footage"
}
```

---
_Generated by [Claude Code](https://claude.ai/code)_
