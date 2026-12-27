# stills to one sheet, deletes nothing (use a new TAG): bash scenes/s30/st.sh TAG COLS OUT t1,t2,...
T=$1; C=$2; O=$3; L=$4
timeout 1500 .venv/Scripts/python.exe render.py s30 --at $L --tag $T > logs/s30_r.log 2>&1; grep -B2 -A12 Traceback logs/s30_r.log | tail -14 | cut -c1-500
F=""; for t in ${L//,/ }; do F="$F out/frames/s30_${T}_$(printf %.2f $t).png"; done
.venv/Scripts/python.exe scenes/s30/mont.py $O $C $F; date +%T
