# Audit v1: LITMUS Short, Kelly / Hegseth appeal (CNN, The Lead, Dec. 11, 2026)

Audited file: `/root/run/final.mp4`, md5 `aa1b4add23bcb5d20ce48e8b403a0f39` (matches), 1080x1920, 30 fps, 129.13 s.
Structure: intro 0 to 4.80, footage 4.80 to 120.60, end screen 120.60 to 129.13.
Measured audio offset final minus clip: 4.697 s (cross-correlation 0.98 to 0.99 at six points), so final 120.60 = clip 115.903.

## Checklist

### 1. Per-line calls and counts: FAIL
- Data side matches. All 24 Kelly lines in spec-v1.json equal calls-3run.json in text, call and heat: 23 claims, 6 played up (c7, c10, c14, c17, c22, c24), 0 played down, 17 straight, 1 no-claim. The three runs support the combined calls (dial majority plus readings). Verdict 2.7 Mixed Signals (runs 2.7, 2.7, 2.6). End screen reads "6 OF 23 CLAIMS PUSHED UP": matches.
- On screen it does not hold.
  - (a) The sixth played-up call never lands. The template lands a line's call at its `until`; the last line (c24, played up) has until 116.08 = final 120.78, but the footage is cut at 120.60. Frames 117.5 to 120.56 show the chip "STRAIGHT" under "I'm having to defend it from the Secretary of Defense." and the counter "5 of 22 PLAYED IT UP". The end screen then says 6 of 23.
  - (b) Every call sits under the next sentence. Lines are back to back (until = next at), so the chip, heat and leaned-on of line N show for the whole of line N+1. Frames: 40.6 to 43.8 show "PLAYED UP / 1 of 6 / 2.5 / EMOTION" under "I said something, the president, and then, like, he said I should be hanged." (that line is straight 1.9; the chip is c7's); 36.9 to 40.4 show "STRAIGHT / 2.0 / TRUST" under "They don't like that..." (played up 2.5); 116.5 to 117.3 show "PLAYED UP / 3.0 / EMOTION" under "When I swore an oath..." (straight 1.3). This is template behaviour (template-meter66 line 450, "the call lands at his last word"), but the viewer reads 6 calls against the wrong sentences.

### 2. Caption words and speakers: PASS (one reading not verifiable by ear, see notes)
- All 26 caption lines equal the Whisper text (video-plan.json lines), both passes, apart from the items below.
- Tapper's line: the passes disagree ("appeal at CU in", "appeal at CU and"). Resolved: isolated window clip 0.1 to 3.8, small.en gives "...going to appeal. Let's see you in the Supreme Court, he said."; CNN captions "APPEAL IT. SEE YOU IN THE SUPREME COURT. HE SAID." Caption "appeal it. 'See you in the Supreme Court,' he said." stands.
- "tried" (c9): small.en full pass said "try". Isolated window 39.1 to 41.4: both models "tried" at normal speed, turbo "tried" at 0.75x; CNN "TRIED". Stands.
- c8 "I said something, the president, and then, like, he said I should be hanged.": both models agree in 9 runs (windows 35.7 to 39.3 normal and 0.75x, 36.55 to 39.3, 32.0 to 41.4, and two turbo runs prompted with CNN's wording "didn't like"; none switched). 5 ms RMS shows one unbroken voiced stretch 37.20 to 37.56 with no stop closure, which fits "and then" better than "didn't". CNN prints a different sentence. I cannot listen, so this is machine-resolved only.
- Speakers: Tapper captions 4.80 to 8.32 final on Tapper's audio, first Kelly caption at 8.50 on "Yeah" (onset clip 3.77). Tapper's "Sure, it scares people" (clip about 83.78 to 84.22, then silence to 84.46) falls under Kelly's caption c19, which stays up until 84.32; it is not captioned. Disclosed by the builder; about 0.45 s.

### 3. Captions locked to the audio: PASS
- Render vs spec: first changed frame for all 26 lines within -0.08 / +0.03 s of at + 4.68.
- Caption vs speech onset (clip seconds, 10 ms RMS): Tapper 0.20 vs 0.215 (-0.02); "Yeah" 3.80 vs 3.77 (+0.03); "So the First" 5.14 vs 5.15; "I was elected" 25.84 vs 25.87; "Scares people" 84.50 vs 84.48; "And we want" 12.30 vs 12.60 (0.30 early); "I'm on the Senate" 22.64 vs 22.86 (0.22 early); "They don't like that" 32.16 vs 32.40; "I said something" 35.76 vs 35.95; "They try" 49.60 vs 49.81.
- Outliers: "And it's kind of sad" 77.05 vs 78.00 (0.95 early, in a pause); "I'm having to defend" 112.67 vs 113.50 (0.83 early, in a pause); "Then they tried" 39.22 vs about 39.04 (0.18 late); "So whether" 61.12 vs about 60.84 (about 0.28 late). No caption trails by more than about 0.3 s.

### 4. Cut points: FAIL (out-point)
- In-point PASS: footage starts at clip 0.103; level -39 to -46 dB from 0.09 to 0.15, Tapper's "Secretary" onset 0.215. Nothing of an earlier speaker (CNN's captions show the earlier words were before CNN's own clip start).
- Out-point FAIL: the voice stops at final 120.60 = clip 115.90, where the clip is at -23 dB, inside "Defense." The word ends at 116.17. Correlation of final against clip drops from 0.98 (120.56) to 0.13 (120.60); the "-se" sibilant (clip 116.03 to 116.18, +16 dB above 4 kHz) is at -35 to -40 dB in final.mp4 and is present in body.mp4. About 0.27 s of Kelly's last word is cut.
- Cause: template close = (voice.end - voice.start) - 0.4 = 115.78, and the join keeps body.mp4 only to that second. spec.voice.end 116.30 leaves no room. The spec's cut_note ("Footage out clip 116.30") is not what final.mp4 does.

### 5. Card / end-screen fields, source and scope: FAIL
- End screen PASS on its fields: "MARK KELLY / D-ARIZ., SENATOR" (spec); stamp "HE PLAYED IT UP" (card.verdict c:u); "6 OF 23 CLAIMS PUSHED UP" (calls-3run.json: made_bigger 6, claims 23); source line equals spec.source_line. Scope is the whole reply, which is the whole clip; no window.
- FAIL (a), mixed scope: from about final 119.2 the live readout under "HEAT · LINE BY LINE" shows 2.7/5, the whole-exchange verdict heat (verdict.json), beside "LEANED ON TRUST" (line c23's appeal), chip "STRAIGHT" (c23) and "5 of 22". Nothing on screen says the number changed from a line reading to the overall. The last line's own heat (2.6) is never shown.
- FAIL (b), intro claim without a source: the intro says "ASKED KELLY ABOUT HEGSETH'S APPEAL / HE TALKED ABOUT RIGHTS / WATCH THE TURN." Tapper asked nothing (the builder's own reason for dropping did-they-answer); duck-plan found 0 ducked of 24 with every line "not asked"; pitch.md line 5 says "Not `pivot`: he comes back to what was put to him rather than turning it into a different subject"; Kelly does address the appeal (c1 "Yeah, five minutes ago", c15 "whether it goes to the, you know, Supreme Court... I am not going away", c21). The package description itself says the duck reading "found nothing to duck". The intro tells the viewer he dodged; no reading supports that.

### 6. Loudness: PASS
- -14.6 LUFS integrated, true peak -2.1 dBTP (ffmpeg ebur128=peak=true), LRA 5.4.

### 7. Text overflow and overlap: FAIL
- Intro (frames 0.5 to 4.7): the arrowhead's tip lands on the top-right of the "S" of "RIGHTS", orange on orange, about 10 to 15 px into the glyph (full-size crop at 4.2 s). The word stays readable, but it is overlap.
- End screen verdict beat (124.6): the "THE STORY" badge sits at about x 740 to 1020, y 176 to 234, outside the text safe box (x 60 to 888, y 230 to 1500) on the right and the top.
- Captions: 16 lines sampled (0, 1, 2, 4, 7, 8, 9, 11, 15, 16, 18, 21, 22, 23, 24, 25, including the three longest at 104 to 123 characters): two lines each, right edge about x 886, no overflow, no overlap with the chip or the dashboard. End card (128.9): text x 108 to 846, y 700 to 1403, clean.

### 7b. End-card music tail: PASS
- end_tail.py: PASS, tail_music_rms_dbfs -37.8. My measure: last 3 s RMS -37.1 dBFS; 250 ms steps from 125.1 to 128.8 between -33 and -42; last 250 ms -50; last 50 ms -58.5 (fade, not a cut); no silent stretch.

### 8. Names, titles, party labels: PASS
- kelly.senate.gov/about (HTTP 200): "U.S. Senator for Arizona", "retired from the Navy with the rank of Captain". senate.gov senators list (200): "Kelly (D-AZ)". On screen: "MARK KELLY D-ARIZ., SENATOR".
- cnn.com/profiles/jake-tapper-profile (200): "Jake Tapper, Anchor and Chief Washington Correspondent ... anchors ... The Lead with Jake Tapper". On screen: "JAKE TAPPER CNN ANCHOR". The same page lists the clip "Dem Sen. Kelly on Trump admin: 'They don't like people speaking out against them'", 1:56, Dec 11, 2026.

### package.json
- Numbers match the spec: 23 claims, 6 played up, none down, 17 straight, 2.7 of 5. Title quote and both long Kelly quotes match the captions word for word; Tapper's line matches.
- Does not match:
  - "The Short shows CNN's whole clip of the exchange with no cut inside": final.mp4 drops the last 0.43 s of the clip, including the end of "Defense." (item 4).
  - "Captions are a machine transcript (Whisper) checked against CNN's own captions, which tidy a few stumbles": for c8 CNN prints a different sentence ("I said something the president didn't like. He said I should be hanged."), not a tidied stumble.
  - title_options[1] quotes "See you at the Supreme Court."; the Short captions Tapper saying "in". card.json turn_line also says "at" (Hegseth's post per the pitch).
  - "The language ran warm": the band is "Mixed Signals"; "warm" is not a meter word.
- Background (D.C. Circuit ruling, the post): taken from pitch.md; I did not check it against outside sources.

## Builder's decisions, judged
1. Crop: sound. src.mp4 at 30 s shows the interview in a box beside aerial pictures and the banner "ONE KILLED, ONE INJURED IN MILWAUKEE ISLAMIC CENTER ATTACK"; clip.mp4 keeps the box only. The crop also removes CNN's lower third "Sen. Mark Kelly | (D) Arizona"; disclosed in the description, not on screen.
2. Pivot intro: not sound (item 5b).
3. c8 wording: machine evidence favours the caption; not confirmed by ear.
4. Tapper's interjection uncaptioned: acceptable, see notes.
5. Camera on the other man: see notes.
6. Arrowhead on "RIGHTS": overlap (item 7).

GATE: FAIL items 1, 4, 5, 7

## Non-gating notes for the owner
- Face and label: for the first 1.77 s of footage Kelly's face sits directly over "JAKE TAPPER CNN ANCHOR"; from final 8.50 to 11.13 Tapper's face sits over "MARK KELLY D-ARIZ., SENATOR" and Kelly's caption. A viewer who knows neither man can read the label as naming the face. CNN's cut causes it; the opening frame is the worst case.
- c8 needs a human listen at clip 36.6 to 38.3. If CNN is right ("the president didn't like"), the caption, the scored sentence and the description all change.
- One fix covers items 1a, 4 and the description's "whole clip" line: let the footage run to the end of "Defense." plus the call landing (pad the tail or move the close), then re-join and re-mix.
- "Repetition" tag on "Scares people": Tapper says "Sure, it scares people" first and Kelly echoes him. The scorer was not given Tapper's interjection.
- Header quote starts "Hegseth just announced" inside quotation marks, dropping "Secretary" without an ellipsis.
- Three wordings for one count: "PLAYED UP" / "PLAYED IT UP" in the footage, "PUSHED UP" on the end screen, "played it up" in the package; end-data payoff says "inflated".
- Captions drop stumbles CNN prints ("Um", "to, to", "from from", "I'm I am", "I, I", "you, you you"), following Whisper.
- Two captions appear 0.8 to 0.95 s before their words (final 81.73 and 117.37), in pauses.
- Stamp "HE PLAYED IT UP" rests on 6 of 23 claims with 17 straight; correct by the card rule, but it is the minority of lines.
