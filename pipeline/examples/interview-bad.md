# Interview Shorts: anti-patterns

Each entry happened, with Max's words. Read with `interview-good.md` before step 0 of `prompts/producer.md`.

## X1. A "text-only" interview Short made of quote cards (Massie vs Melania v1, 2026-12-19)
- What happened: a thread was briefed "text-only Short format" and built 70 s of quote cards over the theme music, with
  no footage, no audio and no meter reading, on its own renderer outside producer.md.
- Max, 4:27 PM PT: "This was supposed to be an interview." Then: "have you seen the workflow that we use? We actually have
  videos and a dashboard and all that stuff."
- Rule: "text only" (producer.md, Narration is OFF) means NO NARRATOR VOICE. It never means no footage. An interview Short
  is the speaker on screen, in their own voice, under the dashboard.

## X2. A bespoke renderer with captions and hand-picked underlines (Massie vs Melania v2, same day)
- What happened: the thread pulled the podcast audio from the RSS feed (fine: the publisher's own feed) but then drew its
  own page (waveform, captions, "hedge words" it underlined by hand) instead of scoring the lines with the meter.
- Why it is wrong: the underlines were the thread's judgment, not the meter's; no dash2 body, no intro card, no spotlight
  end, no thumbnail gate, no rubric. The upload gate would refuse it (rubric grade A required), so the work was wasted.
- Rule: underlines come from the meter (`add_marks.py`: the meter's quoted words or picks it can check). If footage cannot
  be fetched in the cloud, stop and tell Max which source is blocked (producer.md step 0); do not invent a body.

## X3. Rendering before the frame was workshopped
- Max, 4:29 PM PT, mid-build: "Hey, what? Don't cut it yet. We're still talking. Keep auditing this idea."
- Rule (already in producer.md, 2026-12-15): a new format or a new kind of video starts as text, outline and script in
  chat, approved before any render. A one-off frame idea ("Claim or hint?") is a new kind of video.

## X4. A frame that grades the speaker the audience likes, without the meter
- Max 4:28 PM PT: "he's not ducking, he's not overplaying or underplaying ... People are going to be sympathetic with
  Massie." The thread first pitched "Did anyone push back? No" while the audio shows the host asking "Like, what do you
  mean?" once. Printing "no pushback" over a visible follow-up reads as a hit job.
- Rule: the friendly format's count comes from `standing-read.mjs` three runs, which judges the host's next words; never
  write the verdict by hand.

## X5. Leading the title or thumbnail with the insinuation itself
- "Maybe she worked for some of these people" is the speaker's hedge about a third person. Putting it alone on the
  thumbnail spreads the claim. Pair it with the named target's reply or use the asker's question as the hook.
