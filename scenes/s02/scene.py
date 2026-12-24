import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import json, numpy as np, skia, math, valley, zonec, dog as dg
DUR=19.; C='assets/cut/s02/'; K='assets/cut/cast/'; O4=C+'cast4/'
INKED=dict(far='far_ink.png',castle='castle_ink.png',patmos='patmos_ink.png',cliff='cliff_ink.png',july='hill_ink.png')      # the same planes, drawn over with fine ink
def setup(S):
    S.V=valley.load(S); S.V['near_tree']=S.V['near_grass']; S.V['field']=S.tex('assets/plates/s02/field3.png'); S.V['clump_b']=S.tex('assets/plates/s02/clump_b3.png'); S.V['patmos']=S.tex('assets/plates/s02/patmos3.png'); S.perch=(2000,0); zonec.setup(S)
    for n,d in dict(plough0=K+'ploughman_rig',horse0=K+'ploughhorse_rig',sower0=C+'sower_rig',plough=O4+'ploughman',horse=O4+'ploughhorse',painter=O4+'painter',poet=C+'cast5/poet',sower=O4+'sower').items(): setattr(S,n,Puppet(S,d))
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
def old(t): return 0. if step(t)<.125 else .85      # the aged paper edge, on single sprites too; not in the first pose, which is the picture scene 01 ends on
def dim(S,t,a=.13,d=.20,f=.05,col=(.40,.37,.36)):
    """fx that knock a figure back in tone and colour"""
    k=slow(t); return dict(tint=(1-a*k,1-a*k,1-(a-.03)*k),sat=1-d*k,flat=f*k,flatcol=col,edge=old(t))
def rig(S,n,t): return getattr(S,n+'0') if step(t)<.125 else getattr(S,n)       # the first pose is exactly the one scene 01 ends on; the thinner cut edge comes with the second
# ---- zone A ----
HOOF=dict(foreN=(282,562),foreF=(107,382),hindN=(98,469),hindF=(271,330))
GO=88.      # ground covered per second; one full step of the horse covers 140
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
    rig(S,'horse',t).draw(hx,hy,hh,t=t,pose=hp,seed=2,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7),**HX_)
    PY=py+10; S.sprite(C+'v2/plough.png',px,PY,scale=k,anchor=(0,1),rot=.5*sin(p*7),z=z,shadow=.40,shadow_blur=9,shadow_off=(5,7),**FX); py=PY
    q0=math.radians(.5*sin(p*7)); at=lambda u,v:(px+k*(u*math.cos(q0)-(v-649)*math.sin(q0)),py+k*(u*math.sin(q0)+(v-649)*math.cos(q0)))
    S.sprite(C+'v2/wheel.png',*at(862,410),scale=k,rot=math.degrees(GO*p/(210*k)),z=z,**FX); S.sprite('assets/plates/s02/wheel_hub.png',*at(840,410),scale=k,rot=.5*sin(p*7),z=z,shadow=.3,shadow_blur=4,shadow_off=(1,2),**FX)
    S.draw2d(rope,x=cx,y=0,w=400,h=1080,z=z)
    for i in range(2): S.sprite(P2+'earthbank.png',share-34-i*640,y-6,scale=.44,sy=.62,anchor=(1,1),flip=bool(i),tint=(.84,.80,.78),z=z)
    L=1500*.42; X=share-26                      # the sole and the share are IN the earth: a bank of clods lies over them, a curl rolls off the blade, the wheel presses its own small heap
    S.sprite(P2+'earthbank.png',X,y+36,scale=.42,anchor=(1,1),z=z); S.sprite(P2+'earthbank.png',X-L+40,y+40,scale=.42,anchor=(1,1),z=z,flip=True)
    S.sprite(P2+f'curl{int(p*8)%3}.png',share+8,y+38,scale=.44,anchor=(.62,1),z=z,shadow=.3,shadow_blur=5,shadow_off=(2,3)); S.sprite(P2+'earthbank.png',px+862*k,y+31,scale=.30,anchor=(.5,1),crop=(.1,.25,.32,1.),z=z)
    r=np.random.RandomState(9); n=22; f=((p*1.5+r.rand(n))%1); q=np.stack([share-6-f*r.uniform(10,70,n),y-14-np.sin(f*np.pi)*r.uniform(6,30,n)],1); S.points(q,np.stack([r.uniform(4,10,n),r.uniform(3,7,n)],1),(.33,.19,.10,.95),rot=f*300,z=z)
    rig(S,'plough',t).draw(x,y,834*k,t=t,pose=add(dict(walk(p,GO/128.,.62,3),armL=0,armR=0),dict(torso=4+1.8*sin(p*5.65),head=2.5*sin(p*2.8))),seed=1,z=z,shadow=.42,shadow_blur=9,shadow_off=(5,7),**FX)
def sower(S,t):
    p=step(t); z=520; x=-452+19*p; y=152; u=(p*.62)%1; sw=sin(u*2*math.pi); ground(S,x,y+1,92,12,z=z); po=dict(walk(p,.8,.7,2),armL=13*sw,armR=0,head=3*sin(p*2),torso=2.5*sw); W=rig(S,'sower',t); M=W.solve(x,y,196,po,t=t,seed=5); hx,hy=W.point(M,'armL',26,196)
    W.draw(x,y,196,t=t,pose=po,seed=5,z=z,shadow=.35,shadow_blur=6,shadow_off=(3,4),**dim(S,t,.12,.22,.08)); r=np.random.RandomState(3); q=[]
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
    p=step(t); z=890; q=dict(z=z,anchor=(.5,1),shadow=.3,shadow_blur=4,shadow_off=(2,2));
    for i,(n,x,y,h,f) in enumerate((('sheep1',2430,122,22,0),('sheep3',2462,120,22,1),('sheep2',2490,124,24,0),('lamb1',2448,126,14,1),('sheep2',2652,121,20,1),('lamb2',2696,124,12,0))): S.sprite(C+'v2/'+n+'.png',x+4*int(p*.5+i*.37),y,h=h,rot=2.*sin(p*1.7+i),flip=bool(f),**q)
def haze(S,t):
    """a warm veil of light over the middle distance"""
    k=1600/3600.; S.sprite(P2+'haze.png',S.cam[0]*k,-70,scale=1.,sx=2600/8.,sy=.60,z=2000,opacity=.34)
# ---- zone B ----
def river_acts(S,t):
    p=step(t); sk=slow(t); x=1185 if p<.125 else keys(t,[(0,1690),(3.4,1640),(6.,1330),(12,1240)]); S.sprite('assets/plates/s02/boat.png',x,214+2.2*sin(p*1.4),scale=.30,anchor=(.5,1),rot=.7*sin(p*1.1),z=430,shadow=.35,shadow_blur=8,shadow_off=(2,8),sat=1-.14*sk,tint=(1-.08*sk,1-.08*sk,1-.06*sk))
    for i,(n,x0,y,s,v,fl) in enumerate((('swan1',760,236,.50,-9,0),('swan2',842,226,.44,5,1))): S.sprite(C+'v2/'+n+'.png',x0+v*p,y+1.2*sin(p*2+i),scale=s*(1 if i==0 else .92),sy=1 if i==0 else .94,flip=bool(fl),anchor=(.5,1),z=400,shadow=.25,shadow_blur=5,shadow_off=(0,5),tint=(1-.34*sk,1-.29*sk,1-.20*sk))
def river(S,t): bankside(S,t); river_acts(S,t)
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
def painter(S,t):
    """fourteen strokes: load the brush at the pot, then pull it across; the paint appears under the tip. 4.1 to 7.5 she steps back to look, and stays there while the page falls."""
    p=step(t); y=334; H=386; q_=H/430.; s=H/2135; ex=1262+(1188-180-966)*s; ey=y-2060*s+(140-176)*s; back=ramp(p,4.125,4.5)-ramp(p,7.25,7.5); x=1262-62*back; lift=-5*abs(sin(p*12.5)) if 0<back<1 else 0
    ground(S,x+6,y+2,206,22); ground(S,1410,y+4,170,17); S.sprite(C+'easel_0.png',ex,ey,scale=s,anchor=(0,0),shadow=.42,shadow_blur=10,shadow_off=(6,8))
    n=sum(1 for q in T_STR if p>=q); k=n-1; u=0.; act=False
    if n: i=int(round((p-T_STR[k])*8)); act=i<4; u=min(1.,i/3.)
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
def stage(S,t):
    p=step(t); knoll(S); blooms(S,t); zonec.stage(S,t); flock(S,t); painter(S,t); poet(S,t); page_fall(S,t); zonec.actors(S,t); near=p>=dg.FLEE; (dg.draw(S,t) if not zonec.under(p) and not near else None); dg.butterfly(S,t); zonec.front(S,t); (dg.draw(S,t) if near else None)      # when it bolts it runs in front of the snail, not behind it
def curve(K):
    """smooth camera path through its keys, never overshooting (monotone cubic)"""
    x,y=map(np.array,zip(*[(float(a),float(b)) for a,b in K])); h=np.diff(x); d=np.diff(y)/h; m=np.zeros(len(x))
    for i in range(1,len(x)-1): m[i]=0 if d[i-1]*d[i]<=0 else 3*(h[i-1]+h[i])/((2*h[i]+h[i-1])/d[i-1]+(h[i]+2*h[i-1])/d[i])
    m[0],m[-1]=d[0],d[-1]
    def f(t): i=int(np.clip(np.searchsorted(x,t)-1,0,len(h)-1)); u=min(1,max(0,(t-x[i])/h[i])); return float(y[i]*(1+2*u)*(1-u)**2+m[i]*h[i]*u*(1-u)**2+y[i+1]*u*u*(3-2*u)+m[i+1]*h[i]*u*u*(u-1))
    return f
# ---- two clocks. The film time t; and the STORY time q=warp(t), in which dog.py and zonec.py are written (scene 18 uses them too). Fourteen poses of waiting are left out, one by one, so that his hurt face can stay:
# the dog that waits for the page (8), one of the cap in the air, one pat on the bald head, one of the digger staring at the pig, four of the seated Fool.
SKIP=(3.,5.5,5.75,6.,6.125,6.375,6.5,6.75,7.125, 9.625,10.375,10.75,10.875, 13.25,13.5,13.625,14.125,14.25,14.375)
POSES=[k/8. for k in range(200) if k/8. not in SKIP]
def warp(t): k=int(math.floor(t*8+1e-6)); return POSES[k]+(t-k/8.)
assert abs(warp(zonec.TADA-zonec.LATE)-zonec.TADA)<1e-6
_W=[(0,0),(2.9,2.9),(3.3,3.425),(5.275,5.4),(6.275,7.4),(8.175,9.3),(8.925,10.175),(9.3,10.8),(9.85,11.475),(11.56,13.275),(11.74,13.6),(12.4,14.775),(13.5,15.875)]
def film(q): return float(np.interp(q,[b for a,b in _W],[a for a,b in _W]))      # when a camera key of the story comes in the film
def path(old,new): return curve([(film(q),v) for q,v in old]+new)
# 0 the wide valley of scene 01; it sinks and closes in on the dog at once and runs with it; rests: the page (5.4 to 6.2), the hat (7.9 to 9.9), the snail (12 to 12.8), his trick (13.5 to 15.4): there it goes nearer to the three men, the open hand between them and him; and in to his face
LEND=zonec.WY-1240*zonec.WK+645*zonec.WK-250*(1/zonec.WK-1)      # so that the wood comes to stand exactly as scene 03 finds it
ZOOM=path([(0,1.),(.4,1.03),(1.5,1.32),(2.5,1.42),(3.5,1.40),(4.4,1.24),(5.4,1.22),(7.1,1.24),(8.0,1.10),(8.8,1.24),(9.7,1.26),(10.5,1.46),(11.2,1.47),(11.75,1.24),(12.4,1.42),(13.4,1.90),(14.55,1.90),(15.1,1.42),(15.9,1.50)],[(13.95,1.60),(14.25,1.72),(14.6,1.74),(14.875,1.71),(15.3,1.15),(16.9,1.15),(17.45,1.),(18.25,1.),(18.8,1/zonec.WK),(19,1/zonec.WK)])
CAM=path([(0,0),(.5,6),(1,40),(1.5,165),(2,380),(2.5,620),(3,835),(3.5,955),(4,1190),(4.5,1450),(5,1690),(5.4,1868),(5.8,1880),(7.0,1888),(7.4,1960),(8.2,2560),(8.7,2800),(9.0,2822),(9.7,2836),(10.5,3000),(11.2,3020),(11.35,3032),(11.8,3130),(12.45,3560),(13.35,3822),(14.55,3846),(15.15,3560),(15.875,3400)],[(13.95,3330),(14.25,3268),(14.6,3270),(14.875,3318),(15.3,3408),(16.0,3412),(16.15,3402),(16.35,3402),(16.5,3424),(16.88,3428),(17.45,3640),(18.05,3846),(18.25,3850)])
LOW=path([(0,0),(.4,4),(1.5,72),(2.6,78),(3.4,64),(4.6,6),(5.4,0),(12.4,0),(13.5,22),(14.55,22),(15.15,0),(15.875,-8)],[(13.95,-28),(14.25,-52),(14.6,-55),(14.875,-50),(15.3,38),(16.0,30),(16.7,31),(16.9,34),(17.45,0),(18.25,0),(18.8,LEND),(19,LEND)])      # low over the field with the dog; down to the ground with the Fool; up to his face
DOLLY=curve([(0,0),(14.875,0),(15.3,600),(16.2,640),(16.75,640),(16.875,612),(17.0,500),(17.125,350),(17.25,190),(17.5,0),(19,0)])      # the camera goes in to him, past the others, and creeps nearer still while his face stays as it is
_L=zonec.LEAD; _D=zonec.DROP-zonec.LATE; zonec.ANCH[:]=[CAM(_D),250*(ZOOM(_D)-1)+LOW(_D)]
zonec.WOOD=curve([(17.9,170),(18.25,170),(18.375,120),(18.5,-130),(18.625,-760),(18.8,-1060-_L+300),(18.958,-1060-_L)])      # left edge of the wood on screen, from 18.25 on; scene 03 takes over at -1060-LEAD with the same speed
_CAM=CAM
def CAM(t): return _CAM(t) if t<18.25 else zonec.WX-zonec.WOOD(min(t,18.958))/ZOOM(t)      # the camera goes with him, and on
def cam(t): return CAM(t)
def _at(t): return CAM(t),250*(ZOOM(t)-1)+LOW(t),DOLLY(t),ZOOM(t)
zonec.CAMAT=lambda q:_at(q-zonec.LATE)
SET=dict(valley.PLANES); SET['field']=(valley.P+'field3.png',)+valley.PLANES['field'][1:]; SET['near_tree']=(valley.P+'near_grass.png',4900,436,.86,-200,0,0)
def _move(n,dx=0,dy=0): f,x,y,s_,z,h,fl=SET[n]; SET[n]=(f,x+dx,y+dy,s_,z,h,fl)
_move('cliff',550,0); _move('july',330,70)               # open sky and pale river behind the Fool's head
def draw(S,t):
    zm=ZOOM(t); S.edge=old(t); S.camera(x=cam(t),y=250*(zm-1)+LOW(t),z=DOLLY(t),zoom=zm); S.film=t; t=warp(t); S.post.update(paper=.30,vig=.26+.10*(slow(t)-ramp(t,4.2,5.2)),sat=1.0,contrast=1.04,gain=(1.025,1.0,.955))
    k=slow(t); far_k=k*(1-ramp(t,4.3,5.6)); h=lambda n,q,a=0.:dict(flat=SET[n][5]+q*k+.05*far_k,sat=1-.10*k-a*far_k)
    fx=dict(far=h('far',.03),castle=h('castle',.20,.12),patmos=h('patmos',.24,.10),cliff=h('cliff',.15),july=h('july',.14),clump_far=dict(sat=1-.2*far_k),clump_b=dict(sat=1-.10*k),clump_a=dict(tint=(1-.12*k,)*3,sat=1-.25*k),bank=dict(sat=1-.22*far_k,tint=(1-.13*far_k,)*3),bank2=dict(sat=1-.22*far_k,tint=(1-.13*far_k,)*3),hedge=dict(sat=1-.35*k,tint=(1-.14*k,)*3),water=dict(tint=(1-.20*far_k,1-.17*far_k,1-.12*far_k)),field=dict(tint=(1-.20*k,1-.21*k,1-.20*k),sat=1-.15*k))
    q=ramp(t,.04,.9)                               # the inked planes and the little cities come in over the first second, so that frame 0 is the picture scene 01 ends on
    if q<1: S.V.update({n:S.V[n+'_soft'] for n in INKED})
    else: S.V.update({n:S.V[n+'_ink'] for n in INKED})
    if S.film>14.9: fx['patmos']['opacity']=0.      # the great rock would look over the roof in the last wide view
    acts=dict(far=far,mid=mid_acts,river=river,field=team,stage=stage,front=lambda S,t:(dg.butterfly(S,t,True),zonec.closing(S,t))); order=valley.ORDER
    def over(S,t,n):
        if 0<q<1: valley.plane(S,{n:S.V[n+'_ink']},n,SET,**{**fx[n],'opacity':q,'shadow':0})
        if n=='far' and q>0: towns(S,q)
    acts.update({'ink_'+n:(lambda S,t,n=n:over(S,t,n)) for n in INKED}); valley.ORDER=[x for n in order for x in ([n,'@ink_'+n] if n in INKED else [n])]
    try: valley.draw_valley(S,t,S.V,acts=acts,planes=SET,skip=('near_branch','flowers'),fx=fx)
    finally: valley.ORDER=order
TOWNS=[(228,-26,0,.215,0),(585,-62,1,.27,0),(1075,-30,0,.23,1),(1345,-60,1,.25,1)]
def towns(S,q):
    for x,y,i,k,f in TOWNS: S.sprite(P2+f'town{i}.png',x,y,scale=k,flip=bool(f),anchor=(.5,1),z=5200,opacity=q,tint=(.80,.86,.92),flat=.34,flatcol=(.60,.72,.82),sat=.80)
