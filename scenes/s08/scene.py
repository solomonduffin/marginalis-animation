"""s08 THE CITY OF EYES. A 0-7 the Marotte lands, the windows wake, the effigy passes; B 7-11 the poet and the flower; C 11-18 the high window, the mirror, the ring."""
from kit import *
import numpy as np, math, sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0,HERE); sys.path.insert(0,os.path.join(ROOT,'scenes','t_villagers'))
from eyes_table import table,small
from moves import MARCH,IDLE,VWALK
from crowd import Crowd
from kit.puppet import mat
DUR=18.0; TB,TC=7.0,11.0; K='assets/cut/s08/'; CAST='assets/cut/cast/'
G=dict(tint=(.80,.60,.47),sat=.60)                                             # the citizens' colours in this light
def setup(S):
    for n in('city','low','dtower','wall','wall_dark','heap','frame','cope','floor','column','window','leafwall','flower','petal','street','streak','streak0','ramp','rope','pin','disc','slot','banner','eye_white','eye_lid','eye_shut','eye_pup'): setattr(S,n,S.tex(K+n+'.png'))
    S.skyt=S.tex('assets/plates/s08/sky.png'); S.T_=np.array(table()+small()); S.nb=len(table()); S.beam=S.tex('assets/cut/s02/beam.png'); S.hats=[S.tex(CAST+f'hat_{n}.png') for n in('straw','mauve','grey')]+[S.tex('assets/cut/s02/cap_purple.png'),S.tex('assets/cut/s02/hat_pink.png')]; S.hoo=S.tex(CAST+'hat_of_order.png'); S.easel=S.tex('assets/cut/s02/easel_2.png'); S.book=S.tex('assets/cut/s02/book.png'); S.pot=S.tex('assets/cut/s02/pot.png'); S.basket=S.tex(CAST+'basket.png')
    S.fool=Puppet(S,'assets/cut/fool/motley'); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.marS=Puppet(S,'assets/cut/fool/marotte_short'); S.poet=Puppet(S,CAST+'poet_rig')
    S.names=['vil_overseer','vil_green','vil_yellow','vil_redhood','vil_pilgrim','sol_green','vil_redlady','sol_red','vil_pointer']; S.ppl={n:Puppet(S,CAST+n) for n in S.names+['trm_red','trm_pink']}
    S.sq=S.tex(np.full((8,8,4),255,np.uint8),key='sq'); y=np.linspace(-1,1,64); a=np.exp(-(np.abs(y)*2.6)**1.3)-math.exp(-2.6**1.3); im=np.zeros((64,8,4),np.uint8); im[...,:3]=255; im[...,3]=(a.clip(0,1)*255)[:,None]; S.glowt=S.tex(im,key='glowt'); w=np.full((16,8,4),255,np.uint8); w[0,:,3]=w[-1,:,3]=0; w[1,:,3]=w[-2,:,3]=130; S.white_=S.tex(w,key='wht'); r=np.zeros((1,256,4),np.uint8); r[...,:3]=(8,4,6); r[0,:,3]=(255*np.exp(-((np.linspace(-1,1,256))*1.9)**2)).astype(np.uint8); S.crowd=Crowd(S,S.names,seed=4)
    if type(S).__module__!='__main__': S.crowd.warm(235,('march',),('order',),order=True)
# ------------------------------------------------ small tools
def line(S,tex,a,b,w,z=0,**fx):
    d=math.hypot(b[0]-a[0],b[1]-a[1]); t=S.tex(tex); S.sprite(t,(a[0]+b[0])/2,(a[1]+b[1])/2,scale=1,sx=d/t.size[0],sy=w/t.size[1],rot=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),z=z,**fx)
def dot(S,x,y,w,h,col,a,z=0,blend='over'): S.points([[x,y]],[[w,h]],(*col,a),z=z,blend=blend)
def veil(S,y0,y1,col,a,z=0,up=False):
    """a soft curtain of dark, 0 at y0 and full at y1"""
    S.sprite(S.ramp,S.cam[0],(y0+y1)/2,scale=1,sx=2600/8/max(S.cam[3],.2),sy=(y1-y0)/256,z=z,flat=1.,flatcol=col,opacity=a)
def ring(S,c,r,w=5.,gl=1.6,op=1.,sy=1.):
    n=400; a=np.radians(np.linspace(-90,270,n)); d=np.stack([np.cos(a),np.sin(a)*sy],1); c=np.asarray(c,float)
    for ww,tx,t_,o_,bl in ((w*9,S.glowt,(1.0*gl*.35,.62*gl*.35,.16*gl*.35),1.,'add'),(w,S.white_,(1.35*gl,.95*gl,.40*gl),1.,'over')):
        nn=np.stack([np.cos(a),np.sin(a)],1); P=np.stack([c+d*r-nn*ww/2,c+d*r+nn*ww/2]); uv=np.stack([np.stack([np.linspace(0,1,n),np.zeros(n)],1),np.stack([np.linspace(0,1,n),np.ones(n)],1)]); S.mesh(tx,P,uv=uv,tint=t_,opacity=o_*op,blend=bl)
def eyes(S,E,look,openf,tint=(1,1,1),z=0,glow=0.):
    """E (n,3) stage x,y,width. look(E)->(n,2) unit-ish vectors; openf bool (n,)"""
    x,y,w=E[:,0],E[:,1],E[:,2]*112/96; o=openf; c=np.array([*tint,1.]); xy=E[:,:2]
    if (~o).any(): S.points(xy[~o],w[~o],c*np.array([.92,.80,.80,1]),img=S.eye_shut,z=z)
    if o.any():
        if glow>0: S.points(xy[o],w[o]*2.4,(1.*glow,.52*glow,.13*glow,1.),z=z,blend='add')
        d=look(E)[o]; S.points(xy[o],w[o],c,img=S.eye_white,z=z); S.points(xy[o]+np.stack([d[:,0]*.225*E[o,2],np.where(d[:,1]<0,.115,.095)*d[:,1]*E[o,2]+.012*E[o,2]],1),w[o]*.94,c*np.array([1.12,1.05,1,1]),img=S.eye_pup,z=z); S.points(xy[o],w[o],c,img=S.eye_lid,z=z)
def slots(S,E,tint,z): S.points(E[:,:2]+E[:,2:]*np.array([[0,.06]]),E[:,2]*1.62,(*tint,1.),img=S.slot,z=z)
def toward(g):
    def f(E): d=np.array(g)[None]-E[:,:2]; r=np.hypot(d[:,0],d[:,1])[:,None]; return d/np.maximum(r,1)*np.clip(r/170,0,1)
    return f
def mixlook(a,b,u): return lambda E:a(E)*(1-u)+b(E)*u
# ------------------------------------------------ the golden colossus on its litter
def effigy(S,x,y,h,t,p,z=0,dim=1.,litter=True):
    """x, y: where the litter stands on the shoulders. Jointed, pinned, worked by poles"""
    dot(S,x,y-h*.62,h*1.9,h*2.0,(.05,.008,.012),.62,z=z)
    beat=int(math.floor(p*3+1e-6)); s=h/640.; sway=2.2*(1 if beat%2 else -1)*(1 if p*3%1<.7 else .3); bob=(-7 if p*3%1<.6 else 0)*s; y=y+bob; g=dict(gild=1.,contrast=1.55,bright=.84,tint=(dim,dim*.96,dim*.9))
    wv=pick((p*.75)%1*4,[(0,0),(1,.5),(2,1.),(3,.5)]); pose=dict(armL=96+34*wv,foreL=22,armR=-84-30*(1-wv),foreR=-34,h_compass=62,torso=sway*.6,head=-7+5*wv,crest=-10*wv+4,legL=9,legR=-12)
    # the poles behind
    for q in(-1,1): line(S,S.beam,(x+q*60*s,y+8*s),(x+q*36*s,y-430*s),13*s,z=z,tint=(.42*dim,.26*dim,.16*dim))
    k=dict(z=z,shadow=.45,shadow_off=(7*s,10*s),shadow_blur=12*s,rim=.35); M=S.fool.draw(x,y-92*s,h,t=t,pose=pose,face='power',show=('crown','compass','robe'),rot=sway*.5,seed=8,jitter=.6,flip=False,parts_fx={'eyes':dict(gild=0,emit=.7,bright=1.,contrast=1.,tint=(1.,.80,.40)),'head':dict(gild=.45,contrast=1.7,bright=.72,sat=0.,tint=(1.10*dim,.74*dim,.30*dim)),**{n:dict(gild=0,contrast=1.5,bright=.55,sat=0.,tint=(.9*dim,.52*dim,.18*dim)) for n in('mouth','brows')}},**{**k,**g})
    pt=lambda n,a: S.fool.point(M,n,*a)
    for n,r in(('armL',21),('foreL',17),('armR',21),('foreR',17),('head',0)):
        if r: X,Y=pt(n,S.fool.parts[n]['pivot']); S.sprite(S.pin,X,Y,w=r*2*s*1.05,rot=37*len(n)+(sway*3),z=z,shadow=.4,shadow_off=(2*s,4*s),shadow_blur=4*s,tint=(dim,dim,dim))
    hl=pt('foreL',(150,400)); hr=pt('foreR',(172,184)); 
    for (hx,hy),sx in((hl,-1),(hr,1)): b=(x+sx*(330+10*wv)*s,y+92*s); line(S,S.beam,b,(hx+sx*3*s,hy+6*s),9*s,z=z,tint=(.62*dim,.40*dim,.24*dim),shadow=.3,shadow_off=(4*s,6*s),shadow_blur=6*s); line(S,S.rope,(x+sx*205*s,y-74*s),(hx,hy),6*s,z=z,tint=(dim*1.25,dim*1.1,dim*.85))
    for sx in(-1,1): X,Y=pt('head',(573,1000)); line(S,S.rope,(X,Y),(x+sx*212*s,y-78*s),5*s,z=z,tint=(dim*1.2,dim*1.05,dim*.8))
    for sx in(-1,1): dot(S,*pt('eyes',(337+sx*165,172)),22*s,22*s,(1.,.60,.18),.45*dim,z=z,blend='add')
    # the litter: a red and gold cloth on two beams
    line(S,S.beam,(x-520*s,y+4*s),(x+520*s,y+4*s),22*s,z=z,tint=(.55*dim,.34*dim,.2*dim)); S.sprite(S.cope,x,y-44*s,scale=1,sx=456*s/(.46*1960),sy=92*s/(.21*882),z=z,crop=(.20,.395,.66,.605),anchor=(.43,.5),shadow=.45,tint=(dim*1.1,dim,dim)); 
    for q in(-1,1): S.sprite(S.beam,x,y-86*s if q<0 else y-4*s,scale=1,sx=476*s/928,sy=15*s/74,z=z,gild=1.,bright=1.2,shadow=.3,tint=(dim,dim,dim))
    return M
def rank(S,t,p,x0,rows,delay=0.,**fx):
    S.crowd.draw(rows,t,sort=False,order=True,z=0,**{**G,'shadow':.42,**fx})
# ------------------------------------------------ A: the city
XC,YC,SC=(38.,-488.,.625); ZC=700.                                                # raw city pixels -> stage
HX,HY=-742.,424.                                                                  # where the Marotte lies
def ex(t): return 1390-232*(t-1.0)
def A(S,t):
    p=step(t); cy=keys(t,[(0,-1960),(.62,-420,lambda u:u),(1.02,14,ease_out),(1.2,0)]); push=smoother(prog(t,3.2,7.2)); zm=1+.075*push; S.camera(18*push,cy-26*push,0,zm); q=math.exp(-(t-1.0)*9) if t>1 else 0; S.shake=(0,9*q*math.cos((t-1)*70)); S.sun=(.62+.03*t,.30)
    hx=XC-1730*SC
    S.sprite(S.skyt,-60,-320,w=3300,z=5000)
    dot(S,250,-150,2300,900,(.95,.30,.06),.20,z=4000,blend='add')
    S.sprite(S.city,XC,YC,scale=SC/.8,anchor=(.5,0),z=ZC,bright=1.14)
    E=S.T_*SC; E=np.stack([E[:,0]+hx,E[:,1]+YC,E[:,2]],1); f0=1600/(1600+ZC); n=len(E); idx=np.arange(n); u=np.array([rnd('o',i) for i in idx]); first=int(np.argmin(np.hypot(S.T_[:,0]-893/.52,S.T_[:,1]-500/.52))); dist=np.hypot(E[:,0]-E[first,0],E[:,1]-E[first,1]); wake=1.56+dist/1900*.6+u*.12; wake[first]=1.25
    op=p>=wake; bl=np.array([rnd('b',i,math.floor(p*8))<.010 for i in idx]); op&=~(bl&(p>2.75)); e=ex(p); tgt=(e-20,-250); L=toward((HX,HY-60)); R=toward(tgt)
    look=L if p<2.5 else mixlook(L,R,1.22) if p<2.62 else R
    slots(S,E[S.nb:],(.78,.62,.52),ZC); eyes(S,E,look,op,tint=(1.,.92,.80),z=ZC,glow=.05)
    for i,(bx,by,bh) in enumerate(((-392,-118,250),(352,-60,250),(640,-70,230),(-640,20,190))): S.sprite(S.banner,bx,by,h=bh,anchor=(.5,0),z=ZC,wave=(5,150,p*5+i*1.7,1),wave_pin='top',shadow=.5,tint=(.92,.80,.72))
    veil(S,60,430,(.035,.012,.018),.93,z=300); dot(S,120,330,2400,460,(.55,.12,.03),.16,z=200,blend='add')
    # the rampart, the people, the colossus
    S.sprite(S.wall,0,372,w=2900,anchor=(.5,0),sy=.10,bright=.85); S.sprite(S.wall,0,414,w=2900,anchor=(.5,0),bright=.62); S.sprite(S.sq,0,415,scale=1,sx=2900/8,sy=.6,tint=(.75,.42,.18),opacity=.8)
    WE=np.array([[-330,478,62],[-60,482,54],[230,478,66],[505,481,54],[790,478,64]],float); eyes(S,WE,look,np.array([p>=1.75+.125*abs(i-1) for i in range(5)]),tint=(.86,.72,.6))
    back=[(e+o,398,220,'march','order',True,.0,dict(who=S.names[(i*5+2)%9],id=i,rate=1.)) for i,o in enumerate(range(-560,1500,118))]; frnt=[(e+o,412,238,'march','order',True,.0,dict(who=S.names[(i*4+1)%9],id=50+i)) for i,o in enumerate(range(-420,1500,126)) if not -90<o<70]
    vis=lambda r:[q for q in r if -1100<q[0]<1150]
    for x,y,*_ in vis(back)+vis(frnt): dot(S,x+6,y+2,150,20,(.02,.008,.01),.75)
    rank(S,t,p,e,vis(back),tint=(.52,.36,.30)); 
    if e<1300: effigy(S,e,206,560,t,p)
    for i,(o,n) in enumerate(((-640,'trm_red'),(-545,'trm_pink'))):
        x=e+o; P=S.ppl[n]; dot(S,x,414,150,20,(.02,.008,.01),.75); P.draw(x,412,246,t=t,pose={**P.rig.get('side',{}),**MARCH(P,p,246),'head':-9 if (p*1.5)%2<1 else 2},face='order',flip=True,seed=30+i,shadow=.42,rim=.3,**G) if x>-1000 else None
    rank(S,t,p,e,vis(frnt)); poetA(S,t,p,e)
    # near things
    S.sprite(S.dtower,1075,-250,h=1650,anchor=(.5,0),z=-260,tint=(.30,.19,.19),shadow=.5); WN=np.array([[922,196,92],[922,366,92]],float); slots(S,WN,(.44,.28,.24),-260); eyes(S,WN,look,np.array([p>=1.875,p>=2.0]),tint=(.66,.47,.37),z=-260)
    heap(S,t,p)
    if t<.80:
        o=1-smooth(prog(t,.38,.80)); y=690-1760*t; S.sprite(S.streak,0,y,w=1940,sy=1.35,screen=True,opacity=o)
        if t<.46: S.sprite(S.streak0,0,y,scale=1,sx=1920/1440,sy=2470/1950,screen=True,opacity=1-smooth(prog(t,.06,.46)))   # daylight of s07 -> the red dusk
    marotte(S,t,p,cy,zm)
    S.post.update(vig=.38+.06*smooth(prog(t,.2,.6)),vcol=(.32,.17,.18),bloom=.5,sat=1.03,expo=1.06)
def poetA(S,t,p,e):
    """he marches with the others until he sees a daisy between the stones"""
    stop=38.; x=e-250; mv=max(x,stop); fx=stop-74
    S.sprite(S.flower,fx,424,h=74,anchor=(.665,.90),rot=-5+3*math.sin(p*1.4),shadow=.3,rim=.2,tint=(1.02,.98,.95))
    if mv>1100: return
    w=VWALK_(p) if x>stop else {}; b=dict(head=keys(p,[(5.75,0),(6.0,-6),(6.25,12),(6.5,17)]),torso=keys(p,[(5.75,0),(6.0,-4),(6.3,9),(6.5,13)]),armL=keys(p,[(6.0,0),(6.4,16)])) if x<=stop else {}
    dot(S,mv,424,150,20,(.02,.008,.01),.8); S.poet.draw(mv,424,242,t=t,pose=add(w,b),hide=('book',),flip=True,seed=4,shadow=.45,rim=.35,tint=(.88,.82,.82),sat=.95)
def VWALK_(p): a=p*1.5*2*math.pi; s_,c=math.sin(a),math.cos(a); return dict(legL=20*s_,legR=-20*s_,torso=1.5*s_,head=3*math.sin(2*a),armL=8*s_,foreR=5*s_,root=(0,0,-6*abs(c)))
def heap(S,t,p):
    z=-120; UP=-46; jump=1.0<=p<1.25; S.sprite(S.heap,-630,600+UP*.6,w=960,flip=True,anchor=(.5,1),z=z,shadow=.6,tint=(.9,.75,.75)); d=dict(z=z,shadow=.5,rim=.25); hp=lambda i:(-26 if p<1.12 else -12)*(rnd('j',i)*.8+.4) if jump else 0
    S.sprite(S.easel,-930,470+UP+hp(1),h=430,rot=-38,anchor=(.5,1),tint=(.62,.50,.45),sat=.8,**d); S.sprite(S.basket,-950,540+UP+hp(2),h=190,rot=14,anchor=(.5,1),tint=(.60,.46,.42),sat=.7,**d)
    for i,(k,x,y,w,r) in enumerate(((3,-852,478,120,-16),(4,-640,524,120,12),(1,-585,530,86,74),(2,-778,512,120,-8),(0,-890,530,190,10))): S.sprite(S.hats[k],x,y+UP+hp(i+3),w=w,rot=r+(6 if jump else 0),tint=(.74,.60,.55),sat=.85,**d)
    S.sprite(S.book,-694,536+UP+hp(9),w=130,rot=-14,tint=(.72,.58,.52),sat=.8,**d); S.sprite(S.pot,-520,540+UP,w=100,rot=28,tint=(.7,.55,.5),**d)
def marotte(S,t,p,cy,zm):
    k=dict(shadow=.45,rim=.4)
    if t<1.0:
        u=smooth(prog(t,.42,1.0)); X,Y=u*HX,cy+u*u*(HY-40-cy) if t>.42 else cy; 
        X=u*HX+S.cam[0]*(1-u); h=300-90*u; n=int(p*8+.01); spin(S,X,Y,h,-174-sum(52+4*i for i in range(n)),t,26+n)   # goes on from the last pose of s07: 26th pose, turning the same way
        return
    f=pick(p,[(1.0,'asleep'),(1.375,'worry'),(1.625,'shock'),(2.0,'worry'),(2.625,'sad'),(3.5,'worry'),(5.0,'sad')]); if_=p<1.12
    rot=keys(p,[(1.0,22),(1.125,-14),(1.25,-6),(1.6,-6),(1.75,-16),(2.0,-12),(2.5,-12),(2.75,8),(3.4,6)]); sq=.72 if if_ else 1.1 if p<1.25 else 1; sh=9*(1 if int(p*8)%2 else -1) if 2.875<=p<3.6 else 0
    M=S.marS.draw(HX,HY+keys(p,[(1.0,6),(1.125,-26),(1.25,0),(1.625,0),(2.0,20)]),205,t=t,pose=dict(head=sh+keys(p,[(1.0,20),(1.25,16),(1.6,0),(2.6,0),(3.8,8)]),crest=keys(p,[(1.0,-26),(1.5,-20),(1.625,26),(2.6,16),(3.5,-14)]),earL=10*math.sin(p*7),earR=8*math.sin(p*6),thread=8*math.sin(p*5)),face=f,rot=rot,squash=sq,seed=2,flip=True,z=0,**k)
    # the rest of the stick, broken off
    u=prog(p,1.0,1.75); a=ease_out(u); X=HX+30+190*a; Y=HY-20-190*math.sin(math.pi*min(1,u*1.0))+118*u; S.sprite(os.path.join(S.mar.dir,'stick.png'),X,Y,h=150,crop=(0,.55,1,1),anchor=(.5,.78),rot=40+500*a if u<1 else 540+68,shadow=.4,rim=.3)
    if t<1.9:
        b=t-1.0; g=np.random.default_rng(3).random((40,4)); an=np.pi*(1+g[:,0]); d=(1-np.exp(-b*5))*(40+190*g[:,1]); k_=np.clip(1-b/.9,0,1); S.points(np.stack([HX+np.cos(an)*d,HY+np.sin(an)*d*.55+40*b],1),(18+40*g[:,2])*(1+b),(.30*k_,.17*k_,.11*k_,.55*k_))
        if t<1.5: v=prog(t,1.0,1.45); ring_small(S,HX,HY-120,20+230*ease_out(v),.8*(1-v))
def ring_small(S,x,y,r,o):
    n=72; a=np.linspace(0,2*np.pi,n); P=np.stack([np.stack([x+np.cos(a)*(r-1.4),y+np.sin(a)*(r-1.4)],1),np.stack([x+np.cos(a)*(r+1.4),y+np.sin(a)*(r+1.4)],1)]); S.mesh(S.sq,P,tint=(1.1,.75,.32),opacity=o)
def spin(S,X,Y,h,deg,t,n):
    """the whole Marotte turning about its middle"""
    s=h/2262.; r=math.radians(deg); ax,ay=0,-.52*h; S.mar.draw(X-(math.cos(r)*ax-math.sin(r)*ay),Y-(math.sin(r)*ax+math.cos(r)*ay),h,t=t,rot=deg,pose=dict(head=16*math.sin(n*1.7),crest=24*math.sin(n*2.1),earL=26*math.sin(n*1.3),earR=-26*math.sin(n*1.9),thread=40*math.sin(n*1.1)),face='shock',seed=9,shadow=.5,shadow_off=(10,16),shadow_blur=18,rim=.5)
# ------------------------------------------------ B: the poet
SB=.95; BX,BY=-1335*SB,300-2770*SB
def B(S,t):
    p=step(t); a=t-TB; push=smoother(prog(t,7.6,10.6)); S.camera(-70*push,30*push,0,1+.14*push); S.sun=(keys(t,[(7,.2),(9.8,.15),(10.6,.75)]),.35)
    for y_ in(-860,-560,-260,40): S.sprite(S.wall,-700,y_,w=2000,anchor=(.5,0),z=520,bright=.42)
    S.sprite(S.low,380*SB+BX,1180*SB+BY,scale=SB,anchor=(0,0),z=500,bright=1.0)
    E=S.T_*SB; E=np.stack([E[:,0]+BX,E[:,1]+BY,E[:,2]*1.12],1); kp=(np.abs(E[:,0])<1250)&(E[:,1]>-760)&(E[:,1]<230); slots(S,E[S.nb:][kp[S.nb:]],(.72,.56,.47),500); E=E[kp]; n=len(E); big=int(np.argmax(E[:,2]-np.abs(E[:,0]+650)*.1)); face=(PX+30,PY-560)
    up=toward((100-626*(p-TB),-820))   # the colossus is over him and goes on to the left, out of the picture
    me=toward(face)
    SW=8.5; u=1.2 if SW<=p<SW+.12 else 1.
    look=up if p<SW else mixlook(up,me,u); op=np.array([not(rnd('c',i,math.floor(p*8))<.012 and not 8.3<p<10.7) and p!=SW-.125 for i in range(n)])
    def lk(E_): L=look(E_).copy(); (L.__setitem__(big,me(E_)[big]) if 8.125<=p<SW else None); return L
    lk2=lambda E_:(up if p<SW else me)(E_)
    sc=np.full(n,1.16 if SW<=p<SW+.12 else 1.09 if SW<=p<SW+.25 else 1.05 if p>=SW else 1.); eyes(S,np.concatenate([E[:,:2],(E[:,2]*sc)[:,None]],1),lk,op,tint=(1.,.9,.76),z=500,glow=.05 if p<SW else .05+.16*math.exp(-(t-SW)*2.2)+.03)
    for i,(bx,by,bh) in enumerate(((395,-470,560),)): S.sprite(S.banner,bx,by,h=bh,anchor=(.5,0),z=490,wave=(7,300,p*4.5+i*1.7,1),wave_pin='top',shadow=.5,tint=(.80,.66,.60))
    veil(S,-60,330,(.035,.012,.018),.80,z=300)
    S.sprite(S.street,0,286,w=2700,anchor=(.5,0),bright=.8)
    near=lambda:S.sprite(S.dtower,-1010,-430,h=1900,anchor=(.5,0),z=-220,tint=(.30,.18,.18),shadow=.5,flip=True); dot(S,PX,420,1900,420,(.85,.36,.10),.16,blend='add')
    # the citizens: they stop, they do not turn, they go on
    stop,go=SW,10.625; v=300; T=p if p<stop else stop if p<go else stop+(p-go); mp=T if not stop<=p<go else None; xs=-v*(T-TB)
    for row,(y,h,o0,dx,tn) in enumerate(((338,372,60,196,.50),(392,430,-40,226,.74))):
        for i in range(-2,14):
            x=o0+i*dx+xs-820+row*30
            if not -1250<x<1250: continue
            P=S.ppl[S.names[(i*4+row*3)%9]]; pose={**P.rig.get('side',{}),**(MARCH(P,mp,h) if mp is not None else {})}; dot(S,x+8,y+4,h*.6,h*.085,(.02,.008,.01),.8); P.draw(x,y,h,t=T,pose=pose,face='order',show=('order',),flip=True,seed=i+20*row,shadow=.42,rim=.3,tint=(tn*1.05,tn*.80,tn*.64),sat=.60)
    poetB(S,t,p,SW); 
    near(); WN=np.array([[-868,40,96],[-868,214,96]],float); slots(S,WN,(.46,.30,.25),-220); eyes(S,WN,lk2,np.array([op[0]|(p>7.4),p>=SW]),tint=(.70,.50,.38),z=-220)
    S.post.update(vig=.55,vcol=(.26,.14,.17),bloom=.5,sat=1.04)
PX,PY,PH=-110.,470.,650.
def poetB(S,t,p,SW):
    q=dict(head=keys(p,[(7,16),(7.5,10),(7.75,17),(8.6,17),(8.9,17),(9.3,4),(9.6,14),(9.75,14)]),torso=keys(p,[(7,4),(7.5,1),(7.75,5),(9.75,5)]),armL=keys(p,[(7,6),(7.75,10),(9.75,8)]),foreR=keys(p,[(7,-4),(7.75,3),(9.75,2)])); still=p>=9.75
    dot(S,PX+16,PY+6,460,64,(.02,.008,.01),.85); k=dict(t=0 if still else t,pose=q,hide=('book',),seed=4,jitter=0 if still else 1.)
    M=S.poet.draw(PX,PY,PH,shadow=.5,shadow_off=(9,13),shadow_blur=16,rim=.4,tint=(1.,.95,.92),sat=1.05,**k)
    G0,G1=8.875,9.875
    if t>G0:
        u=prog(p if p<G1 else G1,G0-.125,G1); yl=PY+20-(PH+60)*float(np.interp(u,[0,.11,.22,.33,.44,.56,.67,.78,.89,1],[0,.12,.30,.47,.61,.69,.74,.785,.85,1.02]))   # quick up the coat, slow over the face
        with S.group(keep=True) as m:
            n=170; x=np.linspace(-420,420,n); e=np.array([rnds(-1,1,'e',i//3,int(p*8)%3)*6+rnds(-2,2,'f',i,int(p*8))+9*math.sin(i*.13+p*3)+5*math.sin(i*.31) for i in range(n)]); S.mesh(S.sq,np.stack([np.stack([PX+x,yl+e],1),np.stack([PX+x,np.full(n,PY+60.)],1)]))
        S.poet.draw(PX,PY,PH,gild=1.,contrast=1.5,bright=.92,mask=m['tex'],shadow=0,rim=.5,parts_fx={'head':dict(contrast=2.0,bright=.80)},**k)
        if u<1:
            with S.group(keep=True) as m2: S.mesh(S.sq,np.stack([np.stack([PX+x,yl+e-3],1),np.stack([PX+x,yl+e+5],1)]))
            S.poet.draw(PX,PY,PH,gild=1.,bright=1.4,emit=2.2,mask=m2['tex'],**k); g=np.random.default_rng(int(t*24)).random((26,3)); S.points(np.stack([PX-150+300*g[:,0],yl-10-70*g[:,1]],1),4+7*g[:,2],(1.7,1.1,.4,.8),blend='add')
        elif t<10.6:
            b=prog(t,9.875,10.35); dot(S,PX+40,PY-PH*.55,500*(1-b)+300,900,(1.,.62,.2),.34*(1-b),blend='add')
    H=M['foreR']@mat(66,96,27,1,1); s=.60; S.sprite_m(S.flower,H@mat(0,0,-4,s,s,372,860),shadow=.4,shadow_off=(5,8),rim=.25,tint=(1.03,1.03,1.03))
    if p>=10.125: pb=min(step(t-10.125),.875); u=pb/.875; S.sprite(S.petal,PX+150-150*u+30*math.sin(pb*8),PY-PH*.70+(PH*.70+4)*u**1.35,h=38,rot=60+190*pb if u<1 else 84,shadow=.45,rim=.2,tint=(1.08,1.06,1.02))
# ------------------------------------------------ C: the hall, the mirror
MX,MY,MH=172.,-34.,430.; ZW=-900.                                                  # the mirror's middle and height at rest; the window wall
RX,RY=MX,MY-6                                                                      # the ring in it
R0=15.
def C(S,t):
    p=step(t); cz=keys(t,[(11,-420),(13.05,672,lambda u:ease_io(u,1.9)),(15.0,728,lambda u:u),(18,745,lambda u:u)]); e=ramp(t,15.0,17.7,0,1,lambda u:ease_io(u,2.1)); f=1600/(1600-cz); cx,cyy=keys(t,[(11,0),(13.05,20),(15,34)]),keys(t,[(11,26),(13.05,8),(15,6)]); Z=(300/(R0*f))**e; k=(1-smooth(prog(t,15.0,16.9))); X,Y=RX-(RX-cx)*k/Z,RY-(RY-cyy)*k/Z; S.camera(X,Y,cz,Z); S.sun=(.45+.03*(t-11),.35)
    dk=1-smooth(prog(t,16.3,17.45))
    if dk>0: hall(S,t,p,dk)
    if cz<638:
        S.sprite(S.window,0,-8,scale=1.,z=ZW); WE=np.array([[-560,-330,190],[545,-120,150],[-640,190,150],[610,330,190],[520,-520,120],[-590,-60,90],[-480,480,110],[690,90,84],[-820,-180,110],[840,-330,120],[-850,420,120],[830,540,120]],float); [S.sprite(S.slot,x,y+w*.02,w=w*1.62,z=ZW,tint=(.75,.66,.62)) for x,y,w in WE]; eyes(S,WE,toward((0,20)),np.array([not(11.75<=p<11.875 and i%3==0) for i in range(12)]),tint=(.80,.62,.48),z=ZW,glow=.05)
    P=S.project(RX,RY); on=ramp(t,13.5,13.75); bl=keys(t,[(16.35,1.),(16.52,.02,ease_in),(16.60,.02),(16.84,1.,ease_out)]); wd=keys(t,[(13.5,2.2),(15.,2.2),(17.7,5.,ease_io)]); R_=R0*f*Z
    if on>0:
        S.camera(0,0,0,1); fl=1+1.6*math.exp(-(t-13.5)*6)
        if t>=17.7: P=(0.,0.); R_=300.
        ring(S,P,R_,wd,1.6*fl,on,sy=bl); S.camera(X,Y,cz,Z)
    v=smooth(prog(t,17.0,17.7)); S.post.update(vig=.62-.20*v,vcol=(.24+.06*v,.13+.07*v,.13+.07*v),bloom=.5-.08*v,sat=1.02)
def hall_pose(t,p):
    q=keys(p,[(11,dict(torso=-3,head=-6,armL=10,armR=-6)),(12.25,dict(torso=-3,head=-6,armL=10,armR=-6)),(12.5,dict(torso=-7,head=-10,armL=-4,armR=0)),(13.25,dict(torso=5,head=6,armL=72,foreL=18,armR=-8)),(13.5,dict(torso=8,head=9,armL=80,foreL=10,armR=-10)),(13.625,dict(torso=-3,head=-10,armL=66,foreL=20,armR=-14),ease_out),(14.2,dict(torso=-1,head=-6,armL=62,foreL=22,armR=-12)),(14.5,dict(torso=7,head=14,armL=56,foreL=26,armR=-10)),(14.9,dict(torso=9,head=17,armL=54,foreL=26,armR=-8)),(15.125,dict(torso=9,head=17,armL=54,foreL=26,armR=-8)),(15.25,dict(torso=8,head=21,armL=55,foreL=25,armR=-8)),(15.5,dict(torso=6,head=1,armL=60,foreL=22,armR=-14)),(16.2,dict(torso=6,head=0,armL=60,foreL=22,armR=-14))])
    return add(q,dangle(t,.5),dict(crest=keys(p,[(11,0),(12.5,-14),(13.5,-10),(13.625,28),(13.875,20),(14.5,-6),(15.25,-6),(15.375,16),(15.625,4)])))
def fool_hall(S,t,p,x,y,h,flip,refl=False,**fx):
    f=pick(p,[(11,'smug'),(12.5,'power'),(13.625,'stare'),(14.0,'blank'),(14.5,'power')]); return S.fool.draw(x,y,h,t=t,pose=hall_pose(t,p),face=f,show=('robe','crown'),flip=flip,seed=6,parts_fx={'eyes':dict(emit=.25)} if not refl else {n:dict(opacity=0) for n in('eyes','brows','mouth')},**fx)
def hall(S,t,p,dk):
    g=lambda k:(k*dk,k*dk*.94,k*dk*.86)
    S.sprite(S.leafwall,0,-150,w=2300,z=900,tint=g(.74),glint=.14*dk); S.sprite(S.cope,-10,-60,w=1080,z=860,tint=g(.62),shadow=.6); S.sprite(S.beam,-10,-60-1080*.225-2,scale=1,sx=1130/928,sy=.34,z=855,gild=1.,tint=g(.9),shadow=.6); S.sprite(S.beam,-10,-60+1080*.225,scale=1,sx=1080/928,sy=.16,z=855,gild=1.,tint=g(.7),shadow=.5)
    dot(S,0,-60,1700,1100,(1.,.55,.16),.20*dk,z=850,blend='add'); S.sprite(S.floor,0,196,w=2700,anchor=(.5,0),z=0,tint=g(.95))
    for z,x,h,b in((620,560,900,.55),(330,600,980,.72),(40,650,1080,.88)):
        for s in(-1,1): dot(S,s*x,300-z*.16,300,50,(.02,.01,.01),.7*dk,z=z); S.sprite(S.column,s*x,306-z*.16,h=h,anchor=(.5,1),flip=s>0,z=z,tint=g(b),shadow=.5)
    k=MH/1470.; aw,ah=489*k*1.02,744*k*1.02; ax,ay=MX,MY-3*k; fy=MY+MH/2; dot(S,MX,fy+66,460,70,(.02,.01,.01),.8*dk)
    for s in(-1,1): line(S,S.beam,(MX+s*92,fy-30),(MX+s*120,fy+66),16,gild=1.,tint=g(.8),shadow=.4)
    with S.group(keep=True) as m: S.sprite(S.sq,ax,ay,scale=1,sx=aw/8,sy=ah/8)
    rh=500.
    with S.group(keep=True) as r:
        S.sprite(S.sq,ax,ay,scale=1,sx=aw/6,sy=ah/6,tint=(.020,.009,.013)); S.sprite(S.cope,ax+30,ay-10,h=ah*1.2,tint=g(.15),sat=.8); dot(S,ax,ay+20,aw*2.2,ah*1.2,(.012,.006,.01),.55)
        FC=np.array([325,655,1.]); H=S.fool.solve(0,0,rh,hall_pose(t,p),seed=6,t=t)['head']; c=H@FC; ox,oy=RX-c[0]-.10*(c[0]-60),RY+2-c[1]; M=fool_hall(S,t,p,ox,oy,rh,False,refl=True,tint=g(.62),sat=.8); H=M['head']; c=H@FC; a=math.degrees(math.atan2(H[1,0],H[0,0])); s=math.hypot(H[0,0],H[1,0]); S.sprite(S.disc,c[0],c[1],scale=1,sx=800*s/256,sy=950*s/256,rot=a,tint=(.012,.006,.010))
    S.layer(r,mask=m['tex']); S.sprite(S.frame,MX,MY,h=MH,shadow=.6,shadow_off=(8,12),shadow_blur=18,tint=g(.80),glint=.13*dk)
    x=keys(p,[(11,-140),(12.5,-140),(13.25,-86)]); rk=1.6*(1 if int(p*8)%2 else -1) if 12.5<=p<13.25 else 0; dot(S,x+6,296,310,44,(.02,.01,.01),.8*dk); fool_hall(S,t,p,x,294,478,True,shadow=.5,rim=.35,rot=rk,tint=(dk,dk*.95,dk*.88))
    if 13.5<t<14.6:
        with S.group(mask=m['tex']): v=prog(t,13.5,14.5); [ring_small(S,ax-aw*.36,ay-6,8+110*ease_out(clamp(v*1.3-.2*i)),.45*(1-v)) for i in range(2) if v*1.3-.2*i>0]
def draw(S,t):
    if t<TB: A(S,t)
    elif t<TC: B(S,t)
    else: C(S,t)
