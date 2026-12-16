# Pitch (slot 2): Steve Witkoff on whether Russia illegally invaded Ukraine (2026-12-15)

**Format:** `did-they-answer`. **Heat guess:** `cool` (he stays flat and procedural: "I think they each have views"; "We're mediators and we're here to end it"). The last two pitches were `warm`, so a cool one is allowed.

## 1. Story and why today
On Tuesday, Dec. 15, at the G20 in Miami, CNN's Alayna Treene interviewed President Trump's two envoys on the Ukraine war, Steve Witkoff and Jared Kushner. The day before, Putin had told the summit by video that Russia did not illegally invade Ukraine. Treene asked whether they agreed. Witkoff said "they each have views", said he had not heard Putin's remarks, and when asked what he personally believes, turned to Kushner. CNN ran it as an exclusive under "Breaking News"; it was picked up Dec. 15 and 16 by Yahoo News, The New Republic, the Jerusalem Post, Raw Story and CNN's own prime time (Burnett, Collins with Susan Rice). It sits inside the paper's lead story (the G20 and Ukraine).

## 2. Source and window
- CNN, the network's own video page: https://www.cnn.com/2026/12/15/politics/video/inside-politics-witkoff-kushner-russia-invasion-ukraine-g20 ("'I think they each have views.' Trump's Special Envoys equivocate over whether Russia illegally invaded Ukraine", Inside Politics, 242 s, 1920x1080). This cut carries Treene's WHOLE question. CNN's shorter digital cut (https://www.cnn.com/2026/12/15/world/video/exclusive-kushner-witkoff-refuse-to-say-whether-putin-illegally-invaded-ukraine-digvid, 102 s) starts mid-question ("...when President Putin argued") and drops her "Okay": use the Inside Politics page.
- **Network footage, owned by CNN. Not public domain.** Credit "Video: CNN, Inside Politics".
- Tested from this cloud box 2026-12-16: `yt-dlp -F <page URL>` lists hls-336 to hls-8166 (1920x1080) plus hls-128 audio. **`--download-sections` on this page writes an empty file** (ffmpeg cannot seek this fragmented-MP4 HLS; measured twice). What works: `yt-dlp -g -f "hls-8166+hls-128" <page URL>` gives the two playlists on CNN's own CDN; fetch `init.mp4` plus `segment_4.mp4` to `segment_25.mp4` of each (6.006 s video, 6.016 s audio segments), concatenate each set into one file, then `ffmpeg -i v.fmp4 -i a.fmp4 -map 0:v -map 1:a -c copy ip.mp4`. That pulled 132 s (stream 18.0 to 150.2 s) at 1920x1080 with audio. The shorter digital page downloads whole with plain `yt-dlp -f "hls-8182+hls-128"` (tested, 102 s).
- **Window (stream seconds, measured from the audio with Whisper small.en word times; pulled clip offset 18.02 s):** question starts 33.3 ("What was your reaction"); Witkoff's last word "Jared?" ends about 102.6; Kushner begins "Yeah" at 102.9. Out-point for the pitch: in the gap after "Jared?" (about 102.7), a hard cut on the punchline. Longer alternative: Kushner's whole answer ends about 139.0 ("and hopefully much more."), the anchor begins at 140.8. The Producer measures silence for the exact cut. Lead-in: none needed outside the window; the question carries Putin's claim.
- The anchor's set-up before the tape (stream 18 to 32 s: "Putin claimed in remarks to the G20 that his invasion of Ukraine was not an invasion") is CNN's own voice and is NOT part of the exchange.

## 3. The question, in full
Alayna Treene (CNN): "What was your reaction, I'm curious, to when President Putin argued that he believes that Russia did not illegally invade Ukraine, that he argued it was self-determination? What do you make of that? Do you agree?"
Follow-up 1: "But you won't say Russia illegally invaded Ukraine at the start of the war?"
Follow-up 2: "Okay. But what do you personally believe?" (Whisper drops "Okay"; CNN's own captions on the page carry it.)

Second reading: CNN's captions on both pages give the same words ("WHAT WAS YOUR REACTION? I'M CURIOUS TO WHEN PRESIDENT PUTIN ARGUED THAT HE BELIEVES THAT RUSSIA DID NOT ILLEGALLY INVADE UKRAINE, THAT HE ARGUED IT WAS SELF-DETERMINATION. WHAT DO YOU MAKE OF THAT? DO YOU AGREE?").

## 4. The answer, word for word (machine transcript, Whisper small.en, checked against CNN's captions)
Witkoff: "You know, I think they each have views." / "I wasn't here to listen to what he had to say yesterday, and I'm going to find the tape and listen to it," / "but I think they each have views. They each have an explanation for why they're here." / "We're mediators, and we're here to end it. And that's what our job is." / "Our job, on behalf of President Trump, as directed by President Trump, is to find the solution to this thing." / "And we find that every time we have communication with people, it helps, it promotes, and that's what we're looking to do."
After follow-up 1: "Well, I haven't heard what he had to say. I actually haven't seen it, so that's why I'm not commenting."
After follow-up 2 (a four-second pause first): "I'm sorry, I'm looking at somebody, I apologize. Jared?"
(Kushner, outside the pitched window: "Yeah, I think that for us, our job is to be mediators and to get involved, and I think that we'll let the politicians make the political statements, but I don't think it's really productive for us to be doing that." ... "we're leaving tonight to Belarus to get 3,400 prisoners of war released" ...)

## 5. Most damning line
"I think they each have views."

## 6. The charge, in the asker's terms
Putin says Russia did not illegally invade Ukraine. Do the president's envoys agree, and will they say Russia illegally invaded?

## 7. Names and titles
- Steve Witkoff, U.S. Special Envoy for Peace Missions (CNN's on-screen title in this footage; whitehouse.gov lists him as Special Envoy). No party or state: an appointee, not a member.
- Jared Kushner, U.S. Special Envoy for Peace Missions (CNN's on-screen title). He is in the frame throughout and is the "Jared" Witkoff turns to.
- Alayna Treene, CNN White House Correspondent (cnn.com/profiles/alayna-treene, read 2026-12-16).

## 8. Length
About 69 s of footage (33.3 to 102.7), so about 90 s with the intro and end screen. Under 180 s.

## 9. Known traps
- Whisper hears "Elena" for "Alayna" and "Whitkov" for "Witkoff" in the anchor's lines; neither is in the window, but check every name.
- At follow-up 2 the two machine passes differ: "I'm sorry, I'm looking at somebody" (digital cut) against "No, I'm looking at somebody" (Inside Politics cut); CNN's captions read "I. KNOW I'M LOOKING AT SOMEBODY". Resolve from the audio. Treene said on air that a White House staffer off camera was signaling to wrap; that context is hers, not on the tape.
- Two people answer. The pitched window is Witkoff alone; Kushner's answer (he also declines) is outside it. The description should say Kushner then answered and also did not say, so the cut is fair to both.
- Kushner stands in the frame while Witkoff talks: never put a WITKOFF caption on Kushner's words or the reverse.
- "They each have views" means Russia and Ukraine. "He" in "what he had to say" is Putin.
- CNN's lower third ("WITKOFF, KUSHNER REFUSE TO SAY RUSSIA INVADED UKRAINE"), a "Moments Ago" tag, the LIVE bug and a ticker are burned into the frame. The chyron states a conclusion; LITMUS shows its own reading.
- Grim subject (a war) under the theme music: flagged for Max.
- Same summit as today's first-slot pitch (#65, Trump's G20 press conference) but a different event: a CNN sit-down with two other people, hours earlier, not the press conference.

## Channel check (2b)
No earlier pitch or Short on Witkoff or Kushner (pitch list and `claude/producer-*` branches read 2026-12-16). Today's #65 (Trump on Zelensky stepping down) is the same Ukraine story from the press conference; this adds the envoys who actually negotiate with Putin declining to say who invaded.

## Topic strength
(1) yes: inside the paper's lead (G20, Ukraine), run by CNN as breaking news and widely picked up. (2) partly: Witkoff and Kushner are known names, Kushner a household one. (3) yes: a plain do-you-agree the answer skips three times. (4) yes: neither man has had a Short.

## Resembles / checked against
Most like G3 (Warren's "was that a lie?": a plain question the speaker will not answer plainly, asked again). Checked against B1 (obvious reading and meter reading may disagree: calm mediator language may score Straight, so the duck reading carries this one), B5 (a perfect count on a short answer is a reason to check) and process failures 3, 7 and 8 (handles on both sides, every speaker named, never carry a name forward).

## Humor scoring (pick)
```
candidate: Steve Witkoff, asked by Alayna Treene, CNN (Inside Politics), Dec. 15, 2026
asked_plain: Putin says Russia did not illegally invade Ukraine. Do you agree?
punchline: "I'm sorry, I'm looking at somebody, I apologize. Jared?"
asked_vs_answered: Asked if Russia invaded Ukraine. Says "they each have views", then hands it to Jared.
kind: squirm
scores (0, 1 or 2 each):
  question_clear:   2   (everyone knows the war; the question is one line)
  gap:              2   (the president's envoy on the war will not say who invaded)
  deadpan:          2   (played completely straight)
  build:            2   (asked three times: views, "haven't seen it", a four-second pause, then "Jared?")
  ends_clean:       1   (the punchline is the last word, but the bit runs about 69 s, not 25)
humor_total: 9
flags: grim-subject
why_it_may_not_land: the first answer is 36 seconds of mediator talk before the follow-ups start to bite.
```
## Humor scoring (runner-up, not pitched)
```
candidate: Jared Kushner, asked by Alayna Treene, CNN (same interview, the next answer), Dec. 15, 2026
asked_plain: What do you personally believe: did Russia illegally invade Ukraine?
punchline: "we'll let the politicians make the political statements"
asked_vs_answered: Asked if Russia invaded Ukraine. Says that is a statement for politicians.
kind: straight-absurd
scores (0, 1 or 2 each):
  question_clear:   2
  gap:              2
  deadpan:          1
  build:            0
  ends_clean:       0
humor_total: 5
flags: grim-subject
why_it_may_not_land: one smooth 36-second answer with the line in the middle and no squirm; same interview, so it is the alternative cut, not a second event.
```
Other candidates read and passed over: Kaitlan Collins and Trump on corruption (CNN page) is the same event as today's first-slot pitch; Sen. Pete Ricketts on Lutnick (CNN Inside Politics, Dec. 15) is a preview with no charge put to him; the Dec. 15 Senate Banking and Judiciary hearings drew no coverage of an exchange.

```json
{
  "format": "did-they-answer",
  "heat_guess": "cool",
  "humor_total": 9,
  "humor_kind": "squirm",
  "asked_vs_answered": "Asked if Russia invaded Ukraine. Says \"they each have views\", then hands it to Jared.",
  "source_url": "https://www.cnn.com/2026/12/15/politics/video/inside-politics-witkoff-kushner-russia-invasion-ukraine-g20",
  "start_s": 33.3,
  "end_s": 102.7,
  "leadin_start_s": null,
  "leadin_end_s": null,
  "speaker": "Steve Witkoff",
  "speaker_title": "U.S. Special Envoy for Peace Missions",
  "asker": "Alayna Treene",
  "asker_title": "CNN White House Correspondent",
  "question": "What was your reaction, I'm curious, to when President Putin argued that he believes that Russia did not illegally invade Ukraine, that he argued it was self-determination? What do you make of that? Do you agree?",
  "damning_line": "I think they each have views.",
  "charge": "Putin says Russia did not illegally invade Ukraine; do the president's envoys agree, and will they say Russia illegally invaded?",
  "est_length_s": 90,
  "resembles": "G3",
  "checked_against": "B1, B5, process failures 3, 7, 8"
}
```
