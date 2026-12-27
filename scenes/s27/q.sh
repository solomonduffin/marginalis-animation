# bash scenes/s27/q.sh COMMAND... : a short graphics job through the line (stills), without the director's note
cd "$(dirname "$0")/../.."; .venv/Scripts/python.exe -m kit.gpuq run "s27 frames" -- "$@" 2>&1 | sed '/^--- note from/,/^---$/d'
