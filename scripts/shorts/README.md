# One line, scored (shorts)

Vertical shorts (1080x1920, 30 fps, under 60 s) in the meter's own look: one speaker, each sentence as text, the needle moving to that sentence's score, the heat graph gaining a point per sentence, a closing line, then an end card ("Read the method", litmustimes.com).

- `render.mjs <spec.json> <out.mp4> <fontsource-dir>` draws the frames with the machine's Playwright and encodes with ffmpeg. It never scores anything: the spec carries the lines and the meter's recorded scores.
- `template.html` is the page; its band table, gauge math and heat graph follow the replay page.
- Sound is one soft tick as each score lands. No music and no broadcast audio or video.
- Fonts: `npm install @fontsource/newsreader @fontsource/instrument-sans` somewhere and pass that `@fontsource` folder.

Spec: `{ speaker, occasion, source_line, graph_label?, closing?: { label, text }, lines: [{ text, score, status, marks, devices, appeal }] }`, where each line is a row from the meter's `/api/score` record. Sentence text must be the transcript's, character for character.
