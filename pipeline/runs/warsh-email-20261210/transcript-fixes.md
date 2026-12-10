# Transcript fixes (machine transcript, Whisper small.en; tie-breaks with Whisper medium.en and published quotes)

No one listened to this audio. Every reading below is from machine passes and published reports.

| Spot (clip s) | Whisper small.en | Shown | Why |
|---|---|---|---|
| 1.2-4.2 | "Chris Riegabert / Ruggabird / Ruggaber / Regeber" | Chris Rugaber, Associated Press | the Fed's own lower third in the footage reads "Chris Rugaber, Associated Press" |
| 27.8-29.1 | "disappointed here. I did not" (most passes) | "disappointed to hear I did not" | Whisper medium.en gives "to hear" on two chunks; Fortune, CBS12 and 2paragraphs (Dec. 9) quote "You might be disappointed to hear I did not receive one of those emails" |
| 11.5-12.3 | "worried it undercuts" / "worried that undercuts" (split) | "worried it undercuts" | medium.en on the 10.0-14.2 chunk gives "it"; the meaning does not change |
| 41.7-42.3 | "have a good relationship" / "I have a good relationship" | "I have a good relationship with the president, very good one." | chunk passes and CNBC / Yahoo Finance quotes |
| 55.2 | "I'm quite secure" / "And I'm quite secure" | "And I'm quite secure" | chunk passes |
| 63.5 | "communicating" / "and communicating" / "in communicating" | "and communicating" | medium.en hears a reduced word there ("in"); "and" is the reading that makes sense |
| 70.4-71.3 | "I heard" / "I will say I heard" | "I will say I heard about it from them." (v2) | the v1 audit found "I will say" in 9 of 10 short passes; medium.en agrees. The scored plan line (rugaber-9) does not carry those three words |
| 80.5-81.4 | "is what they said, [in the] what the email said" | "is what the email said" | a false start, left out of the caption and the scored line; disclosed in the description |
| 82.2 | "email said" / "emails said" | "email said" | 3 of 4 passes and the v1 audit |
| 24.6-25.1 | "Thank you." (asker, after the question) | captioned in v2 | v1 audit |

rugaber-1 ("So I'm not going to have a ton for you on that.") is `noclaim` by the 3-run majority (scored in run 1 only); video-dial.json carried run 1's status, so video-dial-strict.json / video-dial-majority.json set it to noclaim. video-dial-majority.json also takes move tags, appeal and move by 3-run majority (v1 audit, item 5).
