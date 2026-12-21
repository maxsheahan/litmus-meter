#!/usr/bin/env bash
# One-time setup inside a Claude Code cloud routine (Ubuntu 24.04, 4 CPU, measured 2026-12-04: Chromium ~25 s,
# whisper.cpp build ~68 s). Installs into $SHORTS_ENV (default ~/shorts-env) and prints the env lines to source.
# Versions are pinned to what rendered the public Huang Short on the Mac (playwright 1.49.1, fontsource 5.3.0).
set -euo pipefail
# Resolve the repo BEFORE any cd: `bash pipeline/setup.sh` (a relative path) broke here in cloud quick run 1 (2026-12-04).
REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
E="${SHORTS_ENV:-$HOME/shorts-env}"
mkdir -p "$E"
cd "$E"

# The cloud image ships node 22. local-meter.mjs imports server/*.ts, and server/spend.ts uses a parameter property
# that plain type stripping refuses, so the meter runs under tsx (pinned below), which works on node >= 18.
node -e 'const m=+process.versions.node.split(".")[0]; if (m < 18) { console.error("node " + process.versions.node + " is too old (need >= 18)"); process.exit(1) }'
command -v ffmpeg >/dev/null || { sudo apt-get update -qq && sudo apt-get install -y -qq ffmpeg; }
command -v claude >/dev/null || { echo "claude CLI missing: the local meter scores through claude -p" >&2; exit 1; }

[ -f package.json ] || npm init -y >/dev/null
npm install --no-audit --no-fund --save-exact playwright@1.49.1 @fontsource/newsreader@5.3.0 @fontsource/instrument-sans@5.3.0 @fontsource-variable/archivo@5.3.0 @fontsource/jetbrains-mono@5.3.0 tsx@4.19.2 >/dev/null
# template-meter56+ draws the dashboard and card in Archivo (variable width) and JetBrains Mono; without them every stills and
# layout check measures fallback fonts (2026-12-09: three runs passed and failed layout items on the wrong fonts).
[ -e node_modules/@fontsource/archivo ] || ln -s ../@fontsource-variable/archivo node_modules/@fontsource/archivo
npx playwright install --with-deps chromium >/dev/null

python3 -m pip install --quiet --user --break-system-packages "yt-dlp==2026.10.21" 2>/dev/null \
  || python3 -m pip install --quiet --user "yt-dlp==2026.10.21"
# tiktok_cover.py (the one 1080x1440 TikTok cover, Max 2026-12-21): Inter for its type, OpenCV to find the face
python3 -m pip install --quiet --user --break-system-packages "opencv-python-headless==4.10.0.84" 2>/dev/null \
  || python3 -m pip install --quiet --user "opencv-python-headless==4.10.0.84"
[ -f /usr/share/fonts/opentype/inter/Inter-ExtraBold.otf ] || { sudo apt-get update -qq && sudo apt-get install -y -qq fonts-inter; }

if [ ! -x whisper.cpp/build/bin/whisper-cli ]; then
  git clone --quiet --depth 1 https://github.com/ggml-org/whisper.cpp
  cmake -S whisper.cpp -B whisper.cpp/build -DCMAKE_BUILD_TYPE=Release >/dev/null
  cmake --build whisper.cpp/build -j 4 --target whisper-cli >/dev/null
fi
[ -f models/ggml-small.en.bin ] || { mkdir -p models; sh whisper.cpp/models/download-ggml-model.sh small.en models >/dev/null; }

# The local meter and the scripts/shorts runners only need to share A passcode; the cloud never talks to the deployed
# meter, so each run makes a random one in the repo's gitignored .dev.vars (no stored secret).
if ! grep -qs '^METER_PASSCODE=' "$REPO/.dev.vars"; then
  printf 'METER_PASSCODE=%s\n' "$(head -c 24 /dev/urandom | od -An -tx1 | tr -d ' \n')" >> "$REPO/.dev.vars"
fi
git -C "$REPO" check-ignore -q .dev.vars || { echo ".dev.vars is not gitignored; refusing to continue" >&2; exit 1; }

# Scorer: `claude -p` where Claude Code is signed in (the scheduled tasks' environment). Project-thread boxes are not
# signed in (measured 2026-12-10), so there the meter and duck reads go through the queue (pipeline/reference/queue-scoring.md).
CLAUDE_BIN_LINE=""
# Only a sign-in refusal switches to the queue; any other failure (a timeout, a network blip) leaves `claude -p` in place so
# an unattended scheduled run never sits waiting on a queue nobody answers.
if timeout 90 claude -p --model haiku "Reply with the single word ok." 2>&1 | grep -qiE "isn.t signed in|not logged in|authentication error|/login"; then
  echo "claude -p is not signed in here: scoring will use the queue (pipeline/reference/queue-scoring.md)" >&2
  CLAUDE_BIN_LINE="export LITMUS_CLAUDE_BIN=\"$REPO/pipeline/tools/claude-queue.py\""
fi

cat > "$E/env.sh" <<EOF
export SHORTS_ENV="$E"
export NODE_PATH="$E/node_modules"
export F="$E/node_modules/@fontsource"
export WHISPER="$E/whisper.cpp/build/bin/whisper-cli"
export WHISPER_MODEL="$E/models/ggml-small.en.bin"
export TSX="$E/node_modules/.bin/tsx"
export PATH="\$HOME/.local/bin:\$PATH"
$CLAUDE_BIN_LINE
EOF
echo "setup done; run: source $E/env.sh"
