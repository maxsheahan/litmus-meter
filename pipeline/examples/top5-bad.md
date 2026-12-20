# Weekly top 5 Short: anti-patterns (every one happened on 2026-12-20)

Each has the cut, what Max said, and the check that now catches it.

1. **Cards over music, no voice, no footage (v1, 87.6 s).** Max 10:13 AM PT: "it doesn't work as is. It needs video
   for each one, or the anchor voice or something." Check: `top5_check.py` fails any 2 s stretch with no voice or clip.
2. **Narrator comes in late (v2).** The cold open handed off to a silent countdown card. Max: "The narrator needs to
   come in right at the top." Check: open line within 1.5 s of the cold open's end.
3. **Narrator describes, never names (v2).** "Vance was booed..." with no number. Max: "Number 5, you can't just say
   what happens. He has to name it." Check: every name line starts "Number <word>" and has 5+ words.
4. **Hot headlines with no hot text (v2).** Max: "the hot headlines don't have hot text there" and "There's no
   highlighting in the headlines to show hyperbolic or calm language." Check: heat 2.5+ card needs a hot mark; marks
   must be quoted by the page's read (never hand-picked; see interview-bad.md 2).
5. **Clip cut off on the last word (v2, Trump G20).** Max: "I think we cut off Trump and his G20 thing at the end."
   Check: 0.2 s or more after the last word; captions reach it.
6. **Faking the moment.** Max asked to see the "Never Vance" chant. No Fox footage has it (their reporter: the chants
   were the day before). Wrong: lay chant audio from elsewhere or caption a chant that is not heard. Right: tell Max,
   use Vance's own "I see a few of them out there chanting right now", keep the chant in the played-down line.
7. **Translucent caption band over Fox's burned captions.** Two caption sets fight. Use an opaque band.
8. **Running past 3:00.** v3 with Kennedy's 14 s clip ran long. Cut words (the narrator reads only the marked hot
   phrase, "She called it lies." dropped, card tails 0.3 s), never speed up. Check: total under 180 s.
9. **Audio and video out of sync (v4 first cut, Kennedy).** Max: "The audio and video are way out of sync on
   Kennedy." `yt_dlp --download-sections` cut Fox's separate video and audio HLS streams at different boundaries;
   the picture ran 10.1 s behind. ffprobe start times looked fine. Check: `av_sync.py` against the whole source.
10. **Second-best clip because it was already downloaded.** Kim's "I call on you to resign" was newsworthy; Kennedy's
    "Biden ate your homework" is the line people repeat. Max swapped it after v3. Scout the punchline first.
11. **Long form notes applied to the Short, or the reverse.** They are separate videos in separate threads.
