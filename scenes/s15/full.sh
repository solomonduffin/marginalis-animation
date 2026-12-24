#!/bin/bash
cd "/c/Users/Solomon/Documents/Projects/marginalis-animation"; PY="C:/Users/Solomon/Documents/Projects/marginalis-animation/.venv/Scripts/python.exe"
OPENBLAS_NUM_THREADS=6 "$PY" -m kit.gpuq cpu "s15 sim full" -- "$PY" scenes/s15/sim.py 12 scenes/s15/fold12_new.npz .10 && mv scenes/s15/fold12_new.npz scenes/s15/fold12.npz && "$PY" scenes/s15/check.py scenes/s15/fold12.npz 9,10,11,12,13,14,15,16,17,18,19,20
