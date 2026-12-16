#!/usr/bin/env python3
"""Anchor narration for the deep-dive story video (Max 2026-12-12: "Our anchor voice reads it"; deep dive only, every
other format stays text only). One line per segment of cards/story-deepdive.html, read by the LITMUS anchor voice (the
same ElevenLabs voice and settings as gen_vo.py), chained with previous_text/next_text so the read flows.

Usage: python3 story_vo.py <vo-dir> [--max-chars 1500]
  <vo-dir>/lines.json = [{"seg": "s0", "text": "..."}, ...] in segment order (s0, f0.., s2, s3, s4, s5, s6).
  The first line's segment leads with two beats of music before its first word (FIRST_LEAD); the card must start the voice there.
  Writes <seg>.wav per line (trimmed, 48 kHz mono) and beats.json {seg: beats needed} for story_data's brief
  ("beats"), so each card holds until its line is read. Refuses to overwrite, refuses over --max-chars in all.
Key: ELEVENLABS_API_KEY, or none in the cloud (the proxy adds xi-api-key). Never printed.
"""
import json, math, os, subprocess, sys, urllib.request

VOICE = "hbl1ApCfXrFbjNowsAUZ"  # the LITMUS anchor voice (gen_vo.py)
BT = 0.661  # one beat of the Straight bed
LEAD = 0.3  # a line starts 0.3 s into its segment
FIRST_LEAD = 2 * BT  # the video's opening segment: TWO beats (1.32 s) of the theme alone, then the first word lands on a beat (Max 2026-12-16, standing; one beat read as no lead)
GAP = 0.5   # and leaves at least 0.5 s before the next segment
SIGNOFF_AT = 3 * BT  # the sign-off is read as the URL lands (card: endurl pops at segment start + 3 beats)
TRIM = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,areverse"


def beats_needed(seg, secs, first=False):
    lead = SIGNOFF_AT if seg == "s6" else (FIRST_LEAD if first else LEAD)
    return math.ceil((lead + secs + GAP) / BT)


def main():
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(2)
    d = os.path.abspath(sys.argv[1])
    cap = int(sys.argv[sys.argv.index("--max-chars") + 1]) if "--max-chars" in sys.argv else 1500
    lines = json.load(open(os.path.join(d, "lines.json")))
    chars = sum(len(x["text"]) for x in lines)
    if chars > cap:
        sys.exit(f"story_vo: {chars} characters is over the {cap} cap; shorten the lines")
    key = os.environ.get("ELEVENLABS_API_KEY")
    texts = [x["text"] for x in lines]
    beats, billed_total = {}, 0
    for i, x in enumerate(lines):
        wav = os.path.join(d, x["seg"] + ".wav"); mp3 = wav[:-4] + ".mp3"
        if os.path.exists(mp3):
            sys.exit(f"{mp3} exists; refusing to overwrite")
        body = {"text": x["text"], "model_id": "eleven_v4", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0}}
        if i: body["previous_text"] = " ".join(texts[:i])
        if i < len(texts) - 1: body["next_text"] = texts[i + 1]
        req = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format=mp3_44100_128", data=json.dumps(body).encode(),
                                     headers={**({"xi-api-key": key} if key else {}), "Content-Type": "application/json", "Accept": "audio/mpeg"})
        with urllib.request.urlopen(req, timeout=120) as r:
            billed = r.headers.get("x-character-count") or r.headers.get("character-cost")
            open(mp3, "wb").write(r.read())
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", TRIM, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", wav], check=True)
        secs = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", wav]).decode())
        beats[x["seg"]] = beats_needed(x["seg"], secs, first=(i == 0))
        billed_total += int(billed or 0)
        print(x["seg"], f"{secs:.2f}s", "beats", beats[x["seg"]], "billed", billed, "|", x["text"])
    json.dump(beats, open(os.path.join(d, "beats.json"), "w"))
    print("total billed characters:", billed_total)


if __name__ == "__main__":
    main()
