# the snail, thread and dish on the desk while the book is still open: only that part of the finished frames, on the CPU
B=tools/bin/blender-4.5.18-windows-x64/blender.exe
for r in "325 362 2" "362 384 1"; do set -- $r
 c=3; while [ $c = 3 ]; do .venv/Scripts/python.exe -m kit.gpuq cpu "s19 snail patches" -- $B -b --factory-startup --python-exit-code 1 -P scenes/s19/cputest.py -- s19 --patch --snail --a $1 --b $2 --step $3 --w 1600 --out out/frames3d/s19_r2; c=$?; done; echo "RANGE $r code $c"
done
