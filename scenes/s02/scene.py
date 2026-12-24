import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np, skia, math, valley, zonec
DUR=19.; C='assets/cut/s02/'; K='assets/cut/cast/'
def setup(S):
    S.V=valley.load(S); zonec.setup(S)
    for n,d in dict(plough=K+'ploughman_rig',horse=K+'ploughhorse_rig',painter=K+'painter_rig',poet=K+'poet_rig',sower=C+'sower_rig').items(): setattr(S,n,Puppet(S,d))
def ground(S,x,y,w,h=22,k=.40,z=0):
    """contact shadow: a wide soft one and a small dark one"""
    S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
sin=math.sin
# ---- zone A ----
def horse_pose(p,rate=.95):
    a=p*rate*2*math.pi; s,c=sin(a),math.cos(a); return dict(foreN=9*s,foreF=-11*s,hindN=-8*s,hindF=10*s,head=2.2*sin(2*a+.6),torso=.7*sin(2*a),tail=7*sin(a*.8+1),root=(0,0,-2.5*abs(c)))
def team(S,t):
    p=step(t); k=.375; z=140; x=-700+44*p; y=330+2*sin(p*1.1); Z0=-1500
    share=x+37+640*k; xs=np.linspace(Z0,share-120,40); u=(xs-Z0)/1500*.75; yy=np.stack([np.full(40,y-34.),np.full(40,y+48.)]); pts=np.stack([np.stack([xs,xs]),yy],-1); uv=np.stack([np.stack([u,u]),np.stack([np.zeros(40),np.ones(40)])],-1)
    S.mesh('assets/plates/s02/furrow.png',pts,uv=uv,z=z)
    for i in range(14):   # the cut opens at the share: thin slices that widen and darken away from it
        x0=share-120+10*i; x1=x0+10; w0,w1=[max(.10,1-((j)/14.)**2) for j in (i,i+1)]; sl=np.array([[[x0,y+7-41*w0],[x1,y+7-41*w1]],[[x0,y+7+41*w0],[x1,y+7+41*w1]]]); us=[(q-Z0)/1500*.75 for q in (x0,x1)]; S.mesh('assets/plates/s02/furrow.png',sl,uv=np.array([[[us[0],0.],[us[1],0.]],[[us[0],1.],[us[1],1.]]]),z=z)
    ground(S,x+6,y+2,150,z=z); ground(S,x+290,y+8,470,24,z=z); hx=x+815; ground(S,hx-60,y+4,330,26,z=z)
    bob=1.6*sin(p*9.1)+1.2*sin(p*5.3); px,py=x+37,y+11+bob; hy,hh=y+4,1386*.29; hp=horse_pose(p); M=S.horse.solve(hx,hy,hh,hp,t=t,seed=2); a=S.horse.point(M,'torso',34,430); b=(px+1318*k,py-(649-165)*k); cx=(a[0]+b[0])/2
    def rope(c):
        for off,wd,co in((0,4.6,0xFF2B1B12),(-.8,1.7,0xFFB79358)):
            q=skia.Path(); q.moveTo(b[0]-cx,b[1]+off); q.quadTo(0,(a[1]+b[1])/2+13+bob*2+off,a[0]-cx,a[1]+off); c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color=co,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(rope,x=cx,y=0,w=400,h=1080,z=z)
    S.horse.draw(hx,hy,hh,t=t,pose=hp,seed=2,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7))
    S.sprite(C+'plough_v.png',px,py,scale=k,anchor=(0,1),rot=.5*sin(p*7),z=z,shadow=.40,shadow_blur=9,shadow_off=(5,7))
    q0=math.radians(.5*sin(p*7)); at=lambda u,v:(px+k*(u*math.cos(q0)-(v-649)*math.sin(q0)),py+k*(u*math.sin(q0)+(v-649)*math.cos(q0)))
    S.sprite('assets/plates/s02/wheel_turn.png',*at(862,410),scale=k,rot=math.degrees(44*p/(210*k)),z=z); S.sprite('assets/plates/s02/wheel_hub.png',*at(840,410),scale=k,rot=.5*sin(p*7),z=z,shadow=.3,shadow_blur=4,shadow_off=(1,2))
    r=np.random.RandomState(9); n=22; f=((p*1.5+r.rand(n))%1); q=np.stack([share-6-f*r.uniform(10,60,n),y+4-np.sin(f*np.pi)*r.uniform(6,30,n)],1); S.points(q,np.stack([r.uniform(4,10,n),r.uniform(3,7,n)],1),(.33,.19,.10,.95),rot=f*300,z=z)
    S.plough.draw(x,y,834*k,t=t,pose=add(dict(walk(p,.9,.62,3),armL=0,armR=0),dict(torso=4+1.8*sin(p*5.65),head=2.5*sin(p*2.8))),seed=1,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7))
def sower(S,t):
    p=step(t); z=520; x=-330+16*p; y=158; u=(p*.62)%1; sw=sin(u*2*math.pi); ground(S,x,y+1,92,12,z=z)
    S.sower.draw(x,y,196,t=t,pose=dict(walk(p,.8,.7,2),armL=13*sw,armR=0,head=3*sin(p*2),torso=2.5*sw),seed=5,z=z,shadow=.35,shadow_blur=6,shadow_off=(3,4))
    r=np.random.RandomState(3); q=[]
    for i in range(26):
        f=((p*.62+.5)%1-r.rand()*.10)*1.6; 
        if 0<f<.62: q.append([x-62-r.uniform(20,110)*f*1.6,y-112+r.uniform(-20,10)*f+300*f*f])
    if q: S.points(q,3.4,(.96,.82,.45,.95),z=z)
def field_acts(S,t): pass
def mid_acts(S,t): sower(S,t)
# ---- zone B ----
def river_acts(S,t):
    p=step(t); x=1390+13*t; S.sprite('assets/plates/s02/boat.png',x,214+2.2*sin(p*1.4),scale=.30,anchor=(.5,1),rot=.7*sin(p*1.1),z=430,shadow=.35,shadow_blur=8,shadow_off=(2,8))
    for i,(n,x0,y,s,v) in enumerate((('swan1',760,236,.50,-9),('swan2',842,226,.44,-8),('swan1',1900,232,.46,-11))): S.sprite(C+n+'.png',x0+v*p,y+1.2*sin(p*2+i),scale=s,anchor=(.5,1),z=400,shadow=.25,shadow_blur=5,shadow_off=(0,5))
MY=valley.meadow_y
def dogx(p): return -900+345*max(0,p-.9) if p<GRAB else 2136+8*(p-GRAB) if p<GRAB+1. else 2142+430*(p-GRAB-1.)*(p>GRAB+1.)
GRAB=9.7
def flock(S,t):
    p=step(t); dx=dogx(p); L=[]
    for i,(n,x,dy,h,f) in enumerate((('sheep1',742,20,60,0),('sheep2',835,26,68,1),('lamb1',902,44,46,0),('sheep3',972,22,64,0),('sheep1',1048,40,66,1),('lamb2',668,46,44,1))):
        g=(rnd(i,int(p*.9))-.5)*3; u=(dx+60-x)/170.; fr=math.sin(math.pi*u) if 0<u<1 else 0; hop=-46*fr*(1+.3*rnd(i,9)); x+=26*smooth((dx-x)/160)*(1 if i%2 else .5); 
        if n[:4]=='lamb' and not fr: h0=(p*.8+i*.3)%1; hop=-12*sin(h0*math.pi)*(int(p*.8+i)%3!=1)
        L.append((MY(x)+dy,n,x,h,f,g-10*fr,hop))
    for y,n,x,h,f,g,hop in sorted(L):
        if abs(x-S.cam[0])>1150: continue
        ground(S,x,y,h*1.2,10,.34*(1+hop/70)); S.sprite(C+n+'.png',x,y+hop,h=h,anchor=(.5,1),flip=bool(f),rot=g,tint=(1,1,1) if n=='dog' else (1.16,1.13,1.06),shadow=.35,shadow_blur=6,shadow_off=(3,4))
def dog(S,t):
    """runs through the whole valley, scatters the sheep, and at 9.7 steals the page that fell out of the poet's book"""
    p=step(t); x=dogx(p); y=keys(x,[(300,424),(700,min(424,MY(700)+62)),(1000,MY(1000)+66),(1600,MY(1600)+62),(2080,398),(2380,412),(3000,424),(3400,430)],ease=lambda u:u); u=(p*2.5)%1; run=p<GRAB or p>=GRAB+1.
    hop=-24*abs(sin(u*math.pi)) if run else (-10 if p<GRAB+.12 else 0); rot=-9*math.cos(u*2*math.pi)-(9 if 330<x<760 else 0) if run else (16 if p<GRAB+.25 else (-7 if int((p-GRAB)*8)%2 else 5))
    if abs(x-S.cam[0])>1150: return
    h=80; ground(S,x,y,h*1.35,11,.38*(1+hop/60)); S.sprite(C+'dog.png',x,y+hop,h=h,anchor=(.5,1),rot=rot,shadow=.38,shadow_blur=6,shadow_off=(3,5))
    if p>=GRAB+.12:
        r=math.radians(rot); mx,my=h*.80,-h*.74; X=x+mx*math.cos(r)-my*math.sin(r); Y=y+hop+mx*math.sin(r)+my*math.cos(r); S.sprite(P2+'page.png',X,Y,h=50,anchor=(.5,.06),rot=(28+14*sin(p*21) if run else 34*(-1 if int((p-GRAB)*8)%2 else 1)),shadow=.35,shadow_blur=5,shadow_off=(3,4),wave=(3,40,p*18,1))
P2='assets/plates/s02/'
def page_fall(S,t):
    p=step(t); u=p-9.2
    if 0<=u and p<GRAB+.12: v=min(1,u/.5); S.sprite(P2+'page.png',2110+70*v+16*sin(u*13),205+185*v**1.3-46*sin(v*math.pi)*(1-v),h=50,rot=-20+150*v+22*sin(u*15),shadow=.35,shadow_blur=6,shadow_off=(4,6))
def painter(S,t):
    p=step(t); x,y=1262,352; H=430; s=H/2135; ex=1262+(1188-180-966)*s; ey=y-2060*s+(140-176)*s; ground(S,x+6,y+2,230,24); ground(S,x+165,y+4,190,18)
    back=ramp(p,7.7,8.1)-ramp(p,8.9,9.3); x-=30*back; i=int(np.interp(p,[4.6,5.6,6.6,7.6,8.6],[0,1,2,3,4])); st=sin(p*5.2)*(.35+.65*(sin(p*1.3)>-.3))*(1-back); lean=2.2*sin(p*1.05)
    S.sprite(C+f'easel_{i}.png',ex,ey,scale=s,anchor=(0,0),shadow=.42,shadow_blur=10,shadow_off=(6,8))
    pose=dict(foreR=-9+13*st+26*back,torso=lean*.35-4*back,head=3.2*sin(p*1.05)+(-5 if 1.2<(p%3.1)<1.9 else 2)*(1-back)-9*back+5*back*(sin(p*4)>0),pot=1.5*sin(p*2)); S.painter.draw(x,y,H,t=t,pose=pose,seed=3,shadow=.42,shadow_blur=10,shadow_off=(5,8))
    M=S.painter.solve(x,y,H,pose,t=t,seed=3); hx,hy=S.painter.point(M,'foreR',318,42)
    def brush(c):
        q=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=3,Color=0xFF4A2C16); a=math.radians(-24+10*st); dx,dy=math.cos(a),math.sin(a); c.drawLine(-22*dx,-22*dy,26*dx,26*dy,q); q.setColor(0xFFC9992E); q.setStrokeWidth(4); c.drawLine(24*dx,24*dy,29*dx,29*dy,q); q.setColor(0xFF2B4FA0); q.setStrokeWidth(5); c.drawLine(30*dx,30*dy,37*dx,37*dy,q)
    S.draw2d(brush,x=hx,y=hy,w=100,h=100)
def poet(S,t):
    p=step(t); hit=9.2; y=362; H=396; tree=2290; lin=lambda u:u
    x=keys(p,[(2.6,1740),(hit,2098),(hit+.25,2052),(hit+2.4,2052),(hit+6.,2330)],ease=lin); moving=p<hit or p>hit+2.4
    j=max(0,1-(p-hit)/1.1) if p>=hit else 0; wob=j*sin((p-hit)*22)
    pose=dict(walk(p,.85,.55,3),armL=2*sin(p*1.7),armR=0) if moving else dict(armL=-4)
    if p<hit: pose=add(pose,dict(head=7+2*sin(p*1.3),torso=1.5))
    else: u=p-hit; duck=ramp(u,2.4,2.8)-ramp(u,5.,5.6); pose=add(pose,dict(root=(0,0,10*duck)),dict(head=10*duck,torso=7*duck),dict(head=keys(u,[(0,-14),(.4,-10),(.8,-15),(1.15,-13),(1.35,12),(1.75,12),(1.95,0),(2.1,10),(2.35,4)]),torso=keys(u,[(0,-7),(.5,-3),(1.1,-3),(1.35,11),(1.75,11),(1.95,2),(2.1,7),(2.35,1)]),armL=keys(u,[(0,-12),(.6,-4),(1.35,8),(2.3,0)])))
    ground(S,x,y+1,150,18); S.poet.draw(x,y,H,t=t,pose=pose,seed=4,shadow=.42,shadow_blur=10,shadow_off=(5,8))
    S.sprite(C+'tree_flora.png',tree,372,h=615,anchor=(.62,1),rot=1.1*wob+.25*sin(p*1.2),shadow=.38,shadow_blur=12,shadow_off=(7,8),wave=(1.5+7*j,150,p*2.2,1)); ground(S,tree-10,370,150,18)
    if p>=hit:   # leaves shaken loose
        r=np.random.RandomState(5); u=p-hit; n=46; a=r.uniform(-190,60,n); d=r.uniform(0,.5,n); v=r.uniform(70,150,n); f=np.clip(u-d,0,9); xy=np.stack([tree+a+14*np.sin(f*4+a),np.minimum(-60+r.uniform(-30,60,n)+v*f,372+r.uniform(-14,40,n))],1); g=f>0
        if g.any(): S.points(xy[g],np.array([[24,12]]),(.16,.62,.50,1.),rot=(a+np.minimum(f,3)*150)[g])
def stage(S,t):
    zonec.stage(S,t); flock(S,t); far=dogx(step(t))<1650
    if far: dog(S,t)
    painter(S,t); poet(S,t); page_fall(S,t); zonec.actors(S,t)
    if not far: dog(S,t)
def draw(S,t):
    S.camera(x=valley.pan(t)); S.post.update(paper=.30,vig=.28,sat=1.06,contrast=1.03)
    valley.draw_valley(S,t,S.V,acts=dict(mid=mid_acts,river=river_acts,field=team,stage=stage,front=zonec.closing),skip=('near_tree',))
