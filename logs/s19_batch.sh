cd "/c/Users/Solomon/Documents/Projects/marginalis-animation"
HOLD=--hold .venv/Scripts/python.exe scenes/s01/after.py 28792 .venv/Scripts/python.exe scenes/s19/pagebake.py assets/plates/s19/page_s18.png > logs/s19_bake.log 2>&1
.venv/Scripts/python.exe render.py s19 --at 0,1.2,2.25,3.25,5.2,7.25,8.9,10.2,11 --ss 1 > logs/s19_stills.log 2>&1
rm -f logs/s01_pause
