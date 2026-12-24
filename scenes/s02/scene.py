import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np, skia, math, valley, zonec, dog as dg
DUR=19.; C='assets/cut/s02/'; K='assets/cut/cast/'
def setup(S):
    S.V=valley.load(S); zonec.setup(S)
    for n,d in dict(plough=K+'ploughman_rig',horse=K+'ploughhorse_rig',painter=K+'painter_rig',poet=K+'poet_rig',sower=C+'sower_rig').items(): setattr(S,n,Puppet(S,d))
def ground(S,x,y,w,h=22,k=.40,z=0):
    """contact shadow: a wide soft one and a small dark one"""
    S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
sin=math.sin
# ---- zone A ----
HOOF=dict(foreN=(282,562),foreF=(107,382),hindN=(98,469),hindF=(271,330))
def horse_pose(p,rate=.95):
    a=p*rate*2*math.pi; s,c=sin(a),math.cos(a); return dict(foreN=9*s,foreF=-11*s-3,hindN=-8*s,hindF=10*s,head=2.4*sin(2*a+.6),torso=.7*sin(2*a),tail=7*sin(a*.8+1))
def plant(S,x,y,h,p,t,seed,tilt=-4.):
    """keep a fore and a hind hoof on the soil: drop the body onto the near fore hoof, then reach down with the hind legs"""
    po=horse_pose(p); po['root']=(tilt,0,0); H=S.horse; s=h/H.h; M=H.solve(x,y,h,po,t=t,seed=seed); f={k:H.point(M,k,*v) for k,v in HOOF.items()}; dy=y-f['foreN'][1]; po['root']=(tilt,0,dy)
    for k,mx in (('hindN',1.30),('hindF',1.16)): L=(HOOF[k][1]-60)*s; po[k]=(po[k],0,0,1,min(mx,max(1.,1+(y+(0 if k=='hindN' else -10)-f[k][1]-dy)/L)))
    M=H.solve(x,y,h,po,t=t,seed=seed); return po,M,{k:H.point(M,k,*v) for k,v in HOOF.items()}
def team(S,t):
    p=step(t); k=.375; z=140; x=-700+44*p; y=330+2*sin(p*1.1); Z0=-1500
    share=x+37+640*k; xs=np.linspace(Z0,share-120,40); u=(xs-Z0)/1500*.75; yy=np.stack([np.full(40,y-34.),np.full(40,y+48.)]); pts=np.stack([np.stack([xs,xs]),yy],-1); uv=np.stack([np.stack([u,u]),np.stack([np.zeros(40),np.ones(40)])],-1)
    S.mesh('assets/plates/s02/furrow.png',pts,uv=uv,z=z)
    for i in range(14):   # the cut opens at the share: thin slices that widen and darken away from it
        x0=share-120+10*i; x1=x0+10; w0,w1=[max(.10,1-((j)/14.)**2) for j in (i,i+1)]; sl=np.array([[[x0,y+7-41*w0],[x1,y+7-41*w1]],[[x0,y+7+41*w0],[x1,y+7+41*w1]]]); us=[(q-Z0)/1500*.75 for q in (x0,x1)]; S.mesh('assets/plates/s02/furrow.png',sl,uv=np.array([[[us[0],0.],[us[1],0.]],[[us[0],1.],[us[1],1.]]]),z=z)
    ground(S,x+6,y+2,150,z=z); ground(S,x+290,y+8,470,24,z=z); hx=x+800
    bob=1.6*sin(p*9.1)+1.2*sin(p*5.3); px,py=x+37,y+11+bob; hy,hh=y+4,1386*.29; hp,M,hf=plant(S,hx,hy,hh,p,t,2); a=S.horse.point(M,'torso',30,418); b=(px+1322*k,py-(649-368)*k)
    for q in hf.values(): up=max(0,hy-q[1]); ground(S,q[0]-6,hy+3,max(30,74-up),13,.52*max(.12,1-up/46),z)
    ground(S,hx-110,hy+6,330,16,.16,z); cx=(a[0]+b[0])/2
    def rope(c):
        for off,wd,co in((0,8.5,0xFF1E1614),(0,2.2,0xFFC79A3A)):
            q=skia.Path(); q.moveTo(b[0]-cx,b[1]+off); q.quadTo(0,(a[1]+b[1])/2+7+bob+off,a[0]-cx,a[1]+off); c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color=co,StrokeCap=skia.Paint.kButt_Cap,PathEffect=skia.DashPathEffect.Make([5,9],0) if wd<3 else None))
        c.drawCircle(b[0]-cx,b[1],7,skia.Paint(AntiAlias=True,Color=0xFF1E1614)); c.drawCircle(b[0]-cx,b[1],3,skia.Paint(AntiAlias=True,Color=0xFFC79A3A))
    S.horse.draw(hx,hy,hh,t=t,pose=hp,seed=2,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7))
    S.sprite(C+'plough_v.png',px,py,scale=k,anchor=(0,1),rot=.5*sin(p*7),z=z,shadow=.40,shadow_blur=9,shadow_off=(5,7))
    q0=math.radians(.5*sin(p*7)); at=lambda u,v:(px+k*(u*math.cos(q0)-(v-649)*math.sin(q0)),py+k*(u*math.sin(q0)+(v-649)*math.cos(q0)))
    S.sprite('assets/plates/s02/wheel_turn.png',*at(862,410),scale=k,rot=math.degrees(44*p/(210*k)),z=z); S.sprite('assets/plates/s02/wheel_hub.png',*at(840,410),scale=k,rot=.5*sin(p*7),z=z,shadow=.3,shadow_blur=4,shadow_off=(1,2))
    S.draw2d(rope,x=cx,y=0,w=400,h=1080,z=z)
    r=np.random.RandomState(9); n=22; f=((p*1.5+r.rand(n))%1); q=np.stack([share-6-f*r.uniform(10,60,n),y+4-np.sin(f*np.pi)*r.uniform(6,30,n)],1); S.points(q,np.stack([r.uniform(4,10,n),r.uniform(3,7,n)],1),(.33,.19,.10,.95),rot=f*300,z=z)
    S.plough.draw(x,y,834*k,t=t,pose=add(dict(walk(p,.9,.62,3),armL=0,armR=0),dict(torso=4+1.8*sin(p*5.65),head=2.5*sin(p*2.8))),seed=1,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7))
def sower(S,t):
    p=step(t); z=520; x=275+9*p; y=150; u=(p*.62)%1; sw=sin(u*2*math.pi); ground(S,x,y+1,92,12,z=z); po=dict(walk(p,.8,.7,2),armL=13*sw,armR=0,head=3*sin(p*2),torso=2.5*sw); M=S.sower.solve(x,y,196,po,t=t,seed=5); hx,hy=S.sower.point(M,'armL',26,196)
    S.sower.draw(x,y,196,t=t,pose=po,seed=5,z=z,shadow=.35,shadow_blur=6,shadow_off=(3,4)); r=np.random.RandomState(3); q=[]
    for i in range(34):                      # a fan of grain opens from the hand at the end of each swing
        f=((p*.62+.72)%1)*1.6-r.uniform(0,.22)
        if 0<f<.55: q.append([hx-r.uniform(30,190)*f,hy+r.uniform(-50,30)*f+430*f*f])
    if q: q=np.array(q); q=q[q[:,1]<y+22]
    if len(q): S.points(q,3.6,(.98,.86,.50,1.),z=z)
def field_acts(S,t): pass
def mid_acts(S,t): sower(S,t)
# ---- zone B ----
def river_acts(S,t):
    p=step(t); x=1185+9*t; S.sprite('assets/plates/s02/boat.png',x,214+2.2*sin(p*1.4),scale=.30,anchor=(.5,1),rot=.7*sin(p*1.1),z=430,shadow=.35,shadow_blur=8,shadow_off=(2,8))
    for i,(n,x0,y,s,v) in enumerate((('swan1',760,236,.50,-9),('swan2',842,226,.44,-8),('swan1',1900,232,.46,-11))): S.sprite(C+n+'.png',x0+v*p,y+1.2*sin(p*2+i),scale=s,anchor=(.5,1),z=400,shadow=.25,shadow_blur=5,shadow_off=(0,5))
MY=valley.meadow_y
def hop(k):
    """(lift, squash) for step k of a jump: crouch, spring, air, down, land"""
    return ((0,.80),(26,1.12),(46,1.03),(40,1.),(18,1.06),(0,.82),(0,.95),(0,1.))[int(max(0,min(7,k)))]
def flock(S,t):
    p=step(t); L=[]
    for i,(n,x,dy,h,f) in enumerate((('sheep1',742,74,70,0),('sheep2',838,92,78,1),('lamb1',905,122,52,0),('sheep3',985,82,74,0),('sheep1',1078,100,76,1),('lamb2',690,128,50,1))):
        g=(rnd(i,int(p*.9))-.5)*3; k=(p-dg.SCARE)*8-int(rnd(i,3)*3); lift,sq=0,1.; d=1 if i!=5 else -1
        if 0<=k<16: a,b=hop(k%8); lift,sq=a*(1 if k<8 else .6),b; x+=d*46*min(2,(int(k)//8)+min(1,(k%8)/5.)); f=0 if d>0 else 1; g=(-9 if k%8 in(1,2) else 7 if k%8 in(4,) else 0)*d
        elif k>=16: x+=d*92; f=0 if d>0 else 1
        elif dg.SHEEP+.125<=p: g=-6 if f==0 else 6          # heads up: they have seen it
        if n[:4]=='lamb' and k<0: h0=(p*.8+i*.3)%1; lift=12*sin(h0*math.pi)*(int(p*.8+i)%3!=1)
        L.append((MY(x)+dy,n,x,h,f,g,lift,sq))
    for y,n,x,h,f,g,lift,sq in sorted(L):
        if abs(x-S.cam[0])>1150: continue
        ground(S,x,y,h*1.25*(1-lift/140),11,.40*(1-lift/80)); S.sprite(C+n+'.png',x,y-lift,h=h,sy=sq,sx=1/sq**.5,anchor=(.5,1),flip=bool(f),rot=g,tint=(1.10,1.07,1.0),shadow=.35,shadow_blur=6,shadow_off=(3,4))
P2='assets/plates/s02/'
HIT=8.625
def page_fall(S,t):
    """slides out of the book while he is still seeing stars, sails down, lies in the grass until the dog has it"""
    p=step(t); u=p-(HIT+.375)
    if u<0 or p>=dg.GRAB: return
    bx,by=PX+30,205
    if u<.25: x,y,ro,sx=bx+22*u/.25,by+34*u/.25,-14+30*u/.25,1.
    elif u<.875: v=(u-.25)/.625; x,y,ro,sx=bx+22+74*v+34*sin(v*9),by+34+158*v,16+44*sin(v*9),1.
    else: x,y,ro,sx=bx+104,404,78,.72
    if u>=.875: ground(S,x,y+6,90,12,.4)
    S.sprite(P2+'page.png',x,y,h=62,rot=ro,sx=sx,shadow=.38,shadow_blur=6 if u>=.875 else 10,shadow_off=(3,4) if u>=.875 else (8,14),wave=(3,50,p*9,1))
def painter(S,t):
    p=step(t); x,y=1262,352; H=430; s=H/2135; ex=1262+(1188-180-966)*s; ey=y-2060*s+(140-176)*s; ground(S,x+6,y+2,230,24); ground(S,x+165,y+4,190,18)
    back=ramp(p,7.7,8.1)-ramp(p,8.9,9.3); x-=62*back; i=int(np.interp(p,[4.6,5.6,6.6,7.6,8.6],[0,1,2,3,4])); st=sin(p*5.2)*(.35+.65*(sin(p*1.3)>-.3))*(1-back); lean=2.2*sin(p*1.05)
    S.sprite(C+f'easel_{i}.png',ex,ey,scale=s,anchor=(0,0),shadow=.42,shadow_blur=10,shadow_off=(6,8))
    pose=dict(foreR=-9+13*st+26*back,torso=lean*.35-4*back,head=3.2*sin(p*1.05)+(-5 if 1.2<(p%3.1)<1.9 else 2)*(1-back)-9*back+5*back*(sin(p*4)>0),pot=1.5*sin(p*2)); S.painter.draw(x,y,H,t=t,pose=pose,seed=3,shadow=.42,shadow_blur=10,shadow_off=(5,8))
    M=S.painter.solve(x,y,H,pose,t=t,seed=3); hx,hy=S.painter.point(M,'foreR',318,42)
    def brush(c):
        q=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=3,Color=0xFF4A2C16); a=math.radians(-24+10*st); dx,dy=math.cos(a),math.sin(a); c.drawLine(-22*dx,-22*dy,26*dx,26*dy,q); q.setColor(0xFFC9992E); q.setStrokeWidth(4); c.drawLine(24*dx,24*dy,29*dx,29*dy,q); q.setColor(0xFF2B4FA0); q.setStrokeWidth(5); c.drawLine(30*dx,30*dy,37*dx,37*dy,q)
    S.draw2d(brush,x=hx,y=hy,w=100,h=100)
PX=2000
def poet(S,t):
    """8.625 walks into the branch; wobble, leaves; the page slides out; he looks down at it, and up, and the dog has it"""
    p=step(t); u=p-HIT; y=366; H=424; tree=2192
    x=keys(p,[(2.4,1610),(HIT,PX+38),(HIT+.125,PX+20),(HIT+.375,PX-22),(HIT+.75,PX-12),(12.2,PX-12),(15.,PX+190)],ease=lambda v:v); mv=u<0 or p>12.2; j=max(0,1-u/1.2) if u>=0 else 0; wob=j*sin(u*20)
    if mv: pose=add(dict(walk(p,.85,.55,3),armL=2*sin(p*1.7),armR=0),dict(head=7+2*sin(p*1.3),torso=1.5) if u<0 else {})
    else: pose=dict(head=keys(u,[(0,-15),(.125,-17),(.25,8),(.375,-13),(.5,7),(.625,-8),(.75,2),(.875,11),(1.4,13),(1.5,13),(1.625,-13),(1.875,-15),(2.25,-12),(2.5,4),(2.625,14),(2.9,14),(3.1,2),(3.5,0)]),torso=keys(u,[(0,-9),(.125,-10),(.25,5),(.375,-7),(.5,4),(.625,-3),(.875,3),(1.5,5),(1.625,-6),(2.25,-3),(2.5,2),(2.625,12),(2.9,12),(3.1,0)]),armL=keys(u,[(0,-14),(.5,-4),(1.5,6),(1.625,-14),(2.25,-8),(2.6,8),(3.,0)]),legL=keys(u,[(0,0),(.25,-10),(.5,0)]),legR=keys(u,[(0,0),(.25,9),(.5,0)]))
    ground(S,x,y+1,160,18); S.poet.draw(x,y,H,t=t,pose=pose,seed=4,shadow=.42,shadow_blur=10,shadow_off=(5,8))
    ground(S,tree-10,374,160,18); S.sprite(C+'tree_flora.png',tree+5*wob,376,h=660,anchor=(.62,1),rot=2.4*wob+.25*sin(p*1.2),shadow=.38,shadow_blur=12,shadow_off=(7,8),wave=(1.5+12*j,150,p*2.2+u*9*(u>=0),1))
    if u>=0:
        r=np.random.RandomState(5); n=90; a=r.uniform(-215,40,n); d=np.where(np.arange(n)<34,0,r.uniform(.1,.9,n)); v=r.uniform(80,170,n); f=np.clip(u-d,0,9); burst=np.where(np.arange(n)<34,1.,0.)*np.minimum(f,.4); an=r.uniform(0,2*np.pi,n); xx=np.where(np.arange(n)<34,-196+r.uniform(-20,20,n),a); y0=np.where(np.arange(n)<34,-18,r.uniform(-120,10,n))
        xy=np.stack([tree+xx+np.cos(an)*330*burst+16*np.sin(f*4+a),np.minimum(y0+np.sin(an)*260*burst+v*f,376+r.uniform(-10,50,n))],1); g=(f>0)|((np.arange(n)<34)&(u>=0))
        if g.any(): S.points(xy[g],np.stack([r.uniform(18,28,n),r.uniform(9,14,n)],1)[g],np.array([(.13,.52,.42,1.),(.24,.60,.40,1.),(.55,.66,.24,1.)])[r.randint(0,3,n)][g],rot=(a+np.minimum(f,3)*150)[g])
def stage(S,t):
    zonec.stage(S,t); flock(S,t); painter(S,t); poet(S,t); page_fall(S,t); zonec.actors(S,t); dg.draw(S,t); zonec.front(S,t)
ZOOM=[(0,1.),(7.4,1.),(9.1,1.17),(10.5,1.17),(11.5,1.05),(13.5,1.05),(15.1,1.32),(16.6,1.32),(18.3,1.)]   # a gentle push in on each main moment
LEAD=[(0,0),(13.4,0),(15.2,170),(16.5,110),(18.6,0)]
def draw(S,t):
    zm=keys(t,ZOOM); S.camera(x=valley.pan(t)+keys(t,LEAD),y=250*(zm-1),zoom=zm); S.post.update(paper=.30,vig=.28,sat=1.06,contrast=1.03)
    valley.draw_valley(S,t,S.V,acts=dict(mid=mid_acts,river=river_acts,field=team,stage=stage,front=zonec.closing),skip=('near_tree',))
