"""draws the Fool's poses of this scene on the CPU, no light and no set: posecheck.py out.png n,n,n [cols]"""
import sys,cv2,numpy as np,importlib.util as U; sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s03')
sp=U.spec_from_file_location('sc','scenes/s03/scene.py'); m=U.module_from_spec(sp); sp.loader.exec_module(m)
from kit.puppet import Puppet
from kit.motion import add,dangle
C={}
def tx(p):
    if p not in C: a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; a[...,:3]*=a[...,3:]; C[p]=a
    return C[p]
class Fake:
    def __init__(s,w,h,k,cx,cy): s.im=np.zeros((h,w,3),np.float32)+np.array([.46,.50,.33],np.float32); s.k,s.cx,s.cy=k,cx,cy
    def tex(s,*a): return None
    def sprite_m(s,p,M,z=0,**fx):
        a=tx(p.replace('\\','/')); A=np.array([[s.k,0,s.im.shape[1]/2-s.k*s.cx],[0,s.k,s.im.shape[0]/2-s.k*s.cy],[0,0,1.]])@M; sc=abs(np.linalg.det(A[:2,:2]))**.5
        while sc<.5 and min(a.shape[:2])>5: a=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); A=A@np.diag([2,2,1.]); sc*=2
        b=cv2.warpAffine(a,A[:2],(s.im.shape[1],s.im.shape[0]),flags=cv2.INTER_LINEAR); s.im=s.im*(1-b[...,3:])+b[...,:3]
def shot(film,path,n,w=390,h=470,k=1.0):
    q,f,sw,mf,st=film[n]; x,dy=path[n][:2]; x=m.STAND+(x-m.STAND)*(n<m.GO)*(abs(x-m.STAND)<90); S=Fake(w,h,k,m.STAND,m.YG-190); P=m.pins(S,Puppet(S,'assets/cut/fool/motley')); cv2.line(S.im,(0,int(h/2+k*190)),(w,int(h/2+k*190)),(.15,.2,.2),1)
    P.draw(x,m.YG+dy,m.H0,t=n/8,pose=add(q,{a:b*.6 for a,b in dangle(n/8).items() if a!='crest'}),face=f,swap=sw,show=('marotte','openL'),hide=m.GONE,mface=mf,flip=not m.turned(n),seed=3); o=np.ascontiguousarray((S.im.clip(0,1)*255).astype(np.uint8)); cv2.putText(o,f'{n} {n/8:.3f}s x{x:.0f} {f}/{mf}',(4,14),0,.42,(255,255,255),1,cv2.LINE_AA); return o
if __name__=='__main__':
    ns=[int(v) for v in sys.argv[2].split(',')]; c=int(sys.argv[3]) if len(sys.argv)>3 else 5; F=m.film(); fk=Fake(10,10,1,0,0); path=m.lock(m.newparts(fk,Puppet(fk,'assets/cut/fool/motley')),F); path[:,0]+=m.STAND-path[44,0]; R=[shot(F,path,n) for n in ns]
    while len(R)%c: R.append(R[0]*0)
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(R[i:i+c]) for i in range(0,len(R),c)]))
