# No. 3 — Speaker Mike Johnson heckled at the U.S. Capitol Christmas Tree lighting (Wed 2026-12-02)

Sourced and measured 2026-12-07. Nothing rendered, nothing uploaded.

## Time bases

- **t** = seconds in `thehill-7LesgV41Omo-2240-2730-streamcopy.mp4` (and `johnson-thehill-48k-mono.wav`).
- The Hill upload time = t + 1360.00 (file starts at 22:40.00; HLS segment boundary, checked against a frame-accurate re-encode: 0.035 s apart).
- C-SPAN clip `p4_V--xye8w` time = t − 57.877 (audio cross-correlation, same value in six separate 8 s windows, so no drift). The C-SPAN clip covers t 57.88 to 118.06 only.
- FOX45 restream = The Hill + 14:14 (from the earlier notes, not re-measured).

## Files in this folder

| File | What |
|---|---|
| `thehill-7LesgV41Omo-2240-2730-streamcopy.mp4` | The footage. The Hill upload 22:40 to 27:30 (290 s), stream copy of format 232 (H.264 High, 1280x720, 30 fps, 625 kb/s measured) + 140 (AAC 44.1 kHz stereo 128 kb/s). 720p is the top rung YouTube listed for this stream. |
| `johnson-thehill-48k-mono.wav` | 48 kHz mono 16-bit, whole file. |
| `words.json` | 549 words, announcer intro through "Merry Christmas." Each has start/end, upload time, whether the onset was checked on the envelope, every source's time, and an `unsure` note. |
| `thehill-7LesgV41Omo.en-orig.json3`, `captions-thehill-window.json` | YouTube auto-captions (ASR, full video) and the window's words in file time. |
| `whisper-small.json`, `whisper-turbo.json` | Raw whisper-cli output (ggml-small.en, ggml-large-v3-turbo), `-ml 1 -sow`. |
| `crowd-side-channel-thehill.wav`, `crowd-side-channel-cspan.wav` | Left minus right (per-frequency least-squares), which cancels most of the podium mic and leaves the crowd. Listening aid only, never program audio. The Hill one is the cleaner of the two. |
| `envelope-gaps.json` | Silences found on the 1.5 to 5 kHz envelope. |
| `thehill-…info.json`, `dl*.log`, `subs.log`, `wh-*.log` | Download and run logs. |

Download notes: yt-dlp was not blocked. Three things went wrong on the way and are fixed in what is here: (1) the first run died on the caption request (HTTP 429), captions were then fetched alone and came through; (2) `--force-keyframes-at-cuts` re-encoded picture and sound, that file is deleted; (3) stream copy into mkv with Opus failed in ffmpeg (muxer error -22), mp4 with the AAC track worked. yt-dlp warns that no JavaScript runtime is installed, so some formats may be hidden; the listed top rung was 720p.

## What is happening (two sentences)

People in the crowd shout over him about the war in Iran, from about four seconds into his welcome until roughly the half-minute mark, and the shouting then fades under the rest of the speech. He never mentions the war: he tells everyone else he apologizes "on behalf of these folks who don't really believe in" the Christmas spirit, and a minute later says the tradition captures the best of the American spirit "and even free speech."

## Transcript, whole window

Speaker lines: text is the captions plus the reading that makes sense; times are from `words.json` (a `*` means the edge sits on a measured silence, so it is good to about 0.03 s; unstarred edges are Whisper/caption times inside running speech, good to about 0.2 s).

Crowd lines: **I cannot listen.** They are located on the stereo side channel (100 ms RMS) and the words are Whisper's reading of that channel in three separate passes (turbo twice, small once). Treat the wording as a lead to confirm by ear on `crowd-side-channel-thehill.wav`, not as a transcript. Whether a given burst is a boo, a whoop or a shout I could not tell from the waveform.

| t start | t end | Upload | Who | Line |
|---|---|---|---|---|
| 0.00 | 45.3 | 22:40 | Agriculture Secretary Rollins (previous speaker) | "…what George Washington and our Founding Fathers did… Merry Christmas, everyone. Thank you so much." Not part of the segment. |
| 48.5* | 54.5* | 23:28.5 | Announcer | "Ladies and gentlemen, the Honorable Mike Johnson, Speaker of the United States House of Representatives." |
| 54.56 | 59.10 | 23:34.6 | (gap, 4.54 s) | Low crowd murmur only. **Picture cuts to Johnson at the podium at 56.10** (before that the frame is a dark shot of the stage). |
| 59.10* | 60.84 | 23:39.1 | Johnson | "Well, welcome to the United States Capitol." |
| 60.84 | 63.31* | 23:40.8 | Johnson | "We are so happy to welcome you all here." |
| 62.8 | 63.2 | 23:42.8 | Crowd | First loud burst on the side channel, landing on "all here." |
| 63.8 | 64.0 | 23:43.8 | Unclear | Short burst. Captions print "Um"; it may be him or a shout. Left out of `words.json`. |
| 64.42* | 68.2 | 23:44.4 | Johnson | "It's so great to be with Secretary Rollins and this incredible delegation." |
| 64.4 | 65.0 | 23:44.4 | Crowd | Sustained loud burst (0.6 s). Whisper: "Woo!"/"Whoa!", which is also how it writes a boo. |
| 66.4 | 67.1 | 23:46.4 | Crowd | Second sustained burst, same character. |
| 68.0 | 71.6 | 23:48.0 | Protesters | Continuous shouting. Whisper, all three passes: "…the war in Iran! …the war in Iran!" (first word heard as "And/At/Let"; "Stop the war in Iran!" and "No more war in Iran!" are the chants reported by IBTimes and the Daily Beast). |
| 69.19 | 77.16* | 23:49.2 | Johnson | "The, the Idaho delegation, the senators and the representatives are some of the most powerful, [pause 73.37 to 73.74] the most important, most effective members of Congress." |
| 72.7 | 74.0 | 23:52.7 | Protester | Whisper, all three passes: "How about a peaceful Christmas?" |
| 74.4 | 75.8 | 23:54.4 | Protesters | "…the war in Iran!" |
| 76.0 | 79.0 | 23:56.0 | Crowd | Unclear. One pass heard "Get rid of this group", one "Losers! Losers!" (loud burst 78.4 to 79.0). Not reliable. |
| 77.16 | 78.02 | 23:57.2 | (gap, 0.86 s) | Shouting audible in the gap (−52 dBFS at its quietest). |
| 78.02* | 83.57* | 23:58.0 | Johnson | "To all of you that are here to celebrate the Christmas spirit, I apologize on behalf of these folks who don't really believe in that, I guess." |
| 80.5 | 85.0 | 24:00.5 | Protesters | "…the war in Iran!" twice more (about 81 to 83 and 83 to 85). |
| 83.57 | 85.30 | 24:03.6 | (gap, 1.73 s) | Crowd noise rises through the gap (the reaction to the apology line). Low-heavy, which fits booing more than cheering; that is an inference from the spectrum, not a hearing. |
| 85.30* | 89.02* | 24:05.3 | Johnson | "I want to extend my gratitude to everyone who helped make this evening possible." |
| 89.66* | 95.1 | 24:09.7 | Johnson | "Our Architect of the Capitol, Thomas Austin, [pause 92.20 to 92.93] Chief Tom Schultz of the U.S. Forest Service," |
| 95.76* | 102.51* | 24:15.8 | Johnson | "and all the workers and volunteers and students, and of course, the wonderful drivers who shepherded this tree all across the country." |
| 85 | 110 | 24:05 | Crowd | Shouting continues at a lower level (side channel about 8 to 12 dB under its 64 to 84 peak). No words recovered. |
| 102.51 | 103.60 | 24:22.5 | (gap, 1.09 s) | Near silent. |
| 103.60* | 110.62 | 24:23.6 | Johnson | "We're so glad to have the proud members of the Vandal Marching Band here. They're amazing and joining us all the way from the University of Ohio, Idaho. Yes?" |
| 110.62 | 115.50 | 24:30.6 | Crowd | Cheering, 4.9 s (captions on both uploads: "[cheering]"). The band answering him. |
| 115.50* | 117.90* | 24:35.5 | Johnson | "Your friends and family and fellow students are all very proud of you." |
| — | 118.06 | 24:38.1 | — | **C-SPAN clip ends here.** |
| 119.00* | 123.11* | 24:39.0 | Johnson | "This is the fourth time I've had the privilege of hosting the official lighting of the People's Tree." |
| 123.76* | 128.83* | 24:43.8 | Johnson | "I'm the 56th Speaker, and this happens to be the 56th anniversary of this great tradition that we're doing." |
| 129.29* | 134.2 | 24:49.3 | Johnson | "And I want to tell you that this is the largest crowd we've had since I've been involved, so thank you for being here." |
| 134.18 | 136.62* | 24:54.2 | Johnson | "That's a, a great testament to Idaho as well, I know." |
| 136.62 | 140.30 | 24:56.6 | Crowd | Crowd reaction, 3.7 s. Same bright spectrum as the band cheer at 110.6, so probably cheering/applause; not confirmed. (The aggregator's second "[BOOING]" mark sits near here.) |
| 140.30* | 145.3 | 25:00.3 | Johnson | "Of all the responsibilities that come with being Speaker of the House, this is one of the ones that we look forward to every year." |
| 145.32 | 148.73* | 25:05.3 | Johnson | "The tradition really does capture the very best of the American spirit," |
| 148.73 | 149.56 | 25:08.7 | (pause, 0.83 s) | Near silent. He stops, then adds the next three words. |
| 149.56* | 150.60* | 25:09.6 | Johnson | "and even free speech." |
| 150.60 | 151.09 | 25:10.6 | (gap, 0.49 s) | Near silent. No audible crowd reaction on this feed. |
| 151.09* | 157.81* | 25:11.1 | Johnson | "And, and tonight, of course, marks the beginning of the Christmas season here on Capitol Hill. It's a very special time for all of us." |
| 158.45* | 170.29* | 25:18.5 | Johnson | "But this Christmas, of course, as the great Secretary Rollins referenced, also carries a special significance in the history of our great nation as we close America's 250th birthday year." |
| 170.96* | 177.6 | 25:31.0 | Johnson | "There's another irony here. I was told this tree is exactly 76 feet tall, and of course, all this began in 1776." |
| 179.00* | 189.99* | 25:39.0 | Johnson | "But it was on Christmas night 250 years ago, as Secretary Rollins referenced, that General George Washington and his men crossed the icy Delaware and won a victory that turned the tide of the Revolutionary War." |
| 191.14* | 203.87* | 25:51.1 | Johnson | "The men in those boats were no summertime soldiers. They were true patriots, willing to endure any crisis, weather any storm, and withstand any trial in defense of the liberty that God had given them." |
| 205.17* | 213.98* | 26:05.2 | Johnson | "It was a Christmas miracle in every sense, and history records it as such. And it echoes the greater miracle we celebrate at Christmastime, the birth of our Lord and Savior." |
| 214.81* | 220.6 | 26:14.8 | Johnson | "As the prophet Isaiah foretold, the people who walked in darkness have seen a great light." |
| 221.44* | 232.3 | 26:21.4 | Johnson | "So this season, let us be mindful that even in our darkest hour, even when the odds seem as long as they did on that night on the Delaware, the light of Christ is never lost." |
| 232.98* | 240.0 | 26:33.0 | Johnson | "On behalf of myself, my, my wife Kelly, our family, and the people's house, we wish you all a very Merry Christmas." |
| 240.9 | 290.0 | 26:40.9 | Johnson | Introduces Grace Benson, the Idaho fourth-grader who lights the tree. Not part of the segment. File ends 27:30. |

"even free speech" ends at t 150.60; the file runs 139 s past it.

## Where the sources disagree

| t | Captions | Whisper small | Whisper turbo | Used | Why |
|---|---|---|---|---|---|
| 69.2 | "The the Idaho delegation" | "the the Idaho" | "The IHO delegation" | "The, the Idaho delegation" | Idaho is the tree's state; "IHO" is a mishearing. |
| 103.6 | "We're we're so glad" | "we're so glad" | "We're so glad" | "We're so glad" | C-SPAN word file also has one "We're". **Unsure**: there may be a stammer. |
| 109.3 | "University of Ohio Idaho. Yes?" | "Ohio Idaho yes" | "Idaho. Yes." | "Ohio, Idaho. Yes?" | **Unsure, and it matters**: two of three hear him say "Ohio" and correct himself; the C-SPAN word file has only "Ohio". Do not caption or comment on a slip without a listen. |
| 134.5 | "That's a a great testament" | "that's a great" | "That's a great" | words.json has one "a" | Stammer; harmless. |
| 136.3 | "as well, I know." | same, but timed 1 s late, inside the crowd noise | same | captions' times | Whisper small dragged the phrase into the gap. |
| 151.1 | "And and tonight" | "and and tonight" | "And tonight" | words.json has one "And" | Stammer. |
| 159.7 | "is is the great Secretary Rollins referenced" | "is the great" | "as the great" | "as the great Secretary Rollins referenced" | Only "as" parses. **Unsure.** |
| 181.8 | "ago, Secretary Rollins referenced, the General George Washington and his men crossed" | "as Secretary Rollins reference the General George Washington and has been crossed" | "as Secretary Rollins referenced, that General George Washington has been crossed" | "as Secretary Rollins referenced, that General George Washington and his men crossed" | "and his men crossed" is the only reading that makes sense. |
| 199.1 | "withstand any trial" | "and withstand" | "and withstand" | "and withstand" | Two to one; **unsure**. |
| 210.6 | "we celebrated Christmas time" | "we celebrated Christmas time" | "we celebrate at Christmastime" | "we celebrate at Christmastime" | Tense and sense. **Unsure.** |
| 234.0 | "my my wife Kelly" | "my wife Kelly" | "my wife Kelly" | one "my" in words.json | Stammer. |
| 59.1 | "Well," 59.01 | 58.24 | 58.68 | 59.10 | Whisper small is 0.86 s early; the envelope shows no speech-band energy before 59.10. |
| 48.5 | "Ladies" 48.41 | 46.44 | 48.20 | 48.50 (envelope) | Whisper small 2 s early. Announcer words in `words.json` are rough; do not cut on them. |

Word timing, plainly: 49 word onsets sit on a measured silence and are trustworthy. 113 of 549 words carry an `unsure` note, nearly all because Whisper small, the captions and the C-SPAN word file disagree by more than 0.5 s inside running speech where the envelope cannot settle it. The worst stretches are 64.4 to 67.6 ("It's so great… delegation", under the loudest shouting), 78.0 to 78.9, 85.3 to 86.4, 115.5 to 117.4 and 135.5 to 141.5. Both proposed cuts start and end on starred edges.

## Proposed cuts

Both open on the first word he says and close on a finished sentence. All four points are in measured gaps.

### TIGHT, 44.8 s

- **In: t 58.695** (upload 23:38.70; C-SPAN 0.82). Quietest 40 ms of the 2.95 s between the camera cut to Johnson (56.10) and his first word (59.10); −61.3 dBFS. First word: **"Well,"** at 59.10.
- **Out: t 103.460** (upload 24:43.46; C-SPAN 45.58). Quietest 40 ms (−63.7 dBFS) of the 1.09 s gap after **"…all across the country."** (ends 102.51; next word "We're" 103.60).
- Holds: the welcome, the shouting about Iran starting four seconds in, the apology line, the 1.7 s of crowd after it, and the thank-yous he presses on with. It lies wholly inside the C-SPAN clip.
- It does not hold "even free speech." If that line must be in a short cut, the only way is a jump: 58.695 to 85.155 (the quietest point after "I guess.", −57.4 dBFS, crowd still audible there) then 139.925 to 150.820, 37.4 s. That is an edited exchange, not a whole passage.

### WIDE, 92.1 s

- **In: t 58.695** (upload 23:38.70), same as TIGHT. First word **"Well,"**.
- **Out: t 150.820** (upload 25:10.82). Quietest 40 ms (−64.6 dBFS) of the 0.49 s gap after **"…and even free speech."** (ends 150.60; next word "And" 151.09). Only 0.22 s of tail and 0.27 s before he goes on, so a short fade or a held frame will be needed.
- Holds everything from the welcome through the free-speech line, unbroken: shouting, apology, thank-yous, the band cheer, "largest crowd we've had," and the pause before "and even free speech."
- A calmer out, if 0.49 s is too tight: t 158.225 (upload 25:18.23), after "It's a very special time for all of us.", 0.64 s gap, 99.5 s total.

## Footage: The Hill against C-SPAN (t 57.88 to 118.06)

| | The Hill 7LesgV41Omo | C-SPAN p4_V--xye8w |
|---|---|---|
| Picture | 1280x720, 30 fps, H.264 High, 625 kb/s | 1280x720, 29.97 fps, AV1, 592 kb/s |
| Framing | Same pool camera, same shot | Same |
| Burned-in graphics | None seen at t 50, 60, 80, 112, 150, 200 | Lower third "SPEAKER JOHNSON (R-LA) HOSTS U.S. CAPITOL CHRISTMAS TREE LIGHTING CEREMONY" plus the C-SPAN bug, covering the podium, all the way through |
| Camera cuts | One, at t 56.10; none after | None in the clip |
| Sound | AAC 128 kb/s, 44.1 kHz stereo; quiet (−37 dBFS median) | AAC 128 kb/s, 44.1 kHz stereo; about 13 dB louder (−24 dBFS median) |
| Crowd in the mix | Side channel 16 dB under the mid; left/right correlation 0.95 | Side channel 12 dB under the mid; correlation 0.87. So about 4 dB more crowd relative to his voice, not a different mix |
| Coverage | Whole speech | First 60 s only; ends before "largest crowd" and "even free speech" |

Recommendation: **The Hill for all of it, picture and sound.** It is the only source that has the whole passage, it has no graphics over the podium, and using one source avoids a 13 dB level jump and a look change at 118 s. C-SPAN's sound carries the crowd only about 4 dB more strongly, which a mix can match from The Hill's own stereo track (keep it stereo: the crowd lives in the left/right difference, and a mono fold-down loses some of it). Use the C-SPAN clip only if the C-SPAN bug is wanted on screen as provenance for TIGHT, which fits inside it.

Not checked: picture sync between the two sources to the frame (the audio offset is exact; in the side-by-side frames the mouth positions differ slightly).

## Facts

| Fact | Value | Source |
|---|---|---|
| Name | Mike Johnson | The Hill video title, "Mike Johnson hosts annual Capitol Christmas Tree lighting ceremony", https://www.youtube.com/watch?v=7LesgV41Omo |
| Office | Speaker of the U.S. House of Representatives | Announcer in the footage, t 48.5 to 54.5: "the Honorable Mike Johnson, Speaker of the United States House of Representatives" |
| Party, state | Republican, Louisiana | C-SPAN title "House Speaker Johnson (R-LA) Heckled by Anti-Iran War Protestors at Christmas Tree Lighting", https://www.youtube.com/watch?v=p4_V--xye8w; The Hill description "House Speaker Mike Johnson (R-La.)" |
| Event | Annual lighting ceremony for the U.S. Capitol Christmas Tree (the "People's Tree"; a 76-foot Engelmann spruce from Idaho) | The Hill video description, same URL |
| Date | Wednesday 2 December 2026 | The Hill stream release date 2026-12-02 (its info.json); IBTimes UK: "on Wednesday, 2 December 2026" |
| Place | U.S. Capitol, Washington, D.C. | His first line, t 59.1: "welcome to the United States Capitol"; IBTimes UK: "the annual Capitol Christmas tree lighting ceremony in Washington, DC"; Daily Beast: "on the Capitol lawn" |
| What the protest was about | The war in Iran. C-SPAN: "House Speaker Mike Johnson (R-LA) was booed by anti-Iran war protestors during his remarks at the annual Christmas tree lighting ceremony at the United States Capitol." | C-SPAN video description, https://www.youtube.com/watch?v=p4_V--xye8w |
| Same, second source | "Demonstrators chanted 'No more war in Iran!' and 'Stop the war in Iran!' as he spoke." | IBTimes UK, Niloy Chakrabarti, 3 Dec 2026, https://www.ibtimes.co.uk/mike-johnson-protesters-capitol-christmas-tree-lighting-1836453 |
| Same, third source | Protesters chanted "No more war in Iran!" and "Stop the war in Iran!"; "Johnson has become a target for anti-war protesters" | Daily Beast, Briana Charles, 3 Dec 2026, https://www.thedailybeast.com/maga-speaker-mike-johnson-humiliated-by-hecklers-at-christmas-tree-lighting-event |

The IBTimes and Daily Beast quotes were pulled by an automated page reader, not read in full by me; check the wording on the page before either is quoted on screen. The C-SPAN and The Hill lines are copied from the videos' own metadata. Who the protesters were (any named group) and how many were removed: not established.
