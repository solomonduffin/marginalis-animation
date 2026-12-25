import sys; sys.path[:0]=['.','scenes/s19','scenes/s01','scenes/t_drolleries']
import numpy as np, math
from kit.puppet import Puppet,mat
from kit.hands import fists
import moves as dm
class F:
    def tex(s,*a,**k): return None
S=F(); P=fists(S,Puppet(S,'assets/cut/fool/motley')); N=Puppet(S,'assets/cut/cast/snail'); by=lambda x: 1022-20*np.sin((x+500)/330.)+.000045*x*x
def tip(root,torso,armL,foreL,rot=-76):
    pose=dict(root=(root,0,0),torso=(torso,0,0),armL=(armL,0,0),foreL=(foreL,0,0)); M=P.solve(0,0,510,pose,True,0,1.,0.,11,0); hx,hy=P.point(M,'hips',390,455); M=P.solve(-505-hx,by(-505.)-2-hy,510,pose,True,0,1.,0.,11,0); q=P.parts['handL']['at']; m=M['foreL']@mat(q[0],q[1],rot,1.02,1.02,400,45); h=M['foreL']@np.array([*q,1]); return (m@np.array([0,45,1.]))[:2],(m@np.array([900,45,1.]))[:2],h[:2]
x=-205.; M=N.solve(x,by(x)+7,208,{},True,0,1,0,1,0)
print('shell pts',[N.point(M,'shell',*q) for q in((330,560),(470,300),(735,190),(790,400),(1010,250),(1250,420),(1370,590),(1330,760),(712,760))])
for a in [(8,0,72,43),(8,5,59,23)]: print(a,tip(*a))
T=np.array([-316.,850.]); best=[]
for to in (4,8,12):
    for A in range(20,90,5):
        for f in range(-20,80,5):
            for r in(-76,-60,-90,-105):
                a,b,h=tip(8,to,A,f,r); d=min(np.hypot(*(a-T)),np.hypot(*(b-T))); best.append((d+.0*abs(r+76),to,A,f,r,a.round(),b.round(),h.round()))
best.sort(key=lambda z:z[0])
for b in best[:14]: print(b)
print('----')
for T,lab in(((-281.,863.),'touch'),((-316.,838.),'near')):
    best=[]
    for ro in (8,4,0):
      for to in (0,-5,-10,-15):
        for A in range(20,100,5):
          for f in range(-20,80,5):
            for r in(-76,):
                a,b,h=tip(ro,to,A,f,r); d=np.hypot(*(a-np.array(T))); best.append((round(float(d),1),ro,to,A,f,r,a.round(),b.round(),h.round()))
    best.sort(key=lambda z:z[0]+abs(z[1]-8)*.5+abs(z[2])*.3); print(lab); [print(b) for b in best[:6]]
