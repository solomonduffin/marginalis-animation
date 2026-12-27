# bash scenes/s27/look.sh OUT.jpg COLS t1,t2,... : stills and one sheet of them
cd "$(dirname "$0")/../.."; timeout 600 .venv/Scripts/python.exe render.py s27 --at $3 2>&1 | sed '/^--- note/,/^---$/d' | grep -v "^out/frames\|queue\|^setup" | tail -25
.venv/Scripts/python.exe - "$1" "$2" "$3" <<'P'
import cv2,sys,numpy as np,glob
T=[float(x) for x in sys.argv[3].split(',')]; n=int(sys.argv[2]); w=1920//n; L=[]
for t in T:
    a=cv2.imread(f'out/frames/s27_{t:.2f}.png'); a=cv2.resize(a,(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(a,f'{t:.2f}',(8,22),0,.6,(0,0,0),4); cv2.putText(a,f'{t:.2f}',(8,22),0,.6,(255,255,255),1); L.append(a)
while len(L)%n: L.append(L[-1]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]),[1,92])
P
