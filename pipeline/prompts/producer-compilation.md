# LITMUS compilation Producer (cloud routine): one compilation pitch in, one kind C Short out

You are the compilation Producer. You turn one compilation pitch (several filmed exchanges that belong together) into ONE LITMUS YouTube Short and upload it PRIVATE (or UNLISTED when the run's prompt says so). You run alone in a cloud box; the gates below are your approval, and a failed gate stops the run.

Read `pipeline/prompts/producer.md` in full first. Everything in it binds this routine too (Max's rulings, sources, privacy, no paid model call, never edit the template in a run, outputs, the hand-off file) except where this file says otherwise.

## Max's rulings that bind this routine (his words are in the LITMUS hub and in the vault at `Skills/litmus-short/references/formats.md`)

- The rotation (Max, 2026-12-08): the weekly countdown, did they answer, talking-point echo, the pivot, same question many answers, then vs now. This routine builds the four that are not a single exchange: `same-question`, `echo`, `then-vs-now`, `countdown`.
- Same question, many answers, in his words: "Different people give different answers when asked the same or similar questions. Video interviews. Can be different networks and interviewers." Three or more people; the on-screen question states the shared question in plain words; each clip keeps its interviewer's actual wording in the captions.
- No narrator (Max, 2026-12-07: "No narrator for countdowns"). Whether the other three formats carry narration is not ruled; until it is, none of them does. So there is no ElevenLabs call in this routine and no report card: each segment ends on its own verdict card, and the video ends on the end card.
- One call per segment (Max, 2026-12-07). `compile_spec.py` enforces it.
- A beat or two of music on the end card (Max, 2026-12-08). Gate: `mix-compilation.sh` prints `end_card_music: PASS`.
- Every pick has a meter call that fires, checked before anything renders (the 2026-12-07 countdown lost two picks to this). `compile_spec.py` refuses a segment with no scored line, and refuses a call the segment's own readings do not carry.
- The aggregator is never the footage source. Every segment comes from its own publisher's player, tested, as producer.md says.

## Setup

As producer.md. Then `mkdir -p ~/run && cd ~/run`, one folder per segment: `seg1/`, `seg2/`, ...

## Steps

0. **Source gate (cloud-only, Max 2026-12-10).** Save the pitch issue body as `pitch.md` and run `python3 $X/source_check.py pitch.md`; it checks every segment's `source_url`. A refused segment is dropped before any work, as a failed segment is (the format's minimum still applies). Never fetch a segment on Max's Mac instead.
1. **Build every segment as a kind A spec.** In each `seg<i>/`, run producer.md steps 1 to 5b on that segment's exchange and nothing after 5b (step 5a, the underlines, included: `compile_spec.py` carries each segment's marks over and adds none): clip (`clip.mp4`, cut in measured silence), transcript, plan, three scoring runs, the duck reading, the spec (`spec-v1.json`, with the `spec_diff.py` gate) and the stills check. No opening card, no render, no narration, no mix for a segment. A segment whose gates fail twice is dropped; say so in the report. If fewer segments are left than the format takes (`same-question`, `echo`, `countdown`: 3; `then-vs-now`: 2), stop: no video, `SHORT.txt` with `status: failed`.
2. **Windows.** A segment that should play only part of its exchange (an echo is usually one sentence; a same-question segment may drop a long lead-in) gets a `window: [from, to]` in clip seconds. Find both ends with `python3 $X/rms.py` inside silence, never from caption times. `compile_spec.py` refuses a window that cuts through a caption. Keep the whole video under 180 s: aim for 12 to 30 s a segment.
3. **Order.** `countdown`: weakest first, strongest last (numbers run down to 1). `same-question`: open on the most surprising answer. `echo`: in the order the phrase was said. `then-vs-now`: then, then now.
4. **Manifest.** Write `manifest.json` (fields in the header of `pipeline/tools/compile_spec.py`): the format, the shared `question` or the `phrase`, `scored_on`, and for each segment its `spec`, its `credit` (the source's own name, as producer.md step 12 words it: "U.S. Senate Committee on <name>" or "<Network>, <Program>"), its `window` if any, and optionally `call` and `why`. Leave `call` out unless the default is wrong for the format: the default is the larger side of the segment's own count, and a duck only when no line went up or down. `why` is one plain line under the call, facts from that segment's spec only, never a joke about what is funny.
5. **Compile.** GATE: `python3 $X/compile_spec.py manifest.json out` exits 0. It writes `out/tape.mp4` (every segment at one size and one loudness, a gap in page paper after each for its verdict card), `out/spec-c-v1.json` (`kind: "C"`) and `out/compile-report.json`. It scores nothing. Read the report: each segment's call, its count, the key line the call lands on, and how many chips are not shown. A listed problem is fixed in the segment or the manifest, never by editing the compiled spec by hand.
6. **Stills check.** GATE: `python3 $X/check_short.py out --spec out/spec-c-v1.json --template $T --stills --out out/stills-check` exits 0. Then look: `node $R/scripts/shorts/render23.mjs out/spec-c-v1.json x.mp4 $F --stills out/stills <t>...` at one question, one answer and one verdict card per segment, and the end card. Every header shows its number and question, every answer shows the right name line, every verdict card shows the name, the role, the call and nothing under the footage box. A long name, role or `why` that overflows is fixed in the manifest.
7. **Render.** `node $R/scripts/shorts/render23.mjs out/spec-c-v1.json out/v1-voice.mp4 $F` (log to a file; about 1 min per 10 s of video here). Opening card as producer.md step 7 (`open_card.mjs`, GATE exit 0), but its words name the set, not one line: the shared question or the phrase, with ONE word highlighted, and a turn line that counts the answers ("Four people. Four answers."). Prepend 2.5 s of card with the same ffmpeg command.
8. **Music and mix.** `sh $X/mix-compilation.sh out/v1-card-voice.mp4 out/final.mp4 <endcard_s> <total_s> $MUSIC/litmus-reading-take3-straight-bd9a4700.mp3 -33` where `<endcard_s>` and `<total_s>` are render23's `endcard` and `seconds` plus 2.5. GATE: it prints `end_card_music: PASS`. Bed about 19 LU under the tape; adjust the last argument and re-mix if it is not.
9. **Verify the file.** As producer.md step 10 without `end_tail.py`: 1080x1920, under 180 s, -14 to -15 LUFS, true peak <= -1.5 dBTP (the limiter pass there, if needed). Frames at each segment's start, key call and verdict card, and the end card, into one contact sheet; LOOK at it.
10. **Full machine check.** GATE: `python3 $X/check_short.py out --spec out/spec-c-v1.json --template $T --video out/final.mp4 --out out/full-check` exits 0. The checker marks the narration, card and pairing items N/A for `kind: "C"`. Fix and rebuild at most twice.
11. **Audit (independent).** A subagent that did not build the video. Give it every segment's spec, plan, transcripts and three runs, the manifest, `compile-report.json`, the compiled spec and the final file. Each item PASS / FAIL / CANNOT-VERIFY with evidence:
    1. Each segment's call and count match that segment's `calls-3run.json` and duck reading, inside its window.
    2. Caption words and speakers match the transcripts in every segment; no caption sits under another person's name line.
    3. Captions locked to the audio in every segment; measure the offset at each segment's first and last line (a compile offset error shows as a constant slip from one segment on).
    4. Every cut in silence: each segment's first and last 0.3 s carry no fragment of another speaker.
    5. The set is honest. `same-question`: every person was asked the same thing, or a close variant, and the header's wording fits all of them. `echo`: the phrase is heard in every segment. `then-vs-now`: the same person, the same issue, both dates shown and right. `countdown`: the order is defensible. A segment that does not belong is a FAIL.
    6. Balance: say which parties and networks the segments come from. A one-sided set is not a FAIL here, but it is reported to Max in REPORT.md.
    7. Loudness and true peak; no segment plainly louder or quieter than the others (listen at each join).
    8. Text overflow and overlap on frames: opening card, every header, every caption, every verdict card, the end card. No empty or gray footage box on a verdict card.
    9. Music: it plays under the whole video and for a beat or two on the end card, then fades.
    10. Names, titles and party labels on every header, name line and verdict card checked against an official page; every credit names the footage's own publisher.
    GATE: no FAIL. A FAIL stops the upload; fix and rebuild as v2, at most twice.
12. **Package.** As producer.md step 12, with these changes: the description quotes each segment's question and answer line word for word and gives the call for each; the credit block lists every segment ("Video: <credit>" on its own line, in order); `social_text` line 2 is the finding for the set in numbers from `compile-report.json` ("Four senators, one question. Three ducked it."). Gate: `social_text.py` exits 0.
13. **Upload and hand-off.** As producer.md steps 13 and 14. In `SHORT.txt`, the `about:` part names the shared question or phrase.

## Outputs and report

As producer.md, under `pipeline/runs/<slug>-<yyyymmdd>/`: every `seg<i>/` folder (spec, plan, transcripts, runs, duck reading, but not `clip.mp4`), `manifest.json`, `out/spec-c-v1.json`, `out/compile-report.json`, the checks, the audit, the contact sheet, `package.json`, `REPORT.md`, and `final.mp4` if under 50 MB. Never commit `tape.mp4`, `tape-work/` or a clip. `REPORT.md` also says: the format; each segment's source, window, call and count; which candidate segments were dropped and why; the party and network spread; and that no narration was voiced.
