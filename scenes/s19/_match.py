import sys; sys.argv=['x','C:/Users/Solomon/AppData/Local/Temp/claude/s/680452973034/scratchpad/s19c2/dummy.jpg']+['6.5']
exec(open('scenes/s19/_cpu.py').read())
import pull19 as QP, path as PT
def paint(tp,bg):
    P=QP.cam(tp); p=MG.step(tp); a=QP.at(QP.walk(p)); q=PT.project(P,(*a,0.)); z=2666.667*1.079779/2320/q[2]; x,y=MG.tab(a); S.L=[]; m._snail(p,tp); o=bg.astype(np.float32); sh=np.zeros(bg.shape[:2],np.float32)
    for f,M in S.L:
        if not isinstance(f,str): continue
        T=(np.array([[z,0,960+q[0]-x*z],[0,z,540+q[1]-y*z],[0,0,1.]])@M)[:2]; b=cv2.warpAffine(im(f),T,(1920,1080),flags=cv2.INTER_AREA); al=b[...,3:]/255; o=o*(1-al)+b[...,:3]
    return o.clip(0,255).astype(np.uint8)
def bgf(k):
    L=np.load(f'out/frames3d/s19_p/{1000+k:05d}.npz')['rgb'].astype(float)*1.5; return ((1-np.exp(-L*1.55))**(1/2.2)*255)[...,::-1].clip(0,255).astype(np.uint8)
b=bgf(242); c=paint(242/24,b); o=np.vstack([b[780:1080,60:760],c[780:1080,60:760],(b[780:1080,60:760]//2+c[780:1080,60:760]//2)])
cv2.imwrite('C:/Users/Solomon/AppData/Local/Temp/claude/s/680452973034/scratchpad/s19c2/match.jpg',o)
for k in(177,205,228): cv2.imwrite(f'C:/Users/Solomon/AppData/Local/Temp/claude/s/680452973034/scratchpad/s19c2/mk{k}.jpg',paint(k/24,bgf(k)))
