# Weekly top 5 Short (countdown, anchor voice, real clips)

Format added 2026-12-20 (Max: "this is a new format, so we're going to have to add it to our plugin suite and add lessons
and one-shots and anti-patterns"). Reference build: `pipeline/top5/ref-2026-12-20/` (production.json + build/).
Read `pipeline/examples/top5-good.md` and `pipeline/examples/top5-bad.md` before step 1. The long-form top 5 is a
separate video and a separate thread (Max 2026-12-20: "I need the long form and the short form of the top 5 to have
separate threads").

Run `python3 pipeline/lessons/preflight.py --task top5-weekly` first.

## What it is
Vertical 1080x1920, under 3:00 (YouTube Shorts limit; a longer file is a regular video). The week's five news events,
ranked by how many distinct outlets covered each (Max 2026-12-20 picked "Most covered (outlets)"; ties by report count).
One entry per EVENT: merge the day clusters first (the weekly letter ranker ranks clusters, so it repeats one event).

## Order (every beat is required; `pipeline/tools/top5_check.py` gates them)
1. Cold open: the No. 1 story's own footage, about 8 to 10 s, ending on a sentence end (12-20: House gavel, "the bill is
   passed").
2. Anchor voice comes in right after the cold open (within 1.5 s): "This week's top five stories, ranked by how many
   outlets covered them." Max 12-20: "The narrator needs to come in right at the top."
3. Per story, No. 5 to No. 1:
   - Name card + the anchor NAMES it: "Number five: JD Vance, booed at AmericaFest." Who and what, never just the
     event (Max 12-20: "The narrator has to name what they are... He has to name it").
   - The real clip, captions in an opaque band (Fox vertical clips carry burned captions; a translucent band shows
     them through). Captions are verbatim, stutters included ("So, so President Biden ate your homework"). The clip
     ends 0.2 s or more after the last word (Max 12-20: "we cut off Trump ... at the end").
   - Cards: calm, hottest left, hottest right, each with outlet, lean and heat. Hot marks (orange) are ONLY phrases the
     page's own read quotes from that headline (member.howItWasTold / overplay.how); teal marks only on words the
     headline puts in quotes. Every card at heat 2.5+ carries a hot mark (Max 12-20: "the hot headlines don't have
     hot text there"); pick a card whose read cites headline words over one that does not.
   - The anchor reads both hot headlines (at least the marked words) and then the played-down line from the lead
     page: "Four reports left out that ...". No. 1's framing, where the anchor reads the headline, is the model.
4. Close: "Every story had a calm telling and a hot one. Litmus shows you which is which, at litmus report dot com.
   Follow Litmus for next week's top five." Then the end card.

No stretch over 2 s without voice or clip audio (12-20 v1 was cards over music and "doesn't work as is").

## Clips
- Fox clips: `python3 -m yt_dlp` works from the cloud. Fox serves video-only and audio-only HLS streams. NEVER use
  `--download-sections` on them: each stream is cut at its own segment boundary (12-20 Kennedy clip: picture 10.1 s
  behind the sound). Download the whole video format (`-f hls-1747`) and the whole audio, then cut both at the same
  ss in one ffmpeg call. Then run `python3 pipeline/tools/av_sync.py <clip> <video> <audio> <ss>`; a FAIL blocks the
  cut.
- A clip shows what happened; it is never faked. If the footage lacks the moment (12-20: no "Never Vance" chant on
  any Fox tape; Fox says the chants were the day before), say so to Max and use the speaker's own line about it.
- Name spellings in the voice follow the glossary (Ghislaine = "Jih-lane"); full names, not acronyms.

## Build (reference scripts in `pipeline/top5/ref-2026-12-20/build/`, paths are that day's /tmp)
cards.json + clips.json + vo/lines.json -> `story_vo.py` (ElevenLabs anchor voice, refuses to overwrite: new dir) ->
render.mjs (s3cards.html, page clock stepped) -> clipov.mjs (caption PNGs; shrinks a caption until it sits in the
safe box) -> clip.sh n -> assemble.py (timeline.json) -> mix.sh (bed loudnorm -21 ducked under dialog, final -14 LUFS).

## Gates before Max sees it
1. `python3 pipeline/top5/make_production.py <build> <snapshot.json> production.json`
2. `python3 pipeline/tools/top5_check.py production.json` must PASS.
3. `av_sync.py` on every clip cut from separate streams.
4. Whole-cut transcript (faster-whisper) matches the script; stills of each clip and card; safe box 0 misses.
5. Review artifact with the downloads capability: full video, both covers (TikTok 3:4 crop shown), YouTube and TikTok
   text with copy buttons. Held: uploading needs Max's word, asked once.
