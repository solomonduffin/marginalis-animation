"""python scenes/s16/half.py a:b ..   half frames (optical flow) between rendered plaster frames, for the parts of the scene where the clock runs slowly; skips blinks. -> out/frames3d/s16/half/NNNNN.png = halfway between N and N+1"""
import sys,os; sys.path[:0]=['scenes/s16']; import tween,tl,cv2
O='out/frames3d/s16/half/'; os.makedirs(O,exist_ok=True); n=0
for q in sys.argv[1:]:
    a,b=map(float,q.split(':'))
    for f in range(int(a*24),int(b*24)+1):
        A,B=(f'{tween.D}{g:05d}.png' for g in(f,f+1))
        if abs(tl.lids((f+1)/24)-tl.lids(f/24))>.02 or not(os.path.exists(A) and os.path.exists(B)): continue
        cv2.imwrite(f'{O}{f:05d}.png',tween.tween(tween.rd(f),tween.rd(f+1)),[cv2.IMWRITE_PNG_COMPRESSION,2]); n+=1
print('half frames',n)
