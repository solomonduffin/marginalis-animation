"""s08 THE CITY OF EYES, 17 s. A 0-5 the Marotte lands, the windows wake, the colossus is carried past; B 5-10.25 the man in blue and the daisy; C 10-17 the palace window (he sees what he did), the mirror, the ring.
People are finished drawings from bake_folk.py (assets/cut/s08/bk), one per pose; put() stands them on the ground."""
from kit import *
import numpy as np, math, sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0,HERE)
from eyes_table import table,small
from kit.puppet import mat
DUR=17.0; TB,TC=5.0,10.0; K='assets/cut/s08/'; CAST='assets/cut/cast/'; BK=K+'bk/'; L0=.625     # L0: the Marotte lands
lin=lambda u:u
def setup(S):
    for n in('low','wall','heap','cope','floor','column','leafwall','flower','petal','street','streak','ramp','rope','disc','slot','eye_white','eye_lid','eye_pup'): setattr(S,n,S.tex(K+n+'.png'))
    S.flower=S.tex(K+'flower2.png'); S.tuft=[S.tex(K+f'tuft_{q}.png') for q in 'bf']; S.ray=S.tex(K+'ray.png'); S.hole=S.tex(K+'hole.png'); S.flowerG=S.tex(K+'flower_g.png'); S.flowerH=S.tex(K+'flower_h.png'); S.city=S.tex(K+'city2.png'); S.banner=S.tex(K+'banner2.png'); S.dtower=S.tex(K+'dtower2.png'); S.window=S.tex(K+'window2.png'); S.frame=S.tex(K+'mirror2.png'); S.glass=S.tex(K+'glass2.png'); S.eye_shut=S.tex(K+'eye_shut2.png'); S.crownt=S.tex('assets/cut/fool/motley/crown.png')
    S.skyt=S.tex('assets/plates/s08/sky.png'); S.T_=np.array(table()+small()); S.nb=len(table()); S.beam=S.tex('assets/cut/s02/beam.png'); S.hats=[S.tex(CAST+f'hat_{n}.png') for n in('straw','mauve','grey')]+[S.tex('assets/cut/s02/cap_purple.png'),S.tex('assets/cut/s02/hat_pink.png')]; S.easel=S.tex('assets/cut/s02/easel_2.png'); S.book=S.tex('assets/cut/s02/book.png'); S.pot=S.tex('assets/cut/s02/pot.png'); S.basket=S.tex(CAST+'basket.png')
    S.mar=Puppet(S,'assets/cut/fool/marotte'); S.marS=Puppet(S,'assets/cut/fool/marotte_short'); S.king=Puppet(S,'assets/cut/fool/motley'); S.HJ=json.load(open(os.path.join(ROOT,'assets/cut/s08/hold/hold.json'))); S.king.parts['foreLo'].update(img='../../s08/hold/foreLo.png',pivot=[400.,140.],scale=.5); S.king.parts['eyes']['faces']['golddn']='../../s08/hold/eyes_golddn.png'; [S.king.parts[p_]['faces'].update(v_) for p_,v_ in json.load(open(os.path.join(ROOT,'assets/cut/s08/hold/face.json'))).items()]; [S.tex(os.path.join(S.king.dir,f_)) for p_ in('eyes','brows','mouth') for f_ in S.king.parts[p_]['faces'].values()]; S.tex('assets/cut/s08/hold/eyes_golddn.png'); S.J={}; [S.J.update(json.load(open(os.path.join(ROOT,BK,f'bk_{n}.json')))) for n in('poet','crowd','colossus')]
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
FR=['vil_green','vil_redlady','vil_yellow','vil_rosegown','sol_red','vil_redhood','vil_pilgrim','vil_overseer','vil_orange']; BA=['vil_pointer','sol_green','vil_overseer','vil_redhood','vil_green','sol_red','vil_rosegown','vil_pilgrim','sol_green','vil_redlady','vil_yellow']; BE=['vil_redhood','vil_overseer','vil_yellow','vil_green','vil_pilgrim']
def shade(i): v=rnd('cl',i); return ((1.0,.80,.66),(.92,.82,.70),(1.05,.74,.60),(.86,.76,.70))[int(v*3.99)]
# ------------------------------------------------ the golden colossus on its litter
def effigy(S,x,y,h,t,p,rot=0.,z=0):
    """x, y: the middle of the litter, resting on the poles"""
    s=h/640.; r=math.radians(rot); R=lambda a,b:(x+math.cos(r)*a*s-math.sin(r)*b*s,y+math.sin(r)*a*s+math.cos(r)*b*s); beat=int(math.floor(p*3+1e-6)); sway=1.6*(1 if beat%2 else -1)*(1 if p*3%1<.7 else .3)
    dot(S,x,y-h*.62,h*1.7,h*1.9,(.05,.008,.012),.66,z=z); v=pick((p*.75)%1*4,[(0,0),(1,1),(2,2),(3,1)]); n=f'col_{v}'
    dot(S,*R(0,-h*.80/s),h*1.02,h*1.12,(.030,.006,.012),.60,z=z); dot(S,*R(14,-h*.97/s),h*.86,h*.62,(.022,.004,.010),.86,z=z)      # calm dark air behind his head and arms
    S.sprite(S.cope,*R(0,-44),scale=1,sx=470*s/(.46*1960),sy=88*s/(.21*882),z=z,rot=rot,crop=(.20,.395,.66,.605),anchor=(.43,.5),shadow=.45,tint=(.86,.66,.62))
    for yy,wd,hh in((-88,500,17),(-3,500,17)): S.sprite(S.beam,*R(0,yy),scale=1,sx=wd*s/928,sy=hh*s/74,rot=rot,z=z,tint=(.86,.55,.24),bright=1.05,shadow=.4)
    X,Y=R(0,-93); M=put(S,n,X,Y,h,rot=rot+sway*.6,z=z,shadow=.55,tint=(.80,.76,.72),contrast=1.08)
    for k,sx in(('tL',-1),('tR',1)): a=pt(S,M,n,k); line(S,S.rope,R(sx*222,-90),(a[0],a[1]+10*s),9*s,z=z,tint=(.95,.74,.52),shadow=.5)
    dot(S,*R(0,-92),250*s,40*s,(.02,.006,.006),.75,z=z); S.sprite(S.beam,*R(0,-84),scale=1,sx=300*s/928,sy=30*s/74,rot=rot,z=z,tint=(.92,.60,.27),bright=1.05,shadow=.5)      # a rail in front of his feet: he stands in the litter
    for k in('eL','eR'): dot(S,*pt(S,M,n,k),24*s,24*s,(1.,.62,.18),.35,z=z,blend='add')
def pole(S,x,y,rot,w,tn,s=.8): r=math.radians(rot); d=560*s; line(S,S.beam,(x-math.cos(r)*d,y-math.sin(r)*d),(x+math.cos(r)*d,y+math.sin(r)*d),w,tint=tn,shadow=.5,shadow_off=(4,8),shadow_blur=7)
# ------------------------------------------------ A: the city
XC,YC,SC=(38.,-488.,.625); ZC=700.                                                # raw city pixels -> stage
HX,HY=-742.,424.                                                                  # where the Marotte lies
def ex(t): return keys(t,[(-1,1500),(2.5,640,lin),(2.75,618,lin),(3.25,440,lin),(5,14,lin)])
STOP,FH=30.,242.                                                                  # the man in blue
def A(S,t):
    p=step(t); fall=keys(t,[(0,-1500),(.26,-640,lin),(.64,14,ease_out),(.8,0)]); u=keys(t,[(.16,0),(.62,1),(1.34,1),(2.55,0)]); push=smoother(prog(t,3.5,5.3)); zm=1+.82*u+.20*push; cx=-455*u+34*push; cy=fall+238*u+44*push; S.camera(cx,cy,0,zm); q=math.exp(-(t-L0)*9) if t>L0 else 0; S.shake=(0,9*q*math.cos((t-L0)*70)); S.sun=(.62+.03*t,.30)
    hx=XC-1730*SC
    S.sprite(S.skyt,-60,-320,w=3300,z=5000)
    dot(S,250,-150,2300,900,(.95,.30,.06),.20,z=4000,blend='add')
    S.sprite(S.city,XC,YC-170*SC/.8,scale=SC/.8,anchor=(.5,0),z=ZC,bright=1.14)
    E=S.T_*SC; E=np.stack([E[:,0]+hx,E[:,1]+YC,E[:,2]],1); n=len(E); idx=np.arange(n); un=np.array([rnd('o',i) for i in idx]); first=int(np.argmin(np.hypot(S.T_[:,0]-893/.52,S.T_[:,1]-500/.52))); dist=np.hypot(E[:,0]-E[first,0],E[:,1]-E[first,1]); wake=1.5+dist/1900*.62+un*.12; wake[first]=1.25
    op=p>=wake; bl=np.array([rnd('b',i,math.floor(p*8))<.010 for i in idx]); op&=~(bl&(p>2.6)); op&=~((idx!=first)&(p>=3.0+.75*un)&(np.array([rnd('cm',i) for i in idx])<np.where(E[:,2]<np.median(E[:,2]),.72,.30))); e=ex(p); tgt=(e-20,-250); L=toward((HX,HY-60)); R=toward(tgt)
    look=L if p<2.25 else mixlook(L,R,1.22) if p<2.375 else R
    slots(S,E[S.nb:],(.78,.62,.52),ZC); eyes(S,E,look,op,tint=(1.,.92,.80),z=ZC,glow=.05)
    for i,(bx,by,bh) in enumerate(((-392,-118,250),(352,-60,250),(640,-70,230),(-640,20,190))): S.sprite(S.banner,bx,by,h=bh,anchor=(.5,0),z=ZC,wave=(5,150,p*5+i*1.7,1),wave_pin='top',shadow=.5,tint=(.92,.80,.72))
    veil(S,60,430,(.035,.012,.018),.93,z=300); dot(S,120,330,2400,460,(.55,.12,.03),.16,z=200,blend='add')
    # the rampart, the people, the colossus
    S.sprite(S.wall,0,372,w=2900,anchor=(.5,0),sy=.10,bright=.85); S.sprite(S.wall,0,414,w=2900,anchor=(.5,0),bright=.62); S.sprite(S.sq,0,415,scale=1,sx=2900/8,sy=.6,tint=(.75,.42,.18),opacity=.8)
    WE=np.array([[-330,478,62],[-60,482,54],[230,478,66],[505,481,54],[790,478,64]],float); eyes(S,WE,look,np.array([p>=1.75+.125*abs(i-1) for i in range(5)]),tint=(.86,.72,.6))
    lur=keys(p,[(2.25,0),(2.5,-2.4),(2.625,-7.6),(2.875,-6.4),(3.125,2.8),(3.375,-1.2),(3.625,0)]); dip=keys(p,[(2.375,0),(2.625,15),(2.875,12),(3.25,0)]); beat=5 if p*3%1<.6 else 0; ly=222-beat+dip*.5
    fr=int(p*12+.01)%8 if not 2.5<=p<2.75 else 2; G=dict(sat=.62)
    def man(i,x,y,h,who,b=None,tn=1.,rot=0,**k):
        if not -1150<x<1200: return
        foot(S,x,y,h); c=shade(i); put(S,f'{who}_{b or "m"}{(fr+(0 if b!="t" else 0))%8}',x,y,h,flip=True,rot=rot,tint=(c[0]*tn*.86,c[1]*tn*.80,c[2]*tn*.76),**{**G,**k})
    for i,o in enumerate(range(-570,1500,118)): c=abs(o)<440; man(i,e+o,398,218,BE[i%5] if c else BA[(i*3+2)%11],'b' if c else None,.40 if c else .60)
    if e<1350: pole(S,e,ly-10,lur,13,(.34,.21,.13)); effigy(S,e,ly,520,t,p,lur); pole(S,e,ly+16,lur,16,(.60,.38,.23))
    for i,o in enumerate([-425,-215,-5,205,415]+list(range(560,1500,132))):
        c=abs(o)<450; st=c and o<-150 and 2.5<=p<3.0; man(50+i,e+o,413+(7 if st else 0),238,BE[(3,0,2,1,4)[i]] if c else FR[(i*2+1)%9],'b' if c else None,.98,rot=-7 if st else 0)
    for i,(o,n_) in enumerate(((-655,'trm_red'),(-560,'trm_pink'))): man(90+i,e+o,414,246,n_)
    poetA(S,t,p,e)
    # near things
    S.sprite(S.dtower,1075,-250,h=1650,anchor=(.5,0),z=-260,tint=(.30,.19,.19),shadow=.5); WN=np.array([[922,196,92],[922,366,92]],float); slots(S,WN,(.44,.28,.24),-260); eyes(S,WN,look,np.array([p>=1.875,p>=2.0]),tint=(.66,.47,.37),z=-260)
    heap(S,t,p)
    if t<.42: S.sprite(S.streak,0,327-1760*t,w=1940,sy=1.35,screen=True,opacity=1-smooth(prog(t,.04,.34)))       # the last picture of s07 goes on
    marotte(S,t,p,cx,cy)
    S.post.update(vig=.44,vcol=(.32,.17,.18),bloom=.5,sat=1.03,expo=1.06)
def grab(S,name,M,h,rot,gy=None,k=.42,fl=None):
    """the daisy in his hand; with the fingers over the stem. gy: which point of the stem he holds (flower px)"""
    s=h/1651*.70; X,Y=pt(S,M,name,'hand'); gy=gy or 815; gx=372-(860-gy)*.0875; S.sprite_m(fl or S.flower,mat(X,Y,rot,s,s,gx,gy),shadow=k,shadow_off=(h*.007,h*.011),shadow_blur=h*.014,rim=.25,tint=(1.03,1.03,1.03)); return X,Y
def aim(dx,dy,q):
    """how to hold the daisy so that its head is (dx,dy) from the hand: turn and point of the stem"""
    v=lambda g:(214-372+(860-g)*.0875,156-g); L=min(max(math.hypot(dx,dy)/q,150),720); a,b=290.,860.
    for _ in range(24): g=(a+b)/2; a,b=(g,b) if math.hypot(*v(g))<L else (a,g)
    w=v(g); return math.degrees(math.atan2(dx,-dy)-math.atan2(w[0],-w[1])),g
def hand(S,name,M,**fx): S.sprite_m(BK+name+'_h.png',M@mat(*S.J[name]['p']['foot'],0,1,1,*S.J[name+'_h']['p']['foot']),**fx)
def tuft(S,x,y,h,i): S.sprite(S.tuft[i],x,y,scale=h/1651*.86,anchor=(.5,.81),tint=(.80,.70,.62),sat=.8)      # the crack in the boards it grows from
def ground_flower(S,x,y,h,p,rot=0): s=h/1651*.70; S.sprite_m(S.flowerG,mat(x,y,rot,s,s,372,860),shadow=.4,shadow_off=(h*.007,h*.011),shadow_blur=h*.014,rim=.25,tint=(1.03,1.02,1.))
def reach(S,h): q=S.J['poet_grip']; s=h/q['h']; dy=(q['p']['hand'][1]-q['p']['foot'][1])*s; return (q['p']['hand'][0]-q['p']['foot'][0])*s-.0875*dy+4,dy      # the stem leans: its foot stands a little to the right of the fist
def poetA(S,t,p,e):
    """he marches with the others, passes a daisy between the stones, stops, turns round and goes down to it"""
    y=430; x=max(e-250,STOP); fx=STOP+reach(S,FH)[0]; tn=dict(tint=(.96,.90,.90),sat=1.)
    dot(S,fx,y-54,150,170,(.03,.010,.014),.55*smooth(prog(t,3.4,4.2))); 
    if x>1150: tuft(S,fx,y+4,FH,0); ground_flower(S,fx,y+4,FH,p,2*math.sin(p*1.4)); tuft(S,fx,y+4,FH,1); return
    foot(S,x,y,FH,.85)
    n,fl=('poet_w%d'%(int(p*12+.01)%8),True) if x>STOP else pick(p,[(0,('poet_stop',True)),(4.125,('poet_stop',False)),(4.25,('poet_see',False)),(4.5,('poet_go',False)),(4.75,('poet_pick',False))])
    tuft(S,fx,y+4,FH,0); put(S,n,x,y,FH,flip=fl,shadow=.45,**tn); ground_flower(S,fx,y+4,FH,p,2*math.sin(p*1.4)); tuft(S,fx,y+4,FH,1)
    if n=='poet_pick': hand(S,n,mat(x,y,0,FH/S.J[n]['h'],FH/S.J[n]['h'],*S.J[n]['p']['foot']),**tn)
def heap(S,t,p):
    z=-120; UP=-46; jump=L0<=p<L0+.25; S.sprite(S.heap,-630,600+UP*.6,w=960,flip=True,anchor=(.5,1),z=z,shadow=.6,tint=(.9,.75,.75)); d=dict(z=z,shadow=.5,rim=.04,edge=.95); hp=lambda i:(-26 if p<L0+.12 else -12)*(rnd('j',i)*.8+.4) if jump else 0
    S.sprite(S.easel,-930,470+UP+hp(1),h=430,rot=-38,anchor=(.5,1),tint=(.62,.50,.45),sat=.8,**d); S.sprite(S.basket,-950,540+UP+hp(2),h=190,rot=14,anchor=(.5,1),tint=(.60,.46,.42),sat=.7,**d)
    for i,(k,x,y,w,r) in enumerate(((3,-852,478,120,-16),(4,-640,524,120,12),(1,-585,530,86,74),(2,-778,512,120,-8),(0,-890,530,190,10))): S.sprite(S.hats[k],x,y+UP+hp(i+3),w=w,rot=r+(6 if jump else 0),tint=(.74,.60,.55),sat=.85,**d)
    S.sprite(S.book,-694,536+UP+hp(9),w=130,rot=-14,tint=(.72,.58,.52),sat=.8,**d); S.sprite(S.pot,-520,540+UP,w=100,rot=28,tint=(.7,.55,.5),**d)
def marotte(S,t,p,cx,cy):
    k=dict(shadow=.45,rim=.4)
    if t<L0:
        u=smooth(prog(t,.06,L0)); X=u*HX+cx*(1-u); Y=cy+u*u*(HY-40-cy); h=300-90*u; n=int(p*8+.01) if t>.03 else -1; spin(S,X,Y,h,-174-sum(52+4*i for i in range(n)) if n>=0 else -126,t,26+n)   # goes on from the last pose of s07: 26th pose, turning the same way
        return
    q=p-L0; f=pick(p,[(0,'asleep'),(L0+.375,'worry'),(1.375,'shock'),(1.875,'worry'),(2.5,'sad'),(3.25,'worry'),(4.5,'sad')]); if_=q<.12
    rot=keys(q,[(0,22),(.125,-14),(.25,-6),(.6,4),(.74,4),(.875,-16),(1.25,-12),(1.75,-12),(2.,8),(2.6,6)]); sq=.72 if if_ else 1.1 if q<.25 else 1; sh=12*(1 if int(p*8)%2 else -1) if .25<=q<.5 or 2.125<=q<2.9 else 0
    S.marS.draw(HX,HY+keys(q,[(0,6),(.125,-26),(.25,0),(.75,0),(1.2,20)]),205,t=t,pose=dict(head=sh+keys(q,[(0,20),(.25,16),(.6,-6),(1.7,0),(2.8,8)]),crest=keys(q,[(0,-26),(.5,-20),(.75,26),(1.6,16),(2.5,-14)]),earL=10*math.sin(p*7),earR=8*math.sin(p*6),thread=8*math.sin(p*5)),face=f,rot=rot,squash=sq,seed=2,flip=True,z=0,**k)
    b=t-L0
    if b<.9:
        g=np.random.default_rng(3).random((40,4)); an=np.pi*(1+g[:,0]); d=(1-np.exp(-b*5))*(40+190*g[:,1]); k_=np.clip(1-b/.9,0,1); S.points(np.stack([HX+np.cos(an)*d,HY+np.sin(an)*d*.55+40*b],1),(18+40*g[:,2])*(1+b),(.30*k_,.17*k_,.11*k_,.55*k_))
        if b<.375: burst(S,HX,HY-60,int(b*8+.01))
def burst(S,x,y,k):
    """the knock of the landing, as an engraver would cut it: a few short tapering strokes, new on each pose"""
    for i in range(13):
        a=math.pi*(1.02+.96*(i+.5+rnds(-.3,.3,'bu',i,k))/13); r0=(70,120,165)[k]+rnds(-12,12,'b0',i,k); r1=r0+(95,75,40)[k]*rnds(.6,1.15,'b1',i,k); c,s_=math.cos(a),math.sin(a); w=(4.2,3.2,2.)[k]; n=(-s_*w/2,c*w/2); A0,B0=(x+c*r0,y+s_*r0),(x+c*r1,y+s_*r1)
        S.mesh(S.sq,np.array([[[A0[0]-n[0],A0[1]-n[1]],[B0[0]-n[0]*.15,B0[1]-n[1]*.15]],[[A0[0]+n[0],A0[1]+n[1]],[B0[0]+n[0]*.15,B0[1]+n[1]*.15]]]),tint=(.98,.70,.36),opacity=(.95,.8,.5)[k])
def spin(S,X,Y,h,deg,t,n):
    """the whole Marotte turning about its middle"""
    s=h/2262.; r=math.radians(deg); ax,ay=0,-.52*h; S.mar.draw(X-(math.cos(r)*ax-math.sin(r)*ay),Y-(math.sin(r)*ax+math.cos(r)*ay),h,t=t,rot=deg,pose=dict(head=16*math.sin(n*1.7),crest=24*math.sin(n*2.1),earL=26*math.sin(n*1.3),earR=-26*math.sin(n*1.9),thread=40*math.sin(n*1.1)),face='shock',seed=9,shadow=.5,shadow_off=(10,16),shadow_blur=18,rim=.5)
# ------------------------------------------------ B: the man in blue
SB=.95; BX,BY=-1335*SB,300-2770*SB; PX,PY,PH=-110.,470.,650.; SW=6.5; G0,G1,GE=7.0,9.125,9.375     # SW: all eyes turn to him; G0-G1: the gold climbs; GE: his eyes go last
ACT=[(5.0,'pick'),(5.125,'grip'),(5.25,'tug'),(5.375,'tug2'),(5.625,'pop'),(5.75,'free'),(5.875,'nose'),(6.0,'in1'),(6.125,'in2'),(6.375,'out'),(6.5,'hear'),(6.625,'look'),(7.0,'feet'),(7.25,'sq'),(7.375,'hv1'),(7.5,'hv2'),(7.625,'stp1'),(7.875,'stp2'),(8.0,'lift1'),(8.25,'lift2'),(8.375,'str1'),(8.5,'str2'),(8.625,'str1'),(8.75,'hold3'),(8.875,'holdb'),(9.0,'hold')]
LEV=[(7.0,.05),(7.125,.07),(7.25,.10),(7.375,.13),(7.5,.18),(7.625,.23),(7.75,.28),(7.875,.33),(8.0,.39),(8.125,.45),(8.25,.51),(8.375,.555),(8.5,.575),(8.625,.585),(8.75,.67),(8.875,.735),(9.0,.75),(9.125,1.08)]     # it waits at the heart (8.4-8.7) and under the chin (8.9-9.1)
GO=9.625; GAP=400.                                                                  # the march goes on; the empty ground round him
def lev_(p): return 0. if p<G0 else pick(p,LEV)
# the witnesses, left to right. who, x where they stop, when they stop, [time, pose, step from there], when they go on. Poses: WIT in bake_folk.py
WT=[('vil_rosegown',-1190,6.5,[],9.75),('vil_pointer',-1010,6.625,[],9.875),
 ('vil_green',-652,6.5,[(6.75,'y0',0),(7.125,'y1',-4),(7.375,'y2',-10),(7.75,'y3',-10),(8.,'y2',-10),(8.25,'y3',-10),(8.5,'y2',-10),(8.875,'y4',-10)],9.875),      # throws his hands up before his face
 ('vil_redhood',-490,6.625,[(6.75,'y0',0),(7.0,'y1',-8),(7.25,'y2',-22),(7.625,'y3',-26),(7.875,'y2',-26),(8.125,'y3',-26),(8.375,'y2',-26),(8.625,'y3',-26),(9.0,'y4',-26)],9.75),      # starts back, palms out: not me
 ('vil_orange',306,6.5,[(6.625,'x0',0),(7.0,'x1',12),(7.25,'x2',24),(7.5,'x3',34),(8.875,'x4',34)],9.75),      # hand to her cheek, open-mouthed
 ('vil_pilgrim',536,6.625,[(6.75,'x0',0),(7.25,'x1',10),(7.375,'x1',22),(7.625,'x2',30),(8.125,'x3',30),(8.375,'x2',30),(8.625,'x3',30),(9.0,'x4',30)],9.875),      # is it on me too? looks at his own hands
 ('sol_red',772,6.5,'time',9.625),                                                                              # goes on marking time; at 7.875 he sees it and stops dead, at 9.0 he is a soldier again
 ('vil_overseer',1065,6.625,[],9.75),('vil_rosegown',1230,6.5,[],9.875)]
def shine(p,x):
    """how much of the gold's light reaches somebody at x: grows with the gold, trembles from pose to pose"""
    return (0. if p<6.875 else keys(p,[(6.875,.45),(7.5,.85),(8.5,1.2),(9.125,1.55),(9.375,1.3),(9.75,.8)])*rnds(.90,1.06,'sh',int(p*8)))*math.exp(-max(0,abs(x-PX)-330)/1100)
def crowdB(S,p):
    """behind, a dark mass that marches, stops, and gives way. In front nine people with air between them, each with one thing to do"""
    v=300; y,h=332,352
    for i in range(-2,14):
        late=.25 if i%7==3 else .125 if i%5==1 else 0; s0,g0=SW+late,GO+.125*(i*3%3); T=p if p<s0 else s0 if p<g0 else s0+(p-g0); x=60+i*188-v*(T-TB)-560; d=60+i*188-v*(s0-TB)-560-(PX+70); sg=1 if d>0 else -1; ad=abs(d); t0=G0+.125+.125*int(ad/190); t0=G0+.125+.125*int(max(0,1000-ad)/260); run=max(0,p-t0-.125) if d<1500 else 0.; x+=sg*860*run*min(1.,.6+run)
        if not -1250<x<1250: continue
        mv=p<s0 or run>0; fl=d<0 if run>0 else True if p<t0 else d>0; put(S,f"{BA[(i*4+4)%11]}_{f'm{int(p*12+.01)%8}' if mv else 'f' if p>=t0 else 's'}",x,y,h,flip=fl,tint=(.30,.22,.21),sat=.35,contrast=.8,shadow=.2)
    y,h=396,432
    for n,xs,s0,A_,g0 in WT:
        c=shade(len(n)*3+int(xs/50)); tn=.72; c=(tn*c[0],tn*c[1]*.93,tn*c[2]*.88); c=(c[0]*.95,c[1]*1.0,c[2]*.96) if n in('vil_pilgrim','vil_green') else c
        if p<s0 or p>=g0:
            x=xs+v*(s0-p) if p<s0 else xs+(A_[-1][2] if A_ and A_!='time' else 0)-v*(p-g0)
            if -1250<x<1250: foot(S,x,y,h); put(S,f"{n}_m{int(p*12+.01)%8}",x,y,h,flip=True,tint=c,sat=.62)
            continue
        if A_=='time': k,dx=('x3' if 7.875<=p<9.0 else ('x1','x0','x2','x0')[int((p-SW)*8+.01)//2%4]),0
        elif not A_ or p<A_[0][0]: k,dx=None,0
        else: k,dx=[q[1:] for q in A_ if p>=q[0]][-1]
        x=xs+dx; fl=x>PX; foot(S,x,y,h); L=shine(p,x) if k else 0.; c=(c[0]*(1+.42*L),c[1]*(1+.30*L),c[2]*(1+.10*L)); m=f'{n}_{k}' if k else n+'_s'; fl=fl if k else True; put(S,m,x,y,h,flip=fl,tint=c,sat=.62)
        if k and L>.01: put(S,m+'_r',x,y,h,flip=fl,blend='add',shadow=0,opacity=min(1,L*.72),tint=(1.18,.90,.58))
def rays(S,P,yl,o,k,lev):
    """gilded rays, as painters laid them: leaf on red bole, straight and flaming by turns, no two alike. They come down in front of him and end where the gold is climbing"""
    P=np.array(P,float); n=9; hi=PX+108-92*smooth(prog(lev,.35,.75)); lo=PX-108+30*smooth(prog(lev,.5,.8))
    for i in range(n):
        big=i%2==0; u=(i+.5)/n+rnds(-.035,.035,'rx',i); b=np.array([lo+(hi-lo)*u,yl+rnds(-2,9,'ry',i,k)]); d=b-P; L=np.hypot(*d); d/=L; nn=np.array([-d[1],d[0]]); s=np.linspace(0,1,20); a0=46+(0 if big else rnds(60,190,'ra',i)); r=a0+(L-a0)*s; w=1.6+(rnds(6.5,10.5,'rw',i) if big else rnds(2.6,4.,'rw',i))*s; w*=np.where(s>.97,.35,1.); c=P[None]+d[None]*r[:,None]; u0=(i*.137)%.38; uv=np.stack([np.stack([u0+s*.62,np.zeros(20)],1),np.stack([u0+s*.62,np.ones(20)],1)])
        S.mesh(S.ray,np.stack([c-nn*w[:,None]/2,c+nn*w[:,None]/2]),uv=uv,tint=(1.34,1.16,.80),opacity=o*(rnds(.80,1.,'ro',i,k) if big else rnds(.5,.85,'ro',i,k))); dot(S,b[0],b[1],44,28,(1.,.66,.24),.45*o,blend='add')
def beam_(S,P,yl,o):
    P=np.array(P,float); c=np.array([PX+4,(PY+8+yl)/2]); d=c-P; nn=np.array([-d[1],d[0]])/np.hypot(*d); hw=70+.36*(PY-yl); S.mesh(S.glowt,np.stack([np.stack([P-nn*12,c-nn*hw]),np.stack([P+nn*12,c+nn*hw])]),uv=np.array([[[.1,0],[.9,0]],[[.1,1],[.9,1]]]),tint=(1.,.60,.20),opacity=.20*o,blend='add')
def B(S,t):
    p=step(t); z=keys(t,[(5,440),(5.55,440),(6.3,500),(6.42,500),(6.82,0),(7.2,0),(9.3,110),(10.25,132)]); cx=keys(t,[(5,PX+130),(5.5,PX+130),(5.95,PX+70),(6.42,PX+70),(6.82,-24),(7.2,-24),(9.3,-34),(10.25,-38)]); cy=keys(t,[(5,PY-272),(5.5,PY-280),(5.95,PY-395),(6.42,PY-400),(6.82,6),(7.2,6),(9.3,26),(10.25,30)]); S.camera(cx,cy,z,1); S.sun=(.2,.35)
    for y_ in(-860,-560,-260,40): S.sprite(S.wall,-700,y_,w=2000,anchor=(.5,0),z=520,bright=.42)
    S.sprite(S.low,380*SB+BX,1180*SB+BY,scale=SB,anchor=(0,0),z=500,flat=.26,flatcol=(.105,.062,.072),sat=.9)
    E=S.T_*SB; E=np.stack([E[:,0]+BX,E[:,1]+BY,E[:,2]*1.12],1); kp=(np.abs(E[:,0])<1250)&(E[:,1]>-760)&(E[:,1]<230)&~((np.abs(E[:,0]-PX-60)<300)&(E[:,1]>-215)); slots(S,E[S.nb:][kp[S.nb:]],(.72,.56,.47),500); E=E[kp]; n=len(E); big=int(np.argmax(E[:,2]-np.abs(E[:,0]+650)*.1)); face=(PX+30,PY-560)
    up=toward((100-626*(p-TB),-820)); me=toward(face); u=1.2 if SW<=p<SW+.12 else 1.
    look=up if p<SW else mixlook(up,me,u); op=np.array([not(rnd('c',i,math.floor(p*8))<.012 and not SW-.2<p<GO+.1) and p!=SW-.125 for i in range(n)])
    def lk(E_): L=look(E_).copy(); (L.__setitem__(big,me(E_)[big]) if SW-.375<=p<SW else None); return L
    sc=np.full(n,1.16 if SW<=p<SW+.12 else 1.09 if SW<=p<SW+.25 else 1.05 if p>=SW else 1.); Es=np.concatenate([E[:,:2],(E[:,2]*sc)[:,None]],1); dim=1-.45*smooth(prog(t,6.7,7.0))*(1-smooth(prog(t,9.3,9.7))); eyes(S,Es,lk,op,tint=(1.*dim,.9*dim,.76*dim),z=500,glow=.05 if p<SW else (.05+.16*math.exp(-(t-SW)*2.2)+.03)*dim)
    if dim<1: eyes(S,Es[big:big+1],me,op[big:big+1],tint=(1.12,1.,.82),z=500,glow=.16*(1-dim)/.45)     # the others grow dim, the great one does not
    lit=keys(t,[(6.68,0),(6.80,1.25),(6.95,1),(9.1,1),(9.35,.0)])      # the great eye: the ring lights up in it, and its rays find his shoes
    bw=E[big,2]; bv=me(E)[big]; bc=(E[big,0]+bv[0]*.225*bw,E[big,1]+.095*bv[1]*bw+.012*bw)
    S.sprite(S.banner,470,-470,h=560,anchor=(.5,0),z=490,wave=(7,300,p*4.5,1),wave_pin='top',shadow=.5,tint=(.74,.60,.54))
    alone=smooth(prog(t,7.0,8.4)); veil(S,-60,330,(.035,.012,.018),.80,z=300); dot(S,PX+90,40,1050,1250,(.030,.011,.015),.34+.16*alone,z=300)
    S.sprite(S.street,0,286,w=2700,sy=1.32,anchor=(.5,0),bright=.8,tint=(.90,.84,.88)); dot(S,PX,420,1900,420,(.85,.36,.10),.10,blend='add')
    lev=lev_(p); yl=PY+16-(PH+40)*lev; gw=keys(t,[(6.85,0),(7.4,.35),(9.1,1.),(9.8,.6)]); dot(S,PX+10,PY-300,1150,980,(1.,.42,.12),.17*gw,z=280,blend='add'); crowdB(S,p); dot(S,PX,PY+6,1500*(.4+.6*gw),150,(1.,.55,.18),.26*gw,blend='add')
    if lit>.01:
        P=S.project(*bc,500); f=S.cammat(500)[0,0]/S.cammat(0)[0,0]; P0=S.project(0,0,0); P1=S.project(100,0,0); m0=(P1[0]-P0[0])/100; Pw=((P[0]-P0[0])/m0,(P[1]-P0[1])/m0); r_=bw*.175*f*1.13
        hit=(0. if p<6.875 else .55 if p<7.0 else 1.)*min(1,lit)
        dot(S,PX+16,PY+4,430,90,(1.,.62,.20),.34*hit,blend='add')
        if hit>0: beam_(S,Pw,max(yl,PY-PH*.90),hit)
        S.camera(0,0,0,1); dot(S,*P,r_*10,r_*10,(1.,.55,.14),.22*lit,blend='add'); dot(S,*P,r_*1.7,r_*1.7,(.02,.008,.01),.9); ring(S,P,r_,4.6,1.7*min(1.3,lit),min(1,lit)); S.camera(cx,cy,z,1)
    poetB(S,t,p,lev,yl)
    if lit>.01 and hit>0: rays(S,Pw,max(yl,PY-PH*.80),hit,int(p*8+.01),lev)
    S.sprite(S.dtower,-1010,-430,h=1900,anchor=(.5,0),z=-220,tint=(.36,.21,.20),shadow=.5,flip=True); WN=np.array([[-868,40,96],[-868,214,96]],float); slots(S,WN,(.46,.30,.25),-220); eyes(S,WN,(lambda E_:(up if p<SW else me)(E_)),np.array([p!=SW-.125,p>=SW]),tint=(.70,.50,.38),z=-220)
    S.post.update(vig=.55,vcol=(.26,.14,.17),bloom=.5,sat=1.04)
FLW={'pop':(112,98),'stp1':(128,2),'stp2':(134,4),'free':(118,78),'up':(92,30),'nose':(56,66),'in1':(50,60),'in2':(46,56),'out':(54,64),'hear':(72,48),'look':(110,6),'feet':(132,2),'sq':(140,-4),'hv1':(128,2),'hv2':(132,6),'lift1':(176,8),'lift2':(222,-34),'str1':(262,-66),'str2':(276,-84),'hold3':(250,-58),'hold':(250,-58),'holdb':(250,-58)}     # where the head of the daisy is, seen from his eyes
def poetB(S,t,p,lev,yl):
    a=pick(p,ACT); n='poet_'+a; [(dot(S,PX+q_+5,PY+5,190,46,(.02,.008,.01),.75),dot(S,PX+q_,PY+3,130,22,(.01,.004,.006),.85)) for q_ in(-59,88)]; s=PH/S.J[n]['h']; tr=1.6*(1 if int(p*8)%2 else -1) if a in('hv1','hv2','stp1') else 0; M=mat(PX+tr,PY,0,s,s,*S.J[n]['p']['foot']); k=dict(tint=(1.,.95,.92),sat=1.05); sh=dict(shadow=.5,shadow_off=(9,13),shadow_blur=16); S.sprite_m(BK+n+'.png',M,**k,**sh)
    if t>G0-.02 and n+'_g' in S.J:
        g=S.J[n+'_g']; Mg=M@mat(*S.J[n]['p']['foot'],0,1,1,*g['p']['foot']); m=170; x=np.linspace(-430,430,m); e=np.array([rnds(-1,1,'e',i//3,int(p*8)%3)*6+rnds(-2,2,'f',i,int(p*8))+9*math.sin(i*.13+p*3)+5*math.sin(i*.31) for i in range(m)]); Z=lambda a_,b_:S.mesh(S.sq,np.stack([np.stack([PX+x,a_],1),np.stack([PX+x,b_],1)]))
        with S.group(keep=True) as g1: Z(yl+e,np.full(m,PY+60.))
        S.sprite_m(BK+n+'_g.png',Mg,mask=g1['tex'],tint=(.95,.91,.86))
        if p<G1:
            with S.group(keep=True) as g2: Z(yl+e-3,yl+e+7)
            S.sprite_m(BK+n+'_g.png',Mg,emit=2.6,mask=g2['tex']); q=np.random.default_rng(int(t*24)).random((26,3)); S.points(np.stack([PX-130+290*q[:,0],yl-10-70*q[:,1]],1),4+7*q[:,2],(1.7,1.1,.4,.8),blend='add')
        elif p<GE:                                                   # his eyes go last
            c=pt(S,M,n,'eyes')
            with S.group(keep=True) as g3: S.points([c],[[92,56]],(1,1,1,1),rot=[28])
            S.sprite_m(BK+n+'.png',M,mask=g3['tex'],**k)
        if t>=GE: b=prog(t,GE,GE+.45); dot(S,PX+30,PY-PH*.55,500*(1-b)+300,900,(1.,.62,.2),.30*(1-b),blend='add')
    # the daisy
    hx,hy=reach(S,PH); tuft(S,PX+hx,PY,PH,0)
    if p<5.625:
        c0=pt(S,M,n,'hand'); bx=PX+hx; dv=(c0[0]-bx,c0[1]-PY); q=PH/1651*.70; pull=p>=5.25; dot(S,bx,PY+2,74,20,(.02,.008,.01),.85); S.sprite_m(S.flowerG,mat(bx,PY,(math.degrees(math.atan2(dv[0],-dv[1]))+5.0 if pull else 0),q,q*(math.hypot(*dv)/-hy if pull else 1),372,860),shadow=.4,shadow_off=(4,7),shadow_blur=9,rim=.25,tint=(1.03,1.02,1.)); tuft(S,PX+hx,PY,PH,1); hand(S,n,M,**k)
    else:
        tuft(S,PX+hx,PY,PH,1); ox,oy=FLW[a]; ec=pt(S,M if a!='hold3' else mat(PX,PY,0,s,s,*S.J['poet_hold']['p']['foot']),n if a!='hold3' else 'poet_hold','eyes'); hc=pt(S,M,n,'hand'); rot,gy=aim(ec[0]+ox-hc[0],ec[1]+oy-hc[1],PH/1651*.70); nod=4.*math.sin((p-9.0)*5)*math.exp(-(p-9.0)*.6) if p>=9.0 else 0
        if a in('lift2','str1','str2','hold3','hold','holdb') or lev>.3: dot(S,ec[0]+ox,ec[1]+oy+6,250,250,(.025,.010,.014),.55*smooth(prog(t,7.9,8.5)))      # calm, dark air round the flower
        X,Y=grab(S,n,M,PH,rot+nod,gy,fl=S.flowerH if p>=9.25 else None)
        if hc[1]>yl+6: hand(S,n,M,gild=1.,bright=1.05,contrast=1.3)
        else: hand(S,n,M,**k)
        if p<6.1: v=prog(t,5.6,6.1); q=np.random.default_rng(8).random((22,3)); S.points(np.stack([PX+hx+(q[:,0]-.5)*150*(.3+v),PY-8-90*q[:,1]*math.sin(math.pi*min(1,v*1.1))+20*v],1),5+9*q[:,2],(.20,.10,.06,.9*(1-v)))
        if p>=9.25: pb=min(step(t-9.25),.75); u=pb/.75; hd=(ec[0]+ox,ec[1]+oy); S.sprite(S.petal,hd[0]+14+60*u+30*math.sin(pb*8.5),hd[1]+12+(PY+6-hd[1]-12)*u**1.4,h=50,rot=60+190*pb if u<1 else 84,shadow=.45,rim=.2,tint=(1.12,1.09,1.03))
# ------------------------------------------------ C: the hall, the mirror
MX,MY,MH=212.,-6.,408.; ZW=-900.                                                  # the mirror's middle and height at rest; the window wall
RX,RY=MX,MY-44                                                                     # the ring in it
R0=12.; ON=13.25                                                                   # the ring lights up
def C(S,t):
    if t>=TM: close(S,t); return
    p=step(t); cz=keys(t,[(10,175),(11.04,219,lin),(11.75,672,lambda u:ease_io(u,1.8))]); X,Y=keys(t,[(10,-52),(11.04,-52),(11.7,20)]),keys(t,[(10,104),(11.04,100),(11.6,8),(11.75,6)]); Z=1.; S.camera(X,Y,cz,Z); S.sun=(.45+.03*(t-10),.35)
    hall(S,t,p,1.)
    if cz<638:
        S.sprite(S.window,0,-8,scale=1.,z=ZW,tint=(.84,.80,.78)); S.sprite(S.cope,-2,516,scale=1,sx=600/(.46*1960),sy=78/(.21*882),crop=(.20,.395,.66,.605),anchor=(.43,.5),z=ZW,tint=(.62,.44,.40),shadow=.5); WE=np.array([[-470,-250,150],[-760,-120,96],[505,-395,118],[640,60,210],[-700,170,170],[-905,250,120],[880,-180,96],[560,420,92],[-430,60,70],[905,400,130],[-1050,-420,150],[1080,120,90]],float); eyes(S,WE,toward((0,20)),np.array([not(10.625<=p<10.75 and i%3==0) for i in range(len(WE))]),tint=(.86,.66,.50),z=ZW,glow=.05)
    if cz<430: below(S,p,X,Y,cz,Z); S.camera(X,Y,cz,Z)
    S.post.update(vig=.62,vcol=(.24,.13,.13),bloom=.5,sat=1.02)
# the king is the Fool's own puppet with his real arms. time, face, swap, pose. Angles as in docs/cast/FOOL.md
def arms(P,q):
    """L: where the fingers of his open hand are, R: where his fist is; both seen from the middle of his face, in rig units, unflipped (he looks to the left). The elbow hangs down. L=None: the arm hangs"""
    q=dict(q); M=P.solve(0,0,P.h,q,jitter=0); f=np.array(P.point(M,'head',325,655)); iT=np.linalg.inv(M['torso'])
    for key,arm,fore,tip in(('L','armL','foreLo',(192.,560.)),('R','armR','foreR',(255.,248.))):
        g=q.pop(key,None)
        if g is None: continue
        A,B=P.parts[arm],P.parts[fore]; sh=q.pop(key+'s',(0,0)); S0=np.array(A['at'],float)+sh; v1=np.array(B['at'],float)-A['pivot']; v2=np.array(tip)-B['pivot'] if key=='R' else np.array([0.,494.]); T=(iT@np.array([*(f+np.array(g,float)),1.]))[:2]; d=T-S0; D=np.hypot(*d); L1,L2=np.hypot(*v1),np.hypot(*v2); D=min(max(D,abs(L1-L2)+2),L1+L2-2); a0=math.atan2(d[1],d[0]); c=math.acos(max(-1,min(1,(L1*L1+D*D-L2*L2)/(2*L1*D)))); th=max((a0+c,a0-c),key=lambda v:math.sin(v)); e=S0+L1*np.array([math.cos(th),math.sin(th)]); w=T-e; an=lambda v:math.atan2(v[1],v[0]); a1=math.degrees(th-an(v1)); a2=math.degrees(an(w)-an(v2))-a1
        q[arm]=((a1+180)%360-180,*sh); q[fore]=(a2+180)%360-180
    return q
KING=[(10,'delight',{},dict(torso=1,head=7,crest=-6,L=(-330,-60),armR=-7,foreR=-4)),(10.125,'delight',{},dict(torso=1,head=9,crest=8,L=(-270,-110),armR=-7,foreR=-4)),(10.25,'smug',dict(eyes='down'),dict(torso=-3,head=-10,crest=-8,L=(-330,20),armR=-7,foreR=-4)),
 (10.5,'worry',dict(eyes='down'),dict(torso=-5,head=-15,crest=-34,earL=10,earR=-8,L=(-250,300),armR=-8,foreR=-4)),(10.625,'sad',dict(eyes='down'),dict(torso=-4,head=-12,crest=-42,earL=16,earR=-14,L=(40,285),armR=-6,foreR=-2)),
 (10.875,'sad',dict(eyes='closed'),dict(torso=-6,head=-15,crest=-48,earL=18,earR=-16,L=(30,290),armR=-6,foreR=-2)),(11.0,'sad',{},dict(torso=1,head=6,crest=-30,armL=8,foreLo=6,armR=-6,foreR=-4)),(11.375,'calm',{},dict(torso=-2,head=-4,crest=-12,armL=8,foreLo=6,armR=-6,foreR=-4))]
def below(S,p,X,Y,cz,Z):
    """what he sees from the window: the man he turned to gold, his living daisy, and everybody's back"""
    k=1600/670.; S.camera(X*k,Y*k,0,Z*670/(670-cz)); G=650.; hp=292.; px=-520.
    S.sprite(S.street,0,G-92,w=2700,sy=1.32,anchor=(.5,0),bright=.62); dot(S,px+10,G-150,620,560,(.03,.010,.014),.62); dot(S,px,G-130,520,420,(1.,.55,.16),.20,blend='add')
    for i,(o,who,b,fl,h,dy) in enumerate(((-262,'vil_green','s',True,262,-20),(-372,'vil_redhood','d',True,270,-6),(196,'vil_overseer','s',False,262,-22),(300,'vil_redlady','d',False,268,-8),(408,'sol_red','s',False,276,-20),(520,'vil_yellow','s',False,264,-6),(640,'vil_orange','s',False,268,-20),(760,'vil_pilgrim','d',False,268,-8),(900,'vil_pointer','s',False,268,-20),(1040,'vil_rosegown','s',False,270,-6),(1170,'sol_green','s',False,268,-18))):
        c=shade(i+7); foot(S,px+o,G+dy,h); put(S,f'{who}_{b}',px+o,G+dy,h,flip=fl,tint=(.60*c[0],.55*c[1],.53*c[2]),sat=.55)
    [dot(S,px+q_,G+4,84,20,(.01,.004,.006),.85) for q_ in(-27,40)]; n='poet_hold_g'; M=put(S,n,px,G,hp,tint=(1.02,.97,.9)); ec=pt(S,M,n,'eyes'); hc=pt(S,M,n,'hand'); q=hp/PH; rot,gy=aim(ec[0]+250*q-hc[0],ec[1]-58*q-hc[1],hp/1651*.70); grab(S,n,M,hp,rot,gy,fl=S.flowerH)
def hall(S,t,p,dk):
    g=lambda k:(k*dk,k*dk*.94,k*dk*.86)
    S.sprite(S.leafwall,0,-150,w=2300,z=900,tint=g(.60),glint=.12*dk); S.sprite(S.cope,-10,-60,w=1080,z=860,tint=(.30*dk,.20*dk,.22*dk),sat=.55,shadow=.6); S.sprite(S.beam,-10,-60-1080*.225-2,scale=1,sx=1130/928,sy=.34,z=855,gild=1.,tint=g(.8),shadow=.6); S.sprite(S.beam,-10,-60+1080*.225,scale=1,sx=1080/928,sy=.16,z=855,gild=1.,tint=g(.6),shadow=.5)
    dot(S,-140,-40,900,900,(1.,.55,.16),.20*dk,z=850,blend='add'); S.sprite(S.floor,0,196,w=2700,anchor=(.5,0),z=0,tint=g(.95))
    for z,x,h,b in((620,560,900,.55),(330,600,980,.72),(40,650,1080,.88)):
        for s in(-1,1): dot(S,s*x,300-z*.16,300,50,(.02,.01,.01),.7*dk,z=z); S.sprite(S.column,s*x,306-z*.16,h=h,anchor=(.5,1),flip=s>0,z=z,tint=g(b),shadow=.5)
    # the mirror stands on a step of its own
    fy=MY+MH/2; mw=MH*1100/1500; dot(S,MX+6,fy+74,mw*1.75,64,(.02,.01,.01),.9*dk); S.sprite(S.cope,MX,fy+37,scale=1,sx=mw*1.12/(.46*1960),sy=66/(.21*882),crop=(.20,.395,.66,.605),anchor=(.43,.5),tint=g(.55))
    for yy,wd,hh in((2,mw*1.20,13),(72,mw*1.26,15)): S.sprite(S.beam,MX,fy+yy,scale=1,sx=wd/928,sy=hh/74,tint=(.80*dk,.52*dk,.23*dk),shadow=.5)
    S.king.parts['foreLo']['z']=9; fc,sw,q=[k[1:] for k in KING if p>=k[0]][-1]; q=arms(S.king,q)
    with S.group(keep=True) as m: S.sprite(S.glass,MX,MY,h=MH)
    with S.group(keep=True) as r:
        S.sprite(S.sq,MX,MY,scale=1,sx=mw/7,sy=MH/7,tint=(.020*dk,.009*dk,.013*dk)); S.sprite(S.cope,MX+30,MY-10,h=MH*1.1,tint=g(.13),sat=.6); dot(S,MX,MY,mw*2.,MH*1.1,(.012,.006,.01),.5)
        rx=keys(p,[(11.375,-112),(11.5,-46,lin),(11.625,4)])
        if p>=11.375: S.king.draw(MX+rx,MY+318,455,t=t,pose=q,face=fc,swap=sw,show=SHOW,sleeves='front',jitter=.3,tint=g(.66),sat=.82)
        S.mesh(S.sq,np.array([[[MX-150,MY+170],[MX-60,MY+170]],[[MX+60,MY-220],[MX+120,MY-220]]]),tint=(.8,.75,.7),opacity=.05*dk)
    S.layer(r,mask=m['tex']); S.sprite(S.frame,MX,MY,h=MH,shadow=.6,shadow_off=(8,12),shadow_blur=18,tint=g(.66),glint=.10*dk); S.sprite(S.crownt,MX,MY-MH/2+12,w=84,anchor=(.5,1),tint=g(.62),shadow=.5)
    # at the window, and from there to the mirror, always ahead of us; the hem of his robe stays on the floor
    edge=11.0<=t<11.0+1/30; u=keys(p,[(11.0,0),(11.625,1,lambda v:ease_out(v,2.0))])+(.2 if 11.0<=p<11.125 and not edge else 0); x,y,h,z=[a+(b-a)*u for a,b in((-50,-150),(806,302),(890,500),(-868,0))]; x+=0 if edge else ([0]+[v for k_,v in XK if p>=k_])[-1]      # edge: the paper on its edge, one frame only
    w_=1 if int(p*8)%2 else -1; q=dict(q); bob=0.
    if 11.125<=p<11.625: q['torso']=q['torso']+1.6*w_; q['head']=q['head']-2*w_; bob=5.*(w_>0)
    if p>=11.375: dot(S,x+4,y+2,250,46,(.012,.004,.006),1.,z=z); dot(S,x-30,y+8,360,60,(.012,.004,.006),.8,z=z)
    if edge: q['root']=(0,0,0,.40,1)
    M=S.king.draw(x,y-bob,h,t=t,pose=q,face=fc,swap=sw,flip=p>=11.0,show=SHOW,sleeves='front',jitter=.5,z=z,shadow=.5,tint=(1.02,.97,.90),rim=.2)      # his cuff is the painter's own now (bake_hold.py)
SHOW=('robe','crown','compass','openL'); XK=[(11.0,107),(11.125,101),(11.25,64),(11.375,0)]      # XK: his first steps lie further right, so that fist and Compass stay clear of the left door post
# ------------------------------------------------ the mirror, close: his head on the left, the other one on the right
TM=11.75; FX,FY,FH_=468.,34.,1110.                                                  # the frame: middle and height
QX,QY=452.,-44.; R1=66.                                                             # where the face in the glass is, and the ring in it
HK,HR=3340.,2740.
# time, face, swap, where his face is, pose (L, R: see arms())
CK=(-94,46)                                                                         # the cheek he touches
# L: the tips of his open hand, seen from his face (rig units); Lr: where the fingers point (0 = up, minus = towards his face)
# hold: the Compass in his fist: (x, y of the fist on the stage, lean, opening)
CL=[(11.75,'smug',{},(-376,-30),dict(torso=-3,head=-8,crest=-10)),(11.875,'smug',{},(-364,-28),dict(torso=-4,head=1,crest=6,L=(-250,430),Lr=8)),(12.0,'smug',{},(-356,-26),dict(torso=-4,head=-3,crest=-4,L=(-205,170),Lr=2)),(12.125,'smug',{},(-350,-26),dict(torso=-4,head=0,crest=4,L=CK,Lr=-22)),
 (12.25,'curious',{},(-338,-24),dict(torso=-5,head=-4,crest=-8,L=CK,Lr=-22)),(12.375,'wonder',dict(eyes='wide'),(-318,-22),dict(torso=-7,head=-8,crest=-14,L=(-150,96),Lr=-6)),
 (12.5,'shock',{},(-432,-58),dict(torso=14,head=7,crest=30,earL=24,earR=-30,L=(-262,20),Lr=16)),(12.625,'shock',{},(-460,-50),dict(torso=13,head=4,crest=-16,earL=16,earR=-18,L=(-275,-20),Lr=22)),(12.75,'shock',{},(-452,-46),dict(torso=12,head=5,crest=12,earL=8,earR=-10,L=(-250,20),Lr=12)),
 (12.875,'shock',{},(-444,-42),dict(torso=9,head=4,crest=-8,earL=4,earR=-4,L=(-160,60),Lr=-6)),(13.0,'cry',dict(eyes='wide'),(-440,-38),dict(torso=7,head=4,crest=-20,earL=8,earR=-8,L=CK,Lr=-24)),(13.125,'cry',dict(eyes='wide'),(-436,-36),dict(torso=6,head=2,crest=-26,earL=10,earR=-10,L=(-90,72),Lr=-20)),
 (13.25,'shock',{},(-444,-42),dict(torso=8,head=7,crest=18,earL=14,earR=-6,L=(-190,110),Lr=6)),(13.375,'wonder',{},(-416,-34),dict(torso=2,head=3,crest=6,L=(-245,150),Lr=14)),(13.5,'wonder',dict(eyes='gold'),(-400,-30),dict(torso=-1,head=-1,crest=0,L=(-270,160),Lr=20)),(13.625,'wonder',dict(eyes='goldwide'),(-392,-28),dict(torso=-2,head=-3,crest=-4,L=(-282,152),Lr=23)),
 (13.75,'power',{},(-392,-28),dict(torso=-3,head=-6,crest=-8,L=(-276,172),Lr=20)),(13.875,'power',dict(eyes='golddn'),(-398,-20),dict(torso=-3,head=5,crest=10,L=(-262,400),Lr=26)),
 (14.0,'power',dict(eyes='golddn'),(-410,-14),dict(torso=-2,head=9,crest=16,hold=(-44,735,13,5))),(14.125,'power',dict(eyes='golddn'),(-414,-16),dict(torso=-1,head=7,crest=4,hold=(-52,520,8,5))),
 (14.25,'power',{},(-442,-32),dict(torso=2,head=-8,crest=-20,hold=(-36,306,-5,4))),(14.375,'power',{},(-436,-24),dict(torso=1,head=-5,crest=8,hold=(-48,358,3,5))),
 (14.5,'power',{},(-436,-24),dict(torso=1,head=-9,crest=-10,hold=(-48,352,4,27))),(14.625,'power',{},(-433,-24),dict(torso=0,head=-7,crest=-2,hold=(-48,355,3,20))),(14.875,'power',{},(-433,-22),dict(torso=0,head=-9,crest=6,hold=(-48,356,3.5,20)))]
HO='assets/cut/s08/hold/'; KS=.52
def kingAt(S,where,h,pose,flip,t,jit,glow=None,rx=None,**k):
    """draw him so that the middle of his face is at a given place, with the painter's own hands (bake_hold.py). rx: where the fist stands if not where the pose says (the reflection)"""
    q=dict(pose); L=q.pop('L',None); Lr=q.pop('Lr',0); hd=q.pop('hold',None); P=S.king; M=P.solve(0,0,h,q,flip=flip,jitter=0); a=P.point(M,'head',325,655); X,Y=where[0]-a[0],where[1]-a[1]
    M=P.draw(X,Y,h,t=t,pose=q,flip=flip,jitter=jit,show=('robe','crown','openL'),hide=('armL','foreLo','armR','foreR','handR','tasB'),**k); kk={a_:b_ for a_,b_ in k.items() if a_ in('tint','sat')}; s=h/HK; J=S.HJ; sg=1 if flip else -1      # sg: +1 he looks to the right
    sh=dict(shadow=.45,shadow_off=(-7*s,13*s),shadow_blur=15*s)
    if L is not None:
        k_=h/P.h; tip=np.array([where[0]-sg*L[0]*k_,where[1]+L[1]*k_]); o=J['open']; v=np.array(o['tip'])-o['wrist']; q0=math.degrees(math.atan2(v[0],-v[1])); g=.44*s; r=math.radians(Lr*sg); w=tip-np.hypot(*v)*g*np.array([math.sin(r),-math.cos(r)])
        el=np.array([where[0]+sg*150*s+(w[0]-where[0]-sg*150*s)*.55,980*s]); arm(S,'sleeveL',w+(el-w)/np.hypot(*(el-w))*6*s,el,sg<0,s*.46,s*.37,near=lambda:S.sprite_m(HO+'open.png',mat(w[0],w[1],Lr*sg-q0*sg,g*sg,g,*o['wrist']),edge=.85,**sh,**kk),**sh,**kk)
    if hd:
        x,y,lean,op=hd; x=x if rx is None else rx(x); c=KS*s; F=J['fist']; Mf=mat(x,y,lean*sg,-c*sg,c,*F['grip']); at_=lambda p:(Mf@np.array([*F[p],1.]))[:2]; hg=at_('hinge'); w=at_('wrist')
        arm(S,'sleeveR',w,w+np.array([-sg*math.cos(math.radians(57)),math.sin(math.radians(57))]),sg>0,s*.60,s*.42,**sh,**kk)
        lg=380.*s/1332; ta=lean+sg*0; gd=dict(edge=0.,contrast=1.12,shadow=.4,shadow_off=(-6*s,10*s),shadow_blur=10*s,glint=.12*max(kk['tint'][0],0),**kk)
        for n in('legA','legB'): d0=J[n]['ang']*-sg; want=180+lean*sg+(-op/2 if n=='legA' else op/2)*sg; S.sprite_m(HO+n+'.png',mat(hg[0],hg[1],want-d0,-lg*sg,lg,*J[n]['pivot']),**gd)
        S.sprite_m(HO+'fist.png',Mf,edge=.85,**sh,**kk); S.sprite_m('assets/cut/fool/compass/joint.png',mat(hg[0],hg[1]-6*s,lean*sg,-.35*s*sg,.35*s,144,129),**gd)
    return M
def arm(S,n,w,el,mir,sx,sy,near=None,**k):
    """a sleeve from the wrist w towards the elbow el (out of the picture below); the hand first, so that the cuff closes round the wrist"""
    if near: near()
    d=np.asarray(el)-w; a=math.degrees(math.atan2(d[1],d[0])); sx=max(sx,(790-w[1])/max(.3,d[1]/np.hypot(*d))/752);      # long enough to leave the picture
    S.sprite_m(HO+n+'.png',mat(w[0],w[1],a-180 if mir else a,-sx if mir else sx,sy,*S.HJ[n]['cuff']),edge=.85,**k)
def cuff(S,M,right=False,**k):
    """plain gold over the zigzag of his cuffs: small, the zigzag looks like letters (W A V)"""
    for part,x,y,a,w,h in(('foreLo',200,376,0,94,29),)+((('foreR',188.6,182.2,-46.2,107,29),) if right else ()): S.sprite_m(S.beam,M[part]@mat(x,y,a,w/92.8,h/74,.35*928,37),crop=(.30,0,.40,1),gild=1.,**k)
def close(S,t):
    p=step(t); e=ramp(t,14.4,16.7,0,1,lambda u:ease_io(u,2.05)); Z=(300/R1)**e; k=1-smooth(prog(t,14.4,15.95)); cx=keys(t,[(TM,18),(14.4,34,lin)]); cy=keys(t,[(TM,-2),(14.4,-8,lin)]); Z0=1+.035*smooth(prog(t,TM,14.4)); Z=Z0*(300/(R1*Z0))**e; X,Y=QX-(QX-cx)*k*Z0/Z,QY-(QY-cy)*k*Z0/Z; S.camera(X,Y,0,Z); S.sun=(.45+.03*(t-10),.35)
    dk=1-smooth(prog(t,15.3,16.45)); g=lambda v:(v*dk,v*dk*.94,v*dk*.86); _,fc,sw,at,q=[c for c in CL if p>=c[0]][-1]; q=dict(q); q['tasL']=q['tasR']=4+3*math.sin(p*9); gone=keys(p,[(12.125,0),(12.25,.6),(12.375,1.)]); on=ramp(t,ON,ON+.25)
    lit=keys(p,[(ON-.125,0),(ON,.5),(13.375,.62),(13.5,.8),(13.625,.95),(13.75,1.)])     # the gold creeps over him
    if dk>0:
        S.sprite(S.leafwall,-200,-520,w=2300,tint=g(.40)); S.sprite(S.cope,-330,60,h=1330,tint=(.34*dk,.215*dk,.22*dk),sat=.55,shadow=.6); S.sprite(S.cope,-330+1330*1960/882*.995,60,h=1330,tint=(.34*dk,.215*dk,.22*dk),sat=.55)
        dot(S,-420,-60,1300,1200,(1.,.50,.16),.10*dk,blend='add'); dot(S,FX+30,FY+60,1250,1500,(.02,.008,.01),.62*dk)
        [S.sprite(S.column,-905,640,h=1500,anchor=(.5,1),tint=g(.55),shadow=.6)]
        mw=FH_*1100/1500
        with S.group(keep=True) as m: S.sprite(S.glass,FX,FY,h=FH_)
        with S.group(keep=True) as r:
            S.sprite(S.sq,FX,FY,scale=1,sx=mw/7,sy=FH_/7,tint=(.020*dk,.010*dk,.014*dk)); S.sprite(S.cope,FX+60,FY-10,h=FH_*1.15,tint=g(.15),sat=.5); dot(S,FX,FY,mw*1.9,FH_*1.1,(.012,.006,.01),.45)
            fa=(QX+(-352-at[0])*.22*(1-smooth(prog(p,13.125,13.375))),QY+(at[1]+46)*.3*(1-smooth(prog(p,13.125,13.375)))); M=kingAt(S,fa,HR,q,False,t,.35 if p<13.125 else 0,rx=lambda x:QX-(x-at[0])*.53,face=fc if p<12.375 else 'blank',swap=sw if p<12.375 else {},tint=g(.70),sat=.80)
            if gone>0:
                c=S.king.point(M,'head',325,655); hs=HR/3130/3; an=math.degrees(math.atan2(M['head'][1,0],M['head'][0,0]))
                S.sprite(S.hole,c[0],c[1],scale=1,sx=600*hs/512*1.12*gone,sy=830*hs/512*1.12*gone,rot=an)      # it opens from the middle of the face; never a dark veil over a face
            if lit>0: dot(S,QX,QY,760,760,(1.,.55,.16),.16*lit*dk,blend='add')
            S.mesh(S.sq,np.array([[[FX-330,FY+470],[FX-190,FY+470]],[[FX+110,FY-520],[FX+250,FY-520]]]),tint=(.8,.75,.7),opacity=.045*dk)
        S.layer(r,mask=m['tex']); S.sprite(S.frame,FX,FY,h=FH_,shadow=.6,shadow_off=(-14,18),shadow_blur=30,tint=g(.70),glint=.10*dk)
        with S.group(keep=True) as gk: kingAt(S,at,HK,q,True,t,.35,face=fc,swap=sw,tint=(dk*1.0,dk*.95,dk*.88),rim=.2*dk,parts_fx=dict(eyes=dict(emit=.9)) if p>=13.5 else None)
        S.layer(gk)
        if lit>0:
            fx=at[0]; edge_=fx+330-430*lit      # how far to the left the light has come
            with S.group(mask=gk['tex'],blend='add'):
                dot(S,edge_+420,QY+40,1100,1250,(1.,.58,.16),.25*lit*dk); dot(S,edge_+330,QY+20,640,820,(1.,.70,.26),.20*lit*dk)
    P=S.project(QX,QY); bl=keys(t,[(15.35,1.),(15.52,.02,ease_in),(15.60,.02),(15.84,1.,ease_out)]); wd=keys(t,[(ON,4.4),(14.4,4.4),(16.7,5.,ease_io)]); R_=R1*Z
    if on>0:
        S.camera(0,0,0,1); fl=1+1.6*math.exp(-(t-ON)*6)
        if t>=16.7: P=(0.,0.); R_=300.
        ring(S,P,R_,wd,1.6*fl,on,sy=bl); S.camera(X,Y,0,Z)
    v=smooth(prog(t,16.0,16.7)); S.post.update(vig=.62-.20*v,vcol=(.24+.06*v,.13+.07*v,.13+.07*v),bloom=.5-.08*v,sat=1.02)
def draw(S,t):
    if t<TB: A(S,t)
    elif t<TC: B(S,t)
    else: C(S,t)
