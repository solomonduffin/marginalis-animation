"""the painted world of each people (bake_world.py, bake_world2.py). Everything is paper: it slides in, and at the turning it shows its blank back like everybody else."""
from kit import *
import math
W_='assets/cut/s12/w/'
class World:
    def __init__(s,S,turned,night,back,TURN):
        s.S=S; s.turned=turned; s.night=night; s.back=back; s.TURN=TURN; s.sz={}
        import cv2
        for n in ('band','cloud1','cloud3','cloud4','hills','hillsL','grove','pine2','pine3','green','shore','rockL','rockB','arch','meadow'): S.tex(W_+n+'.png'); s.sz[n]=cv2.imread(W_+n+'.png',-1).shape[:2]
    def piece(s,n,x,y,w,t,p,z,paper='J',flip=False,ink=.60,sh=.35,rot=0,crop=None,anchor=(.5,0),turn=True,k=1.,**fx):
        """one cut-out of scenery: x = middle, y = top, w = width"""
        S=s.S; sx,bk=s.turned(p); tn=s.night(t); h,W=s.sz[n]; u0,v0,u1,v1=crop or (0,0,1,1); tint=fx.pop('tint',(1,1,1)); f=dict(shadow=sh,shadow_off=(4,8),shadow_blur=12,rim=.22); f.update(fx); f['tint']=tuple(a*b*k for a,b in zip(tint,tn))
        if not turn:                                             # a strip that lies on the page cannot turn: its colour goes
            q=round(clamp((p-s.TURN)*8/3,0,1)*3)/3
            if q>0: f.update(flat=.66*q,flatcol=tuple(a*b for a,b in zip(s.back[paper],tn)),sat=lerp(1,.45,q))
            sx=1.
        elif bk: f.update(flat=ink,flatcol=tuple(a*b*(.95+.08*rnd(n,x)) for a,b in zip(s.back[paper],tn)),sat=.35); flip=not flip
        S.sprite(W_+n+'.png',x,y,w=w,anchor=anchor,flip=flip,sx=sx,z=z,rot=rot,crop=(u0,v0,u1,v1),**f)
    # ------------------------------------------------ Japan: hills, gold clouds, the sun half behind one of them, pines
    def japan_far(s,t,p):
        d=min(p,10.25); a=lambda t0,dx: (1-ease_out(prog(p,t0,t0+.75),3))*dx
        s.piece('hills',430,-236,1080,t,p,860,ink=.66,sh=0,rim=0,opacity=.96)
        s.piece('hillsL',-690,-250,560,t,p,840,ink=.66,sh=0,rim=0,opacity=.96)
        s.piece('band',-420+a(5.0,-900),-566,1120,t,p,760,ink=.62); s.piece('band',560+a(5.25,900),-585,1000,t,p,740,flip=True,ink=.62)
        s.piece('cloud1',-1010+a(5.125,-500)-2*d,-420,560,t,p,700,ink=.62)
    def japan_near(s,t,p):
        """in front of the sun"""
        d=min(p,10.25); a=lambda t0,dx: (1-ease_out(prog(p,t0,t0+.75),3))*dx
        s.piece('cloud3',-420-5*d,10,800,t,p,585,ink=.62,tint=(1.05,1.0,.93)); s.piece('cloud4',420-3*d,34,1050,t,p,560,ink=.62,tint=(1.04,.99,.92))
        s.piece('grove',-800,-140,520,t,p,430,ink=.58,sh=.4); s.piece('pine2',-60,-18,236,t,p,400,ink=.58,sh=.4,flip=True)
        s.piece('pine3',890+a(5.5,600),-110,420,t,p,410,ink=.58,sh=.4,flip=True)
    def shore(s,t,p,y,z): s.piece('shore',60-.10*min(p,10.25)*60,y,2200,t,p,z,turn=False,sh=.3,shadow_off=(0,-4),rim=.2,tint=(1.02,.98,.92))
    # ------------------------------------------------ Persia: rocks like coral, blossom, flowers in gold grass
    def persia(s,t,p,z,sink=0.):
        if p<6.5: return
        a=lambda t0,dx: (1-back_out(prog(p,t0,t0+.625),1.1))*dx; g=130*sink
        s.piece('rockL',-838+a(6.75,-560),-206+g,372,t,p,z+60,'P',ink=.56,sh=.5)
        s.piece('rockB',-262+a(7.125,-1000),358+g*.4,520,t,p,z+40,'P',flip=True,ink=.56,sh=.5,crop=(0,.40,1,1)) if 0 else None
        s.piece('rockB',-640+a(6.5,-760),318+g*.4,560,t,p,z+30,'P',ink=.56,sh=.5)
    # ------------------------------------------------ Ethiopia: an arch with birds
    def ethiopia(s,t,p):
        if p<7.25: return
        y=-520-(1-back_out(prog(p,7.25,7.875),1.1))*760; s.piece('arch',690,y,470,t,p,300,'E',ink=.60,sh=.5,rim=.3,tint=(1.12,1.04,.94))
    def meadow(s,t,p,y,z):
        if p<8.: return
        s.piece('meadow',(1-back_out(prog(p,8.,8.625),1.1))*1100+10,y,1100,t,p,z,'M',turn=False,anchor=(0,0),sh=.45,shadow_off=(0,-6),rim=.3)
