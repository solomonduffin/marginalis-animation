"""The acting of the king in the wide shots: one dictionary for each held pose. Places are screen units for a figure 372 high, from the point on the floor under him.
Keys: actor.py. x = where he stands (tower floor -252..252); c1,c2 capes; cl = lean of the Compass he carries."""
import numpy as np, math
from kit.motion import *
import actor as Ac, king as Kg, world as Wd
K=lambda **k:k
def pose(b,**k): return {**b,**k}
# ---------------------------------------------- the tearing page
crouch=K(x=-122,hx=-10,hy=40,lean=17,head=4,crest=18,fL=(48,2),fR=(-44,6),tL=0,tR=0,hL=(34,-196),hR=(-82,-150),eL=1.,eR=1.,sk=-8,fw=.18,ls=.90,c1=-26,c2=-40,cl=50)
shield=K(x=-140,hx=-18,hy=32,lean=-27,head=4,crest=-30,fL=(66,-8),fR=(-50,8),tL=24,tR=0,hL=(-2,-318),hR=(-126,-172),eL=1.,eR=1.,sk=-30,fw=.24,ls=.92,c1=-82,c2=-104,cl=62)
half=pose(shield,x=-132,hx=-14,hy=40,lean=-4,head=8,crest=30,fL=(56,-2),tL=8,hL=(44,-262),hR=(-104,-158),sk=-18,c1=-58,c2=-76,cl=56)
sag=pose(shield,hy=44,lean=-14,head=10,crest=10,fL=(52,0),tL=4,hL=(12,-296),hR=(-108,-140),sk=-6,ls=.88,c1=-30,c2=-46,cl=54)
drag=K(x=-108,hx=22,hy=34,lean=-55,head=-34,crest=34,fL=(124,2),fR=(160,-50),tL=30,tR=-18,hL=(-79,-238),hR=(-88,-200),eL=1.,eR=1.,sk=66,fw=.26,ls=.88,c1=78,c2=101,cl=-30)
reach=pose(drag,x=-120,hx=-2,hy=30,lean=-30,head=-12,crest=6,fL=(40,2),fR=(74,-2),tL=8,tR=10,sk=30,c1=38,c2=60)                    # the passing pose: he has turned and got hold of it, the cape begins to fill
kneel=K(x=-104,hx=-4,hy=66,lean=24,head=12,crest=8,fL=(44,2),fR=(-62,6),tL=0,tR=-20,hL=(58,-70),hR=(-70,-124),eL=1.,eR=1.,sk=-4,fw=.22,ls=.80,c1=6,c2=-14,cl=44)
rise=K(x=-104,hx=-2,hy=24,lean=9,head=-2,crest=2,fL=(28,2),fR=(-34,4),tL=0,tR=0,hL=(44,-118),hR=(-56,-138),eL=-1.,eR=1.,sk=0,fw=.10,ls=.93,c1=-10,c2=-20,cl=38)
stare=K(x=-104,hx=0,hy=3,lean=-3,head=-20,crest=-8,fL=(17,2),fR=(-15,3),tL=0,tR=0,hL=(34,-142),hR=(-44,-148),eL=-1.,eR=1.,sk=2,fw=.02,ls=1.,c1=-9,c2=-16,cl=33)
# ---------------------------------------------- the great circle (his left hand is on the Compass: hL comes from there)
proud=K(x=-104,hx=0,hy=0,lean=2,head=-6,crest=0,fL=(24,2),fR=(-28,4),tL=0,tR=0,hR=(-34,-176),eR=1.,eL=1.,sk=-13,fw=.12,ls=1.,c1=-57,c2=-80)
dip=pose(proud,hx=8,hy=30,lean=13,head=10,crest=16,hR=(-60,-140),sk=-8,ls=.93)
up=pose(proud,hx=-8,hy=-2,lean=-13,head=-16,crest=-14,fR=(-36,4),hR=(-92,-300),sk=-18,c1=-66,c2=-92)
stab=pose(proud,hx=8,hy=40,lean=20,head=10,crest=20,fL=(44,2),fR=(-56,4),hR=(-104,-268),sk=-20,fw=.22,ls=.90,c1=-84,c2=-108)
draw_=pose(proud,hx=6,hy=22,lean=14,head=20,crest=8,fL=(34,2),fR=(-42,4),hR=(-84,-196),sk=-12,ls=.95,c1=-60,c2=-82)
look=pose(draw_,hy=14,lean=10,head=24,crest=2,hR=(-30,-172),c1=-40,c2=-58)
nope=pose(proud,hy=4,lean=-6,head=2,crest=-20,hR=(-26,-176),c1=-44,c2=-62)
push=pose(proud,hx=-6,hy=2,lean=-10,head=-12,crest=-12,fL=(34,2),fR=(-42,4),hR=(-98,-296),sk=-18,fw=.18,c1=-66,c2=-92)
swell=pose(push,hx=-4,hy=-3,lean=-17,head=-24,crest=-20,fL=(28,2),fR=(-34,4),hR=(-88,-326),sk=-22,c1=-80,c2=-104)
def between(p,L,tr=.25):
    """held poses: each stays until tr before the next one begins, then goes there in two steps"""
    for (a,q),(b,r) in zip(L,L[1:]):
        if p<b-1e-6: return q if p<=b-tr+1e-6 else mix(q,r,ease_out((p-b+tr)/tr)*.9)
    return L[-1][1]
def mix(a,b,u): return {k:(tuple(np.array(a[k],float)*(1-u)+np.array(b[k],float)*u) if isinstance(a[k],tuple) else a[k] if k in('eL','eR') else a[k]*(1-u)+b[k]*u) for k in a if k in b}
def wob(p,q,a):
    """he trembles: whole body, never the feet"""
    if a<=0: return q
    w=lambda f,k,s=0: a*k*math.sin(p*f+s); r=dict(q); r['lean']+=w(17,2.2); r['head']+=w(23,2.6,1); r['hy']+=w(19,2.); r['sk']+=w(13,5); r['c1']+=w(9,5); r['c2']+=w(11,6,2); return r
def compassM(S,point,lean,sc,open_=24,gl=.6):
    """the Compass seen from its other side (arc to the left)"""
    s=Wd.CS*sc; r=math.radians(lean); L=math.hypot(855,2523)*s; a=Wd.HA+r; hx,hy=point[0]-L*math.cos(a),point[1]+L*math.sin(a); f=dict(gild=.35,glint=gl,shadow=.45,shadow_off=(4,7),shadow_blur=6); ab=a+math.pi-math.radians(open_); aB=math.atan2(2502,862)
    S.sprite(S.c_B,hx,hy,scale=s,rot=-math.degrees(ab-aB),flip=True,anchor=(78/955,-52/2460),**f); S.sprite(S.c_A,point[0],point[1],scale=s,rot=-lean,flip=True,anchor=(16/2058,2575/2583),**f); S.sprite(S.c_J,hx,hy,scale=s,rot=-lean,flip=True,anchor=(.512,.471),**f)
    return lambda k:(point[0]+(hx-point[0])*k,point[1]+(hy-point[1])*k)
def play(S,t,q,y=114.,kind='carry',**kw):
    """carry: the Compass in his right hand; hang: he hangs on to it with both hands, it sticks in the floor at his left (facing left)"""
    x=q['x']
    if kind=='carry':
        hold=('front',lambda f: Kg.held(S,t,f['R'],q['cl'],f=q.get('gf',.70),sc=.72,open_=q.get('op',20))); return Ac.actor(S,t,x,y,dict(q,gR=q['cl']),gripR=True,front='L',hold=hold,capes=((q['c1'],1.,.90),(q['c2'],.76,.76)),**kw)
    pt=(q.get('px',-233.),y-6.); on={}
    hold=('front',lambda f: compassM(S,pt,q['cl'],.86)); a=Wd.HA+math.radians(q['cl']); L=math.hypot(855,2523)*Wd.CS*.86; on=lambda k:(pt[0]-L*k*math.cos(a)-x,pt[1]+L*k*math.sin(a)-y)
    return Ac.actor(S,t,x,y,dict(q,hL=on(.97),hR=on(.80),gL=10,gR=14),flip=False,gripL=True,gripR=True,front='RL',hold=hold,capes=((q['c1'],1.,.94),(q['c2'],.76,.80)),**kw)
def show(S,t,n,x,y,**kw):
    q=dict(globals()[n]); dx=x-q['x']; q['x']=x; sw=dict(eyes='wide')
    if 'hL' not in q: q.update(hL=(66,-190),cl=-21,gf=.62)
    if n in('drag','reach'): q['px']=-233+dx; return play(S,t,q,y,'hang',face='shock',swap=sw,wind=1.1,wave=1.2,**kw)
    if n=='stare' or n=='rise': q.update(gf=.84,op=9)
    return play(S,t,q,y,face='shock',swap=sw,wind=.8,wave=.8 if n!='stare' else .3,**kw)
