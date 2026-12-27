# bash scenes/s27/wayB/test.sh TAG : whole movement, 24 pictures a second, 960x540, and a sheet
cd "$(dirname "$0")/../../.."; PY=.venv/Scripts/python.exe
$PY render.py t_crumpleB --preview --smooth 2>&1 | grep -v "^---" | tail -4
cp out/preview/t_crumpleB.mp4 out/check/crB_$1.mp4; $PY tools/frames.py out/check/crB_$1.mp4 --every 0.1667 --cols 6 --w 320 -o out/check/crB_$1.jpg | tail -1
