"""s15: checks the finished video. python scenes/s15/verify.py out/scenes/s15.mp4 sheet.png"""
import cv2,sys,numpy as np,os
p=sys.argv[1]; c=cv2.VideoCapture(p); n=int(c.get(7)); fps=c.get(5); print(p,n,'frames',fps,'fps',n/fps,'s',int(c.get(3)),'x',int(c.get(4)))
F={}; small=[]
want=[0,12,24,36,48,72,100,140,160,200,232,272,300,344,376,400,424,440,460,479]
for k in range(n):
    ok,a=c.read()
    if not ok: print('cannot read frame',k); break
    small.append(cv2.resize(a,(160,90),interpolation=cv2.INTER_AREA).astype('f4'))
    if k in want: F[k]=a
def disc(a,bright):
    g=a.astype('f4').mean(2); m=(g>bright).astype('u1'); num,lab,st,ce=cv2.connectedComponentsWithStats(m); i=1+st[1:,4].argmax(); x,y,w,h,_=st[i]; s=1920/a.shape[1]; print('   box centre (%.0f,%.0f) half size %.0f x %.0f'%((x+w/2)*s-960,(y+h/2)*s-540,w/2*s,h/2*s))
print('first frame, the moon'); disc(F[0],175); print('last frame, the solid'); disc(F[479],26); a=F[479]; print('   corners',[a[y,x].tolist() for y,x in((20,20),(20,-20),(-20,20),(-20,-20))])
d=np.array([abs(b-a).mean() for a,b in zip(small,small[1:])]); r=[(d[k]/(np.median(d[max(0,k-6):k+7])+.25),(k+1)/fps) for k in range(len(d))]; print('largest single changes',[(round(float(x),1),round(t,2)) for x,t in sorted(r,reverse=True)[:6]]); print('identical neighbours',int((d<.02).sum()))
T=[cv2.putText(cv2.resize(F[k],(640,360),interpolation=cv2.INTER_AREA),'%.2f'%(k/fps),(8,20),0,.55,(255,255,255),1) for k in want]; cv2.imwrite(sys.argv[2],np.vstack([np.hstack(T[i:i+4]) for i in range(0,20,4)]))
