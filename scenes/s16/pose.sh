#!/bin/bash
cd "/c/Users/Solomon/Documents/Projects/marginalis-animation"; V=out/frames3d/s16; rm -f $V/at/pose_*.png
.venv/Scripts/python.exe tools/blend.py "s16 look" scenes/s16/render3d.py pose $1 $2 $3 2>&1 | grep -i "error\|Traceback" | tail -12
.venv/Scripts/python.exe scenes/s16/view.py $V/pose.png $V/at/pose_*.png
