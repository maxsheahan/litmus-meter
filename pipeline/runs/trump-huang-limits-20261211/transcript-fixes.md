# Transcript fixes (machine transcripts; nobody listened to the audio)

Passes: Whisper small.en on the 75 s pull (scout), Whisper small.en on clip.wav, Whisper medium.en on clip.wav, and NBC's own captions from the same player (vtt).

| Where | Whisper | Captioned as | Why |
|---|---|---|---|
| Question | "Jensen Wong" (all three passes; NBC's captions write both "HUANG" and "WONG") | "Jensen Huang" | The Nvidia chief's name; NBC's own caption of this question reads "JENSEN HUANG". |
| Line 4 | "his strength is chipped" (small on the pull, medium) vs "chips" (small on the clip, NBC captions) | "chips" | NBC's captions and the sense of the next line ("the genius of making chips"). |
| Line 6 | "It's not salesmanship, it's the genius" (small on the pull, medium) vs "It's not salesmanship. It's not a -- it's the genius" (small on the clip) vs NBC captions "IT'S NOT SALESMANSHIP. IT'S NOT. IT'S IT'S THE GENIUS" | "It's not salesmanship." / "It's not, it's the genius of making chips." | Two of four readings hear the repeated "it's not"; kept as NBC's captions give it. Not resolved by ear. |
| Line 7 | "And that's -- there's nothing" (small on the clip; NBC captions "AND THAT'S THERE'S") vs "and there's nothing" (small on the pull, medium) | "And there's nothing more important..." | The false start "that's" is left out of the caption and of the scored line; disclosed in the description. Not resolved by ear. |
| Line 1 | one spoken sentence "There are always limits, certainly, but I'd like to see him get back into the company and come out with the two new chips." | two lines, split at "but" | The pitch's format is `pivot`: the concession and the turn are scored as separate claims. Both scored straight. |
| "Blackwell" | "Blackwell" in every pass | "Blackwell" | Nvidia's chip line. |

## v2, after audit v1 (item 2)

A third model was run: Whisper large-v3-turbo on clip.wav gives "It's not salesmanship. It's the genius of making chips. And there's nothing more important...", the same as medium.en (no repeated "It's not", no "that's"). small.en and NBC's captions hear both false starts, and the auditor's energy envelope suggests they were spoken. Nobody listened.

Ruling for v2, applied the same way to both: the captions leave out both false starts. Line 6 is captioned "It's the genius of making chips." and line 7 "And there's nothing more important...". These captions equal the medium.en and large-v3-turbo readings word for word and are the words every reading agrees on. The scored sentence for line 6 still carries "It's not," (video-plan.json); the scores were not rerun. The description says two false starts are left out. Where to listen: clip 20.2 to 22.0 s and 23.9 to 25.3 s.

The header was changed to carry both parts of the question, because the duck reading is about the second part ("Will you be speaking with lawmakers on that?"). The header is a shortened wording ("Will you talk to lawmakers on that?") so the two-line header clears the footage (check item 19); the reporter's exact words are in the captions and in spec.asked.
