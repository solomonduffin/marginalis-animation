#!/bin/bash
# bash scenes/s15/runsim.sh FPS OUT.png times   (solve in the CPU queue, then draw a flick sheet)
cd "/c/Users/Solomon/Documents/Projects/marginalis-animation"; PY="C:/Users/Solomon/Documents/Projects/marginalis-animation/.venv/Scripts/python.exe"
export OPENBLAS_NUM_THREADS=6 OMP_NUM_THREADS=6
"$PY" -m kit.gpuq cpu "s15 sim" -- "$PY" scenes/s15/sim.py $1 && "$PY" scenes/s15/flick.py "$2" "$3" 2>/dev/null
