"""python scenes/s16/tween2.py   fills what is missing between 02883 and 03077 (the giving, the click) by optical flow: first the middle of gaps of 4, then of 2. Only for slow parts. --redo makes them again (new real frames nearby)."""
import sys,os; sys.path[:0]=['scenes/s16']; import tween,cv2
A,B=2883,3077; CUT=3021;      # the first frame of the wide shot: never blend across it
ok=lambda a,b:(a<CUT)==(b<CUT)
L=tween.D+'tween_dir2.txt'; p=lambda f:f'{tween.D}{f:05d}.png'
if '--redo' in sys.argv and os.path.exists(L):
    for f in open(L).read().split():
        if os.path.exists(p(int(f))): os.remove(p(int(f)))
    os.remove(L)
n=0
for d in(2,1):
    for f in range(A,B+1):
        if os.path.exists(p(f)) or not ok(f-d,f+d) or d==2 and(os.path.exists(p(f-1)) or os.path.exists(p(f+1))) or not(os.path.exists(p(f-d)) and os.path.exists(p(f+d))): continue
        cv2.imwrite(p(f),tween.tween(tween.rd(f-d),tween.rd(f+d)),[cv2.IMWRITE_PNG_COMPRESSION,2]); open(L,'a').write(f'{f}\n'); n+=1
print('tweened',n,'still missing',[f for f in range(A,B+1) if not os.path.exists(p(f))])
