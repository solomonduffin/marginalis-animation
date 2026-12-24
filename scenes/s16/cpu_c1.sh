#!/bin/sh
# plaster frames of round 1 on the CPU queue, in turns of under two minutes: sh scenes/s16/cpu_c1.sh q|spi plan.txt
while :; do
CPU=1 MORE=3 .venv/Scripts/python.exe -m kit.gpuq cpu "s16 $1" -- tools/bin/blender-4.5.18-windows-x64/blender.exe -b --factory-startup --python-exit-code 1 -P scenes/s16/render3d.py -- c1 $1 $2 2>&1 | grep -E "^FRAME|DONE|rror"
grep -q . /dev/null; [ "$(cat $2 | wc -w)" -le "$(ls out/frames3d/s16/$1 2>/dev/null | grep -v tmp | wc -l)" ] && break
done
