# Pitch (paper, brief 1): Dave McCormick on the report that Trump promised China more chips (2026-12-16)

Tied to the paper's **brief 1** for 2026-12-17: "Commerce Secretary Lutnick heads into a Senate grilling over Nvidia chip exports to China". The paper's lead (Trump's veto of the second Epstein files bill, late Dec. 16) had no question-and-answer exchange on a source's own player in the last 24 hours (see "What was checked" below), so this pitch uses brief 1.

## Story and why today
Howard Lutnick testifies to the Senate Banking Committee on Thursday, Dec. 17, on Nvidia export licenses and chips reaching China. On Wednesday afternoon, Dec. 16 (live, about 3:53 p.m. ET), Fox News's Martha MacCallum interviewed Sen. Dave McCormick, whom she introduced as one of the senators who will question Lutnick, and asked him about a report in Chinese media that President Trump promised China more chips at the G20. He did not say whether he thinks it is true.

## Source (tested)
- Fox News, "The Story with Martha MacCallum", Dec. 16, 2026. Fox's own video page: https://www.foxnews.com/video/6409810908112 ("$200M in Nvidia chips found in stolen trucks", 344 s). Network footage, owned by Fox News; not public domain.
- Tested from this cloud box: `yt-dlp -F https://www.foxnews.com/video/6409810908112` lists HLS formats up to 1280x720, and `yt-dlp -f "bv*[height<=1080]+ba/b" --merge-output-format mp4 --download-sections "*120-300" ...` pulled 180 s at 1280x720.
- Window (seconds of the Fox video, measured from the audio by a Whisper small.en machine transcript, approximate; the Producer measures silence): question 235 to 252, answer 252 to 298. Lead-in (her remark before the question) 217 to 235. The host's next words start at about 298 ("Through remote access issues.").

## The question, in full (machine transcript, Whisper small.en)
Lead-in, Martha MacCallum: "Yeah, there's no doubt that this competition is akin to the nuclear battle, to the space battle, where you have technology that when it's shared, amps up the rivalry between the two greatest superpowers in the country. And right now, United States and China, to be sure."
Question: "There's reporting from Chinese media that President Trump in their meetings at the G20 promised more chips to China. That has not been substantiated on the White House side. You know, do you have anything to share with us on that? What do you think about that report? Do you think it's true?"

## The answer, word for word (machine transcript, Whisper small.en)
Dave McCormick: "Well, there's two things we need to do to win the AI race. One is to maintain the innovation at home. And the other is to make sure that the Chinese don't steal or get access to our most advanced chips. And the president's been very clear, and I think wisely, that lagging chips, chips that are a couple years behind the leading chips, are chips that we can share more broadly. But the more advanced chips really give us a unique advantage in this AI competition with China, which we really must win. And so I won't respond to any unverified reports, but I do think the president's made clear that those most advanced chips cannot fall in the hands of the Chinese. And I think from the reports we're seeing, it looks like somehow through smuggling or through remote access, those Blackwell chips have gotten into the hands of the Chinese."

## Most damning line
"And so I won't respond to any unverified reports."

## The charge, in the asker's terms
That President Trump, in his G20 meetings, promised more chips to China. She asks a plain yes-or-no: "Do you think it's true?"

## Speakers
- Dave McCormick, U.S. Senator, Republican, Pennsylvania (mccormick.senate.gov; Fox's on-screen label reads "Dave McCormick (R-PA)"). The host says he will question Lutnick at the Banking Committee hearing.
- Martha MacCallum, anchor of "The Story with Martha MacCallum", Fox News (foxnews.com/shows/the-story; the show's name is on screen).

## Format, heat, length
- Format: `did-they-answer`. Asked whether the report is true, he lists what it takes to win the AI race, praises the president's position, and says he will not respond to unverified reports.
- heat_guess: `cool`. The hottest words are "which we really must win" and "cannot fall in the hands of the Chinese".
- Estimated length: about 63 s of footage, under 90 s with intro and end.
- Topic strength: (1) yes, Drudge leads "LUTNICK HOT SEAT" and it is the paper's first brief; (2) a sitting senator who will question Lutnick, not a household name; (3) yes, a plain "Do you think it's true?" that the answer skips; (4) yes, McCormick has no Short in the last three days.
- Channel check: no earlier pitch or Short on McCormick. Earlier Nvidia Shorts exist (Huang hearing Dec. 3 and 4, Rubio on chips Dec. 9, Trump on Huang Dec. 10); this one adds the question of what Trump promised China, the day before Lutnick testifies.

## Humor scoring
```
candidate: Sen. Dave McCormick, asked by Martha MacCallum, Fox News (The Story), Dec. 16, 2026
asked_plain: Did Trump promise China more chips at the G20? Is it true?
punchline: "And so I won't respond to any unverified reports"
asked_vs_answered: Asked if Trump promised China more chips. Talks about winning the AI race.
kind: swerve
scores:
  question_clear: 2   (one fact, three plain asks ending "Do you think it's true?")
  gap:            1   (he stays on chips but never touches whether it is true)
  deadpan:        1   (said as a sober policy answer)
  build:          0   (no follow-up; the host moves on)
  ends_clean:     1   (the refusal comes in the middle; the answer ends on smuggling)
humor_total: 5
flags: none
why_it_may_not_land: declining to comment on an unverified report is a routine non-answer; the laugh is small.
```
Runner-up:
```
candidate: Sen. John Kennedy, asked by an unnamed reporter, Fox News clip, Dec. 16, 2026
asked_plain: Your reaction to reports Huang had sex with other foreign nationals?
punchline: "I mean, I wouldn't let the guy around my wife."
asked_vs_answered: Asked about Huang's affairs. Says it is his business, then the wife line.
kind: straight-absurd
scores:
  question_clear: 2
  gap:            1
  deadpan:        0
  build:          1
  ends_clean:     2
humor_total: 6
flags: in-on-it, prepared-joke
why_it_may_not_land: Kennedy is in on the joke, the asker is unnamed, the clip is a 404x720 vertical crop, and it is about Huang's affairs rather than the Lutnick hearing.
```
The Kennedy clip is one point funnier but fails the named-asker rule and is not about the brief; McCormick clears every rule.

## Resembles / checked against
- Resembles G3 (Warren "was that a lie?"): a yes-or-no question the speaker will not answer yes or no.
- Checked against Part 2 no. 1 (the lead-in is given with its window), no. 5 (Whisper wrote "Wong" for Huang elsewhere in the segment; no such name falls inside this window; "Blackwell" is Nvidia's chip line), and no. 10 (the charge is stated inside the window).

## Known traps
- The report is from Chinese media and, in the host's words, "has not been substantiated on the White House side". The Short must show that line of her question; LITMUS does not say whether the report is true.
- Split screen with file footage of Trump and Xi beside the two speakers; the chyron names McCormick with "Senate Foreign Relations Committee" while the host introduces him as questioning Lutnick at Banking. Label him "Sen. Dave McCormick (R-Pa.)" only.
- Her lead-in says "two greatest superpowers in the country" (her slip); it is outside the Short's window.
- The source video is 344 s; 180 s (120 to 300) were pulled for this pitch. No more than that is needed.

## What was checked for the lead (Epstein veto) and why none qualified
- NBC News video "Trump sends message to House after vetoing Epstein Files Transparency Act II" (10:03): the House clerk reading the veto message. No question, no answer.
- CNN "Trump strongly considers a veto of Epstein files bill, sources say" (1:06) and CBS "Final day for Trump to sign or veto Epstein files bill" (1:04): anchor and correspondent reports, no exchange.
- Fox News "Trump tells Congress he vetoes new Epstein files bill" (0:28): an anchor read.
- Speaker Mike Johnson's "Everybody will vote their conscience" and Thomas Massie's "heaven help him" were said to reporters at the Capitol; no video of either was found on a network's or government's own player (CNN politics video sitemap, Fox video sitemap, NBC and CBS pages, whitehouse.gov videos).
- Hosts that did not serve this box: c-span.org (403), thehill.com (403 to the fetcher), ms.now (403 at its edge, known).

```json
{
  "format": "did-they-answer",
  "heat_guess": "cool",
  "humor_total": 5,
  "humor_kind": "swerve",
  "asked_vs_answered": "Asked if Trump promised China more chips. Talks about winning the AI race.",
  "source_url": "https://www.foxnews.com/video/6409810908112",
  "start_s": 235,
  "end_s": 298,
  "leadin_start_s": 217,
  "leadin_end_s": 235,
  "speaker": "Dave McCormick",
  "speaker_title": "U.S. Senator (R-Pa.)",
  "asker": "Martha MacCallum",
  "asker_title": "Anchor, The Story with Martha MacCallum, Fox News",
  "question": "There's reporting from Chinese media that President Trump in their meetings at the G20 promised more chips to China. That has not been substantiated on the White House side. You know, do you have anything to share with us on that? What do you think about that report? Do you think it's true?",
  "damning_line": "And so I won't respond to any unverified reports.",
  "charge": "That President Trump promised China more chips in his G20 meetings.",
  "est_length_s": 63,
  "resembles": "G3",
  "checked_against": "Part 2 nos. 1, 5, 10"
}
```
