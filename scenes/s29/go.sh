# bash scenes/s29/go.sh start t1,t2,...   then   bash scenes/s29/go.sh show t1,t2,... [cols w]: stills and one sheet out/s29w/m1.jpg
L=out/s29w/go.log
if [ $1 = start ]; then for t in ${2//,/ }; do rm -f out/frames/s29_$(printf %.2f $t).png; done; rm -f $L out/s29w/m1.jpg; nohup .venv/Scripts/python.exe render.py s29 --at $2 > $L 2>&1 & exit; fi
for i in $(seq 1 46); do grep -q "BRIEF\|Traceback" $L && break; [ $(grep -c "out/frames" $L) -ge $(echo $2 | tr ',' '\n' | wc -l) ] && break; sleep 2; done
grep -A8 "Traceback\|Error" $L | tail -5; tail -1 $L; .venv/Scripts/python.exe scenes/s29/mont.py out/s29w/m1.jpg ${3:-3} ${4:-760} $2; date
