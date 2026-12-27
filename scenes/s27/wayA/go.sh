# bash scenes/s27/wayA/go.sh DIR f0 f1 step samples [w h]
timeout 2400 .venv/Scripts/python.exe tools/blend.py "crumpleA $1" scenes/s27/wayA/world.py out/frames3d/s27A/$1 ${6:-960} ${7:-540} $5 $2 $3 $4 110 2>&1 | grep -vE "^Fra|^Saved|^$| Time:|Not freed|quality|LTS|quit" | tail -${N:-12}
