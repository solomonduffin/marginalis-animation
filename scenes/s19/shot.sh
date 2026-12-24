# bash scenes/s19/shot.sh "--t 13.2,9 --samples 20 --w 1920 --out DIR" LABEL
.venv/Scripts/python.exe -m kit.gpuq run "$2" -- tools/bin/blender-4.5.18-windows-x64/blender.exe -b --factory-startup --python-exit-code 1 -P scenes/s19/book3d19.py -- s19f $1 2>&1 | grep -aE "FRAME|ALL DONE|CHUNK|Error|error|Trace|line " 
