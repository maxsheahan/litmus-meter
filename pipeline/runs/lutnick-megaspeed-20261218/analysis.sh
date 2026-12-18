set -e
source ~/shorts-env/env.sh
cd /home/user/litmus-meter/pipeline/analysis && mkdir -p ~/run/out && python3 -m litmus_analysis analyze ~/run/fx ~/run/out/analysis.json --model sonnet
