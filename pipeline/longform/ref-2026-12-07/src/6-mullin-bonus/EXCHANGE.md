# 6. Mullin bonus: the exchange (v1, 2026-12-07)

## Source

- URL: https://www.youtube.com/watch?v=WheCXZQFY2s
- Title: "Secretary Mullin to Hold a Press Conference Highlighting Major CDL Arrest Milestone."
- Channel: U.S. Department of Homeland Security (channel id UCpkaznWj_9PIVgO0BRKXu8w, the channel that also carries DHS's Mullin, Noem and ICE press conferences)
- Was live: yes. Stream start (release_timestamp) 2026-12-03 06:50 PST / 09:50 EST / 14:50 UTC. upload_date in metadata is 20261204 (UTC day the VOD was finalized).
- Duration 3620 s. Captions: YouTube automatic only (no uploaded captions). Saved: `dhs-WheCXZQFY2s-meta-v1.en.vtt`, metadata `dhs-WheCXZQFY2s-meta-v1.info.json`.

## Local files

- Window: `dhs-WheCXZQFY2s-3800-4400-v1.mp4` (source 38:00 to 44:00, 1920x1080 AV1 30 fps, Opus 48 kHz)
- Audio: `dhs-WheCXZQFY2s-3800-4400-48k-mono-v1.wav` (48 kHz mono s16)
- Cut: `mullin-cut-A-2463.52-2478.40-v1.mp4` (H.264 1080p, AAC 48 kHz, 14.90 s)
- Whisper (large-v3-turbo): `whisper-segs-v1.json`, `whisper-words-v1.json`
- **Offset: source = file + 2280.000 s.** Measured, not assumed: cross-correlation of the window's audio against the full stream audio (`verify/full-audio-WheCXZQFY2s-v1.webm`) gave 2280.0005 s at two points (file 0 s and file 175 s; normalized peaks 0.82 and 0.92).

## Transcript

Times from the 20 ms envelope and Whisper word stamps; the Yes boundary is +/- 0.3 s because the question runs straight into the answer with no measurable gap.

| File s | Source s | Source clock | Speaker | Words (winning reading) |
|---|---|---|---|---|
| 178.95-179.30 | 2458.95-2459.30 | 40:58.95 | Mullin | "Yes, ma'am." (calls on the reporter) |
| 181.55-183.18 | 2461.55-2463.18 | 41:01.55 | Reporter | "Hi, Rebecca from the Associated Press." |
| 183.60-~189.6 | 2463.60-~2469.6 | 41:03.60 | Reporter | "Can you clarify, of those 5,200 arrests, roughly, are any of them, are they all immigrants or are they any of them?" |
| ~189.6-~190.2 | ~2469.6-~2470.2 | 41:09.6 | Mullin | "Yes." |
| ~190.2-197.95 | ~2470.2-2477.95 | 41:10.2 | Mullin | "The ones that we're talking about, the 5,188 were all, in my opinion, um, issued uh a CDL illegally." |
| 198.75-~204.1 | 2478.75-~2484.1 | 41:18.75 | Reporter | "And can you qual-, can you explain, though, why aren't any of them company executives, managers? I mean, all these drivers" |
| ~204.1-205.9 | ~2484.1-2485.9 | 41:24.1 | Mullin | "I think we just, we just discussed that here." |

## Readings compared

| Spot | YouTube auto captions | Published transcript (Tommy Christopher Substack) | Whisper large-v3-turbo | Winner |
|---|---|---|---|---|
| "of/if those 5,200" | "if those" | "of those" | "of those" | **of** (transcript + Whisper; sense) |
| first either-or half | "are any of them or are they all immigrants" | "are any of them, are they all immigrants" | "are any of them, are they all immigrants" | **"are any of them, are they all immigrants"** |
| tail of the question | "or are they any of them" | "or are they any of them?" | full pass: dropped; cut and narrow slices: "or any of them" / "or that any of" | **"or are they any of them"** (captions + transcript outrank Whisper). The words run fast into "Yes"; "or any of them" is a possible hearing. Either way the either-or is on tape. |
| "CDL" | "CDL" | "CDL" | "CDO" (full pass), "CDL" (cut pass) | **CDL** |
| fillers in the answer | "in my opinion, um issued uh a CDL" | none | "um" heard in the listen pass | Verbatim tape has "um" (and likely "uh"); the published quote drops them. Not material. |

The quote in CANDIDATES.md matches the tape in every word that carries meaning.

## The cut (proposed: A)

- **In: file 183.52 s = source 2463.52 s (41:03.52). Out: file 198.40 s = source 2478.40 s (41:18.40). Length 14.88 s** (rendered file 14.90 s).
- First words: "Can you clarify, of those 5,200 arrests..." Last words: "...issued a CDL illegally."
- Edge levels (listen.py, 40 ms RMS): **in -69.0 dB, out -64.4 dB.**
- In-gap: "Press." ends 183.18, "Can" starts 183.60 (0.42 s gap; floor -59 to -69 dB). In placed 0.34 s after "Press.", 0.08 s before "Can".
- Out-gap: "illegally." decays by 197.95, "And can you" starts 198.75 (0.80 s gap; floor -62 to -67 dB). Out placed 0.45 s after "illegally.", 0.35 s before the next question.
- 1.2 s outside each edge (Whisper on 1.2 s windows): before in = "the Associated Press."; after out = the reporter's "And can you qual-" (Whisper hears "I mean, can you call it?", a mishearing of the stammer).
- listen.py's own 4 s windows: before = "Hi, Rebecca from the Associated Press."; after = "Can you explain though why aren't any of them company executives?"
- Re-transcription of the rendered clip: "Can you clarify, of those 5,200 arrests roughly, are any of them, are they all immigrants or any of them? Yes, the ones that we're talking about, the 5,188 were all, in my opinion, issued a CDL illegally."

### Alternate B (keeps the outlet on tape)

- In file 181.00 = source 2461.00 (41:01.00), same out. 17.40 s. Edge dB in -67.1 / out -64.4. Starts with "Hi, Rebecca from the Associated Press." The 1.2 s before it is near-silence (-65 to -67 dB, one click at file 180.10); Whisper invents "Thank you." there, a known short-window hallucination. Mullin's "Yes, ma'am." ends 1.7 s before the in.

## On screen

One continuous wide-to-medium shot of the podium; no camera cut inside the cut (ffmpeg scene score never above 0.15), only a slow zoom. The reporter is off camera for the whole question. During the question Mullin stands at the DHS-seal podium, silent, listening; a woman in a white sweater stands to his right (screen left), a man in a dark suit and light blue tie to his left, a third man at the right edge; an "U.S. Immigration and Customs Enforcement" seal sign hangs behind, US flag and DHS flag beside it; the back of an audience member's head sits in the bottom-left foreground. From "Yes." on, Mullin is seen speaking at the podium. Contact sheet: `contact-v1.jpg` (file 184.50, 188.80, 190.00, 197.20 s).
