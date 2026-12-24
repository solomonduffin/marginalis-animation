"""draw the Fool's poses on the CPU, no light and no set: posecheck.py out.png t,t,t [close]"""
import sys,types,math,cv2,numpy as np,importlib.util as U; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s04')
sp=U.spec_from_file_location('sc','scenes/s04/scene.py'); m=U.module_from_spec(sp); sp.loader.exec_module(m)
from kit.puppet import Puppet
C={}
def tx(p):
    if p not in C: a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; a[...,:3]*=a[...,3:]; C[p]=a
    return C[p]
class Fake:
    def __init__(s,w,h,k,cx,cy): s.im=np.zeros((h,w,3),np.float32)+.32; s.k,s.cx,s.cy=k,cx,cy
    def tex(s,*a): return None
    def sprite_m(s,p,M,z=0,**fx):
        a=tx(p.replace('\\','/')); A=np.array([[s.k,0,s.im.shape[1]/2-s.k*s.cx],[0,s.k,s.im.shape[0]/2-s.k*s.cy],[0,0,1.]])@M; sc=abs(np.linalg.det(A[:2,:2]))**.5
        while sc<.5 and min(a.shape[:2])>3: a=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); A=A@np.diag([2,2,1.]); sc*=2
        b=cv2.warpAffine(a,A[:2],(s.im.shape[1],s.im.shape[0]),flags=cv2.INTER_LINEAR); s.im=s.im*(1-b[...,3:])+b[...,:3]
def shot(t,w=380,h=420,k=1.75):
    S=Fake(w,h,k,0,0); S.fool=Puppet(S,m.C+'motley_w'); m.paths(S); f=dict(m.fool_state(t)); x,y,pose,flip=[f.pop(q) for q in('x','y','pose','flip')]; f.setdefault('show',('marotte',)); sq=f.get('squash',1.); S.cx,S.cy=x,(449 if t<5.5 else y)-88; gy=y
    q=m.step(t); o=5.625<=t<m.T0 or 8.5<=q<10.375; f['show']=tuple(f['show'])+(('openL',) if o else ('openS',) if 10.375<=q<18.125 else ()); pose=dict(pose,foreLo=pose.get('foreL',0))
    if f.pop('flat',False): pose=m.flatpose(pose); f['show']=tuple(f['show'])+('flat',); y=y+1-(max(v[1] for g in m.soles(S,pose,flip,x,y,sq) for v in g)-y); cv2.line(S.im,(0,int(h/2+k*(gy-S.cy))),(w,int(h/2+k*(gy-S.cy))),(.1,.1,.1),1)
    S.fool.draw(x,y,m.FH,t=t,pose=pose,flip=flip,seed=4,**f); o=np.ascontiguousarray((S.im.clip(0,1)*255).astype(np.uint8)); cv2.putText(o,f'{t:.3f} x{x:.0f}',(4,14),0,.45,(255,255,255),1,cv2.LINE_AA); return o
if __name__=='__main__':
    ts=[float(v) for v in sys.argv[2].split(',')]; c=6; R=[shot(t) for t in ts]
    while len(R)%c: R.append(R[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]))
