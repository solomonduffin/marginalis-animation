"""try-outs for single poses (not part of the film)"""
import sys; sys.path.insert(0,'scenes/s25')
from base import *
DUR=9.
def setup(S): setup_base(S)
def draw(S,t):
    S.shader('vec4 image(vec2 p){return vec4(.45,.35,.5,1.);}',{}); n=int(t); p=step(t)
    if n==0:
        for i,(a,f,b,g) in enumerate([(-150,-90,-150,90),(-150,90,-150,-90),(-130,-110,-130,110),(-130,110,-130,-110),(-160,60,-160,-120),(-110,-120,-110,-120)]): S.V_['vil_green'].draw(-800+320*i,300,560,t=t,pose=dict(armL=a,foreL=f,armR=b,foreR=g),face='shock',seed=1)
    if n==1:
        for i,(w,q) in enumerate([('vil_orange',dict(armR=-42)),('vil_orange',dict(armR=-80)),('vil_yellow',dict(V='up')),('vil_yellow',dict(armL=-150,foreL=-60,armR=-150,foreR=-60)),('vil_yellow',dict(armL=-150,foreL=60,armR=-150,foreR=60)),('vil_rosegown',dict(armR=-80,armL=-90,foreL=-90))]): P=S.V_[w]; q=P.rig['up'] if 'V' in q else q; P.draw(-800+320*i,300,560,t=t,pose=q,face='scared' if i%2 else 'shock',seed=1)
    if n==2:
        for i,a in enumerate((-10,15,40,65,90)):
            P=S.stocking; x=-700+380*i; ln=(-10,0,6,12,12)[i]; q=dict(arms=a,legL=14,legR=-12); P.draw(x,400,520,t=t,pose=q,face='effort',seed=1,rot=ln); M=P.solve(x,400,520,q,False,ln,1.,1.,1,p); h=P.point(M,'arms',95,85); S.points([h],[(16,16)],(1,1,0,1)); print(a,ln,round(h[0]-x),round(h[1]-400))
    if n==3:
        P=S.fool
        for i,sw in enumerate(({},{'eyes':'left'},{'eyes':'right'},{'eyes':'wide'},{'eyes':'down'})): P.draw(-760+380*i,1350,1500,t=t,pose={},face='shock',swap=sw,flip=True,show=('robe','crown','openL','openR'),seed=2)
    if n==4: S.sprite('assets/cut/s02/house.png',-500,400,h=640); S.sprite('assets/cut/s06/house.png',200,400,h=640); S.sprite('assets/cut/s06/cottage.png',700,400,w=500)
