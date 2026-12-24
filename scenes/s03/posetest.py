from kit import *
DUR=2.
def setup(S): S.f=Puppet(S,'assets/cut/fool/motley')
A=lambda dx,dy,a,f,m:dict(armR=(a,dx,dy),foreR=f,m_stick=m)
W=dict(torso=6,head=-4)
POSES=[A(-150,0,75,15,-85),A(-230,20,80,10,-85),A(-230,20,60,45,-100),A(-300,40,90,0,-90),A(-300,30,70,40,-105),A(-380,30,80,20,-95),
 add(A(-300,40,80,15,-88),dict(torso=8,legL=52,shinL=-75,legR=-6,shinR=-8,armL=-35,foreL=-30)),add(A(-300,40,80,15,-88),dict(torso=10,legL=36,shinL=-14,legR=-14,shinR=-12,armL=-35,foreL=-30)),
 add(A(-300,40,80,15,-88),dict(torso=8,legL=20,shinL=-10,legR=-28,shinR=-18,armL=-25,foreL=-20)),add(A(-300,40,80,15,-88),dict(torso=8,legR=52,shinR=-75,legL=-6,shinL=-8,armL=-35,foreL=-30)),
 add(A(-300,40,80,15,-88),dict(torso=-6,head=(0,0,0,-1,1),legR=52,shinR=-75,legL=-6,shinL=-8,armL=-35,foreL=-30)),add(A(-300,40,80,15,-88),dict(torso=-8,head=0,crest=(0,0,0,-1,1),m_head=(0,0,0,-1,1),armL=60,foreL=60))]
def draw(S,t):
    S.shader('vec4 image(vec2 p){return vec4(.35,.45,.45,1.);}')
    for i,q in enumerate(POSES): S.f.draw(-790+(i%6)*316,-20+(i//6)*530,470,t=t,pose=q,face='worry' if i%2 else 'curious',show=('marotte',),mface='worry',flip=True,seed=i)
