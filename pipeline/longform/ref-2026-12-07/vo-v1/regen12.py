# Weekly long-form narration (copy of warren/vo-v1/gen.py; line count from lines.md). All lines, chained like vo-v3/vo-v4 (previous_text = earlier lines, next_text = the following line). Key never printed.
import json, os, subprocess, urllib.request
here = os.path.dirname(os.path.abspath(__file__))
lines = [l.strip() for l in open(os.path.join(here, "lines.md")) if l.strip() and not l.startswith("#")]
N = len(lines); assert N >= 10, N
key = next(l.split("=", 1)[1].strip().strip('"') for l in open("/Users/maxsheahan/SF City Walks Demo/.dev.vars") if l.startswith("ELEVENLABS_API_KEY="))
trim = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,areverse"

import sys
i = 11; text = lines[i]
for take in ("12b", "12c"):
    mp3 = os.path.join(here, take + ".mp3")
    if os.path.exists(mp3): raise SystemExit(f"{mp3} exists; refusing to overwrite")
    body = {"text": text, "model_id": "eleven_v4", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0}, "previous_text": " ".join(lines[:i])}
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/hbl1ApCfXrFbjNowsAUZ?output_format=mp3_44100_128", data=json.dumps(body).encode(),
                                 headers={"xi-api-key": key, "Content-Type": "application/json", "Accept": "audio/mpeg"})
    with urllib.request.urlopen(req, timeout=120) as r:
        billed = r.headers.get("x-character-count") or r.headers.get("character-cost")
        open(mp3, "wb").write(r.read())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", trim, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", os.path.join(here, take + ".wav")], check=True)
    print(take, "billed", billed)
