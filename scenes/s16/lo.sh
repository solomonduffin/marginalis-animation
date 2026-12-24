#!/bin/bash
# lo.sh  a:b:step ...   plaster frames, one queue slot per chunk (M=hi for final size). Frames that exist are skipped, nothing is deleted.
cd "/c/Users/Solomon/Documents/Projects/marginalis-animation"
for q in "$@"; do IFS=: read a b s <<< "$q"; MORE=3 CHUNK=${CHUNK:-85} .venv/Scripts/python.exe tools/blend.py "s16 ${M:-lo}" scenes/s16/render3d.py ${M:-lo} $a $b ${s:-1} 2>&1 | grep "^FRAME\|DONE\|rror"; done
