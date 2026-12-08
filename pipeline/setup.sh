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
# archivo + jetbrains-mono: the new dashboard (template-meter63/64) sets its call box, numbers and labels in them; 5.2.6 is what
# rendered the countdown (43KQipUa_Cc) on the Mac.
npm install --no-audit --no-fund --save-exact playwright@1.49.1 @fontsource/newsreader@5.3.0 @fontsource/instrument-sans@5.3.0 \
  @fontsource/archivo@5.2.6 @fontsource/jetbrains-mono@5.2.6 tsx@4.19.2 >/dev/null
npx playwright install --with-deps chromium >/dev/null

python3 -m pip install --quiet --user --break-system-packages "yt-dlp==2026.10.21" 2>/dev/null \
  || python3 -m pip install --quiet --user "yt-dlp==2026.10.21"
# short_check/ (the litmus-video plugin's check) needs numpy, scipy and Pillow; faster-whisper is optional (its onset
# cross-check falls back to the RMS onset when it cannot load).
python3 -m pip install --quiet --user --break-system-packages numpy==2.2.6 scipy==1.15.3 pillow==11.2.1 2>/dev/null \
  || python3 -m pip install --quiet --user numpy==2.2.6 scipy==1.15.3 pillow==11.2.1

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

cat > "$E/env.sh" <<EOF
export SHORTS_ENV="$E"
export NODE_PATH="$E/node_modules"
export F="$E/node_modules/@fontsource"
export WHISPER="$E/whisper.cpp/build/bin/whisper-cli"
export WHISPER_MODEL="$E/models/ggml-small.en.bin"
export TSX="$E/node_modules/.bin/tsx"
export PATH="$E/whisper.cpp/build/bin:\$HOME/.local/bin:\$PATH"
export SHORT_CHECK_CACHE="$E/short-check-whisper.sqlite"
export SHORT_CHECK_WHISPER_MODEL="$E/models/ggml-small.en.bin"
export SHORT_CHECK_NODE_PATH="$E/node_modules"
EOF
echo "setup done; run: source $E/env.sh"
