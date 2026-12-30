import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import json, numpy as np, skia, math, valley, zonec, dog as dg, act2
DUR=26.625; HOLD=.5; REST0=4.; C='assets/cut/s02/'; K='assets/cut/cast/'; O4=C+'cast4/'
INKED=dict(far='far_ink.png',castle='castle_ink.png',patmos='patmos_ink.png',cliff='cliff_ink.png',july='hill_ink.png')      # the same planes, drawn over with fine ink
def setup(S):
    S.V=valley.load(S); S.V['near_tree']=S.V['near_grass']; S.V['field']=S.tex('assets/plates/s02/field3.png'); S.V['clump_b']=S.tex('assets/plates/s02/clump_b3.png'); S.V['patmos']=S.tex('assets/plates/s02/patmos3.png'); S.perch=(2000,0); zonec.setup(S)
    for n,d in dict(plough0=K+'ploughman_rig',horse0=K+'ploughhorse_rig',sower0=C+'sower_rig',plough=O4+'ploughman',horse=O4+'ploughhorse',painter=O4+'painter',poet=C+'cast6/poet',sower=O4+'sower').items(): setattr(S,n,Puppet(S,d))
    S.b1=Puppet(S,C+'cast6/builder1'); S.tex(C+'bfly_red.png')      # the man in red with the painted head (bake_c2.py)
    for n,f in INKED.items(): S.V[n+'_soft']=S.V[n]; S.V[n+'_ink']=S.tex('assets/plates/s02/'+f)
def ground(S,x,y,w,h=22,k=.40,z=0):
    """contact shadow: a wide soft one and a small dark one"""
    S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
sin=math.sin
def back(t):
    """0 at frame 0 (scene 01 hands over that picture), 1 from 1.1 s"""
    return ramp(t,.04,1.1)
def slow(t):
    """the same cloud for the plough team, the sower, the hedge and the far castle: it takes three seconds to come"""
    return ramp(t,.1,3.2)
def old(t): return .85*ramp(step(t),.0,1.)      # the aged paper edge, on single sprites too; not in the first pose, which is the picture scene 01 ends on
def dim(S,t,a=.13,d=.20,f=.05,col=(.40,.37,.36)):
    """fx that knock a figure back in tone and colour"""
    k=slow(t); return dict(tint=(1-a*k,1-a*k,1-(a-.03)*k),sat=1-d*k,flat=f*k,flatcol=col,edge=.85)
def rig(S,n,t): return getattr(S,n)
def rdraw(S,n,t,*a,**k):
    getattr(S,n).draw(*a,t=t,**k)
# ---- zone A ----
HOOF=dict(foreN=(282,562),foreF=(107,382),hindN=(98,469),hindF=(271,330))
GO=70.      # ground covered per second; one full step of the horse covers 140
def horse_pose(p,rate=GO/140.):
    a=p*rate*2*math.pi; s,c=sin(a),math.cos(a); return dict(foreN=13*s,foreF=-17*s-3,hindN=-13*s,hindF=15*s,head=2.4*sin(2*a+.6)+3.5*max(0,s),torso=1.4*sin(2*a),tail=9*sin(a*.8+1))
def plant(S,x,y,h,p,t,seed,tilt=-4.):
    """keep a fore and a hind hoof on the soil: drop the body onto the near fore hoof, then reach down with the hind legs"""
    po=horse_pose(p); po['root']=(tilt,0,0); H=rig(S,'horse',t); s=h/H.h; M=H.solve(x,y,h,po,t=t,seed=seed); f={k:H.point(M,k,*v) for k,v in HOOF.items()}; dy=y-f['foreN'][1]; po['root']=(tilt,0,dy)
    for k,mx in (('hindN',1.30),('hindF',1.16)): L=(HOOF[k][1]-60)*s; po[k]=(po[k],0,0,1,min(mx,max(1.,1+(y+(0 if k=='hindN' else -10)-f[k][1]-dy)/L)))
    M=H.solve(x,y,h,po,t=t,seed=seed); return po,M,{k:H.point(M,k,*v) for k,v in HOOF.items()}
def team(S,t):
    p=step(t); k=.375; z=140; FX=dim(S,t); HX_=dim(S,t,.10,.22,.04); x=-700+GO*p; y=330+2*sin(p*1.1); Z0=-1500
    share=x+37+640*k; xs=np.linspace(Z0,share-120,40); u=(xs-Z0)/1500*.75; yy=np.stack([np.full(40,y-34.),np.full(40,y+48.)]); pts=np.stack([np.stack([xs,xs]),yy],-1); uv=np.stack([np.stack([u,u]),np.stack([np.zeros(40),np.ones(40)])],-1)
    S.mesh('assets/plates/s02/furrow.png',pts,uv=uv,z=z)
    xs=share-120+np.linspace(0,140,15); w=np.maximum(.04,1-(np.linspace(0,1,15))**2.); v=np.linspace(0,1,5)      # one fine mesh narrowing to a point under the share
    S.mesh('assets/plates/s02/furrow.png',np.stack([np.tile(xs,(5,1)),y+7+(v[:,None]*82-41)*w[None]],-1),uv=np.stack([np.tile((xs-Z0)/1500*.75,(5,1)),np.tile(v[:,None],(1,15))],-1),z=z)
    ground(S,x+6,y+2,150,z=z); ground(S,x+290,y+8,470,24,z=z); hx=x+868
    bob=1.6*sin(p*9.1)+1.2*sin(p*5.3); px,py=x+37,y+11+bob; hy,hh=y+4,1386*.29; hp,M,hf=plant(S,hx,hy,hh,p,t,2); a=rig(S,'horse',t).point(M,'torso',30,418); b=(px+1322*k,py-(649-368)*k)
    for q in hf.values(): up=max(0,hy-q[1]); ground(S,q[0]-6,hy+3,max(30,74-up),13,.52*max(.12,1-up/46),z)
    ground(S,hx-110,hy+6,330,16,.16,z); cx=(a[0]+b[0])/2
    def rope(c):
        for off,wd,co in((0,8.5,0xFF1E1614),(0,2.2,0xFFC79A3A)):
            q=skia.Path(); q.moveTo(b[0]-cx,b[1]+off); q.quadTo(0,(a[1]+b[1])/2+7+bob+off,a[0]-cx,a[1]+off); c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color=co,StrokeCap=skia.Paint.kButt_Cap,PathEffect=skia.DashPathEffect.Make([5,9],0) if wd<3 else None))
        if p<.125: c.drawCircle(b[0]-cx,b[1],7,skia.Paint(AntiAlias=True,Color=0xFF1E1614)); c.drawCircle(b[0]-cx,b[1],3,skia.Paint(AntiAlias=True,Color=0xFFC79A3A)); return
        for wd,co in((6.,0xFF1E1614),(1.3,0xFF9C7830)):      # three turns round the post
            for j in(-1,0,1): c.drawLine(b[0]-cx-24+2*j,b[1]-4+j*6.5,b[0]-cx+2+j,b[1]+2+j*6.5,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color=co,StrokeCap=skia.Paint.kRound_Cap))
    rdraw(S,'horse',t,hx,hy,hh,pose=hp,seed=2,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7),**HX_)
    PY=py+10; S.sprite(C+'v2/plough.png',px,PY,scale=k,anchor=(0,1),rot=.5*sin(p*7),z=z,shadow=.40,shadow_blur=9,shadow_off=(5,7),**FX); py=PY
    q0=math.radians(.5*sin(p*7)); at=lambda u,v:(px+k*(u*math.cos(q0)-(v-649)*math.sin(q0)),py+k*(u*math.sin(q0)+(v-649)*math.cos(q0)))
    S.sprite(C+'v2/wheel.png',*at(862,410),scale=k,rot=math.degrees(GO*p/(210*k)),z=z,**FX); S.sprite('assets/plates/s02/wheel_hub.png',*at(840,410),scale=k,rot=.5*sin(p*7),z=z,shadow=.3,shadow_blur=4,shadow_off=(1,2),**FX)
    S.draw2d(rope,x=cx,y=0,w=400,h=1080,z=z)
    for i in range(2): S.sprite(P2+'earthbank.png',share-34-i*640,y-6,scale=.44,sy=.62,anchor=(1,1),flip=bool(i),tint=(.84,.80,.78),z=z)
    L=1500*.42; X=share-26                      # the sole and the share are IN the earth: a bank of clods lies over them, a curl rolls off the blade, the wheel presses its own small heap
    S.sprite(P2+'earthbank.png',X,y+36,scale=.42,anchor=(1,1),z=z); S.sprite(P2+'earthbank.png',X-L+40,y+40,scale=.42,anchor=(1,1),z=z,flip=True)
    S.sprite(P2+f'curl{int(p*8)%3}.png',share+8,y+38,scale=.44,anchor=(.62,1),z=z,shadow=.3,shadow_blur=5,shadow_off=(2,3)); S.sprite(P2+'earthbank.png',px+862*k,y+31,scale=.30,anchor=(.5,1),crop=(.1,.25,.32,1.),z=z)
    r=np.random.RandomState(9); n=22; f=((p*1.5+r.rand(n))%1); q=np.stack([share-6-f*r.uniform(10,70,n),y-14-np.sin(f*np.pi)*r.uniform(6,30,n)],1); S.points(q,np.stack([r.uniform(4,10,n),r.uniform(3,7,n)],1),(.33,.19,.10,.95),rot=f*300,z=z)
    rdraw(S,'plough',t,x,y,834*k,pose=add(dict(walk(p,GO/128.,.62,3),armL=0,armR=0),dict(torso=4+1.8*sin(p*5.65),head=2.5*sin(p*2.8))),seed=1,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7),**FX)
def sower(S,t):
    p=step(t); z=520; x=-452+19*p; y=152; u=(p*.62)%1; sw=sin(u*2*math.pi); ground(S,x,y+1,92,12,z=z); po=dict(walk(p,.8,.7,2),armL=13*sw,armR=0,head=3*sin(p*2),torso=2.5*sw); W=rig(S,'sower',t); M=W.solve(x,y,196,po,t=t,seed=5); hx,hy=W.point(M,'armL',26,196)
    rdraw(S,'sower',t,x,y,196,pose=po,seed=5,z=z,shadow=.35,shadow_blur=6,shadow_off=(3,4),**dim(S,t,.12,.22,.08)); r=np.random.RandomState(3); q=[]
    for i in range(34):                      # a fan of grain opens from the hand at the end of each swing
        f=((p*.62+.72)%1)*1.6-r.uniform(0,.22)
        if 0<f<.55: q.append([hx-r.uniform(30,190)*f,hy+r.uniform(-50,30)*f+430*f*f])
    if q: q=np.array(q); q=q[q[:,1]<y+22]
    kb=1-.45*back(t)
    if len(q): S.points(q,3.6,(.98*kb,.86*kb,.50*kb,1.),z=z)
def mid_acts(S,t): sower(S,t)
def farm(S,t):
    """a small crisp farm on the far bank, behind the Fool's close look: barn, trees, a wattle fence, a flock and its shepherd. Nothing here is drawn larger than its own pixels."""
    if S.cam[0]<2350: return
    z=960; p=step(t); q=dict(z=z,anchor=(.5,1),shadow=.22,shadow_blur=6,shadow_off=(3,3))
    for n,x,y,k,f,ti in(('clump_a',2060,104,.17,1,.92),('clump_b',2800,112,.20,0,.94),('clump_a',2660,106,.145,0,1.)): S.sprite(P2+n+'.png',x,y,scale=k,flip=bool(f),tint=(ti,ti,ti*.95),flat=.06,flatcol=valley.HAZE,**q)
    S.sprite(C+'barn_may.png',2235,104,scale=.40,sat=1.25,tint=(1.10,1.02,.90),**q); S.sprite(C+'tree_round.png',2345,104,scale=.26,**q); S.sprite(C+'tree_round.png',2135,106,scale=.20,flip=True,**q)
    S.sprite(C+'moathouse.png',2735,102,scale=.24,sat=1.2,tint=(1.08,1.02,.94),flat=.05,flatcol=valley.HAZE,**q); S.sprite(C+'tree_may_r.png',2585,104,scale=.115,**q)
def far(S,t): farm(S,t); haze(S,t)
def bankside(S,t):
    """on the near side of the water, small: a few sheep on the bank"""
    if S.cam[0]<2350: return
    p=step(t); z=890; S.sprite(C+'shepherd.png',2530,126,h=52,z=z,anchor=(.5,1),rot=1.2*sin(p*.9),shadow=.3,shadow_blur=4,shadow_off=(2,2),flat=.10,flatcol=valley.HAZE); q=dict(z=z,anchor=(.5,1),shadow=.3,shadow_blur=4,shadow_off=(2,2));
    for i,(n,x,y,h,f) in enumerate((('sheep1',2430,122,22,0),('sheep3',2462,120,22,1),('sheep2',2490,124,24,0),('lamb1',2448,126,14,1),('sheep2',2652,121,20,1),('lamb2',2696,124,12,0))): S.sprite(C+'v2/'+n+'.png',x+4*int(p*.5+i*.37),y,h=h,rot=2.*sin(p*1.7+i),flip=bool(f),**q)
def haze(S,t):
    """a warm veil of light over the middle distance"""
    k=1600/3600.; S.sprite(P2+'haze.png',S.cam[0]*k,-70,scale=1.,sx=2600/8.,sy=.60,z=2000,opacity=.34)
# ---- zone B ----
def river_acts(S,t,dx=0.):
    p=step(t); sk=slow(t); x=1185 if p<.125 else dx+keys(t,[(0,1690),(3.4,1640),(6.,1330),(12,1240)]); S.sprite('assets/plates/s02/boat.png',x,214+2.2*sin(p*1.4),scale=.30,anchor=(.5,1),rot=.7*sin(p*1.1),z=430,shadow=.35,shadow_blur=8,shadow_off=(2,8),sat=1-.14*sk,tint=(1-.08*sk,1-.08*sk,1-.06*sk))
    for i,(n,x0,y,s,v,fl) in enumerate((('swan1',760,236,.50,-9,0),('swan2',842,226,.44,5,1))): S.sprite(C+'v2/'+n+'.png',x0+v*p,y+1.2*sin(p*2+i),scale=s*(1 if i==0 else .92),sy=1 if i==0 else .94,flip=bool(fl),anchor=(.5,1),z=400,shadow=.25,shadow_blur=5,shadow_off=(0,5),tint=(1-.34*sk,1-.29*sk,1-.20*sk))
def river(S,t):
    """the boat has its own place now: it comes down the river from the right in the first seconds and lies open on the water between the horse and the painter, no reeds before it; behind the poet the water is empty"""
    bankside(S,t); p=step(t); sk=slow(t)
    swan=lambda i,n,x0,y,s,v,fl: S.sprite(C+'v2/'+n+'.png',x0+v*min(p,4.),y+1.2*sin(p*2+i),scale=s*(1 if i==0 else .92),sy=1 if i==0 else .94,flip=bool(fl),anchor=(.5,1),z=400,shadow=.25,shadow_blur=5,shadow_off=(0,5),tint=(1-.34*sk,1-.29*sk,1-.20*sk))
    swan(1,'swan2',842,226,.44,-9,1)                      # one swan stays where it is, and the boat goes by in front of it; the other makes room
    x=1185 if p<.125 else keys(t,[(0,1500),(2.6,BOATX+40),(4.4,BOATX-10),(12,BOATX-60)]); S.sprite('assets/plates/s02/boat.png',x,214+2.2*sin(p*1.4),scale=.30,anchor=(.5,1),rot=.7*sin(p*1.1),z=430,shadow=.35,shadow_blur=8,shadow_off=(2,8),sat=1-.14*sk,tint=(1-.08*sk,1-.08*sk,1-.06*sk))
    swan(0,'swan1',760,236,.50,-68,0)
BOATX=700
MY=valley.meadow_y
def hop(k):
    """(lift, squash) for step k of a jump: crouch, spring, air, down, land"""
    return ((0,.80),(26,1.12),(46,1.03),(40,1.),(18,1.06),(0,.82),(0,.95),(0,1.))[int(max(0,min(7,k)))]
def flock(S,t):
    p=step(t); L=[]; sh=ramp(t,.1,2.6)
    for i,(n,x,dy,h,f) in enumerate((('sheep1',800,120,88,0),('sheep2',905,152,102,1),('lamb1',842,172,60,0),('sheep3',985,122,96,0),('sheep1',1082,146,92,1),('lamb2',1010,176,58,1))):
        g=(rnd(i,int(p*.9))-.5)*3; k=(p-dg.SCARE)*8-int(rnd(i,3)*3); lift,sq=0,1.; d=.72 if 950<x<1050 else -1
        if 0<=k<16: a,b=hop(k%8); lift,sq=a*(1 if k<8 else .6),b; x+=d*62*min(2,(int(k)//8)+min(1,(k%8)/5.)); f=0 if d>0 else 1; g=(-9 if k%8 in(1,2) else 7 if k%8 in(4,) else 0)*d
        elif k>=16: x+=d*124; f=0 if d>0 else 1
        elif dg.SHEEP+.125<=p: g=-6 if f==0 else 6          # heads up: they have seen it
        if n[:4]=='lamb' and k<0: h0=(p*.8+i*.3)%1; lift=12*sin(h0*math.pi)*(int(p*.8+i)%3!=1)
        L.append((MY(x)+dy,n,x,h,f,g,lift,sq))
    for y,n,x,h,f,g,lift,sq in sorted(L):
        if abs(x-S.cam[0])>1150: continue
        ground(S,x,y,h*1.25*(1-lift/140),11,.40*(1-lift/80)); S.sprite(C+'v2/'+n+'.png',x,y-lift,h=h,sy=sq,sx=1/sq**.5,anchor=(.5,1),flip=bool(f),rot=g,tint=(1.10-.40*sh,1.07-.37*sh,1.0-.30*sh),sat=1-.30*sh,edge=old(t),shadow=.35,shadow_blur=6,shadow_off=(3,4))
P2='assets/plates/s02/'
HIT=5.0; PEEL=5.375; LAND=6.625
def book_at(S,t):
    """where the loose page sits in the book, on the figure as it is posed now"""
    x,y,H,pose=poet_pose(t); M=S.poet.solve(x,y,H,pose,t=t,seed=4); return S.poet.point(M,'book',196,118)
def page_fall(S,t):
    """peels off the book, stands up, comes free, sails out over the open grass to the dog. Nothing else moves meanwhile."""
    p=step(t)
    if not PEEL<=p<dg.GRAB: return
    n=int(round((p-PEEL)*8)); bx,by=book_at(S,PEEL)      # lifts, slides down over the lower edge of the book, hangs a moment on the robe, then sails off to the left
    if p<LAND:
        dx,dy,ro,sx,h=[(0,0,-24,.80,58),(-3,12,-15,.92,64),(-12,40,-4,1.,70),(-24,72,10,1.,72),(-58,90,36,.92,72),(-100,100,18,1.,72),(-132,120,-14,1.,72),(-116,160,-38,.9,72),(-128,204,-8,1.,72),(-152,240,26,.92,72)][min(n,9)]
        S.sprite(P2+'page.png',bx+dx,by+dy,h=h,rot=ro,sx=sx,shadow=.45,shadow_blur=6+min(n,6),shadow_off=(4+min(n,6),6+2.5*min(n,6)),wave=(3 if n>2 else 1,50,p*9,1)); return
    ground(S,1846,404,104,13,.45); S.sprite(P2+'page.png',1846,397,h=68,rot=76,sx=.72,shadow=.38,shadow_blur=6,shadow_off=(3,4))
STR=json.load(open(C+'strokes/strokes.json')); T_STR=[.375+.375*i for i in range(9)]+[7.5,8.,8.5,9.,9.5]
def painter(S,t,T=None):
    """fourteen strokes: load the brush at the pot, then pull it across; the paint appears under the tip. 4.1 to 7.5 she steps back to look, and stays there while the page falls."""
    p=step(t); y=334; H=386; q_=H/430.; s=H/2135; ex=1262+(1188-180-966)*s; ey=y-2060*s+(140-176)*s; T_=T or T_STR; back=0. if T else ramp(p,4.125,4.5)-ramp(p,7.25,7.5); x=1262-62*back; lift=-5*abs(sin(p*12.5)) if 0<back<1 else 0
    ground(S,x+6,y+2,206,22); ground(S,1410,y+4,170,17); S.sprite(C+'easel_0.png',ex,ey,scale=s,anchor=(0,0),shadow=.42,shadow_blur=10,shadow_off=(6,8))
    n=sum(1 for q in T_ if p>=q); k=n-1; u=0.; act=False
    if n: i=int(round((p-T_[k])*8)); act=i<4; u=min(1.,i/3.)
    for j in range(n):
        d=STR[j]; v=1. if j<k else u
        if v>0: S.sprite(C+f'strokes/{j}.png',ex+d['x']*s,ey+d['y']*s,scale=s,anchor=(0,0),crop=(0,0,v,1))
    c=STR[max(0,k)]['col']; pose=dict(torso=2.*sin(p*1.05)*.35-4*back,head=3*sin(p*1.05)+(-9-5*(sin(p*4)<0))*back+(4 if act else 0)*(1-back),pot=1.5*sin(p*2),root=(0,0,lift))
    M=S.painter.solve(x,y,H,pose,t=t,seed=3); E=S.painter.point(M,'foreR',44,251); h0=S.painter.point(M,'foreR',318,42); vx,vy=h0[0]-E[0],h0[1]-E[1]; R0=math.hypot(vx,vy); a0=math.atan2(vy,vx)
    if act and u>0 and back==0: d=STR[k]; tx,ty=[ex*(i==0)+ey*(i==1)+(d['p0'][i]+(d['p1'][i]-d['p0'][i])*u)*s for i in(0,1)]; ba=math.radians(-14)
    elif back>0: tx,ty=x+72*q_,y-300*q_; ba=math.radians(-62)
    else: tx,ty=x+88*q_,y-212*q_; ba=math.radians(24)          # the paint pot
    hx,hy=tx-34*math.cos(ba),ty-34*math.sin(ba); dd=math.hypot(hx-E[0],hy-E[1]); sh=max(0,min(46*q_,(dd-1.12*R0)*1.05)); lean=sh/(46.*q_); pose['root']=(2.5*lean,sh,lift); pose['torso']+=3*lean
    M=S.painter.solve(x,y,H,pose,t=t,seed=3); E=S.painter.point(M,'foreR',44,251); h0=S.painter.point(M,'foreR',318,42); a0=math.atan2(h0[1]-E[1],h0[0]-E[0]); R0=math.hypot(h0[0]-E[0],h0[1]-E[1]); q=max(.80,min(1.26,math.hypot(hx-E[0],hy-E[1])/R0)); da=(math.degrees(math.atan2(hy-E[1],hx-E[0])-a0)+180)%360-180; pose['foreR']=(max(-75,min(70,da)),0,0,q,q)
    S.painter.draw(x,y,H,t=t,pose=pose,seed=3,shadow=.42,shadow_blur=10,shadow_off=(5,8)); M=S.painter.solve(x,y,H,pose,t=t,seed=3); hx,hy=S.painter.point(M,'foreR',318,42)
    def brush(cv):
        g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=3.4,Color=0xFF4A2C16); a=math.atan2(ty-hy,tx-hx) if math.hypot(tx-hx,ty-hy)<70 and act and u>0 else ba; dx,dy=math.cos(a),math.sin(a); cv.drawLine(-24*dx,-24*dy,24*dx,24*dy,g); g.setColor(0xFFC9992E); g.setStrokeWidth(4.6); cv.drawLine(22*dx,22*dy,27*dx,27*dy,g); g.setColor(skia.Color(*c)); g.setStrokeWidth(6.5); cv.drawLine(28*dx,28*dy,35*dx,35*dy,g)
    S.draw2d(brush,x=hx,y=hy,w=120,h=120)
PX=2000
def poet_pose(t):
    p=step(t); u=p-HIT; x=keys(p,[(0.,1490),(HIT,PX+38),(HIT+.125,PX+20),(HIT+.375,PX-10)],ease=lambda v:v)
    if u<0: q=add(dict(walk(p,.85,.55,3),armL=2*sin(p*1.7),armR=0),dict(head=7+2*sin(p*1.3),torso=1.5))
    else:
        g=dg.GRAB-HIT; Z=lambda *k:keys(u,list(k)); q=dict(head=Z((0,-15),(.125,-17),(.25,8),(.375,-9),(.5,-8),(g,-8),(g+.125,12),(g+.5,15),(g+.625,6),(9,6)),torso=Z((0,-9),(.125,-10),(.25,5),(.375,-4),(.5,-3),(g,-3),(g+.125,8),(g+.375,11),(g+.625,6),(9,6)),
            armL=Z((0,-14),(.375,-4),(g,-4),(g+.125,14),(g+.375,58),(g+.5,66),(g+.625,60),(9,60)),legL=Z((0,0),(.25,-10),(.375,0)),legR=Z((0,0),(.25,9),(.375,0)))
    return x,386,456,q
def poet(S,t):
    """5.0 walks into the branch; stars, leaves; stands dazed while a page peels out of his book; 7.0 the dog has it, he bends after it and throws up his arm"""
    if t>=zonec.AWAY: draw_tree(S,t,2206,step(t),step(t)-HIT,0,0); return
    p=step(t); u=p-HIT; tree=2206; x,y,H,pose=poet_pose(t); j=max(0,1-u/.5) if u>=0 else 0; wob=j*sin(u*20); M=S.poet.solve(x,y,H,pose,t=t,seed=4); S.perch=S.poet.point(M,'head',150,34)
    draw_tree(S,t,tree,p,u,wob,j)
    ground(S,x,y+1,176,20); S.poet.draw(x,y,H,t=t,pose=pose,seed=4,shadow=.42,shadow_blur=10,shadow_off=(5,8)); falling(S,p,u,tree)
def draw_tree(S,t,tree,p,u,wob,j):
    ground(S,tree-14,378,290,26,.50); S.sprite(C+'tree_flora3.png',tree+5*wob,394,h=680,anchor=(.62,1),rot=3.2*wob+.25*sin(p*1.2),shadow=.38,shadow_blur=12,shadow_off=(7,8),wave=(1.5+3.5*j,330,p*2.2+u*9*(u>=0),1))
    for q,dx,dy,k,fl in(('tuft2',-78,392,.34,0),('tuft1',-22,398,.40,1),('tuft0',52,392,.32,1),('tuft1',92,386,.26,0)): S.sprite(P2+q+'.png',tree+dx,dy,scale=k,anchor=(.5,1),flip=bool(fl),tint=(.98,1.,.82),shadow=.22,shadow_blur=4,shadow_off=(2,3))
def falling(S,p,u,tree):
    """the knock runs up the trunk; two leaves let go first, then a loose shower, each from the underside of the crown"""
    if not 0<=u<5: return
    r=np.random.RandomState(5); n=34; a=r.uniform(-235,95,n); a[:2]=(-150,-60); d=np.concatenate([[.0,.125],.25+r.rand(n-2)**1.4*1.1]); v=r.uniform(120,190,n); f=u-d; y0=-50-.0009*(a+70)**2+r.uniform(-12,16,n); g=f>0; f=np.clip(f,0,9)
    xy=np.stack([tree+a+22*np.sin(f*4.2+a)-14*f,np.minimum(y0+v*f+26*np.sin(f*2.1+a)*np.minimum(f,1),378+r.uniform(-8,46,n))],1); hx,hy=PX+18,376-365; g&=~((np.abs(xy[:,0]-hx)<62)&(np.abs(xy[:,1]-hy)<78))      # never across his face
    if g.any(): S.points(xy[g],r.uniform(20,29,n)[g],np.array([(.50,.62,.24,1.),(.68,.76,.30,1.),(.90,.80,.34,1.)])[r.randint(0,3,n)][g],rot=(a+np.sin(np.minimum(f,3)*5+a)*70)[g],img=C+'leaf.png')
def knoll(S):
    """the meadow itself, lifted in a soft swell under the corner of the crooked house, so that the house has ground to stand on"""
    if S.cam[0]<1500: return
    u=np.linspace(2360,3040,35); v=np.linspace(0,1,7); ut=(u-250)/.92; top=np.array([(valley.meadow_y(q)-92)/.92-26 for q in u]); lift=92*np.exp(-((u-2705)/135.)**2); vv=top[None]+v[:,None]*150; Y=92+.92*vv-lift[None]*(1-v[:,None])**1.3; S.mesh('assets/plates/s02/meadow2.png',np.stack([np.tile(u,(7,1)),Y],-1),uv=np.stack([np.tile(ut/5400.,(7,1)),vv/823.],-1))
FLW=[q if q[1]<1000 else (q[0],q[1],q[2],q[3]*(.72+.5*((i*7)%5)/4),*q[4:]) for i,q in enumerate(valley.FLOW) if q[1]<1000 or (i%5 in(0,2) and not 138<q[0]-valley.meadow_y(q[1])<232 and not (q[1]>3480 and q[0]>335))]      # fewer, of several sizes, never on the path
def blooms(S,t):
    o=1-.5*slow(t)
    for y,x,n,k,f,ro in FLW:
        if abs(x-S.cam[0])<1080: S.sprite(P2+n+'.png',x,y,scale=k,flip=f,rot=ro,anchor=(.5,1),opacity=o)
def flock_t(t): return float(np.interp(t,[0,act2.SHEEP+1,act2.SCARE+1,99],[0,dg.SHEEP,dg.SCARE,98+dg.SCARE-act2.SCARE]))      # flock() keeps its own older clock (scene 18 uses it)
def story(t):
    """film time -> story time of act2.py: at the woman painter everybody else stands still for half a second, out of the picture"""
    return t if t<REST0 else REST0 if t<REST0+HOLD else t-HOLD
def runclock(t):
    """the clock of the dog and the butterfly: one second behind the film until they rest at the painter; there it catches up while they sit still, and from film 4.5 on it is the story time"""
    return t-1. if t<REST0 else REST0-1+(t-REST0)*(1.5-HOLD)/HOLD if t<REST0+HOLD-1e-6 else t-HOLD
F_=lambda s:s+HOLD                                       # the times of act2.py after the rest, in film time
T_HER=[.375+.375*i for i in range(9)]+[4.,4.625,5.25]     # her strokes, in film time: three while we look at her
def stage(S,t):
    s=story(t); knoll(S); blooms(S,t); act2.stage(S,s); flock(S,flock_t(t)); painter(S,min(t,5.75),T_HER); draw_tree(S,s,act2.TREE,step(s),step(s)-HIT,0,0); act2.poet(S,s); act2.actors(S,s); act2.butterfly(S,runclock(t)); act2.front(S,s,runclock(t))
def curve(K):
    """smooth camera path through its keys, never overshooting (monotone cubic)"""
    x,y=map(np.array,zip(*[(float(a),float(b)) for a,b in K])); h=np.diff(x); d=np.diff(y)/h; m=np.zeros(len(x))
    for i in range(1,len(x)-1): m[i]=0 if d[i-1]*d[i]<=0 else 3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    m[0],m[-1]=d[0],d[-1]
    def f(t): i=int(np.clip(np.searchsorted(x,t)-1,0,len(h)-1)); u=min(1,max(0,(t-x[i])/h[i])); return float(y[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+y[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1))
    return f
# ---- the camera, in film time. One long walk to the right with rests: the painter, the poet (the page), the house (the plank, the thatch); then it runs along with the dog to HIM; nearer for the stick, back for the throw;
# with his leap to the house (still from the gift to the raised book), in to his face, out again to him and the snail, and after him to the wood.
WX=act2.WX; T=DUR; A2=act2; IN_=A2.CLOSE+.5; OUT2=A2.CAMSTILL; ZO=1.42; LEND=zonec.WY-1240*zonec.WK+645*zonec.WK-250*(1/zonec.WK-1)      # so that the wood comes to stand exactly as scene 03 finds it
ZOOM=curve([(0,1.),(.5,1.03),(1.8,1.32),(2.7,1.42),(3.3,1.45),(4.0,1.88),(4.5,1.90),(5.7,2.0),(F_(A2.OFF),2.0),(F_(A2.LEGS)-.15,1.50),(F_(A2.LEGS)+.1,1.45),(F_(A2.SEES)+.1,1.45),(F_(A2.OFFER)+.3,1.60),(F_(A2.BOLT),1.60),(F_(A2.MEET)+.375,1.92),(F_(A2.STICK),1.94),(F_(A2.STICK)+.5,2.10),(F_(A2.LOWH),2.10),(F_(A2.WIND)+.125,1.64),(F_(A2.THROW)+.375,1.64),(F_(A2.OUTC)+.25,1.80),(F_(A2.PICK),1.80),(F_(A2.PAN),1.76),(F_(A2.LEAP)+.1,1.42),(F_(A2.GIVE)+.125,1.66),(F_(A2.CLOSE),1.66),(F_(IN_),1.2),(F_(A2.CAMOUT),1.2),(F_(OUT2),1.74),(F_(A2.BREATH),1.74),(F_(A2.EYES)+.1,1.66),(F_(A2.GO)+.1,1.66),(F_(A2.GO)+1.,ZO),(T-1.3,ZO),(T-.2,1/zonec.WK),(T,1/zonec.WK)])
LOW=curve([(0,0),(.5,4),(1.8,72),(2.7,78),(3.3,64),(4.0,-66),(4.5,-67),(5.7,-76),(F_(A2.OFF),-76),(F_(A2.LEGS)-.15,-34),(F_(A2.LEGS)+.1,-22),(F_(A2.SEES)+.1,-22),(F_(A2.OFFER)+.3,-125),(F_(A2.BOLT)+.05,-122),(F_(A2.MEET)+.375,-72),(F_(A2.STICK),-74),(F_(A2.STICK)+.5,-92),(F_(A2.LOWH),-92),(F_(A2.WIND)+.125,-58),(F_(A2.THROW)+.375,-58),(F_(A2.OUTC)+.25,-75),(F_(A2.PICK),-75),(F_(A2.PAN),-72),(F_(A2.LEAP)+.1,-52),(F_(A2.GIVE)+.125,-58),(F_(A2.CLOSE),-58),(F_(IN_),0),(F_(A2.CAMOUT),0),(F_(OUT2),-58),(F_(A2.BREATH),-58),(F_(A2.EYES)+.1,-56),(F_(A2.GO)+.1,-56),(F_(A2.GO)+1.,0),(T-1.3,0),(T-.2,LEND),(T,LEND)])      # low over the field with the dog, then level
DOLLY=curve([(0,0),(F_(A2.CLOSE),0),(F_(IN_),625),(F_(A2.CAMOUT),625),(F_(OUT2),0),(T,0)])
zonec.WOOD=curve([(T-1.3,215),(T-1.2,180),(T-1.0,80),(T-.8,-130),(T-.6,-500),(T-.4,-1030),(T-.2,-1060-1160+570),(T-.0417,-1060-1160)])      # left edge of the wood on screen at the end; scene 03 takes over at -1060-1160 with the same speed
CAM0=curve([(0,0),(.6,6),(1.2,40),(1.8,160),(2.4,400),(3.0,730),(3.5,1030),(4.0,1226),(4.5,1232),(5.2,1620),(5.7,1795),(F_(A2.OFF),1797),(F_(A2.OFF)+.3,2150),(F_(A2.LEGS)-.15,2640),(F_(A2.LEGS)+.1,2816),(F_(A2.SEES)+.1,2830),(F_(A2.OFFER)+.3,2890),(F_(A2.BOLT),2935),(F_(A2.BOLT)+.25,3230),(F_(A2.BOLT)+.5,3640),(F_(A2.MEET)+.375,3835),(F_(A2.STICK),3838),(F_(A2.LOWH),3840),(F_(A2.WIND)+.125,3900),(F_(A2.THROW)+.375,3905),(F_(A2.PICK),3890),(F_(A2.PAN),3880),(F_(A2.LEAP)+.1,3560),(F_(A2.GIVE)+.125,3430),(F_(A2.CLOSE),3430),(F_(IN_),3513),(F_(A2.CAMOUT),3513),(F_(OUT2),3690),(F_(A2.BREATH),3692),(F_(A2.EYES)+.1,3790),(F_(A2.GO)+.1,3795),(T-1.2,WX-zonec.WOOD(T-1.2)/ZOOM(T-1.2))])
def CAM(t): return CAM0(t) if t<T-1.2 else WX-zonec.WOOD(min(t,T-.0417))/ZOOM(t)
def cam(t): return CAM(t)
Y_FACE=6.                                          # what stands in the middle of the close view: x 3596, y 6, on him
def CAMY(t):
    y=250*(ZOOM(t)-1)+LOW(t); u=ramp(t,F_(act2.CLOSE),F_(IN_))*(1-ramp(t,F_(act2.CAMOUT),F_(OUT2))); return y+(.5*(Y_FACE+zonec.ANCH[1])-y)*u
zonec.OUT2=OUT2; at_=lambda q:[CAM(q),250*(ZOOM(q)-1)+LOW(q)]; zonec.ANCH[:]=at_(F_(act2.CLOSE)); zonec.ANC2=at_(F_(OUT2))
SET=dict(valley.PLANES); SET['field']=(valley.P+'field3.png',)+valley.PLANES['field'][1:]; SET['near_tree']=(valley.P+'near_grass.png',4900,436,.86,-200,0,0)
def _move(n,dx=0,dy=0): f,x,y,s_,z,h,fl=SET[n]; SET[n]=(f,x+dx,y+dy,s_,z,h,fl)
_move('cliff',550,0); _move('july',330,70)               # open sky and pale river behind the Fool's head
def draw(S,t):
    s=story(t); act2.setwood(s); zm=ZOOM(t); S.edge=.85; S.camera(x=CAM(t),y=CAMY(t),z=DOLLY(t),zoom=zm); S.film=s; S.post.update(paper=.30,vig=.26+.10*(slow(t)-ramp(s,5.2,6.4)),sat=1.0,contrast=1.04,gain=(1.025,1.0,.955))
    k=slow(t); far_k=k*(1-ramp(s,5.3,6.9)); h=lambda n,q,a=0.:dict(flat=SET[n][5]+q*k+.05*far_k,sat=1-.10*k-a*far_k)
    fx=dict(fg_hedge=dict(opacity=0.),far=h('far',.03),castle=h('castle',.20,.12),patmos=h('patmos',.24,.10),cliff=h('cliff',.15),july=h('july',.14),clump_far=dict(sat=1-.2*far_k),clump_b=dict(sat=1-.10*k),clump_a=dict(tint=(1-.12*k,)*3,sat=1-.25*k),bank=dict(sat=1-.22*far_k,tint=(1-.13*far_k,)*3),bank2=dict(sat=1-.22*far_k,tint=(1-.13*far_k,)*3),hedge=dict(sat=1-.35*k,tint=(1-.14*k,)*3),water=dict(tint=(1-.20*far_k,1-.17*far_k,1-.12*far_k)),field=dict(tint=(1-.20*k,1-.21*k,1-.20*k),sat=1-.15*k))
    q=ramp(t,1.2,2.3)                               # the inked planes and the little cities come in while the camera runs with the dog (nobody looks up there then), so that the first picture is the one scene 01 ends on
    if q<1: S.V.update({n:S.V[n+'_soft'] for n in INKED})
    else: S.V.update({n:S.V[n+'_ink'] for n in INKED})
    if s>act2.CLOSE+.33: fx['patmos']['opacity']=0.      # the great rock would look over the roof in the last wide view
    acts=dict(far=far,mid=mid_acts,river=river,field=team,stage=stage,front=lambda S,t:(act2.butterfly(S,runclock(t),True),act2.closing(S,story(t)))); order=valley.ORDER
    def over(S,t,n):
        if 0<q<1: valley.plane(S,{n:S.V[n+'_ink']},n,SET,**{**fx[n],'opacity':q,'shadow':0})
        if n=='far' and q>0: towns(S,q)
    acts.update({'ink_'+n:(lambda S,t,n=n:over(S,t,n)) for n in INKED}); valley.ORDER=[x for n in order for x in ([n,'@ink_'+n] if n in INKED else [n])]
    edge=valley.EDGE; valley.EDGE=[(-9999,)+tuple(q[1:]) if 1590<q[0]<1920 else q for q in edge]      # no reeds behind the page and the dog
    try: valley.draw_valley(S,t,S.V,acts=acts,planes=SET,skip=('near_branch','flowers'),fx=fx)
    finally: valley.ORDER=order; valley.EDGE=edge
TOWNS=[(228,-26,0,.215,0),(585,-62,1,.27,0),(1075,-30,0,.23,1),(1345,-60,1,.25,1)]
def towns(S,q):
    for x,y,i,k,f in TOWNS: S.sprite(P2+f'town{i}_v3.png',x,y,scale=k,flip=bool(f),anchor=(.5,1),z=5200,opacity=q,tint=(.80,.86,.92),flat=.34,flatcol=(.60,.72,.82),sat=.80)
