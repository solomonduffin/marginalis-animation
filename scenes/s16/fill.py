"""python scenes/s16/fill.py   waits until farm3.py is done, then makes the odd plaster frames that are missing (nw 427-455, hi T 19.0 to 26.2 and the last wide shot) from their two neighbours (tween.py), 6 at a time, first frames first."""
import sys,os,time; sys.path[:0]=['scenes/s16']; import tween,cv2,numpy as np
from multiprocessing import Pool
R='out/frames3d/s16/'; p=lambda d,f:f'{R}{d}/{f:05d}.png'
def rd(d,f): i=cv2.imread(p(d,f),cv2.IMREAD_UNCHANGED).astype('f4'); al=i[...,3:]/255.; return np.concatenate([i[...,:3]*al,i[...,3:]],-1)
def one(a):
    d,f=a
    if os.path.exists(p(d,f)) or not(os.path.exists(p(d,f-1)) and os.path.exists(p(d,f+1))): return 0
    q=f'{R}{d}/{f:05d}.t.png'; cv2.imwrite(q,tween.tween(rd(d,f-1),rd(d,f+1)),[cv2.IMWRITE_PNG_COMPRESSION,2]); os.replace(q,p(d,f)); open(R+'tween_last.txt','a').write(f'{d} {f}\n'); return 1
if __name__=='__main__':
    O=[('nw',f) for f in range(428,455,2)]+[('hi',f) for f in list(range(457,628,2))+list(range(3022,3077,2))]
    while 'FARM DONE' not in open(R+'farm3.log').read(): time.sleep(.3)
    with Pool(6) as P: print(time.strftime('%H:%M:%S'),'filled',sum(P.imap(one,O)),flush=True)
    print('missing',[f for f in range(456,629) if not os.path.exists(p('hi',f))],[f for f in range(3021,3078) if not os.path.exists(p('hi',f))],[f for f in range(427,456) if not os.path.exists(p('nw',f))])
