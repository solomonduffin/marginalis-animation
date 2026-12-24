import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import json, numpy as np, skia, math, valley, zonec, dog as dg
DUR=19.; C='assets/cut/s02/'; K='assets/cut/cast/'
def setup(S):
    S.V=valley.load(S); S.V['near_tree']=S.V['near_grass']; S.V['field']=S.tex('assets/plates/s02/field3.png'); zonec.setup(S)
    for n,d in dict(plough=K+'ploughman_rig',horse=K+'ploughhorse_rig',painter=K+'painter_rig',poet=K+'poet_rig',sower=C+'sower_rig').items(): setattr(S,n,Puppet(S,d))
def ground(S,x,y,w,h=22,k=.40,z=0):
    """contact shadow: a wide soft one and a small dark one"""
    S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
sin=math.sin
# ---- zone A ----
HOOF=dict(foreN=(282,562),foreF=(107,382),hindN=(98,469),hindF=(271,330))
def horse_pose(p,rate=.95):
    a=p*rate*2*math.pi; s,c=sin(a),math.cos(a); return dict(foreN=13*s,foreF=-17*s-3,hindN=-13*s,hindF=15*s,head=2.4*sin(2*a+.6)+3.5*max(0,s),torso=1.4*sin(2*a),tail=9*sin(a*.8+1))
def plant(S,x,y,h,p,t,seed,tilt=-4.):
    """keep a fore and a hind hoof on the soil: drop the body onto the near fore hoof, then reach down with the hind legs"""
    po=horse_pose(p); po['root']=(tilt,0,0); H=S.horse; s=h/H.h; M=H.solve(x,y,h,po,t=t,seed=seed); f={k:H.point(M,k,*v) for k,v in HOOF.items()}; dy=y-f['foreN'][1]; po['root']=(tilt,0,dy)
    for k,mx in (('hindN',1.30),('hindF',1.16)): L=(HOOF[k][1]-60)*s; po[k]=(po[k],0,0,1,min(mx,max(1.,1+(y+(0 if k=='hindN' else -10)-f[k][1]-dy)/L)))
    M=H.solve(x,y,h,po,t=t,seed=seed); return po,M,{k:H.point(M,k,*v) for k,v in HOOF.items()}
def team(S,t):
    p=step(t); k=.375; z=140; x=-700+44*p; y=330+2*sin(p*1.1); Z0=-1500
    share=x+37+640*k; xs=np.linspace(Z0,share-120,40); u=(xs-Z0)/1500*.75; yy=np.stack([np.full(40,y-34.),np.full(40,y+48.)]); pts=np.stack([np.stack([xs,xs]),yy],-1); uv=np.stack([np.stack([u,u]),np.stack([np.zeros(40),np.ones(40)])],-1)
    S.mesh('assets/plates/s02/furrow.png',pts,uv=uv,z=z)
    xs=share-120+np.linspace(0,140,15); w=np.maximum(.04,1-(np.linspace(0,1,15))**2.); v=np.linspace(0,1,5)      # one fine mesh narrowing to a point under the share
    S.mesh('assets/plates/s02/furrow.png',np.stack([np.tile(xs,(5,1)),y+7+(v[:,None]*82-41)*w[None]],-1),uv=np.stack([np.tile((xs-Z0)/1500*.75,(5,1)),np.tile(v[:,None],(1,15))],-1),z=z)
    ground(S,x+6,y+2,150,z=z); ground(S,x+290,y+8,470,24,z=z); hx=x+868
    bob=1.6*sin(p*9.1)+1.2*sin(p*5.3); px,py=x+37,y+11+bob; hy,hh=y+4,1386*.29; hp,M,hf=plant(S,hx,hy,hh,p,t,2); a=S.horse.point(M,'torso',30,418); b=(px+1322*k,py-(649-368)*k)
    for q in hf.values(): up=max(0,hy-q[1]); ground(S,q[0]-6,hy+3,max(30,74-up),13,.52*max(.12,1-up/46),z)
    ground(S,hx-110,hy+6,330,16,.16,z); cx=(a[0]+b[0])/2
    def rope(c):
        for off,wd,co in((0,8.5,0xFF1E1614),(0,2.2,0xFFC79A3A)):
            q=skia.Path(); q.moveTo(b[0]-cx,b[1]+off); q.quadTo(0,(a[1]+b[1])/2+7+bob+off,a[0]-cx,a[1]+off); c.drawPath(q,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color=co,StrokeCap=skia.Paint.kButt_Cap,PathEffect=skia.DashPathEffect.Make([5,9],0) if wd<3 else None))
        c.drawCircle(b[0]-cx,b[1],7,skia.Paint(AntiAlias=True,Color=0xFF1E1614)); c.drawCircle(b[0]-cx,b[1],3,skia.Paint(AntiAlias=True,Color=0xFFC79A3A))
    S.horse.draw(hx,hy,hh,t=t,pose=hp,seed=2,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7))
    PY=py+10; S.sprite(C+'v2/plough.png',px,PY,scale=k,anchor=(0,1),rot=.5*sin(p*7),z=z,shadow=.40,shadow_blur=9,shadow_off=(5,7)); py=PY
    q0=math.radians(.5*sin(p*7)); at=lambda u,v:(px+k*(u*math.cos(q0)-(v-649)*math.sin(q0)),py+k*(u*math.sin(q0)+(v-649)*math.cos(q0)))
    S.sprite(C+'v2/wheel.png',*at(862,410),scale=k,rot=math.degrees(44*p/(210*k)),z=z); S.sprite('assets/plates/s02/wheel_hub.png',*at(840,410),scale=k,rot=.5*sin(p*7),z=z,shadow=.3,shadow_blur=4,shadow_off=(1,2))
    S.draw2d(rope,x=cx,y=0,w=400,h=1080,z=z)
    for i in range(2): S.sprite(P2+'earthbank.png',share-34-i*640,y-6,scale=.44,sy=.62,anchor=(1,1),flip=bool(i),tint=(.84,.80,.78),z=z)
    L=1500*.42; X=share-26                      # the sole and the share are IN the earth: a bank of clods lies over them, a curl rolls off the blade, the wheel presses its own small heap
    S.sprite(P2+'earthbank.png',X,y+36,scale=.42,anchor=(1,1),z=z); S.sprite(P2+'earthbank.png',X-L+40,y+40,scale=.42,anchor=(1,1),z=z,flip=True)
    S.sprite(P2+f'curl{int(p*8)%3}.png',share+8,y+38,scale=.44,anchor=(.62,1),z=z,shadow=.3,shadow_blur=5,shadow_off=(2,3)); S.sprite(P2+'earthbank.png',px+862*k,y+31,scale=.30,anchor=(.5,1),crop=(.1,.25,.32,1.),z=z)
    r=np.random.RandomState(9); n=22; f=((p*1.5+r.rand(n))%1); q=np.stack([share-6-f*r.uniform(10,70,n),y-14-np.sin(f*np.pi)*r.uniform(6,30,n)],1); S.points(q,np.stack([r.uniform(4,10,n),r.uniform(3,7,n)],1),(.33,.19,.10,.95),rot=f*300,z=z)
    S.plough.draw(x,y,834*k,t=t,pose=add(dict(walk(p,.9,.62,3),armL=0,armR=0),dict(torso=4+1.8*sin(p*5.65),head=2.5*sin(p*2.8))),seed=1,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7))
def sower(S,t):
    p=step(t); z=520; x=-452+19*p; y=152; u=(p*.62)%1; sw=sin(u*2*math.pi); ground(S,x,y+1,92,12,z=z); po=dict(walk(p,.8,.7,2),armL=13*sw,armR=0,head=3*sin(p*2),torso=2.5*sw); M=S.sower.solve(x,y,196,po,t=t,seed=5); hx,hy=S.sower.point(M,'armL',26,196)
    S.sower.draw(x,y,196,t=t,pose=po,seed=5,z=z,shadow=.35,shadow_blur=6,shadow_off=(3,4)); r=np.random.RandomState(3); q=[]
    for i in range(34):                      # a fan of grain opens from the hand at the end of each swing
        f=((p*.62+.72)%1)*1.6-r.uniform(0,.22)
        if 0<f<.55: q.append([hx-r.uniform(30,190)*f,hy+r.uniform(-50,30)*f+430*f*f])
    if q: q=np.array(q); q=q[q[:,1]<y+22]
    if len(q): S.points(q,3.6,(.98,.86,.50,1.),z=z)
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
    """on the near side of the water, small: a shepherd and his sheep on the bank"""
    if S.cam[0]<2350: return
    p=step(t); z=890; q=dict(z=z,anchor=(.5,1),shadow=.3,shadow_blur=4,shadow_off=(2,2)); S.sprite(C+'shepherd.png',2388,121+0*p,h=50,rot=1.5*sin(p*1.3),**q)
    for i,(n,x,y,h,f) in enumerate((('sheep1',2430,122,22,0),('sheep3',2462,120,22,1),('sheep2',2490,124,24,0),('lamb1',2448,126,14,1),('sheep1',2620,121,21,1),('sheep3',2650,124,23,0))): S.sprite(C+'v2/'+n+'.png',x+4*int(p*.5+i*.37),y,h=h,rot=2.*sin(p*1.7+i),flip=bool(f),**q)
def haze(S,t):
    """a warm veil of light over the middle distance"""
    k=1600/3600.; S.sprite(P2+'haze.png',S.cam[0]*k,-70,scale=1.,sx=2600/8.,sy=.60,z=2000,opacity=.34)
# ---- zone B ----
def river_acts(S,t):
    p=step(t); x=1185+9*t; S.sprite('assets/plates/s02/boat.png',x,214+2.2*sin(p*1.4),scale=.30,anchor=(.5,1),rot=.7*sin(p*1.1),z=430,shadow=.35,shadow_blur=8,shadow_off=(2,8))
    for i,(n,x0,y,s,v,fl) in enumerate((('swan1',760,236,.50,-9,0),('swan2',842,226,.44,5,1))): S.sprite(C+'v2/'+n+'.png',x0+v*p,y+1.2*sin(p*2+i),scale=s*(1 if i==0 else .92),sy=1 if i==0 else .94,flip=bool(fl),anchor=(.5,1),z=400,shadow=.25,shadow_blur=5,shadow_off=(0,5))
def river(S,t): bankside(S,t); river_acts(S,t)
MY=valley.meadow_y
def hop(k):
    """(lift, squash) for step k of a jump: crouch, spring, air, down, land"""
    return ((0,.80),(26,1.12),(46,1.03),(40,1.),(18,1.06),(0,.82),(0,.95),(0,1.))[int(max(0,min(7,k)))]
def flock(S,t):
    p=step(t); L=[]
    for i,(n,x,dy,h,f) in enumerate((('sheep1',800,120,88,0),('sheep2',905,152,102,1),('lamb1',842,172,60,0),('sheep3',985,122,96,0),('sheep1',1082,146,92,1),('lamb2',1010,176,58,1))):
        g=(rnd(i,int(p*.9))-.5)*3; k=(p-dg.SCARE)*8-int(rnd(i,3)*3); lift,sq=0,1.; d=1 if x>950 else -1
        if 0<=k<16: a,b=hop(k%8); lift,sq=a*(1 if k<8 else .6),b; x+=d*62*min(2,(int(k)//8)+min(1,(k%8)/5.)); f=0 if d>0 else 1; g=(-9 if k%8 in(1,2) else 7 if k%8 in(4,) else 0)*d
        elif k>=16: x+=d*124; f=0 if d>0 else 1
        elif dg.SHEEP+.125<=p: g=-6 if f==0 else 6          # heads up: they have seen it
        if n[:4]=='lamb' and k<0: h0=(p*.8+i*.3)%1; lift=12*sin(h0*math.pi)*(int(p*.8+i)%3!=1)
        L.append((MY(x)+dy,n,x,h,f,g,lift,sq))
    for y,n,x,h,f,g,lift,sq in sorted(L):
        if abs(x-S.cam[0])>1150: continue
        ground(S,x,y,h*1.25*(1-lift/140),11,.40*(1-lift/80)); S.sprite(C+'v2/'+n+'.png',x,y-lift,h=h,sy=sq,sx=1/sq**.5,anchor=(.5,1),flip=bool(f),rot=g,tint=(1.10,1.07,1.0),shadow=.35,shadow_blur=6,shadow_off=(3,4))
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
STR=json.load(open(C+'strokes/strokes.json')); T_STR=[2.25+.5*i for i in range(11)]+[9.5,10.,10.5]
def painter(S,t):
    """fourteen strokes: load the brush at the pot, then pull it across; the paint appears under the tip. 7.75 to 9.25 she steps back to look."""
    p=step(t); y=352; H=430; s=H/2135; ex=1262+(1188-180-966)*s; ey=y-2060*s+(140-176)*s; back=ramp(p,7.75,8.125)-ramp(p,8.875,9.25); x=1262-62*back; lift=-5*abs(sin(p*12.5)) if 0<back<1 else 0
    ground(S,x+6,y+2,230,24); ground(S,1427,y+4,190,18); S.sprite(C+'easel_0.png',ex,ey,scale=s,anchor=(0,0),shadow=.42,shadow_blur=10,shadow_off=(6,8))
    n=sum(1 for q in T_STR if p>=q); k=n-1; u=0.; act=False
    if n: i=int(round((p-T_STR[k])*8)); act=i<4; u=min(1.,i/3.)
    for j in range(n):
        d=STR[j]; v=1. if j<k else u
        if v>0: S.sprite(C+f'strokes/{j}.png',ex+d['x']*s,ey+d['y']*s,scale=s,anchor=(0,0),crop=(0,0,v,1))
    c=STR[max(0,k)]['col']; pose=dict(torso=2.*sin(p*1.05)*.35-4*back,head=3*sin(p*1.05)+(-9-5*(sin(p*4)<0))*back+(4 if act else 0)*(1-back),pot=1.5*sin(p*2),root=(0,0,lift))
    M=S.painter.solve(x,y,H,pose,t=t,seed=3); E=S.painter.point(M,'foreR',44,251); h0=S.painter.point(M,'foreR',318,42); vx,vy=h0[0]-E[0],h0[1]-E[1]; R0=math.hypot(vx,vy); a0=math.atan2(vy,vx)
    if act and u>0 and back==0: d=STR[k]; tx,ty=[ex*(i==0)+ey*(i==1)+(d['p0'][i]+(d['p1'][i]-d['p0'][i])*u)*s for i in(0,1)]; ba=math.radians(-14)
    elif back>0: tx,ty=x+72,y-300; ba=math.radians(-62)
    else: tx,ty=x+88,y-212; ba=math.radians(24)          # the paint pot
    hx,hy=tx-34*math.cos(ba),ty-34*math.sin(ba); dd=math.hypot(hx-E[0],hy-E[1]); sh=max(0,min(46,(dd-1.12*R0)*1.05)); lean=sh/46.; pose['root']=(2.5*lean,sh,lift); pose['torso']+=3*lean
    M=S.painter.solve(x,y,H,pose,t=t,seed=3); E=S.painter.point(M,'foreR',44,251); h0=S.painter.point(M,'foreR',318,42); a0=math.atan2(h0[1]-E[1],h0[0]-E[0]); R0=math.hypot(h0[0]-E[0],h0[1]-E[1]); q=max(.80,min(1.26,math.hypot(hx-E[0],hy-E[1])/R0)); da=(math.degrees(math.atan2(hy-E[1],hx-E[0])-a0)+180)%360-180; pose['foreR']=(max(-75,min(70,da)),0,0,q,q)
    S.painter.draw(x,y,H,t=t,pose=pose,seed=3,shadow=.42,shadow_blur=10,shadow_off=(5,8)); M=S.painter.solve(x,y,H,pose,t=t,seed=3); hx,hy=S.painter.point(M,'foreR',318,42)
    def brush(cv):
        g=skia.Paint(AntiAlias=True,StrokeCap=skia.Paint.kRound_Cap,StrokeWidth=3.4,Color=0xFF4A2C16); a=math.atan2(ty-hy,tx-hx) if math.hypot(tx-hx,ty-hy)<70 and act and u>0 else ba; dx,dy=math.cos(a),math.sin(a); cv.drawLine(-24*dx,-24*dy,24*dx,24*dy,g); g.setColor(0xFFC9992E); g.setStrokeWidth(4.6); cv.drawLine(22*dx,22*dy,27*dx,27*dy,g); g.setColor(skia.Color(*c)); g.setStrokeWidth(6.5); cv.drawLine(28*dx,28*dy,35*dx,35*dy,g)
    S.draw2d(brush,x=hx,y=hy,w=120,h=120)
PX=2000
def poet(S,t):
    """8.625 walks into the branch; wobble, leaves; the page slides out; he looks down at it, and up, and the dog has it"""
    p=step(t); u=p-HIT; y=366; H=424; tree=2192
    x=keys(p,[(2.4,1610),(HIT,PX+38),(HIT+.125,PX+20),(HIT+.375,PX-22),(HIT+.75,PX-12),(12.2,PX-12),(15.,PX+190)],ease=lambda v:v); mv=u<0 or p>12.2; j=max(0,1-u/1.2) if u>=0 else 0; wob=j*sin(u*20)
    if mv: pose=add(dict(walk(p,.85,.55,3),armL=2*sin(p*1.7),armR=0),dict(head=7+2*sin(p*1.3),torso=1.5) if u<0 else {})
    else: pose=dict(head=keys(u,[(0,-15),(.125,-17),(.25,8),(.375,-13),(.5,7),(.625,-8),(.75,2),(.875,11),(1.4,13),(1.5,13),(1.625,-13),(1.875,-15),(2.25,-12),(2.5,4),(2.625,14),(2.9,14),(3.1,2),(3.5,0)]),torso=keys(u,[(0,-9),(.125,-10),(.25,5),(.375,-7),(.5,4),(.625,-3),(.875,3),(1.5,5),(1.625,-6),(2.25,-3),(2.5,2),(2.625,12),(2.9,12),(3.1,0)]),armL=keys(u,[(0,-14),(.5,-4),(1.5,6),(1.625,-14),(2.25,-8),(2.6,8),(3.,0)]),legL=keys(u,[(0,0),(.25,-10),(.5,0)]),legR=keys(u,[(0,0),(.25,9),(.5,0)]))
    ground(S,x,y+1,160,18); S.poet.draw(x,y,H,t=t,pose=pose,seed=4,shadow=.42,shadow_blur=10,shadow_off=(5,8))
    ground(S,tree-10,374,160,18); S.sprite(C+'tree_flora.png',tree+5*wob,376,h=660,anchor=(.62,1),rot=3.2*wob+.25*sin(p*1.2),shadow=.38,shadow_blur=12,shadow_off=(7,8),wave=(1.5+3.5*j,330,p*2.2+u*9*(u>=0),1))
    for q,dx,dy,k,fl in(('tuft2',-22,392,.46,0),('tuft1',-66,390,.62,1),('tuft0',18,396,.52,1)): S.sprite(P2+q+'.png',tree+dx,dy,scale=k,anchor=(.5,1),flip=bool(fl),tint=(.98,1.,.82),shadow=.22,shadow_blur=4,shadow_off=(2,3))
    if u>=0:
        r=np.random.RandomState(5); n=90; a=r.uniform(-215,40,n); d=np.where(np.arange(n)<34,0,r.uniform(.1,.9,n)); v=r.uniform(80,170,n); f=np.clip(u-d,0,9); burst=np.where(np.arange(n)<34,1.,0.)*np.minimum(f,.4); an=r.uniform(0,2*np.pi,n); xx=np.where(np.arange(n)<34,-196+r.uniform(-20,20,n),a); y0=np.where(np.arange(n)<34,-18,r.uniform(-120,10,n))
        xy=np.stack([tree+xx+np.cos(an)*330*burst+16*np.sin(f*4+a),np.minimum(y0+np.sin(an)*260*burst+v*f,376+r.uniform(-10,50,n))],1); g=(f>0)|((np.arange(n)<34)&(u>=0))
        hx,hy=(-60,-60) if u<0 else (PX+18,376-365); g&=~((np.abs(xy[:,0]-hx)<62)&(np.abs(xy[:,1]-hy)<78)&(u>.25))      # never across his face while we look at it
        if g.any(): S.points(xy[g],np.stack([r.uniform(18,28,n),r.uniform(9,14,n)],1)[g],np.array([(.34,.44,.18,1.),(.46,.54,.22,1.),(.66,.62,.26,1.)])[r.randint(0,3,n)][g],rot=(a+np.minimum(f,3)*150)[g])
def stage(S,t):
    zonec.stage(S,t); flock(S,t); painter(S,t); poet(S,t); page_fall(S,t); zonec.actors(S,t); (dg.draw(S,t) if not 11.375<=step(t)<=11.625 else None); zonec.front(S,t)
def curve(K):
    """smooth camera path through its keys, never overshooting (monotone cubic)"""
    x,y=map(np.array,zip(*[(float(a),float(b)) for a,b in K])); h=np.diff(x); d=np.diff(y)/h; m=np.zeros(len(x))
    for i in range(1,len(x)-1): m[i]=0 if d[i-1]*d[i]<=0 else 3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    m[0],m[-1]=d[0],d[-1]
    def f(t): i=int(np.clip(np.searchsorted(x,t)-1,0,len(h)-1)); u=min(1,max(0,(t-x[i])/h[i])); return float(y[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+y[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1))
    return f
# a push in on each main moment; the long close look at the Fool is 13.5 to 17
ZOOM=curve([(0,1.),(7.4,1.),(9.1,1.17),(10.5,1.17),(11.5,1.05),(12.5,1.05),(13.4,1.20),(14.2,1.42),(15.3,1.90),(17.0,1.90),(18.4,1.05),(19,1.)])
# up to 12.2 the common pan of the valley; then the camera runs after the dog and finds the Fool
CAM=curve([(12.2-.05,valley.pan(12.15)),(12.2,valley.pan(12.2)),(12.875,2780),(13.5,3130),(14.3,3560),(15.25,3822),(16.95,3850),(17.6,3925),(19,4100)])
LOW=curve([(0,0),(14.3,0),(15.4,22),(16.95,22),(18.2,0),(19,0)])      # sink to the ground with him
def cam(t): return valley.pan(t) if t<12.2 else CAM(t)
SET=dict(valley.PLANES); SET['field']=(valley.P+'field3.png',)+valley.PLANES['field'][1:]; SET['near_tree']=(valley.P+'near_grass.png',4900,436,.86,-200,0,0)
def _move(n,dx=0,dy=0): f,x,y,s_,z,h,fl=SET[n]; SET[n]=(f,x+dx,y+dy,s_,z,h,fl)
_move('cliff',430,0); _move('july',330,70)               # open sky and pale river behind the Fool's head
def draw(S,t):
    zm=ZOOM(t); S.camera(x=cam(t),y=250*(zm-1)+LOW(t),zoom=zm); S.post.update(paper=.30,vig=.26,sat=1.0,contrast=1.04,gain=(1.025,1.0,.955))
    valley.draw_valley(S,t,S.V,acts=dict(far=far,mid=mid_acts,river=river,field=team,stage=stage,front=zonec.closing),planes=SET,fx=dict(near_branch=dict(tint=(1.35,1.18,.95),sat=.80,flat=.10,flatcol=(.55,.62,.45))))
