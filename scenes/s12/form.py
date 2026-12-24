"""The Universal Form, assembled from vishvarupa_mia (form.json, cut_form.py). All coordinates are pixels of the scan; the figure's own axis is x=3160."""
import json,math,os
from kit import *
import numpy as np
D='assets/cut/s12/form/'; AX=3160.
class Form:
    def __init__(s,S):
        s.S=S; m=json.load(open(D+'form.json')); s.K=m['K']; s.P=m['parts']; s.im={k:D+k+'.png' for k in s.P}
        s.im.update({k:D+k+'2.png' for k in('body','breast','hair') if os.path.exists(D+k+'2.png')}); s.kb=m.get('kb',.8); [S.tex(v) for v in s.im.values()]; S.tex(D+'w_H.png'); [S.tex(D+'x_'+w[0]+'.png') for sd in 'LR' for w in s.WHEEL[sd] if w[0]!='H']; S.tex(D+'w_R0.png')
        s.arms={'L':[f'L{i}' for i in range(12)],'R':[f'R{i}' for i in range(14)]}; s.ang={}
        for sd in 'LR':
            for a in s.arms[sd]: b=s.P[a]['box']; p=s.P[a]['pivot']; c=((b[0]+b[2])/2,(b[1]+b[3])/2); s.ang[a]=math.degrees(math.atan2(c[1]-p[1],c[0]-p[0]))
        # resting angle of each arm = towards its hand
        H=dict(L0=(1700,2520),L1=(1510,2700),L2=(1370,2830),L3=(1260,3010),L4=(1190,3230),L5=(1190,3460),L6=(1140,3690),L7=(1200,3930),L8=(1330,4110),L9=(1440,4320),L10=(1590,4460),L11=(1940,4560),R0=(4410,2400),R1=(4580,2430),R2=(4680,2680),R3=(4760,2830),R4=(4840,2950),R5=(4910,3150),R6=(4920,3330),R7=(4930,3530),R8=(4940,3700),R9=(4930,3880),R10=(4850,4070),R11=(4800,4230),R12=(4600,4420),R13=(4380,4490))
        s.hand=H
        for a,h in H.items(): p=s.P[a]['pivot']; s.ang[a]=math.degrees(math.atan2(h[1]-p[1],h[0]-p[0]))
    def part(s,n,x,y,k,dx=0,dy=0,rot=0,piv=None,mir=False,**fx):
        """draw scan part n: the scan point (AX,0) lies at stage (x,y), k = stage units per scan pixel; dx,dy scan pixels; rot degrees about piv (scan pixels)"""
        b=s.P[n]['box']; c=math.cos(math.radians(rot)); q=math.sin(math.radians(rot)); e=k/(s.kb if n in('hair','breast') else s.K); px,py=piv or (AX,0); f=-1 if mir else 1
        # texture pixel u -> scan: b+u/K ; about pivot ; to stage
        ox,oy=b[0]-px,b[1]-py; M=np.array([[f*c*e,-f*q*e,x+f*k*(c*ox-q*oy+px+dx-AX)],[q*e,c*e,y+k*(q*ox+c*oy+py+dy)],[0,0,1.]]); s.S.sprite_m(s.im[n],M,**fx)
    # ------------------------------------------------------------ the whole figure
    # k: stage units per scan pixel; (x,y): where the scan point (AX,YH) sits, YH = the heart
    YH=3000.
    CL=dict(L=(2150.,3400.),R=(4215.,3420.))
    @staticmethod
    def _soft(v,lim,w):
        """v rises, stops softly at lim"""
        d=lim-v
        return v if d>=w else (lim if d<=-w else lim-(d+w)**2/(4*w))
    def fan(s,sd,rank,o,x,y,k,t,fx):
        """one rank of one side. o 0 (all arms down, hidden) .. 1 (open)"""
        if o<=0: return
        P=s.P; names=s.arms[sd]; C=s.CL[sd]; sg=-1 if sd=='L' else 1
        if rank==0: spec=[(a,None,1.,0.) for a in names]
        else:
            n,f,a0,a1,r0,sh=s.RANK[rank-1]; spec=[]; nm=[a for a in names if a not in('R1','L10','R0' if rank%2 else 'x')]
            for i in range(n): spec.append((nm[(i*5+sh)%len(nm)],lerp(a0,a1,i/(n-1)),f,r0))
        # elevation above straight down, 0..180: 90 = out to the side, 160 = nearly up
        def el(a): return (s.ang[a]-90)%360 if sd=='L' else (90-s.ang[a])%360
        top=max((el(a) if e is None else e) for a,e,_,_ in spec)
        th=(top+16)*o-8
        order=range(len(spec)-1,-1,-1) if rank==0 else range(len(spec)-1,-1,-1)
        for i in order:
            a,e,f,r0=spec[i]; E=el(a); tg=E if e is None else e; v=max(-6.,s._soft(th,tg,9.)); v+=.55*math.sin(t*.8-tg*.045+rank)*smooth(prog(o,.8,1.)) # slow breath, a wave that climbs the fan
            ph=math.radians(v); d=(-math.sin(ph)*(1 if sd=='L' else -1),math.cos(ph)); p=P[a]['pivot']
            rot=(v-E)*(1 if sd=='L' else -1)
            if tg>12 and v<44: # while it hangs folded behind the body its shoulder would stick out: it appears as it swings
                op=smooth(prog(v,8.,min(44.,max(20.,tg-6.))))
                if op<=0: continue
                fx_=dict(fx,opacity=op)
            else: fx_=fx
            if rank==0: tuck=1-smooth(prog(v,34.,88.)); s.part(a,x,y-s.YH*k,k,dx=-sg*330*tuck,dy=130*tuck,rot=rot,piv=p,**fx_) # while the arm is low its shoulder stays behind the breast
            else:
                hi=smooth(prog(v,112.,162.)); r0=r0*lerp(1.,.40 if rank==1 else .66,hi)*lerp(.30,1.,smooth(prog(v,30.,84.))); f=f*lerp(1.,1.20,hi) # the steep arms are rooted lower, behind their neighbours
                q=(C[0]+d[0]*r0,C[1]+d[1]*r0); s.part_at(a,x+(q[0]-AX)*k,y+(q[1]-s.YH)*k,k*f,rot,p,**fx_)
    RANK=[(20,1.16,166.,30.,560.,3),(28,1.34,166.,38.,1230.,7)]
    def part_at(s,n,X,Y,k,rot,p,**fx):
        """scan point p of part n lands on stage point (X,Y)"""
        b=s.P[n]['box']; c=math.cos(math.radians(rot)); q=math.sin(math.radians(rot)); e=k/s.K; ox,oy=b[0]-p[0],b[1]-p[1]; s.S.sprite_m(D+n+'_f.png',np.array([[c*e,-q*e,X+k*(c*ox-q*oy)],[q*e,c*e,Y+k*(q*ox+c*oy)],[0,0,1.]]),**fx)
    # ------------------------------------------------------------ the wheel: ten arms a side, twenty different drawings, all rooted behind the shoulder
    # (name, mirrored, elevation above the horizon, reach of the hand in scan pixels from the centre); 'H' is the open hand
    CX,CY=411.,3150.
    WHEEL=dict(L=[('L1',0,55.,1790),('H',1,48.5,1560),('L2',0,42.,1800),('L3',0,35.5,1500),('L5',0,29.,1800),('L8',0,22.5,1500),('L7',0,16.,1800),('L6',0,9.5,1500),('R11',1,3.,1800)],
               R=[('R2',0,55.,1790),('H',0,48.5,1560),('R4',0,42.,1800),('R5',0,35.5,1500),('R3',0,29.,1800),('R6',0,22.5,1500),('R7',0,16.,1800),('R10',0,9.5,1500),('R8',0,3.,1830)])
    def arm_at(s,n,X,Y,k,rot,mir,img=None,p=None,**fx):
        """the shoulder point of arm n lands on stage point (X,Y), turned by rot"""
        P=s.P[n]; b=P['box']; p=p or P['pivot']; c=math.cos(math.radians(rot)); q=math.sin(math.radians(rot)); f=-1. if mir else 1.; e=k/s.K; pad=0. if img else 340./s.K; ox,oy=f*(b[0]-pad-p[0]),b[1]-pad-p[1]; s.S.sprite_m(D+(img or 'x_'+n)+'.png',np.array([[f*c*e,-q*e,X+k*(c*ox-q*oy)],[f*q*e,c*e,Y+k*(q*ox+c*oy)],[0,0,1.]]),**fx)
    def wheel(s,x,y,k,t,T0,gap,dur,fx,fx2=None):
        """pair by pair from the bottom up, each a little too far and back, then quite still"""
        for sd,sg in (('L',-1),('R',1)):
            W=s.WHEEL[sd]; cx,cy=x+sg*s.CX*k,y+(s.CY-s.YH)*k; n=len(W)
            for i in sorted(range(n),key=lambda i:(-W[i][3]>-1600,-i)):       # the far reaching ones lie behind the near ones
                a,mir,e,rh=W[i]; w=prog(t,T0+(n-1-i)*gap,T0+(n-1-i)*gap+dur)
                if w<=0: continue
                u=back_out(w,1.25)
                if a=='H':
                    E=math.radians(e-24*(1-u)+.30*math.sin(t*.9-i*.5)*smooth(prog(w,.9,1.))); s.long_hand(cx,cy,sg,E,(rh-330-1500*(1-u))*k,k*1.22,**fx); continue
                p=s.P[a]['pivot']; h=s.hand[a]; vx,vy=(h[0]-p[0])*(-1 if mir else 1),h[1]-p[1]; ln=math.hypot(vx,vy); f=min(1.32,max(1.12,(rh-560)/ln)); E=math.radians(e-24*(1-u)+.30*math.sin(t*.9-i*.5)*smooth(prog(w,.9,1.))); dx,dy=sg*math.cos(E),-math.sin(E)
                rot=math.degrees(math.atan2(dy,dx)-math.atan2(vy,vx)); r=(rh-ln*f)-1500*(1-u); s.arm_at(a,cx+dx*r*k,cy+dy*r*k,k*f,rot,mir,**{**fx,**((fx2 or {}) if rh>1600 else {})})
    def long_hand(s,cx,cy,sg,E,r,k,**fx):
        """the open hand on a long arm: the wrist, at (150,300) of the picture, lies at r from the centre"""
        e=k/s.K; X,Y=cx+sg*math.cos(E)*r,cy-math.sin(E)*r; th=math.atan2(sg*math.cos(E),math.sin(E)); c,q=math.cos(th),math.sin(th); f=float(-sg)
        s.S.sprite_m(D+'w_H.png',np.array([[f*c*e,-q*e,X-(f*c*e*150-q*e*300)],[f*q*e,c*e,Y-(f*q*e*150+c*e*300)],[0,0,1.]]),**fx)
    def halo(s,x,y,k,t,T0,gap,dur,fx,cols):
        """behind the wheel: a quiet ring of open hands on long arms, darker, only a rhythm"""
        for sg in (-1,1):
            cx,cy=x+sg*s.CX*k,y+(s.CY-s.YH)*k
            for i in range(9):
                w=prog(t,T0+i*gap,T0+i*gap+dur)
                if w<=0: continue
                u=back_out(w,1.1); s.long_hand(cx,cy,sg,math.radians(6.2+6.5*i-20*(1-u)),(2060-1300*(1-u))*k,k,**{**fx,'tint':cols[(i*2+(sg>0))%len(cols)]})
    def rows(s):
        if not hasattr(s,'_rows'):
            s._rows=[]
            for r in range(4):
                L=sorted([n for n in s.P if n.startswith(f'h{r}L')],key=lambda n:int(n[3:])); Rr=sorted([n for n in s.P if n.startswith(f'h{r}R')],key=lambda n:int(n[3:])); s._rows.append((L,Rr,f'h{r}C'))
        return s._rows
    def heads(s,x,y,k,u,fx):
        """u(r) 0..1 for each tier (0 = top): the side faces glide out from behind the one that looks at us"""
        Y=y-s.YH*k
        for r in (3,2,1,0):
            L,Rr,C=s.rows()[r]; far=1010.; g=u(r)*(far+60)
            for side,sg in ((L,-1),(Rr,1)):
                for n in reversed(side):
                    b=s.P[n]['box']; home=abs((b[0]+b[2])/2-3155); d=s._soft(max(g,0.),home,70.)-home # hidden behind the centre face while d=-home
                    if g<30: continue
                    s.part(n,x,Y,k,dx=sg*d,**fx)
            s.part(C,x,Y,k,**fx)
        g=u(0)*1070.
        for j in sorted(range(13),key=lambda j:-abs(j-6)):
            n=f'c{j}'; b=s.P[n]['box']; home=(b[0]+b[2])/2-3180; d=s._soft(g+150,abs(home),70.)-abs(home); s.part(n,x,Y,k,dx=(1 if home>0 else -1)*min(0,d),**fx)
    def body(s,x,y,k,**fx): s.part('body',x,y-s.YH*k,k,**fx)
