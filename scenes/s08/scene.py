"""s08 THE CITY OF EYES, 17 s. A 0-6 the Marotte lands, the windows wake, the colossus is carried past; B 6-10 the man in blue and the daisy; C 10-17 the palace window, the mirror, the ring.
People are finished drawings from bake_folk.py (assets/cut/s08/bk), one per pose; put() stands them on the ground."""
from kit import *
import numpy as np, math, sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0,HERE)
from eyes_table import table,small
from kit.puppet import mat
DUR=17.0; TB,TC=6.0,10.0; K='assets/cut/s08/'; CAST='assets/cut/cast/'; BK=K+'bk/'; L0=.625     # L0: the Marotte lands
lin=lambda u:u
def setup(S):
    for n in('low','dtower','wall','heap','cope','floor','column','leafwall','flower','petal','street','streak','ramp','rope','disc','slot','banner','eye_white','eye_lid','eye_pup'): setattr(S,n,S.tex(K+n+'.png'))
    S.city=S.tex(K+'city2.png'); S.window=S.tex(K+'window2.png'); S.frame=S.tex(K+'mirror2.png'); S.glass=S.tex(K+'glass2.png'); S.eye_shut=S.tex(K+'eye_shut2.png'); S.crownt=S.tex('assets/cut/fool/motley/crown.png')
    S.skyt=S.tex('assets/plates/s08/sky.png'); S.T_=np.array(table()+small()); S.nb=len(table()); S.beam=S.tex('assets/cut/s02/beam.png'); S.hats=[S.tex(CAST+f'hat_{n}.png') for n in('straw','mauve','grey')]+[S.tex('assets/cut/s02/cap_purple.png'),S.tex('assets/cut/s02/hat_pink.png')]; S.easel=S.tex('assets/cut/s02/easel_2.png'); S.book=S.tex('assets/cut/s02/book.png'); S.pot=S.tex('assets/cut/s02/pot.png'); S.basket=S.tex(CAST+'basket.png')
    S.mar=Puppet(S,'assets/cut/fool/marotte'); S.marS=Puppet(S,'assets/cut/fool/marotte_short'); S.J={}; [S.J.update(json.load(open(os.path.join(ROOT,BK,f'bk_{n}.json')))) for n in('poet','crowd','kings','colossus')]
    S.sq=S.tex(np.full((8,8,4),255,np.uint8),key='sq'); y=np.linspace(-1,1,64); a=np.exp(-(np.abs(y)*2.6)**1.3)-math.exp(-2.6**1.3); im=np.zeros((64,8,4),np.uint8); im[...,:3]=255; im[...,3]=(a.clip(0,1)*255)[:,None]; S.glowt=S.tex(im,key='glowt'); w=np.full((16,8,4),255,np.uint8); w[0,:,3]=w[-1,:,3]=0; w[1,:,3]=w[-2,:,3]=130; S.white_=S.tex(w,key='wht')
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
    """E (n,3) stage x,y,width. look(E)->(n,2) unit-ish vectors; openf bool (n,). Every eye has its own height and tilt"""
    n=len(E); w=E[:,2]*112/96; o=openf; c=np.array([*tint,1.]); xy=E[:,:2]; v=np.array([rnd('ev',i) for i in range(n)]); v2=np.array([rnd('ew',i) for i in range(n)]); wh=np.stack([w*(.94+.14*v2),w*(.80+.42*v)],1); ro=(v2-.5)*13; hh=.80+.42*v; lt=c*np.stack([.86+.2*v2]*3+[np.ones(n)],1)
    if (~o).any(): S.points(xy[~o],wh[~o],(lt*np.array([.95,.9,.9,1]))[~o],rot=ro[~o],img=S.eye_shut,z=z)
    if o.any():
        if glow>0: S.points(xy[o],w[o]*2.4,(1.*glow,.52*glow,.13*glow,1.),z=z,blend='add')
        d=look(E)[o]; S.points(xy[o],wh[o],lt[o],rot=ro[o],img=S.eye_white,z=z); S.points(xy[o]+np.stack([d[:,0]*.225*E[o,2],hh[o]*np.where(d[:,1]<0,.115,.095)*d[:,1]*E[o,2]+.012*E[o,2]],1),w[o]*.94*np.minimum(1,hh[o]+.06),c*np.array([1.12,1.05,1,1]),img=S.eye_pup,z=z); S.points(xy[o],wh[o],c,rot=ro[o],img=S.eye_lid,z=z)
def slots(S,E,tint,z): S.points(E[:,:2]+E[:,2:]*np.array([[0,.06]]),E[:,2]*1.62,(*tint,1.),img=S.slot,z=z)
def toward(g):
    def f(E): d=np.array(g)[None]-E[:,:2]; r=np.hypot(d[:,0],d[:,1])[:,None]; return d/np.maximum(r,1)*np.clip(r/170,0,1)
    return f
def mixlook(a,b,u): return lambda E:a(E)*(1-u)+b(E)*u
def put(S,name,x,y,h,flip=False,rot=0,z=0,**fx):
    """stand a finished drawing with its feet at (x,y); h is the height of the standing figure. returns its matrix (drawing px -> stage)"""
    q=S.J[name]; s=h/q['h']; M=mat(x,y,rot,-s if flip else s,s,*q['p']['foot']); S.sprite_m(BK+name+'.png',M,z=z,**{**dict(shadow=.42,shadow_off=(h*.018,h*.03),shadow_blur=max(2,h*.035)),**fx}); return M
def pt(S,M,name,k): v=M@np.array([*S.J[name]['p'][k],1.]); return float(v[0]),float(v[1])
def foot(S,x,y,h,a=.8,w=.6): dot(S,x+h*.02,y+h*.004,h*w,h*.085,(.02,.008,.01),a); dot(S,x,y+h*.006,h*w*.6,h*.045,(.01,.004,.006),a*.8)
FR=['vil_green','vil_redlady','vil_yellow','vil_astronomer','sol_red','vil_redhood','vil_pilgrim','vil_overseer','vil_orange']; BA=['vil_pointer','sol_green','vil_overseer','vil_redhood','vil_green','sol_red','vil_astronomer','vil_pilgrim','sol_green','vil_redlady','vil_yellow']; BE=['vil_redhood','vil_overseer','vil_yellow','vil_green','vil_pilgrim']
def shade(i): v=rnd('cl',i); return ((1.0,.80,.66),(.92,.82,.70),(1.05,.74,.60),(.86,.76,.70))[int(v*3.99)]
# ------------------------------------------------ the golden colossus on its litter
def effigy(S,x,y,h,t,p,rot=0.,z=0):
    """x, y: the middle of the litter, resting on the poles"""
    s=h/640.; r=math.radians(rot); R=lambda a,b:(x+math.cos(r)*a*s-math.sin(r)*b*s,y+math.sin(r)*a*s+math.cos(r)*b*s); beat=int(math.floor(p*3+1e-6)); sway=1.6*(1 if beat%2 else -1)*(1 if p*3%1<.7 else .3)
    dot(S,x,y-h*.62,h*1.7,h*1.9,(.05,.008,.012),.66,z=z); v=pick((p*.75)%1*4,[(0,0),(1,1),(2,2),(3,1)]); n=f'col_{v}'
    S.sprite(S.cope,*R(0,-44),scale=1,sx=470*s/(.46*1960),sy=88*s/(.21*882),z=z,rot=rot,crop=(.20,.395,.66,.605),anchor=(.43,.5),shadow=.45,tint=(.86,.66,.62))
    for yy,wd,hh in((-88,500,17),(-3,500,17)): S.sprite(S.beam,*R(0,yy),scale=1,sx=wd*s/928,sy=hh*s/74,rot=rot,z=z,tint=(.86,.55,.24),bright=1.05,shadow=.4)
    X,Y=R(0,-93); M=put(S,n,X,Y,h,rot=rot+sway*.6,z=z,shadow=.55,tint=(.80,.76,.72),contrast=1.08)
    for k,sx in(('tL',-1),('tR',1)): a=pt(S,M,n,k); line(S,S.rope,R(sx*222,-90),(a[0],a[1]+10*s),5*s,z=z,tint=(.95,.78,.60))
    for k in('eL','eR'): dot(S,*pt(S,M,n,k),24*s,24*s,(1.,.62,.18),.35,z=z,blend='add')
def pole(S,x,y,rot,w,tn,s=.8): r=math.radians(rot); d=560*s; line(S,S.beam,(x-math.cos(r)*d,y-math.sin(r)*d),(x+math.cos(r)*d,y+math.sin(r)*d),w,tint=tn,shadow=.5,shadow_off=(4,8),shadow_blur=7)
# ------------------------------------------------ A: the city
XC,YC,SC=(38.,-488.,.625); ZC=700.                                                # raw city pixels -> stage
HX,HY=-742.,424.                                                                  # where the Marotte lies
def ex(t): return keys(t,[(0,1500),(3.5,640,lin),(3.75,618,lin),(4.25,440,lin),(6,14,lin)])
STOP,FH=30.,242.                                                                  # the man in blue
def A(S,t):
    p=step(t); fall=keys(t,[(0,-1500),(.26,-640,lin),(.64,14,ease_out),(.8,0)]); u=keys(t,[(.16,0),(.62,1),(1.34,1),(2.55,0)]); push=smoother(prog(t,4.5,6.3)); zm=1+.82*u+.20*push; cx=-455*u+34*push; cy=fall+238*u+44*push; S.camera(cx,cy,0,zm); q=math.exp(-(t-L0)*9) if t>L0 else 0; S.shake=(0,9*q*math.cos((t-L0)*70)); S.sun=(.62+.03*t,.30)
    hx=XC-1730*SC
    S.sprite(S.skyt,-60,-320,w=3300,z=5000)
    dot(S,250,-150,2300,900,(.95,.30,.06),.20,z=4000,blend='add')
    S.sprite(S.city,XC,YC-170*SC/.8,scale=SC/.8,anchor=(.5,0),z=ZC,bright=1.14)
    E=S.T_*SC; E=np.stack([E[:,0]+hx,E[:,1]+YC,E[:,2]],1); n=len(E); idx=np.arange(n); un=np.array([rnd('o',i) for i in idx]); first=int(np.argmin(np.hypot(S.T_[:,0]-893/.52,S.T_[:,1]-500/.52))); dist=np.hypot(E[:,0]-E[first,0],E[:,1]-E[first,1]); wake=1.5+dist/1900*.62+un*.12; wake[first]=1.25
    op=p>=wake; bl=np.array([rnd('b',i,math.floor(p*8))<.010 for i in idx]); op&=~(bl&(p>2.6)); e=ex(p); tgt=(e-20,-250); L=toward((HX,HY-60)); R=toward(tgt)
    look=L if p<2.375 else mixlook(L,R,1.22) if p<2.5 else R
    slots(S,E[S.nb:],(.78,.62,.52),ZC); eyes(S,E,look,op,tint=(1.,.92,.80),z=ZC,glow=.05)
    for i,(bx,by,bh) in enumerate(((-392,-118,250),(352,-60,250),(640,-70,230),(-640,20,190))): S.sprite(S.banner,bx,by,h=bh,anchor=(.5,0),z=ZC,wave=(5,150,p*5+i*1.7,1),wave_pin='top',shadow=.5,tint=(.92,.80,.72))
    veil(S,60,430,(.035,.012,.018),.93,z=300); dot(S,120,330,2400,460,(.55,.12,.03),.16,z=200,blend='add')
    # the rampart, the people, the colossus
    S.sprite(S.wall,0,372,w=2900,anchor=(.5,0),sy=.10,bright=.85); S.sprite(S.wall,0,414,w=2900,anchor=(.5,0),bright=.62); S.sprite(S.sq,0,415,scale=1,sx=2900/8,sy=.6,tint=(.75,.42,.18),opacity=.8)
    WE=np.array([[-330,478,62],[-60,482,54],[230,478,66],[505,481,54],[790,478,64]],float); eyes(S,WE,look,np.array([p>=1.75+.125*abs(i-1) for i in range(5)]),tint=(.86,.72,.6))
    lur=keys(p,[(3.25,0),(3.5,-1.6),(3.625,-5.2),(3.875,-4.4),(4.125,1.8),(4.375,-.7),(4.625,0)]); dip=keys(p,[(3.375,0),(3.625,11),(3.875,9),(4.25,0)]); beat=5 if p*3%1<.6 else 0; ly=222-beat+dip*.5
    fr=int(p*12+.01)%8 if not 3.5<=p<3.75 else 2; G=dict(sat=.62)
    def man(i,x,y,h,who,b=None,tn=1.,rot=0,**k):
        if not -1150<x<1200: return
        foot(S,x,y,h); c=shade(i); put(S,f'{who}_{b or "m"}{(fr+(0 if b!="t" else 0))%8}',x,y,h,flip=True,rot=rot,tint=(c[0]*tn*.86,c[1]*tn*.80,c[2]*tn*.76),**{**G,**k})
    for i,o in enumerate(range(-570,1500,118)): c=abs(o)<440; man(i,e+o,398,218,BE[i%5] if c else BA[(i*3+2)%11],'b' if c else None,.60)
    if e<1350: pole(S,e,ly-10,lur,13,(.34,.21,.13)); effigy(S,e,ly,520,t,p,lur); pole(S,e,ly+16,lur,16,(.60,.38,.23))
    for i,o in enumerate(range(-430,1500,123)):
        c=abs(o)<450; st=c and o<-150 and 3.5<=p<4.0; man(50+i,e+o,413+(7 if st else 0),238,BE[(i*2+1)%5] if c else FR[(i*2+1)%9],'b' if c else None,.98,rot=-7 if st else 0)
    for i,(o,n_) in enumerate(((-655,'trm_red'),(-560,'trm_pink'))): man(90+i,e+o,414,246,n_)
    poetA(S,t,p,e)
    # near things
    S.sprite(S.dtower,1075,-250,h=1650,anchor=(.5,0),z=-260,tint=(.30,.19,.19),shadow=.5); WN=np.array([[922,196,92],[922,366,92]],float); slots(S,WN,(.44,.28,.24),-260); eyes(S,WN,look,np.array([p>=1.875,p>=2.0]),tint=(.66,.47,.37),z=-260)
    heap(S,t,p)
    if t<.42: S.sprite(S.streak,0,327-1760*t,w=1940,sy=1.35,screen=True,opacity=1-smooth(prog(t,.04,.42)))       # the last picture of s07 goes on
    marotte(S,t,p,cx,cy)
    S.post.update(vig=.44,vcol=(.32,.17,.18),bloom=.5,sat=1.03,expo=1.06)
def grab(S,name,M,h,rot,gy=None,k=.42):
    """the daisy in his hand; with the fingers over the stem. gy: which point of the stem he holds (flower px)"""
    s=h/1651*.70; X,Y=pt(S,M,name,'hand'); gy=gy or 815; gx=372-(860-gy)*.0875; S.sprite_m(S.flower,mat(X,Y,rot,s,s,gx,gy),shadow=k,shadow_off=(h*.007,h*.011),shadow_blur=h*.014,rim=.25,tint=(1.03,1.03,1.03)); return X,Y
def aim(dx,dy,q):
    """how to hold the daisy so that its head is (dx,dy) from the hand: turn and point of the stem"""
    v=lambda g:(214-372+(860-g)*.0875,156-g); L=min(max(math.hypot(dx,dy)/q,150),720); a,b=290.,860.
    for _ in range(24): g=(a+b)/2; a,b=(g,b) if math.hypot(*v(g))<L else (a,g)
    w=v(g); return math.degrees(math.atan2(dx,-dy)-math.atan2(w[0],-w[1])),g
def hand(S,name,M,**fx): S.sprite_m(BK+name+'_h.png',M@mat(*S.J[name]['p']['foot'],0,1,1,*S.J[name+'_h']['p']['foot']),**fx)
def ground_flower(S,x,y,h,p,rot=0): s=h/1651*.70; S.sprite_m(S.flower,mat(x,y,rot,s,s,372,860),shadow=.4,shadow_off=(h*.007,h*.011),shadow_blur=h*.014,rim=.25,tint=(1.03,1.02,1.))
def reach(S,h): q=S.J['poet_grip']; s=h/q['h']; return (q['p']['hand'][0]-q['p']['foot'][0])*s,(q['p']['hand'][1]-q['p']['foot'][1])*s
def poetA(S,t,p,e):
    """he marches with the others, passes a daisy between the stones, stops, turns round and goes down to it"""
    y=430; x=max(e-250,STOP); fx=STOP+reach(S,FH)[0]; tn=dict(tint=(.96,.90,.90),sat=1.)
    dot(S,fx,y-54,150,170,(.03,.010,.014),.55*smooth(prog(t,4.4,5.2))); 
    if x>1150: ground_flower(S,fx,y+4,FH,p,2*math.sin(p*1.4)); return
    foot(S,x,y,FH,.85)
    n,fl=('poet_w%d'%(int(p*12+.01)%8),True) if x>STOP else pick(p,[(0,('poet_stop',True)),(5.125,('poet_stop',False)),(5.25,('poet_see',False)),(5.5,('poet_go',False)),(5.75,('poet_pick',False))])
    put(S,n,x,y,FH,flip=fl,shadow=.45,**tn); ground_flower(S,fx,y+4,FH,p,2*math.sin(p*1.4))
    if n=='poet_pick': hand(S,n,mat(x,y,0,FH/S.J[n]['h'],FH/S.J[n]['h'],*S.J[n]['p']['foot']),**tn)
def heap(S,t,p):
    z=-120; UP=-46; jump=L0<=p<L0+.25; S.sprite(S.heap,-630,600+UP*.6,w=960,flip=True,anchor=(.5,1),z=z,shadow=.6,tint=(.9,.75,.75)); d=dict(z=z,shadow=.5,rim=.25); hp=lambda i:(-26 if p<L0+.12 else -12)*(rnd('j',i)*.8+.4) if jump else 0
    S.sprite(S.easel,-930,470+UP+hp(1),h=430,rot=-38,anchor=(.5,1),tint=(.62,.50,.45),sat=.8,**d); S.sprite(S.basket,-950,540+UP+hp(2),h=190,rot=14,anchor=(.5,1),tint=(.60,.46,.42),sat=.7,**d)
    for i,(k,x,y,w,r) in enumerate(((3,-852,478,120,-16),(4,-640,524,120,12),(1,-585,530,86,74),(2,-778,512,120,-8),(0,-890,530,190,10))): S.sprite(S.hats[k],x,y+UP+hp(i+3),w=w,rot=r+(6 if jump else 0),tint=(.74,.60,.55),sat=.85,**d)
    S.sprite(S.book,-694,536+UP+hp(9),w=130,rot=-14,tint=(.72,.58,.52),sat=.8,**d); S.sprite(S.pot,-520,540+UP,w=100,rot=28,tint=(.7,.55,.5),**d)
def marotte(S,t,p,cx,cy):
    k=dict(shadow=.45,rim=.4)
    if t<L0:
        u=smooth(prog(t,.06,L0)); X=u*HX+cx*(1-u); Y=cy+u*u*(HY-40-cy); h=300-90*u; n=int(p*8+.01); spin(S,X,Y,h,-174-sum(52+4*i for i in range(n)),t,26+n)   # goes on from the last pose of s07: 26th pose, turning the same way
        return
    q=p-L0; f=pick(p,[(0,'asleep'),(L0+.375,'worry'),(1.375,'shock'),(1.875,'worry'),(2.5,'sad'),(3.25,'worry'),(4.5,'sad')]); if_=q<.12
    rot=keys(q,[(0,22),(.125,-14),(.25,-6),(.6,4),(.74,4),(.875,-16),(1.25,-12),(1.75,-12),(2.,8),(2.6,6)]); sq=.72 if if_ else 1.1 if q<.25 else 1; sh=12*(1 if int(p*8)%2 else -1) if .25<=q<.5 or 2.125<=q<2.9 else 0
    S.marS.draw(HX,HY+keys(q,[(0,6),(.125,-26),(.25,0),(.75,0),(1.2,20)]),205,t=t,pose=dict(head=sh+keys(q,[(0,20),(.25,16),(.6,-6),(1.7,0),(2.8,8)]),crest=keys(q,[(0,-26),(.5,-20),(.75,26),(1.6,16),(2.5,-14)]),earL=10*math.sin(p*7),earR=8*math.sin(p*6),thread=8*math.sin(p*5)),face=f,rot=rot,squash=sq,seed=2,flip=True,z=0,**k)
    # the rest of the stick, broken off, flies up and away
    u=prog(p,L0,L0+.75); X=HX+30+250*ease_out(u); Y=HY-20-230*math.sin(math.pi*u)+118*u; S.sprite(os.path.join(S.mar.dir,'stick.png'),X,Y,h=150,crop=(0,.55,1,1),anchor=(.5,.78),rot=40+500*ease_out(u) if u<1 else 540+68,shadow=.4,rim=.3)
    b=t-L0
    if b<.9:
        g=np.random.default_rng(3).random((40,4)); an=np.pi*(1+g[:,0]); d=(1-np.exp(-b*5))*(40+190*g[:,1]); k_=np.clip(1-b/.9,0,1); S.points(np.stack([HX+np.cos(an)*d,HY+np.sin(an)*d*.55+40*b],1),(18+40*g[:,2])*(1+b),(.30*k_,.17*k_,.11*k_,.55*k_))
        if b<.5: v=prog(b,0,.45); ring_small(S,HX,HY-120,20+230*ease_out(v),.8*(1-v))
def ring_small(S,x,y,r,o):
    n=72; a=np.linspace(0,2*np.pi,n); P=np.stack([np.stack([x+np.cos(a)*(r-1.4),y+np.sin(a)*(r-1.4)],1),np.stack([x+np.cos(a)*(r+1.4),y+np.sin(a)*(r+1.4)],1)]); S.mesh(S.sq,P,tint=(1.1,.75,.32),opacity=o)
def spin(S,X,Y,h,deg,t,n):
    """the whole Marotte turning about its middle"""
    s=h/2262.; r=math.radians(deg); ax,ay=0,-.52*h; S.mar.draw(X-(math.cos(r)*ax-math.sin(r)*ay),Y-(math.sin(r)*ax+math.cos(r)*ay),h,t=t,rot=deg,pose=dict(head=16*math.sin(n*1.7),crest=24*math.sin(n*2.1),earL=26*math.sin(n*1.3),earR=-26*math.sin(n*1.9),thread=40*math.sin(n*1.1)),face='shock',seed=9,shadow=.5,shadow_off=(10,16),shadow_blur=18,rim=.5)
# ------------------------------------------------ B: the man in blue
SB=.95; BX,BY=-1335*SB,300-2770*SB; PX,PY,PH=-110.,470.,650.; SW=7.5; G0,G1=8.0,9.125     # SW: all eyes turn to him; G0-G1: the gold climbs
ACT=[(6.0,'pick'),(6.125,'grip'),(6.375,'tug'),(6.625,'free'),(6.75,'up'),(6.875,'nose'),(7.0,'in1'),(7.125,'in2'),(7.375,'out'),(7.5,'hear'),(7.625,'look'),(8.0,'feet'),(8.25,'pul1'),(8.375,'pul3'),(8.5,'pul2'),(8.625,'turn'),(8.75,'shld'),(8.875,'end')]
def B(S,t):
    p=step(t); z=keys(t,[(6,440),(6.55,440),(7.3,500),(7.42,500),(7.82,0),(8.1,0),(10,130)]); cx=keys(t,[(6,PX+130),(6.5,PX+130),(6.95,PX+70),(7.42,PX+70),(7.82,-24),(8.1,-24),(10,-70)]); cy=keys(t,[(6,PY-215),(6.5,PY-225),(6.95,PY-395),(7.42,PY-400),(7.82,6),(8.1,6),(10,34)]); S.camera(cx,cy,z,1); S.sun=(.2,.35)
    for y_ in(-860,-560,-260,40): S.sprite(S.wall,-700,y_,w=2000,anchor=(.5,0),z=520,bright=.42)
    S.sprite(S.low,380*SB+BX,1180*SB+BY,scale=SB,anchor=(0,0),z=500,flat=.20,flatcol=(.17,.062,.045))
    E=S.T_*SB; E=np.stack([E[:,0]+BX,E[:,1]+BY,E[:,2]*1.12],1); kp=(np.abs(E[:,0])<1250)&(E[:,1]>-760)&(E[:,1]<230); slots(S,E[S.nb:][kp[S.nb:]],(.72,.56,.47),500); E=E[kp]; n=len(E); big=int(np.argmax(E[:,2]-np.abs(E[:,0]+650)*.1)); face=(PX+30,PY-560)
    up=toward((100-626*(p-TB),-820)); me=toward(face); u=1.2 if SW<=p<SW+.12 else 1.
    look=up if p<SW else mixlook(up,me,u); op=np.array([not(rnd('c',i,math.floor(p*8))<.012 and not 7.3<p<9.8) and p!=SW-.125 for i in range(n)])
    def lk(E_): L=look(E_).copy(); (L.__setitem__(big,me(E_)[big]) if 7.125<=p<SW else None); return L
    sc=np.full(n,1.16 if SW<=p<SW+.12 else 1.09 if SW<=p<SW+.25 else 1.05 if p>=SW else 1.); Es=np.concatenate([E[:,:2],(E[:,2]*sc)[:,None]],1); eyes(S,Es,lk,op,tint=(1.,.9,.76),z=500,glow=.05 if p<SW else .05+.16*math.exp(-(t-SW)*2.2)+.03)
    lit=keys(t,[(7.68,0),(7.80,1.25),(7.95,1),(9.1,1),(9.35,.0)])      # the great eye: the ring lights up in it, and its light falls on his shoes
    bw=E[big,2]; bv=me(E)[big]; bc=(E[big,0]+bv[0]*.225*bw,E[big,1]+.095*bv[1]*bw+.012*bw)
    for i,(bx,by,bh) in enumerate(((395,-470,560),)): S.sprite(S.banner,bx,by,h=bh,anchor=(.5,0),z=490,wave=(7,300,p*4.5+i*1.7,1),wave_pin='top',shadow=.5,tint=(.80,.66,.60))
    veil(S,-60,330,(.035,.012,.018),.80,z=300)
    if lit>.01:
        P=S.project(*bc,500); f=S.cammat(500)[0,0]/S.cammat(0)[0,0]; P2=S.project(PX+20,PY-20,0); S.camera(0,0,0,1); r_=bw*.175*f*1.13; dot(S,*P,r_*10,r_*10,(1.,.55,.14),.22*lit,blend='add'); dot(S,*P,r_*1.7,r_*1.7,(.02,.008,.01),.9); ring(S,P,r_,4.6,1.7*min(1.3,lit),min(1,lit))
        sh=.27*lit*keys(t,[(7.78,0),(7.95,1),(8.9,.8),(9.2,0)]); d=np.array(P2)-np.array(P); nn=np.array([-d[1],d[0]])/np.hypot(*d); a,b=np.array(P)+d*.03,np.array(P2)+d*.10; S.mesh(S.glowt,np.stack([np.stack([a-nn*r_*.8,b-nn*250]),np.stack([a+nn*r_*.8,b+nn*250])]),uv=np.array([[[.1,0],[.9,0]],[[.1,1],[.9,1]]]),tint=(1.,.62,.22),opacity=max(sh,0),blend='add') if sh>.004 else None
        S.camera(cx,cy,z,1)
    S.sprite(S.street,0,286,w=2700,sy=1.32,anchor=(.5,0),bright=.8); dot(S,PX,420,1900,420,(.85,.36,.10),.16,blend='add')
    # the citizens: they stop (two of them late), they do not turn, they go on
    go=9.625; v=300
    for row,(y,h,o0,dx,tn) in enumerate(((340,372,60,200,.46),(394,430,-40,232,.76))):
        for i in range(-2,14):
            late=.25 if (i+row*2)%7==3 else .125 if (i+row)%5==1 else 0; s0,g0=SW+late,go+.125*((i*3+row)%3); T=p if p<s0 else s0 if p<g0 else s0+(p-g0); x=o0+i*dx-v*(T-TB)-560+row*30-(26 if late>.2 else 0)
            if not -1250<x<1250: continue
            who=(BA if row==0 else FR)[(i*4+row*2+4)%(11 if row==0 else 9)]; mv=p<s0 or p>=g0; b=f'm{int(T*12+.01+i%2*0)%8}' if mv else 't' if (i+row)%6==2 and p>SW+.5 else 's'; c=shade(i+20*row); foot(S,x,y,h); put(S,f'{who}_{b}',x,y,h,flip=True,tint=(tn*c[0],tn*c[1]*.92,tn*c[2]*.88),sat=.60)
    poetB(S,t,p)
    S.sprite(S.dtower,-1010,-430,h=1900,anchor=(.5,0),z=-220,tint=(.30,.18,.18),shadow=.5,flip=True); WN=np.array([[-868,40,96],[-868,214,96]],float); slots(S,WN,(.46,.30,.25),-220); eyes(S,WN,(lambda E_:(up if p<SW else me)(E_)),np.array([p!=SW-.125,p>=SW]),tint=(.70,.50,.38),z=-220)
    S.post.update(vig=.55,vcol=(.26,.14,.17),bloom=.5,sat=1.04)
def poetB(S,t,p):
    n='poet_'+pick(p,ACT); foot(S,PX,PY,PH,.85,.7); s=PH/S.J[n]['h']; tr=1.2*(1 if int(p*8)%2 else -1) if 8.25<=p<8.625 else 0; M=mat(PX+tr,PY,0,s,s,*S.J[n]['p']['foot']); k=dict(tint=(1.,.95,.92),sat=1.05); sh=dict(shadow=.5,shadow_off=(9,13),shadow_blur=16); S.sprite_m(BK+n+'.png',M,**k,**sh)
    lev=0
    if t>G0-.02 and n+'_g' in S.J:
        g=S.J[n+'_g']; Mg=M@mat(*S.J[n]['p']['foot'],0,1,1,*g['p']['foot']); lev=keys(p,[(G0,.05),(8.125,.075),(8.25,.09),(8.5,.115),(8.625,.27),(8.75,.45),(8.875,.60),(9.0,.665),(9.125,1.08)],) if p<G1 else 1.1; yl=PY+16-(PH+40)*lev; m=170; x=np.linspace(-430,430,m); e=np.array([rnds(-1,1,'e',i//3,int(p*8)%3)*6+rnds(-2,2,'f',i,int(p*8))+9*math.sin(i*.13+p*3)+5*math.sin(i*.31) for i in range(m)]); Z=lambda a,b:S.mesh(S.sq,np.stack([np.stack([PX+x,a],1),np.stack([PX+x,b],1)]))
        with S.group(keep=True) as g1: Z(yl+e,np.full(m,PY+60.))
        S.sprite_m(BK+n+'_g.png',Mg,mask=g1['tex'],tint=(.95,.91,.86))
        if p<G1:
            with S.group(keep=True) as g2: Z(yl+e-3,yl+e+6)
            S.sprite_m(BK+n+'_g.png',Mg,emit=2.6,mask=g2['tex']); q=np.random.default_rng(int(t*24)).random((26,3)); S.points(np.stack([PX-150+300*q[:,0],yl-10-70*q[:,1]],1),4+7*q[:,2],(1.7,1.1,.4,.8),blend='add')
        elif p<9.25:                                                   # his eyes go last
            c=pt(S,M,n,'eyes')
            with S.group(keep=True) as g3: S.points([c],[[88,58]],(1,1,1,1),rot=[38])
            S.sprite_m(BK+n+'.png',M,mask=g3['tex'],**k)
        if t>=9.25: b=prog(t,9.25,9.7); dot(S,PX+30,PY-PH*.55,500*(1-b)+300,900,(1.,.62,.2),.30*(1-b),blend='add')
    # the daisy
    hx,hy=reach(S,PH); gm=860-(-hy)/(PH/1651*.70); a=S.J[n].get('ang',0)
    if p<6.625:
        c0=pt(S,M,n,'hand'); bx=PX+hx; dv=(c0[0]-bx,c0[1]-PY); q=PH/1651*.70; dot(S,bx,PY+2,74,20,(.02,.008,.01),.85); S.sprite_m(S.flower,mat(bx,PY,(math.degrees(math.atan2(dv[0],-dv[1])) if p>=6.375 else 0),q,q*(math.hypot(*dv)/-hy if p>=6.375 else 1),372,860),shadow=.4,shadow_off=(4,7),shadow_blur=9,rim=.25,tint=(1.03,1.02,1.)); hand(S,n,M,**k); rot=0; X,Y=c0
    elif p<0: ground_flower(S,PX+hx,PY,PH,p,0 if p<6.125 else 3); hand(S,n,M,**k)
    else:
        ox,oy={'free':(118,78),'up':(92,30),'nose':(56,66),'in1':(50,60),'in2':(46,56),'out':(54,64),'hear':(72,48),'look':(88,-4),'feet':(98,18),'pul1':(92,0),'pul2':(100,16),'pul3':(90,-6),'turn':(-58,78),'shld':(-96,62),'end':(-112,58)}[n[5:]]; ec=pt(S,M,n,'eyes'); hc=pt(S,M,n,'hand'); rot,gy=aim(ec[0]+ox-hc[0],ec[1]+oy-hc[1],PH/1651*.70); nod=3.5*math.sin((p-9.0)*5)*math.exp(-(p-9.0)*.8) if p>=9.0 else 0; X,Y=grab(S,n,M,PH,rot+nod,gy)
        if lev>.62 and n+'_h' in S.J: hand(S,n,M,gild=1.,bright=1.05,contrast=1.3)
        else: hand(S,n,M,**k)
        if 6.625<=p<7.1: v=prog(t,6.6,7.1); q=np.random.default_rng(8).random((22,3)); S.points(np.stack([PX+hx+(q[:,0]-.5)*150*(.3+v),PY-8-90*q[:,1]*math.sin(math.pi*min(1,v*1.1))+20*v],1),5+9*q[:,2],(.20,.10,.06,.9*(1-v)))
    if p>=9.375: pb=min(step(t-9.375),.625); u=pb/.625; r=math.radians(rot); hd=(ec[0]+ox,ec[1]+oy); S.sprite(S.petal,hd[0]+14+70*u+26*math.sin(pb*9),hd[1]+12+(PY+6-hd[1]-12)*u**1.4,h=36,rot=60+190*pb if u<1 else 84,shadow=.45,rim=.2,tint=(1.08,1.06,1.02))
# ------------------------------------------------ C: the hall, the mirror
MX,MY,MH=212.,-6.,408.; ZW=-900.                                                  # the mirror's middle and height at rest; the window wall
RX,RY=MX,MY-44                                                                     # the ring in it
R0=15.; ON=13.5                                                                   # the ring lights up
def C(S,t):
    p=step(t); cz=keys(t,[(10,-150),(11.7,672,lambda u:ease_io(u,1.8)),(14.0,728,lin),(17,745,lin)]); e=ramp(t,14.0,16.7,0,1,lambda u:ease_io(u,2.1)); f=1600/(1600-cz); cx,cyy=keys(t,[(10,78),(11.7,20),(14,36)]),keys(t,[(10,-40),(11.7,8),(14,4)]); Z=(300/(R0*f))**e; k=(1-smooth(prog(t,14.0,15.9))); X,Y=RX-(RX-cx)*k/Z,RY-(RY-cyy)*k/Z; S.camera(X,Y,cz,Z); S.sun=(.45+.03*(t-10),.35)
    dk=1-smooth(prog(t,15.3,16.45))
    if dk>0: hall(S,t,p,dk)
    if cz<638:
        S.sprite(S.window,0,-8,scale=1.,z=ZW); WE=np.array([[-470,-250,150],[-760,-120,96],[-700,-118,70],[505,-395,118],[640,60,210],[-560,330,190],[-905,250,120],[880,-180,96],[960,-176,70],[560,420,92],[-430,60,70],[905,400,130],[-1050,-420,150],[1080,120,90]],float); eyes(S,WE,toward((0,20)),np.array([not(10.75<=p<10.875 and i%3==0) for i in range(len(WE))]),tint=(.86,.66,.50),z=ZW,glow=.05)
    P=S.project(RX,RY); on=ramp(t,ON,ON+.25); bl=keys(t,[(15.35,1.),(15.52,.02,ease_in),(15.60,.02),(15.84,1.,ease_out)]); wd=keys(t,[(ON,2.2),(14.,2.2),(16.7,5.,ease_io)]); R_=R0*f*Z
    if on>0:
        S.camera(0,0,0,1); fl=1+1.6*math.exp(-(t-ON)*6)
        if t>=16.7: P=(0.,0.); R_=300.
        ring(S,P,R_,wd,1.6*fl,on,sy=bl); S.camera(X,Y,cz,Z)
    v=smooth(prog(t,16.0,16.7)); S.post.update(vig=.62-.20*v,vcol=(.24+.06*v,.13+.07*v,.13+.07*v),bloom=.5-.08*v,sat=1.02)
KING=[(10,'vain1'),(10.625,'vain2'),(11.0,'vain1'),(11.375,'stand'),(11.625,'lean'),(12.0,'face1'),(12.125,'face2'),(12.5,'shock1'),(12.625,'shock2'),(12.875,'shock3'),(13.0,'shock2'),(13.125,'shock3'),(13.25,'grin1'),(13.5,'comp1'),(13.875,'comp2'),(14.375,'comp1'),(14.875,'comp2')]
def hall(S,t,p,dk):
    g=lambda k:(k*dk,k*dk*.94,k*dk*.86)
    S.sprite(S.leafwall,0,-150,w=2300,z=900,tint=g(.60),glint=.12*dk); S.sprite(S.cope,-10,-60,w=1080,z=860,tint=(.30*dk,.20*dk,.22*dk),sat=.55,shadow=.6); S.sprite(S.beam,-10,-60-1080*.225-2,scale=1,sx=1130/928,sy=.34,z=855,gild=1.,tint=g(.8),shadow=.6); S.sprite(S.beam,-10,-60+1080*.225,scale=1,sx=1080/928,sy=.16,z=855,gild=1.,tint=g(.6),shadow=.5)
    dot(S,-140,-40,900,900,(1.,.55,.16),.20*dk,z=850,blend='add'); S.sprite(S.floor,0,196,w=2700,anchor=(.5,0),z=0,tint=g(.95))
    for z,x,h,b in((620,560,900,.55),(330,600,980,.72),(40,650,1080,.88)):
        for s in(-1,1): dot(S,s*x,300-z*.16,300,50,(.02,.01,.01),.7*dk,z=z); S.sprite(S.column,s*x,306-z*.16,h=h,anchor=(.5,1),flip=s>0,z=z,tint=g(b),shadow=.5)
    # the mirror stands on a step of its own
    fy=MY+MH/2; mw=MH*1100/1500; dot(S,MX+6,fy+74,mw*1.75,64,(.02,.01,.01),.9*dk); S.sprite(S.cope,MX,fy+37,scale=1,sx=mw*1.12/(.46*1960),sy=66/(.21*882),crop=(.20,.395,.66,.605),anchor=(.43,.5),tint=g(.55),shadow=.5)
    for yy,wd,hh in((2,mw*1.20,13),(72,mw*1.26,15)): S.sprite(S.beam,MX,fy+yy,scale=1,sx=wd/928,sy=hh/74,tint=(.80*dk,.52*dk,.23*dk),shadow=.5)
    n='k_'+pick(p,KING); q=S.J[n]['p']; gone=keys(p,[(12.125,0),(12.25,.6),(12.375,1.)])
    with S.group(keep=True) as m: S.sprite(S.glass,MX,MY,h=MH)
    rh=455.; s=rh/S.J[n]['h']; q0=S.J['k_stand']['p']; fdx,fdy=(q['face'][0]-q['foot'][0])*s,(q['face'][1]-q['foot'][1])*s; dm=keys(t,[(13.0,.45),(13.5,0.)]); f0=((q0['face'][0]-q0['foot'][0])*s,(q0['face'][1]-q0['foot'][1])*s); ox,oy=RX-fdx+dm*(fdx-f0[0]),RY-fdy+dm*(fdy-f0[1])
    with S.group(keep=True) as r:
        S.sprite(S.sq,MX,MY,scale=1,sx=mw/7,sy=MH/7,tint=(.020*dk,.009*dk,.013*dk)); S.sprite(S.cope,MX+30,MY-10,h=MH*1.1,tint=g(.13),sat=.6); dot(S,MX,MY,mw*2.,MH*1.1,(.012,.006,.01),.5); M=put(S,n,ox,oy,rh,shadow=0,tint=g(.66),sat=.82); c=pt(S,M,n,'face'); fs=S.J[n]['fs']*s
        if gone>0: S.sprite(S.disc,c[0],c[1],scale=1,sx=830*fs/256,sy=1000*fs/256,rot=S.J[n]['ang'],tint=(.012,.006,.010),opacity=gone)
        S.mesh(S.sq,np.array([[[MX-150,MY+170],[MX-60,MY+170]],[[MX+60,MY-220],[MX+120,MY-220]]]),tint=(.8,.75,.7),opacity=.05*dk)
    S.layer(r,mask=m['tex']); S.sprite(S.frame,MX,MY,h=MH,shadow=.6,shadow_off=(8,12),shadow_blur=18,tint=g(.66),glint=.10*dk); S.sprite(S.crownt,MX,MY-MH/2+12,w=84,anchor=(.5,1),tint=g(.62),shadow=.5)
    x=keys(p,[(10,-168),(11.375,-168),(11.625,-140),(12.0,-126),(12.375,-122),(12.5,-150),(12.625,-172),(13.25,-160),(13.5,-150)]); foot(S,x,292,478,.85*dk,.62); put(S,n,x,294,478,flip=True,shadow=.5,tint=(dk*1.02,dk*.97,dk*.90))
    if 12.125<t<13.2:
        with S.group(mask=m['tex']): v=prog(t,12.125,13.1); [ring_small(S,RX,RY,14+120*ease_out(clamp(v*1.3-.2*i)),.40*(1-v)) for i in range(2) if v*1.3-.2*i>0]
def draw(S,t):
    if t<TB: A(S,t)
    elif t<TC: B(S,t)
    else: C(S,t)
