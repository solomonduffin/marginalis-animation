"""python scenes/s16/fill.py   waits until every even plaster frame from T 19.0 to 26.2 and of the last wide shot is there, then makes the odd ones that are missing from their two neighbours (tween.py), 6 at a time."""
import sys,os,time; sys.path[:0]=['scenes/s16']; import tween,cv2
from multiprocessing import Pool
p=lambda f:f'{tween.D}{f:05d}.png'
def one(f):
    if os.path.exists(p(f)) or not(os.path.exists(p(f-1)) and os.path.exists(p(f+1))): return 0
    q=f'{tween.D}{f:05d}.t.png'; cv2.imwrite(q,tween.tween(tween.rd(f-1),tween.rd(f+1)),[cv2.IMWRITE_PNG_COMPRESSION,2]); os.replace(q,p(f)); open(tween.D+'tween_last.txt','a').write(f'{f}\n'); return 1
if __name__=='__main__':
    E=list(range(456,629,2))+list(range(3021,3078,2)); O=list(range(457,628,2))+list(range(3022,3077,2)); 
    while any(not os.path.exists(p(f)) for f in E): time.sleep(1)
    time.sleep(2); 
    with Pool(6) as P: print(time.strftime('%H:%M:%S'),'filled',sum(P.imap(one,O)),flush=True)
