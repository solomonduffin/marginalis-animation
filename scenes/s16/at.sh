#!/bin/bash
# at.sh times name : stills + view
cd "/c/Users/Solomon/Documents/Projects/marginalis-animation"; V=out/frames3d/s16; rm -f "$V/at/${2:?name}"*.png
.venv/Scripts/python.exe tools/blend.py "s16 look" scenes/s16/render3d.py at $1 $2 2>&1 | grep "RENDER\|SETUP\|rror\|Traceback\|line " | tail -12
.venv/Scripts/python.exe scenes/s16/view.py $V/$2.png $V/at/$2*.png
