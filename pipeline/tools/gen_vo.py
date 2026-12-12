# All lines (one per spotlight beat + the sign-off; was six), chained like vo-v3/vo-v4 (previous_text = earlier lines, next_text = the following line). Key never printed.
import json, os, subprocess, urllib.request
import sys
# Usage: python3 gen_vo.py <vo-dir with lines.md>. Key from ELEVENLABS_API_KEY, never printed. In the "LITMUS Shorts"
# cloud environment the key is a network secret: leave ELEVENLABS_API_KEY unset and the proxy adds xi-api-key.
here = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd()
lines = [l.strip() for l in open(os.path.join(here, "lines.md")) if l.strip() and not l.startswith("#")]
assert 1 <= len(lines) <= 6  # end-screen narration (Max 2026-12-11): one line per spotlight beat, then the sign-off
key = os.environ.get("ELEVENLABS_API_KEY")  # None in the cloud: the network-secret proxy supplies the header
trim = "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.03,areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08,areverse"
total = 0
for i, text in enumerate(lines):
    n = f"{i + 1:02d}"; mp3 = os.path.join(here, n + ".mp3")
    if os.path.exists(mp3): raise SystemExit(f"{mp3} exists; refusing to overwrite")
    body = {"text": text, "model_id": "eleven_v4", "voice_settings": {"stability": 0.5, "similarity_boost": 0.8, "style": 0}}
    if i: body["previous_text"] = " ".join(lines[:i])
    if i < len(lines) - 1: body["next_text"] = lines[i + 1]
    req = urllib.request.Request("https://api.elevenlabs.io/v1/text-to-speech/hbl1ApCfXrFbjNowsAUZ?output_format=mp3_44100_128", data=json.dumps(body).encode(),
                                 headers={**({"xi-api-key": key} if key else {}), "Content-Type": "application/json", "Accept": "audio/mpeg"})
    with urllib.request.urlopen(req, timeout=120) as r:
        billed = r.headers.get("x-character-count") or r.headers.get("character-cost")
        open(mp3, "wb").write(r.read())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", mp3, "-af", trim, "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", os.path.join(here, n + ".wav")], check=True)
    total += int(billed or 0); print(n, "billed", billed, "|", text)
print("total billed characters:", total)
