import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np, skia, math, valley
DUR=19.; C='assets/cut/s02/'; K='assets/cut/cast/'
def setup(S):
    S.V=valley.load(S)
    for n,d in dict(plough=K+'ploughman_rig',horse=K+'ploughhorse_rig',painter=K+'painter_rig',poet=K+'poet_rig',sower=C+'sower_rig').items(): setattr(S,n,Puppet(S,d))
def ground(S,x,y,w,h=22,k=.40,z=0):
    """contact shadow: a wide soft one and a small dark one"""
    S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
sin=math.sin
# ---- zone A ----
def horse_pose(p,rate=.95):
    a=p*rate*2*math.pi; s,c=sin(a),math.cos(a); return dict(foreN=9*s,foreF=-11*s,hindN=-8*s,hindF=10*s,head=2.2*sin(2*a+.6),torso=.7*sin(2*a),tail=7*sin(a*.8+1),root=(0,0,-2.5*abs(c)))
def team(S,t):
    p=step(t); k=.375; z=140; x=-620+44*p; y=330+2*sin(p*1.1)
    ground(S,x+6,y+2,150,z=z); ground(S,x+300,y+6,470,24,z=z); ground(S,x+640,y+4,330,26,z=z)
    bob=1.6*sin(p*9.1)+1.2*sin(p*5.3)
    hx,hy,hh=x+640,y+4,1386*.29; hp=horse_pose(p); M=S.horse.solve(hx,hy,hh,hp,t=t,seed=2); a=S.horse.point(M,'torso',34,430); b=(x+100+1330*k,y-649*k+175*k+bob)
    def rope(c):
        for off,wd,co in((0,4.6,0xFF2B1B12),(-.8,1.7,0xFFB79358)):
            q=skia.Path(); q.moveTo(b[0]-cx,b[1]+off); q.quadTo((a[0]+b[0])/2-cx,(a[1]+b[1])/2+13+bob*2+off,a[0]-cx,a[1]+off); c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color=co,StrokeCap=skia.Paint.kRound_Cap))
    cx=(a[0]+b[0])/2
    S.draw2d(rope,x=cx,y=0,w=400,h=1080,z=z)
    S.horse.draw(hx,hy,hh,t=t,pose=hp,seed=2,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7))
    S.sprite(C+'plough_v.png',x+64,y+6+bob,scale=k,anchor=(0,1),rot=.5*sin(p*7),z=z,shadow=.40,shadow_blur=9,shadow_off=(5,7))
    S.plough.draw(x,y,834*k,t=t,pose=add(dict(walk(p,.9,.62,3),armL=0,armR=0),dict(torso=3+1.2*sin(p*5),head=2*sin(p*2.2))),seed=1,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7))
def sower(S,t):
    p=step(t); z=520; x=20+20*p; y=150; u=(p*.62)%1; sw=sin(u*2*math.pi); ground(S,x,y+1,92,12,z=z)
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
    p=step(t); x=1080+15*t; S.sprite('assets/plates/s02/boat.png',x,214+2.2*sin(p*1.4),scale=.30,anchor=(.5,1),rot=.7*sin(p*1.1),z=430,shadow=.35,shadow_blur=8,shadow_off=(2,8))
    for i,(n,x0,y,s,v) in enumerate((('swan1',760,236,.50,-9),('swan2',842,226,.44,-8),('swan1',1900,232,.46,-11))): S.sprite(C+n+'.png',x0+v*p,y+1.2*sin(p*2+i),scale=s,anchor=(.5,1),z=400,shadow=.25,shadow_blur=5,shadow_off=(0,5))
def flock(S,t):
    p=step(t)
    for i,(n,x,y,h,f,z) in enumerate((('sheep1',700,268,66,0,60),('sheep2',790,262,74,1,60),('lamb1',858,276,50,0,50),('sheep3',930,270,72,0,50),('sheep1',985,284,74,1,30))):
        g=(rnd(i,int(p*.9))-.5)*3; hop=0
        if n=='lamb1': h0=(p*.8)%1; hop=-16*sin(h0*math.pi)*(int(p*.8)%3!=1); x+=6*sin(p*.8)
        ground(S,x,y,h*1.2,10,.34,z); S.sprite(C+n+'.png',x,y+hop,h=h,anchor=(.5,1),flip=bool(f),rot=g+(hop*.4),z=z,shadow=.35,shadow_blur=6,shadow_off=(3,4))
def painter(S,t):
    p=step(t); x,y=1262,352; H=430; s=H/2135; ex=x+(1188-180-966)*s; ey=y-2060*s+(140-176)*s; ground(S,x+6,y+2,230,24); ground(S,x+165,y+4,190,18)
    i=int(np.interp(p,[4.6,5.6,6.6,7.6,8.6],[0,1,2,3,4])); st=sin(p*5.2)*(.35+.65*(sin(p*1.3)>-.3)); lean=2.2*sin(p*1.05)
    S.sprite(C+f'easel_{i}.png',ex,ey,scale=s,anchor=(0,0),shadow=.42,shadow_blur=10,shadow_off=(6,8))
    pose=dict(foreR=-9+13*st,torso=lean*.35,head=3.2*sin(p*1.05)+(-5 if 1.2<(p%3.1)<1.9 else 2),pot=1.5*sin(p*2)); S.painter.draw(x,y,H,t=t,pose=pose,seed=3,shadow=.42,shadow_blur=10,shadow_off=(5,8))
    M=S.painter.solve(x,y,H,pose,t=t,seed=3); hx,hy=S.painter.point(M,'foreR',318,42)
    def brush(c):
        q=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=3,Color=0xFF4A2C16); a=math.radians(-24+10*st); dx,dy=math.cos(a),math.sin(a); c.drawLine(-22*dx,-22*dy,26*dx,26*dy,q); q.setColor(0xFFC9992E); q.setStrokeWidth(4); c.drawLine(24*dx,24*dy,29*dx,29*dy,q); q.setColor(0xFF2B4FA0); q.setStrokeWidth(5); c.drawLine(30*dx,30*dy,37*dx,37*dy,q)
    S.draw2d(brush,x=hx,y=hy,w=100,h=100)
def poet(S,t):
    p=step(t); hit=9.3; y=356; H=396; tree=2290
    x=keys(p,[(3.,1800),(hit,2150),(hit+.25,2128),(hit+1.6,2128),(hit+4.6,2235)],ease=lambda u:u); moving=p<hit or p>hit+1.7
    j=max(0,1-(p-hit)/1.1) if p>=hit else 0; wob=j*sin((p-hit)*22)
    S.sprite(C+'tree_flora.png',tree,362,h=700,anchor=(.62,1),rot=1.1*wob+.25*sin(p*1.2),shadow=.38,shadow_blur=12,shadow_off=(7,8),wave=(1.5+7*j,150,p*2.2,1)); ground(S,tree-10,362,150,18)
    pose=dict(walk(p,.85,.55,3),armL=2*sin(p*1.7),armR=0) if moving else dict(armL=-4)
    pose=add(pose,dict(head=8+2*sin(p*1.3) if p<hit else 0,torso=1.5 if p<hit else 0)); 
    if p>=hit: pose=add(pose,dict(head=-13*j+3,torso=-6*j))
    ground(S,x,y+1,150,18); S.poet.draw(x,y,H,t=t,pose=pose,seed=4,shadow=.42,shadow_blur=10,shadow_off=(5,8))
    if p>=hit:   # leaves shaken loose
        r=np.random.RandomState(5); u=p-hit; n=26; a=r.uniform(-150,90,n); v=r.uniform(40,95,n); d=r.uniform(0,.5,n); f=np.clip(u-d,0,9); xy=np.stack([tree+a+14*np.sin(f*4+a),np.minimum(-20-r.uniform(0,90,n)+v*f*2.0,362+r.uniform(-6,34,n))],1); xy=xy[f>0]
        if len(xy): S.points(xy,np.array([[11,6]]),(.10,.46,.38,.95),rot=(a+f*150)[f>0])
def stage(S,t):
    flock(S,t); painter(S,t); poet(S,t)
def draw(S,t):
    S.camera(x=valley.pan(t)); S.post.update(paper=.30,vig=.28,sat=1.06,contrast=1.03)
    valley.draw_valley(S,t,S.V,acts=dict(mid=mid_acts,river=river_acts,field=team,stage=stage))
