#!/bin/sh
# the great hand on the CPU queue, in turns of under two minutes: sh scenes/s16/cpu_hand.sh hand|fing
while :; do
CPU=1 MORE=3 .venv/Scripts/python.exe -m kit.gpuq cpu "s16 $1" -- tools/bin/blender-4.5.18-windows-x64/blender.exe -b --factory-startup --python-exit-code 1 -P scenes/s16/render3d.py -- v2 $1 $2
[ $? -eq 3 ] || break
done
