# bash scenes/s15/look2.sh out.jpg cols width t,t,..   stills through the queue, then one sheet
.venv/Scripts/python.exe render.py s15 --at $4 2>&1 | tail -1; .venv/Scripts/python.exe scenes/s15/sheet.py out/frames/s15w/$1 $2 $3 $4; date
