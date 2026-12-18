source ~/shorts-env/env.sh; cd ~/run; X=/home/user/litmus-meter/pipeline/tools; M=/home/user/litmus-meter/pipeline/music
python3 $X/focus_end.py did-they-answer spec-v1.json $M/litmus-reading-take3-straight-bd9a4700.mp3 end-data.json --bg last.jpg && node $X/focus_end_render.mjs end-data.json end.mp4 $F
