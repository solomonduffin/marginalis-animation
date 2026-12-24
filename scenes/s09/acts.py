"""The acting of the king in the wide shots: one dictionary for each held pose. Places are screen units for a figure 372 high, from the point on the floor under him.
Keys: actor.py. x = where he stands (tower floor -252..252); c1,c2 capes; cl = lean of the Compass he carries."""
import numpy as np, math
from kit.motion import *
import actor as Ac, king as Kg, world as Wd
K=lambda **k:k
def pose(b,**k): return {**b,**k}
# ---------------------------------------------- the tearing page
crouch=K(x=-122,hx=-10,hy=40,lean=17,head=4,crest=18,fL=(48,2),fR=(-44,6),tL=0,tR=0,hL=(56,-176),hR=(-82,-150),eL=-1.,eR=1.,sk=-8,fw=.18,ls=.90,c1=-26,c2=-40,cl=50)
shield=K(x=-140,hx=-18,hy=32,lean=-27,head=4,crest=-30,fL=(66,-8),fR=(-50,8),tL=24,tR=0,hL=(-2,-318),hR=(-126,-172),eL=1.,eR=1.,sk=-30,fw=.24,ls=.92,c1=-82,c2=-104,cl=62)
half=pose(shield,x=-132,hx=-14,hy=40,lean=-4,head=8,crest=30,fL=(56,-2),tL=8,hL=(44,-262),hR=(-104,-158),sk=-18,c1=-58,c2=-76,cl=56)
sag=pose(shield,hy=44,lean=-14,head=10,crest=10,fL=(52,0),tL=4,hL=(12,-296),hR=(-108,-140),sk=-6,ls=.88,c1=-30,c2=-46,cl=54)
drag=K(x=-42,hx=18,hy=46,lean=-57,head=11,crest=34,fL=(124,2),fR=(160,-50),tL=30,tR=-18,hL=(-79,-238),hR=(-88,-200),eL=1.,eR=1.,sk=66,fw=.26,ls=.88,c1=78,c2=101,cl=-34)
blown=pose(shield,x=-134,lean=-36,hx=-26,head=-4,crest=-40,hL=(-14,-316),fL=(76,-26),tL=40,c1=-88,c2=-112)
turn=K(x=-100,hx=2,hy=30,lean=-20,head=8,crest=22,fL=(52,-10),fR=(-34,4),tL=14,tR=0,hL=(-60,-250),hR=(-66,-236),eL=1.,eR=1.,sk=8,fw=.22,ls=.90,c1=6,c2=18,cl=-14)                    # the passing pose: he swings the Compass over and stabs it into the floor
reach=pose(drag,x=-59,hx=-6,hy=34,lean=-34,head=8,crest=6,fL=(40,2),fR=(74,-2),tL=8,tR=10,sk=30,c1=38,c2=60)                    # the passing pose: he has turned and got hold of it, the cape begins to fill
land=K(x=-74,hx=2,hy=78,lean=-8,head=26,crest=30,fL=(48,3),fR=(-38,5),tL=0,tR=0,hL=(-79,-150),hR=(-88,-170),eL=1.,eR=1.,sk=4,fw=.30,ls=.70,c1=16,c2=30,cl=-24)                          # he comes down on both feet, deep in the knees, both hands on the Compass
pluck=K(x=-92,hx=2,hy=30,lean=-12,head=6,crest=6,fL=(36,3),fR=(-32,5),tL=0,tR=0,hL=(-79,-200),hR=(-88,-210),eL=1.,eR=1.,sk=2,fw=.16,ls=.90,c1=4,c2=12,cl=-20)
kneel=K(x=-104,hx=-4,hy=66,lean=24,head=12,crest=8,fL=(44,2),fR=(-62,6),tL=0,tR=-20,hL=(58,-70),hR=(-70,-124),eL=1.,eR=1.,sk=-4,fw=.22,ls=.80,c1=-20,c2=-34,cl=-62,gf=.74,op=12)
rise=K(x=-104,hx=-2,hy=24,lean=9,head=-2,crest=2,fL=(28,2),fR=(-34,4),tL=0,tR=0,hL=(44,-118),hR=(-56,-138),eL=-1.,eR=1.,sk=0,fw=.10,ls=.93,c1=-10,c2=-20,cl=-55,gf=.82,op=10)
stare=K(x=-104,hx=0,hy=5,lean=-3,head=-20,crest=-8,fL=(27,1),fR=(-19,4),tL=0,tR=0,hL=(42,-141),hR=(-46,-150),eL=-1.,eR=1.,sk=2,fw=.02,ls=1.,c1=-9,c2=-16,cl=-50,gf=.86,op=9)
# ---------------------------------------------- the great circle (his left hand is on the Compass: hL comes from there)
proud=K(x=-104,hx=0,hy=0,lean=2,head=-6,crest=0,fL=(24,2),fR=(-28,4),tL=0,tR=0,hR=(-34,-176),eR=1.,eL=1.,sk=-13,fw=.12,ls=1.,c1=-57,c2=-80)
dip=pose(proud,hx=8,hy=30,lean=13,head=10,crest=16,hR=(-60,-140),sk=-8,ls=.93)
up=pose(proud,x=-94,hx=-8,hy=-2,lean=-13,head=-16,crest=-14,fR=(-36,4),hR=(-128,-262),sk=-18,c1=-66,c2=-92)
stab=pose(proud,hx=8,hy=40,lean=20,head=10,crest=20,fL=(44,2),fR=(-56,4),hR=(-104,-268),sk=-20,fw=.22,ls=.90,c1=-84,c2=-108)
draw_=pose(proud,hx=6,hy=22,lean=14,head=20,crest=8,fL=(34,2),fR=(-42,4),hR=(-84,-196),sk=-12,ls=.95,c1=-60,c2=-82)
look=pose(draw_,hy=14,lean=10,head=24,crest=2,hR=(-66,-158),c1=-40,c2=-58)
nope=pose(proud,hy=4,lean=-6,head=2,crest=-20,hR=(-26,-176),c1=-44,c2=-62)
press=pose(proud,x=-106,hx=4,hy=44,lean=20,head=26,crest=24,fL=(44,2),fR=(-58,4),hR=(34,-196),eR=-1.,sk=-6,fw=.2,ls=.88,c1=-22,c2=-38)
push=pose(proud,x=-84,hx=-6,hy=2,lean=-10,head=-12,crest=-12,fL=(34,2),fR=(-42,4),hR=(-128,-262),sk=-18,fw=.18,c1=-66,c2=-92)
swell=pose(push,x=-80,hx=-4,hy=-3,lean=-17,head=-24,crest=-20,fL=(28,2),fR=(-34,4),hR=(-126,-284),sk=-22,c1=-80,c2=-104)
def tear_act(p):
    """17.0 bent over the hole, 17.375 thrown back, the arm between face and light; 19.125 the light has his cape, he hangs on; 20.75 it lets go; 21.25 he stands and stares. Returns pose, kind, face, swap, wind"""
    W=dict(eyes='own',brows='wild',mouth='o')          # the gold goes out of his eyes: they are his own again
    if p<17.125: return blown,'carry','shock',W,1.
    if p<17.375: return wob(p,shield,1.3),'carry','shock',W,1.
    if p<17.5: return pose(blown,x=-142),'carry','shock',W,1.          # the second blow: the rips are over the parapet
    if p<18.625: return wob(p,pose(shield,x=-146),1.),'carry','shock',W,1.          # he shields himself while the whole page is seen
    if p<21.25: p=p-.375                             # turning, hanging on and landing come 0.375 later than the numbers below say
    if p<18.375: return wob(p,sag,.6),'carry','shock',W,.6
    if p<18.5: return pose(turn,px=-168.,py=-64.),'hang','shock',W,.7
    if p<18.75: return reach,'hang','shock',W,.9
    if p<20.375:                                     # three pulls (18.75, 19.25, 19.75): each time he slips nearer to the light and the Compass leans further; at the third his right hand is torn off
        n=int((p-18.75)/.5+1e-6); u=(p-18.75)%.5; q=pose(drag,x=drag['x']+13*n,px=-209.+8*n,cl=drag['cl']-2.5*n,lean=drag['lean']-3*n)
        if n==2: q=pose(q,loose=True,hR=(58,-352) if u<.24 else (72,-340),head=q['head']+4)
        if u<.12: q=pose(q,x=q['x']+10,lean=q['lean']-7,fR=(172,-74),hy=q['hy']-8,sk=q['sk']+12,crest=48)
        return wob(p,q,1.),'hang','shock',dict(W,eyes='wide' if n!=1 else 'tight'),1.2
    if p<20.5: return pose(reach,x=-52,px=-193.,cl=-32,lean=-22,head=14,sk=14,c1=14,c2=30,hy=48,ls=.84),'hang','worry',dict(eyes='tight',brows='sad',mouth='wobble'),.4          # the pull is gone, the cape falls
    if p<20.625: return pose(land,px=-186.),'hang','worry',dict(eyes='closed',brows='sad',mouth='wobble'),.25
    if p<20.75: return pose(pluck,px=-178.,py=-26.),'hang','worry',dict(eyes='wide',brows='up',mouth='flat'),.2          # he pulls it out
    if p<20.875: return rise,'carry','wonder',dict(eyes='wide',brows='up',mouth='flat'),.2
    u=0. if p<21.5 else .45 if p<21.625 else .8 if p<21.75 else 1.; w=dict(eyes='wide',brows='up',mouth='o' if p>=21.5 else 'flat')          # his free hand rises, open, towards the light
    return pose(stare,head=stare['head']-3*u,lean=stare['lean']+4*u,hL=(42+58*u,-141-165*u),eL=-1. if u<.4 else 1.,c1=stare['c1']+4*math.sin(p*3),sk=2+2*math.sin(p*2.6)),'carry','wonder',w,.25
def circle_act(p,c=None):
    """the great circle. c: angle of the drawing point (radians) while he draws. Returns pose, face, swap, part of the leg he holds"""
    if p<3.75: return proud,'mad',None,.60
    if p<4.0: return mix(proud,dip,.6),'mad',None,.60
    if p<4.25: return dip,'mad',None,.58
    if p<4.375: return mix(dip,up,.5),'mad',None,.56
    if p<5.0: return (up if p<4.8 else pose(up,lean=-17,hy=-5,crest=-26)),'mad',None,.52
    if p<5.25: return stab,'mad',None,.56
    if p<5.875:                                      # the first circle, a small one: he follows it with his whole head
        u=(p-5.25)/.625; a=6.283*u; return pose(draw_,lean=14+5*math.cos(a),head=20+5*math.cos(a),hx=6+4*math.cos(a)),'mad',None,.58
    if p<6.25: return look,'mad',None,.60         # it is closed. he looks at it
    if p<6.5: return nope,'mad',None,.60                               # it is not enough
    if p<6.625: return mix(nope,push,.5),'mad',None,.60
    if p<7.35 or c is None and p<11.: return push,'mad',None,.60
    if p<11.5:
        u=smooth(prog(p,7.35,8.)); C,Q=math.cos(c),math.sin(c); return pose(push,lean=push['lean']+u*15*C,hx=push['hx']+u*9*C,hy=push['hy']+u*(8+6*Q),head=push['head']+u*(12+16*Q),hR=(-126+u*(8-8*C),-262+u*(24+50*Q)),c1=push['c1']+u*14*Q,c2=push['c2']+u*16*Q,sk=push['sk']+u*9*C),'mad',None,.60
    if p<12.: return mix(push,pose(swell,lean=-6,hy=14,head=2),.5+.5*prog(p,11.5,11.875)),'mad',None,.60
    if p<12.25: return swell,'mad',None,.60                             # it is closed: he swells with pride, until we are near him
    if p<12.5: return mix(swell,press,.5),'mad',None,.60
    if p<12.75: return press,'mad',None,.60                             # both hands on the Compass
    d=1. if p<12.875 else 2.; return wob(p,pose(press,lean=press['lean']+5*d,hy=press['hy']+9*d,crest=30),.5),'mad',None,.60          # he leans his whole weight on it, twice, and it goes in
def mix(a,b,u): return {k:(tuple(np.array(a[k],float)*(1-u)+np.array(b[k],float)*u) if isinstance(a[k],tuple) else a[k] if k in('eL','eR') else a[k]*(1-u)+b[k]*u) for k in a if k in b}
def wob(p,q,a):
    """he trembles: whole body, never the feet"""
    if a<=0: return q
    w=lambda f,k,s=0: a*k*math.sin(p*f+s); r=dict(q); r['lean']+=w(17,2.2); r['head']+=w(23,2.6,1); r['hy']+=w(19,2.); r['sk']+=w(13,5); r['c1']+=w(9,5)
    if 'c2' in r: r['c2']+=w(11,6,2)
    return r
def compassM(S,point,lean,sc,open_=24,gl=.6):
    """the Compass seen from its other side (arc to the left)"""
    s=Wd.CS*sc; r=math.radians(lean); L=math.hypot(855,2523)*s; a=Wd.HA+r; hx,hy=point[0]-L*math.cos(a),point[1]+L*math.sin(a); f=dict(gild=.35,glint=gl,shadow=.45,shadow_off=(4,7),shadow_blur=6); ab=a+math.pi-math.radians(open_); aB=math.atan2(2502,862)
    S.sprite(S.c_B,hx,hy,scale=s,rot=-math.degrees(ab-aB),flip=True,anchor=(78/955,-52/2460),**f); S.sprite(Wd.legA(S,open_),point[0],point[1],scale=s*2,rot=-lean,flip=True,anchor=(16/2058,2575/2583),**f); S.sprite(S.c_J,hx,hy,scale=s,rot=-lean,flip=True,anchor=(.512,.471),**f)
    return lambda k:(point[0]+(hx-point[0])*k,point[1]+(hy-point[1])*k)
def play(S,t,q,y=114.,kind='carry',**kw):
    """carry: the Compass in his right hand; hang: he hangs on to it with both hands, it sticks in the floor at his left (facing left)"""
    x=q['x']
    if kind=='carry' and q.get('gf'):                 # arms down: the Compass trails at his side, seen from its other side, so that it does not cross his body
        gf=q['gf']; a=Wd.HA+math.radians(q['cl']); L=math.hypot(855,2523)*Wd.CS*.72
        hold=('front',lambda f: compassM(S,(f['R'][0]+gf*L*math.cos(a),f['R'][1]-gf*L*math.sin(a)),q['cl'],.72,open_=q.get('op',10))); return Ac.actor(S,t,x,y,dict(q,gR=20.),gripR=True,front='L',hold=hold,capes=((q['c1'],1.,.90),(q['c2'],.76,.76)),**kw)
    if kind=='carry':
        hold=('front',lambda f: Kg.held(S,t,f['R'],q['cl'],f=q.get('gf',.70),sc=.72,open_=q.get('op',20))); return Ac.actor(S,t,x,y,dict(q,gR=q['cl']),gripR=True,front='L',hold=hold,capes=((q['c1'],1.,.90),(q['c2'],.76,.76)),**kw)
    pt=(q.get('px',-209.),y-6.+q.get('py',0.)); on={}
    hold=('front',lambda f: compassM(S,pt,q['cl'],.86,open_=19)); a=Wd.HA+math.radians(q['cl']); L=math.hypot(855,2523)*Wd.CS*.86; on=lambda k:(pt[0]-L*k*math.cos(a)-x,pt[1]+L*k*math.sin(a)-y)
    lo=bool(q.get('loose')); return Ac.actor(S,t,x,y,dict(q,hL=on(.86 if lo else .77),gL=10,**(dict(sR=(-60,-10)) if lo else dict(hR=on(1.0),gR=14,sR=(-190,-40)))),flip=False,gripL=True,gripR=not lo,front='L',hold=hold,capes=((q['c1'],1.,.94),(q['c2'],.76,.80)),**kw)
def show(S,t,n,x,y,**kw):
    q=dict(globals()[n]); dx=x-q['x']; sw=dict(eyes='wide')
    if n in('proud','dip','up','stab','draw_','look','nope','push','swell','press'):
        lf=86 if n=='up' else 34 if n in('proud','dip') else 0; return circle(S,t,q,(x+104.,80.),-23. if n!='up' else -29,.56,x=x+104+q['x'],y=y,gl=.5,sc=1.08,lift=lf,open_=42,act=dict(face='mad',wind=.8,wave=.8))
    q['x']=x
    if 'hL' not in q: q.update(hL=(66,-190),cl=-21,gf=.62)
    if n in('drag','reach'): q['px']=-209+dx; return play(S,t,q,y,'hang',face='shock',swap=sw,wind=1.1,wave=1.2,**kw)
    return play(S,t,q,y,face='shock',swap=sw,wind=.8,wave=.8 if n!='stare' else .3,**kw)
    
def circle(S,t,q,C,lean,f,behind=False,x=None,y=114.,**kw):
    """his left hand holds the leg of the planted Compass. kw goes to world.compass"""
    x=q['x'] if x is None else x; g,al=Kg.on_leg(C,lean,f,kw.get('sc',1.08),kw.get('lift',0.)); two=q['eR']<0; act=kw.pop('act',{}); W=kw.pop('pen',None)
    if behind: Wd.compass(S,t,C,lean,W,part='B',**kw)
    q=dict(q,hL=(g[0]-x,g[1]-y),gL=al)
    if two: g2,_=Kg.on_leg(C,lean,f+.16,kw.get('sc',1.08),kw.get('lift',0.)); q.update(hR=(g2[0]-x,g2[1]-y),gR=al,eR=1.,sR=(-150,-20))
    return Ac.actor(S,t,x,y,q,gripL=True,gripR=two,front='L',hold=('front',lambda f_: Wd.compass(S,t,C,lean,W,part='A' if behind else 'AB',**kw)),capes=((q['c1'],1.,.88),(q['c2'],.76,.76)),**act)
