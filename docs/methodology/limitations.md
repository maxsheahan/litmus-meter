# Limitations

- Speakers are typed by hand (no diarization). ASR errors remain (blind audit lists five, incl. "Mara Nathan" vs "he").
- No acoustic analysis; p/H is about words only.
- One fixture (Landry). The Sunday roundup and Lara Trump/Mullin fixtures are next.
- Machine analysis, not human-adjudicated. Model calls ran through a session queue because `claude -p` is not signed in on
  project-thread machines; scheduled use needs a signed-in environment or the API.
- Long questions are clipped to two lines in the header (ellipsis); the full question plays in the transcript.
- Organic safe areas are third-party estimates.
