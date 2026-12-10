# Audit v1: "Same question, many answers" (LITMUS, Should the 12-year-old get adult punishment?)

Auditor: an independent subagent that did not build the video. Audited 2026-12-10, following `pipeline/prompts/producer-compilation.md` step 11.
Files audited: `out/final.mp4` (133.767 s, 1080x1920, 30 fps), `out/v1-voice.mp4`, `out/spec-c-v1.json`, `out/compile-report.json`, `manifest.json`, `segs.json`, all five `seg-*/` folders, `src/`, `intro/intro.html`, `endscr/end.html`.
Scratch work (frames, wavs, scripts) is in `out/audit-work/`.

Clock note: final = v1 + 5.4 s. Measured by cross-correlation, the final's audio sits +0.024 s and its video +1 frame (+0.033 s) after v1+5.4. The shift is the same in every segment, so the relative A/V shift between the two files is about 9 ms and does not matter.

| # | Item | Result |
|---|---|---|
| 1 | Calls and counts match calls-3run and the duck reading, inside the window | PASS |
| 2 | Caption words and speakers match the transcripts | **FAIL** |
| 3 | Captions locked to audio (first and last line, every segment) | PASS |
| 4 | Every cut in silence, no foreign fragment in the first or last 0.3 s | PASS |
| 5 | Set is honest (same or close-variant question, header fits all) | PASS (ruling below) |
| 6 | Balance (parties, networks) | PASS (reported, one-sided on networks) |
| 7 | Loudness and true peak, joins | PASS |
| 8 | Text overflow and overlap on frames, no empty footage box on cards | PASS |
| 9 | Music under the whole video, a beat or two on the end card, then fades | **FAIL** |
| 10 | Names, titles, labels and credits checked against reliable pages | PASS |

---

## 1. Calls and counts: PASS

The `calls-3run.json` lines, the compile report and the verdict cards agree.

| Seg | calls-3run (bigger / smaller / straight) | duck reading (`duck-out/ducks.json`) | compile-report | verdict card |
|---|---|---|---|---|
| 1 Trump | 4/0/0 (all 3 runs overplaying on every line) | 4 x "not asked" | played up, 4 claims, up 4 | "4 OF 4 CLAIMS PLAYED IT UP" |
| 2 Fleischer | 2/0/0 (all 3 runs overplaying) | 2 x "not asked" | played up, 2 claims, up 2 | "2 OF 2 CLAIMS PLAYED IT UP" |
| 3 Grasso | 0/0/2 | answers, answers | answered | "ANSWERED", "Yes: let a judge send it to adult court." |
| 4 Gonzalez | 0/0/2 | aside, **ducks** ("says undecided") | ducked, ducked 1 | "DUCKED", "Says the law needs a look. No yes or no." |
| 5 Mills | 0/0/8 | aside, aside, answers x6 | answered | "ANSWERED", "No: adult charges don't help a child." |

- Windows are the whole clips ([0, dur]). Every scored line in the compiled spec falls inside its window. Trump 0.05 to 8.32 in 0 to 8.367. Fleischer 11.727 to 21.527 in 11.367 to 21.567. Grasso 24.667 to 56.747 in 24.567 to 56.767. Gonzalez 59.777 to 82.487 in 59.767 to 82.6. Mills 85.7 to 117.14 in 85.6 to 117.233.
- Every line's `at` and `until` in `spec-c-v1.json` equals the segment's `spec-v1.json` time plus that segment's offset (0, 11.3667, 24.5667, 59.7667, 85.6), with a difference of 0.000 s on all 26 lines. The text and speaker are the same on all 26.
- The offsets chain correctly: each one equals the previous offset plus the previous segment's duration plus the 3.0 s gap.

## 2. Caption words and speakers: FAIL

What matches:
- After normalizing case and punctuation, the caption text in every segment equals that segment's `transcript.json` word for word: Trump 34/34 words, Fleischer 32/32, Grasso 88/88, Gonzalez 64/64, Mills 95/95.
- Speaker splits are right in every frame I checked (`audit-work/fr/sheet03` to `sheet05`, `audit-work/cap/tile.png`). Cooper's two lines sit under "ANDERSON COOPER CNN" and Grasso's under "GEORGE GRASSO". The reporter's line sits under "REPORTER NEWS CONFERENCE" and Gonzalez's under "ERIC GONZALEZ". No caption sits under another person's name line. The split points match the transcript's speaker-turn dashes and the source transcripts.

**The FAIL: Mills, line 2, a spoken word is missing from the caption.** The caption reads "But let's take a breath and acknowledge that children do childish things." On tape he says "...children do childish **things, right?**" and then "And this law came about...". The evidence:
- `src/f5-fmc-dwf9mrtjoy4vbz5m.txt`, the whole-video transcript: "acknowledge that children do childish things, right? And this law came about".
- My own Whisper passes on `seg-mills/clip.wav`:
  - window 8.0 to 12.5 s, beam 5: "that children do childish things, right?"
  - window 11.0 to 12.4 s: "Right? And this"
  - window 10.9 to 13.4 s: "Right and and this law came about"
- RMS shows a separate burst at clip 11.2 to 11.5 s (-26 to -30 dBFS) after a pause at 10.7 to 11.1 s (-44 to -57 dBFS). That burst is "right?", at v1 about 96.8 s and final about 102.2 s.
- The segment's `transcript.json` dropped it, so the caption and the spec inherited the gap.

The omission does not change the meaning, but captions must be verbatim, and the package quotes each answer word for word. Fix: add "right?" to Mills line 2 in the segment spec (`text` and the `full_text`/plan text), recompile and re-render. The scoring text changes, so re-score the line or note the change.

Two disputed words, judged acceptable but listed:
- **Fleischer, "yeah,"** (builder flag): acceptable. In my passes, the default decode and a prompted decode both heard "Yeah, it deserves". A beam-5 decode heard "It deserves", and the whole-video transcript of the other Fox upload of the same clip (`src/fox-6409440679112.txt`) has no "yeah". RMS shows a short soft burst at 8.70 to 8.75 s and then continuous speech from 9.0 s, which neither proves nor rules out the word. It is a filler that changes nothing. Keeping it is defensible, and so is dropping it. Do not quote it in the description as a certain word.
- **Grasso, "from what we've seen in red,"**: CANNOT-VERIFY the last word. Every pass (the source `.txt`, the segment transcript and three of mine) hears "in red". In context it is probably a name, likely a colleague's report (Cooper later says "...Randy's report", also likely misheard). I left it as heard. Consider checking against CNN's own transcript if one is published.

## 3. Captions locked to audio: PASS

- **Placement of the tape:** each `seg-*/clip.wav` was cross-correlated against v1 and final audio (`audit-work/xc.py`).

  | Seg | v1 slip at head and tail | final slip (vs v1 + 5.4) | correlation r |
  |---|---|---|---|
  | Trump | +0.0000 | +0.0236 | >= 0.95 |
  | Fleischer | +0.0004 | +0.0240 | >= 0.95 |
  | Grasso | +0.0010 | +0.0247 | >= 0.95 |
  | Gonzalez | +0.0017 | +0.0253 | >= 0.95 |
  | Mills | +0.0021 | +0.0257 | >= 0.95 |

  There is no step from one segment on, so there is no compile offset error.
- **Caption switch times on screen:** cropped from final.mp4 at each line's start time +5.4, 0.1 s before and 0.1 s after (`audit-work/cap/tile.png`). Every first and last line I checked shows the old state at -0.1 and the new caption at +0.1:
  - Trump 0.05 and 6.6
  - Fleischer 11.727 and 16.087
  - Cooper 24.667
  - Grasso 34.567 and 53.237
  - Reporter 59.777
  - Gonzalez 66.247 and 75.657
  - Mills 85.7 and 113.22

  So the render follows the spec to within 0.1 s.
- **Caption time vs measured speech onset** (10 ms RMS, clip clock):

  | Seg | First line | Last line |
  |---|---|---|
  | Trump | 0.05 vs about 0.03 | 6.60 vs 6.60 |
  | Fleischer | 0.36 vs about 0.36 | 4.72 vs about 4.85 (caption leads by 0.13 s) |
  | Grasso | Cooper 0.10 vs about 0.05; Grasso 10.00 vs 9.97 | 28.67 vs about 28.8 (soft "and") |
  | Gonzalez | 0.01 vs 0.02 | 9.66 / 15.89 vs within about 0.15 (room tone, onsets soft) |
  | Mills | 0.10 vs 0.09 | 27.62 vs 27.58 |

  Every offset is within ±0.15 s, with no lag in which a caption trails its words noticeably.

## 4. Every cut in silence: PASS

These are the RMS levels in 30 ms blocks for the first and last 0.3 s of each clip, with the source context transcribed around each out point.

| Seg | First 0.3 s | Last 0.3 s | Next words in the source |
|---|---|---|---|
| Trump | -76 dB, then Trump's own "This" from 0.05 | "price." tail, then -70 to -80 | anchor's "So that 13-year-old..." comes later, about 0.6 s after the out point |
| Fleischer | -56 to -66, all pause; speech starts at 0.36 | "sentence." decay to -67 | the Fox clip ends |
| Grasso | Cooper's own "How" from about 0.1 | "court." then -44/-61 | source RMS: speech ends 46.92, pause at -40 (studio floor) to 47.56, "You know, I think society" at 47.59; the out point 46.985 is inside that pause |
| Gonzalez | room tone -35 to -41 (never silent), then the reporter's "I mean" | "accountability." then room tone -38 to -49 | "If he were a few days older" |
| Mills | -62/-57, then Mills's own "But" at 0.09 | "adult." then -59 | "A 12-year-old is a child" at source 97.64, 0.8 s after the out point (96.855) |

- No first or last 0.3 s holds another speaker.
- **Gonzalez head** (builder flag): the clip begins on the reporter's "I mean". The "I" is clipped, because the room never falls silent and the in point is the quietest 30 ms. The fragment belongs to the captioned asker of that same segment, not to an outside speaker, and her caption reads "I mean,". **Acceptable.**

## 5. The set is honest: PASS (ruling on Trump and Fleischer)

What each person was asked, from the tape and the source transcripts in `src/`:

| Seg | Question or prompt | Fits the header? |
|---|---|---|
| 3 Grasso | Cooper, on screen: "How is it acceptable this 13-year-old will serve 18 months? ... what do you think?" | Close variant. He says no, and that a judge should be able to send this individual to adult court. |
| 4 Gonzalez | Reporter, on screen, after "...seeing how people of that age are acting": "how is there accountability if ... they're not getting the most serious consequences?" | Close variant. |
| 5 Mills | FOX 5 anchor, dropped before the in point: "some people are wondering if there was ever a case to charge them as adults ... What do you make of it?" (`src/f5-fmc-dwf9mrtjoy4vbz5m.txt`) | Close variant, about all three suspects. His answer names the 12-year-old. |
| 1 Trump | No question on any tape. Fox: "Here he is last night at the Kennedy Honors". The first bite, cut, is "it's really terrible that because he's young, that he's got to spend very little time in jail." | See ruling. |
| 2 Fleischer | No question; this is an Outnumbered panel answer. Fox's own title: "New York has to change its juvenile punishment laws". | See ruling. |

**Ruling: "close variant" covers Trump and Fleischer, and they belong in the set.**
- **Trump:** the remark is about exactly the header's issue, that the boy gets little jail time because he is 12. His answer ("I don't care if he's 12 years old or if he's 100 years old ... he should pay a much bigger price") is a direct yes to "Should the 12-year-old get adult punishment?". It is a red-carpet press exchange, which is a video interview.
- **Fleischer:** his segment's topic is juvenile punishment law for this child, and "it deserves a life sentence" is only possible through adult punishment.
- **What is honest and what is not:** neither man was shown being asked the header's words, and the duck reading says "not asked" for both. The video does not claim otherwise. The intro says only "Same question. ... Five answers.", the end screen says "Said in public Dec. 3 to 9", and no interviewer caption is shown for either.
- **Condition for the package:** the description and social text must not say these two were "asked" the question. Say "said" or "responded", as the end screen does.
- **Header wording:** it fits all five.
- **Header label:** on segments 3 and 4 the header's label line reads "ANDERSON COOPER" or "REPORTER" above "Should the 12-year-old get adult punishment?", even while Grasso or Gonzalez is answering. A viewer could read the header as Cooper's own words. Cooper's real words are captioned directly below, so this is a style concern, not a FAIL.

**"12-year-old" vs "13-year-old" is defensible.**
- He was 12 at the time of the attack (Thanksgiving Eve, Wed Nov. 25, 2026) and is 13 now. CNN on tape: "this 13-year-old, who was 12 at the time of this alleged killing".
- Fox News (Dec. 7) says the 13-year-old "was 12 at the time of the attack, so his case is in Family Court".
- The legal question (family court, an 18-month maximum) turns on his age at the offense. Gonzalez and Mills both say "12-year-old" on tape.
- Cooper's caption says "13-year-old" under a "12-year-old" header. That is verbatim and correct, but a one-line note in the description ("12 at the time of the attack, now 13") would head off comments.

## 6. Balance: PASS (reported for REPORT.md)

- **Networks:** 4 of 5 clips come from Fox-owned outlets: Fox News (Trump, Fleischer) and FOX 5 New York (Gonzalez, Mills; Fox Television Stations, a Fox Corporation sister of Fox News). 1 of 5 is CNN (Grasso, AC360). The Trump footage is Fox & Friends, whose own bug is on screen.
- **Parties:**
  - Trump: Republican, the sitting President.
  - Fleischer: Republican; press secretary to George W. Bush.
  - Gonzalez: Democrat; elected Brooklyn DA.
  - Grasso: no party role on tape; a retired NYC criminal court judge and former NYPD officer.
  - Mills: no party role; a criminal defense attorney and law professor.
- **The answer split** is 3 yes, 1 no, 1 ducked. Both "played it up" calls are the two Republicans. Not a FAIL. Report the Fox-heavy network mix to Max.

## 7. Loudness and true peak: PASS

- **Whole final:** -14.6 LUFS integrated, LRA 10.0 LU, true peak **-1.5 dBTP**. That is in range (-14 to -15 LUFS, TP <= -1.5), but the peak sits exactly at the limit.
- **Per segment** (integrated, ebur128):

  | Seg | v1 | final |
  |---|---|---|
  | Trump | -14.0 | -14.5 |
  | Fleischer | -13.8 | -14.3 |
  | Grasso | -14.0 | -14.5 |
  | Gonzalez | -14.3 | -14.8 |
  | Mills | -13.8 | -14.3 |

  The spread is 0.5 LU.
- **At each join** (v1, the 3 s either side of the card):

  | Join | Before | After |
  |---|---|---|
  | 1 to 2 | -14.4 | -15.3 |
  | 2 to 3 | -13.6 | -14.1 |
  | 3 to 4 | -14.6 | -14.3 |
  | 4 to 5 | -15.3 | -13.8 |

  The largest step is 1.5 LU (4 to 5). No segment is plainly louder or quieter.
- **Music-only sections:** intro -33.8 LUFS, verdict cards -31.5 to -32.3, end screen -34.7. The bed sits about 19 LU under the tape.

## 8. Text overflow and overlap on frames: PASS

I extracted 40 full-resolution frames from final.mp4 with ffmpeg (`audit-work/fr/f*.png`, sheets `audit-work/fr/sheet00` to `sheet09.png`) and read every sheet. I also read the caption-boundary crops (`audit-work/cap/tile.png`).

- **Intro** (1.0, 2.6, 4.6, 5.3 s): the question wraps cleanly in its box. The five name tags and gauges do not overlap. "FIVE ANSWERS." sits clear.
- **Headers:** all five show their number, the speaker label and the question on one line, clear of the footage.
- **Captions:** every caption sampled fits in at most 2 lines inside the margins. Long lines break cleanly: Fleischer line 2, Grasso c2 in 4 chunks, Gonzalez c2 in 2 chunks, Mills c3 in 2 chunks, Mills c8 hyphenated "12-year-/old". Chips ("PLAYED UP", "ANSWERED THE QUESTION") sit below the captions without touching.
- **Verdict cards** (15.3, 25.2, 63.7, 89.5, 123.9 s): name, role, call and the "why" line each fit, with no overlap. The cards have no footage box at all, so there is no empty or gray box. The empty bordered count box in the dashboard (bottom-left) during answer clips is the template's "N of M" box before a claim lands. It is not a footage box.
- **End screen** (126.2 to 133.2 s): five rows with YES/YES/YES/DUCKED/NO stamps, "THREE YES. ONE NO. ONE DUCKED.", the context line, and the URL card with its credit line. None of them overflows.
- The builder's stills check reports layout item 17 PASS at 1080 and 320 px.

## 9. Music: FAIL

What works:
- I separated the bed by subtracting the music-free `assembled.mp4` from final.mp4 (gain 0.935, `audit-work/mus3.py`).
- The bed plays through the whole body at -32 to -36 dBFS per 10 s, and no 1 s window falls below -39.5 dBFS. It is also present in voice pauses: -36 to -39 dBFS where v1 is below -50.
- It plays on the intro, under every verdict card (-33 to -36 dBFS) and on the end screen. The end screen's first 5.4 s, about 125.2 to 130.6 s, carry the bed at about -35 dBFS.

**The defect: the bed's own track ends, then loops back and restarts under the last second of the end card.**
- `mix-compilation.sh` loops the bed with `-stream_loop -1`. The bed file (`litmus-reading-take3-straight-bd9a4700.mp3`) is 132.36 s long, shorter than the 133.77 s video.
- Measured in final.mp4 in 0.1 s blocks from the end-screen start (125.233 s):
  - The track's own ending fades from about 130.6 s (-51 dBFS) to -89 dBFS at 132.1 to 132.2 s.
  - Sound comes back at **132.33 s**: -48, -51, -39, then -31 to -35 dBFS from 132.7 to 133.3 s.
  - The script's 0.8 s fade then cuts it at 133.77 s.
- The restart lines up with the bed file's loop point: the bed is aligned to video t=0 (correlation r=1.00 at 125.5 s), and the loop falls at 132.36 s. The returning audio matches the opening of the bed track.
- So the viewer hears the music end, about 0.2 s of silence, and then the opening bars of the music start again for about 1.3 s before being cut. That is not "a beat or two on the end card, then fades".
- The script's `end_card_music: PASS` gate cannot catch this, because it only measures RMS over the end card.

Fix, any one of:
- end the bed before its loop point: no `-stream_loop`, and start the 0.8 s fade by about 131.5 s
- trim the end screen so total <= 132.3 s
- use a bed at least 134 s long

## 10. Names, titles, labels and credits: PASS

- **Donald Trump, "President":** correct.
  - Kennedy Center Honors red carpet, Dec. 7, 2026. Fox's own on-screen bug on the clip reads "WASHINGTON MONDAY" (`audit-work/fr/sheet01.png`), and Dec. 7, 2026 is a Monday. The Fox anchor says "last night at the Kennedy Honors" in a segment uploaded Tue Dec. 8, 07:22 ET.
  - No official Kennedy Center page for the 2026 date was found by web search, so the date rests on Fox's bug and the anchor.
- **Ari Fleischer, "Former Bush press secretary":** correct; he was George W. Bush's press secretary, 2001 to 2003. Fox's chyron on the clip says "FORMER WHITE HOUSE PRESS SECRETARY".
- **George Grasso, "Former New York City judge":** CNN's own chyron on the clip reads "George Grasso | Former NYC Criminal Court Judge", and CNN's page description says "Former NYC criminal court judge George Grasso". On tape he says "I retired as a judge back in 2022."
- **Anderson Cooper, "CNN":** correct.
- **Eric Gonzalez, "Brooklyn District Attorney":** correct, per Fox News, Dec. 7, 2026 (foxnews.com/us/13-year-old-suspect-jacky-liang-brooklyn-subway-beating-2-other-open-cases) and FOX 5's page title.
- **Dante Mills:** "Criminal defense attorney" is correct, per FOX 5's page: "Criminal defense attorney and law professor Dante Mills". Minor inconsistency: his name line and the end screen say "Criminal defense attorney", but his **verdict card says "Defense attorney"** (manifest `role`). That is not wrong, but should be made the same.
- **Intro tags** TRUMP / FLEISCHER / GRASSO / GONZALEZ / MILLS: correct.
- **Victim:** the end screen's "Jie Cai "Jacky" Liang" matches Fox News's own spelling ('Jie Cai "Jacky" Liang', Dec. 7, 2026). ABC7 writes "Jacky Jie Cai Liang".
- **Credits:** every one names the footage's own publisher, played from that publisher's own player:

  | Seg | Credit | Source |
  |---|---|---|
  | Trump | Fox News | video.foxnews.com/v/6409421420112 |
  | Fleischer | Fox News | 6409441047112 |
  | Grasso | CNN, Anderson Cooper 360 | cnn.com/2026/12/09/... |
  | Gonzalez | FOX 5 New York | fox5ny.com fmc-0apz7xf8c9w5xzte |
  | Mills | FOX 5 New York | fmc-dwf9mrtjoy4vbz5m |

  The end screen's credit line reads "Video: Fox News, CNN, FOX 5 New York, Dec. 3 to 9, 2026."

---

## Extra checks

**End screen stamps and dates: fair and correct.**
- **Trump YES:** "he should pay a much bigger price", age no matter. Fair.
- **Fleischer YES:** "it deserves a life sentence". Fair.
- **Grasso YES:** a conditional yes. 18 months is not acceptable, the law should be amended, and in this case a judge should be able to send him to adult court. Fair, as a yes by way of a law change.
- **Gonzalez DUCKED:** asked how there is accountability, he says the law needs a look and gives no position on this boy's punishment. Fair for the clip shown.
- **Mills NO:** "There is no benefit to charging a 12-year-old as an adult." Fair.
- **Dates:**
  - Mills Dec. 3: FOX 5 upload Thu Dec. 3, 15:38 ET, recorded while the victim was alive ("Hopefully the victim here is okay").
  - Gonzalez Dec. 7 (Mon, 14:20 ET) and Trump Dec. 7.
  - Fleischer Dec. 8 (Outnumbered; upload Dec. 8).
  - Grasso Dec. 9 (CNN URL date).
  - "Dec. 3 to 9" is right.
  - "After the subway attack" is right for all five: the attack was Nov. 25, and he died Friday Dec. 4. The line does not say "after his death", which would be wrong for Mills.

**Builder flags:**
1. **Mills "children do childish things": acceptable as scored.** The dial said downplaying in 2 of 3 runs, but under `combine3.py`'s strict rule a "smaller" call needs a dial majority AND a readings majority saying it shrinks a charge. All 3 readings runs say `shrinks: false` for mills-2, so "straight" is the rule applied correctly, not an error. It is honest because the video shows no call for that line. The caption on that line is missing "right?" (item 2 FAIL).
2. **Trump and Fleischer readings "not asked": acceptable.** It is the true state of the tape. Their "played up" call comes from the dial (12 of 12 run-lines overplaying), not the duck reading. See item 5 for the package wording condition.
3. **Fleischer "yeah": acceptable** (item 2). It is contested, 2 of 3 of my passes, and meaning-neutral.
4. **Gonzalez's partly heard "I mean": acceptable** (item 4). It is the captioned asker's own words, and the room has no silence to cut in.

**"12-year-old" in the question: defensible** (item 5).

## Outside-scope observations (for the builder, not graded here)

- `out/stills-check/check-spec-c-v1-stills.md` ended **STILLS FAIL** on item 10 (heat-bar peak box: Trump 39%, Fleischer 58%, min 60%).
- `out/full-check-v1/run.log` is empty, so I found no evidence that the step 10 full machine check on final.mp4 ran or exited 0.
- `endscr/end.html` carries a stale comment naming a different Short ("Who won the popular vote in 2020?"). It is invisible, but should be cleaned up.

GATE: FAIL (item 2: Mills caption drops the spoken "right?"; item 9: the music bed loops and restarts under the last 1.3 s of the end card after its own fade)
