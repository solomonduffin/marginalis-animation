"""s18: where every leaf of the Reader is when it goes home (for Blender through bl_reader18.py; numpy only). The picture is the frame of the close shot (camera -330, 20, 1.35). Second 0 = LEAF of great18.py.
 The learned hand has come apart: a row of leaves runs from him down into the black heart of the hole. The front one shows his open hand in its holes; it tips once, like a nod; then the row runs home, the front leaf last."""
import sys; sys.path.insert(0,'scenes/s33')
from rrig import *
H=5.2; N=10; HOME=np.array([1420.,632.]); NOD=.375; RUN=.70; END=1.125
FR=np.array([838.,560.])
sm=lambda u:(lambda q:q*q*(3-2*q))(min(1.,max(0.,u)))
def leaves(t):
    out=[]
    for i in range(N):
        a0=.018*(N-1-i)+.0; e=sm((t-a0)/.26)          # they open one after the other, from the depth to him
        if e<=.02: continue
        r=sm((t-RUN-.030*(N-1-i))/.30)**1.35          # and run home, the last ones first
        s=i/(N-1.); s=s+(1.12-s)*r
        if s>1.06: continue
        q=min(1.,s)**.80; px=FR+(HOME-FR)*q+np.array([0,-95.*math.sin(math.pi*min(1.,s)**.7)]); hp=lerp(470.,26.,min(1.,s)**.62); y=H*F/hp
        nod=0.
        if i==0: v=(t-NOD)/.30; nod=(math.sin(math.pi*min(1.,max(0.,v))))**1.2
        yaw=-16+34*min(1.,s*1.6)+78*(1-e)-58*sm(r*1.6)*(r>0); out.append(dict(c=world(px[0],px[1]+34*nod,y),B=basis(yaw,8+10*s-13*nod,30*nod),k=i%3,a=13,b=13,m=0.,h=H,th=.03,bend=.05+.10*nod))
    return out
def lerp(a,b,u): return a+(b-a)*u
