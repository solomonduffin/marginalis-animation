"""s08 THE CITY OF EYES, version 2, repair round 2, 27.0 s. A 0-6.125 the Marotte falls into the king's city, the windows open, the golden statue is set down, everybody bows but the man in blue; B 6.125-11.5 same place, nearer: he picks the daisy, the great eye turns from the statue and finds him, the beam, the others see it and creep away; B2 -13.75 his face, close, and the gold;
C 13.75-16.5 the king at his window and the golden man under it in one picture, he smiles and turns to the mirror in his room; D 16.5-27.0 the mirror: his own reflection loses robe and crown and is the Fool as he was; the king draws the circle and wipes him out.
People are finished drawings from bake_folk.py, bake_v2.py and bake_c1.py (assets/cut/s08/bk), one per pose; put() stands them on the ground. The robe thrown open: bake_robe.py."""
from kit import *
from kit.acting import beats
from kit.hands import fists
import numpy as np, math, sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0,HERE)
from eyes_table import table,small
from nose import soft_nose
from kit.puppet import mat
DUR=27.0; TB,TB2,TC,TM=6.125,11.5,13.75,16.5; K='assets/cut/s08/'; CAST='assets/cut/cast/'; BK=K+'bk/'; L0=1.375     # L0: the Marotte lands
lin=lambda u:u
GREAT=(1935.,978.,232.)                                                               # the great eye of the palace, raw city pixels: seen in A, B and C, always the same one
def setup(S):
    for n in('low','wall','heap','cope','floor','column','leafwall','flower','petal','street','streak','ramp','rope','disc','slot','eye_white','eye_lid','eye_pup'): setattr(S,n,S.tex(K+n+'.png'))
    S.flower=S.tex(K+'flower2.png'); S.tuft=[S.tex(K+f'tuft_{q}.png') for q in 'bf']; S.ray=S.tex(K+'ray.png'); S.hole=S.tex(K+'hole.png'); S.flowerG=S.tex(K+'flower_g.png'); S.flowerH=S.tex(K+'flower_h.png'); S.city=S.tex(K+'city2.png'); S.cityR=S.tex(K+'cityR.png'); S.banner=S.tex(K+'banner2.png'); S.dtower=S.tex(K+'dtower2.png'); S.window=S.tex(K+'window3.png'); S.frame=S.tex(K+'mirror3.png'); S.glass=S.tex(K+'glass2.png'); S.eye_shut=S.tex(K+'eye_shut2.png'); S.crownt=S.tex('assets/cut/fool/motley/crown.png')
    S.skyt=S.tex('assets/plates/s08/sky.png'); S.T_=np.array(table()+small()); S.T_[3]=(1858,969,.01); S.T_[4]=GREAT; S.nb=len(table()); S.beam=S.tex('assets/cut/s02/beam.png'); S.hats=[S.tex(CAST+f'hat_{n}.png') for n in('straw','mauve','grey')]+[S.tex('assets/cut/s02/cap_purple.png'),S.tex('assets/cut/s02/hat_pink.png')]; S.easel=S.tex('assets/cut/s02/easel_2.png'); S.book=S.tex('assets/cut/s02/book.png'); S.pot=S.tex('assets/cut/s02/pot.png'); S.basket=S.tex(CAST+'basket.png')
    S.mar=Puppet(S,'assets/cut/fool/marotte'); S.marS=Puppet(S,'assets/cut/fool/marotte_short'); S.king=Puppet(S,'assets/cut/fool/motley'); S.HJ=json.load(open(os.path.join(ROOT,'assets/cut/s08/hold/hold.json'))); S.king.parts['foreLo'].update(img='../../s08/hold/foreLo.png',pivot=[400.,140.],scale=.5); S.king.parts['eyes']['faces']['golddn']='../../s08/hold/eyes_golddn.png'; [S.king.parts[p_]['faces'].update(v_) for p_,v_ in json.load(open(os.path.join(ROOT,'assets/cut/s08/hold/face.json'))).items()]; [S.tex(os.path.join(S.king.dir,f_)) for p_ in('eyes','brows','mouth') for f_ in S.king.parts[p_]['faces'].values()]; S.tex('assets/cut/s08/hold/eyes_golddn.png'); S.J={}; [S.J.update(json.load(open(os.path.join(ROOT,BK,f'bk_{n}.json')))) for n in('poet','crowd','colossus','v2','c1')]; S.king.parts['robe']['img']='../../s08/hold/robe_open.png'; S.king.rig['hides']['robe']=[]; S.tex('assets/cut/s08/hold/robe_open.png'); fists(S,S.king); soft_nose(S,S.king); S.palm=S.tex(K+'hold/palm_c1.png')
    S.old=fists(S,Puppet(S,'assets/cut/fool/motley')); soft_nose(S,S.old); [S.old.parts[p_]['faces'].update(v_) for p_,v_ in json.load(open(os.path.join(ROOT,'assets/cut/s08/hold/face.json'))).items()]
    S.KJ=json.load(open(os.path.join(ROOT,'assets/cut/s08/karm/karm.json'))); [S.tex(f'assets/cut/s08/karm/{n_}.png') for n_ in sorted(set(S.KJ.values()))]
    S.sq=S.tex(np.full((8,8,4),255,np.uint8),key='sq'); y=np.linspace(-1,1,64); a=np.exp(-(np.abs(y)*2.6)**1.3)-math.exp(-2.6**1.3); im=np.zeros((64,8,4),np.uint8); im[...,:3]=255; im[...,3]=(a.clip(0,1)*255)[:,None]; S.glowt=S.tex(im,key='glowt'); w=np.full((16,8,4),255,np.uint8); w[0,:,3]=w[-1,:,3]=0; w[1,:,3]=w[-2,:,3]=130; S.white_=S.tex(w,key='wht'); yy,xx=np.mgrid[-1:1:96j,-1:1:96j]; mi=np.zeros((96,96,4),np.uint8); mi[...,:3]=255; mi[...,3]=(np.clip(1.12-np.hypot(xx,yy)*1.15+.10*np.sin(np.arctan2(yy,xx)*5+1)+.06*np.sin(np.arctan2(yy,xx)*9),0,1)**.8*255); S.mist=S.tex(mi,key='mist')
# ------------------------------------------------ small tools
def line(S,tex,a,b,w,z=0,**fx):
    d=math.hypot(b[0]-a[0],b[1]-a[1]); t=S.tex(tex); S.sprite(t,(a[0]+b[0])/2,(a[1]+b[1])/2,scale=1,sx=d/t.size[0],sy=w/t.size[1],rot=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),z=z,**fx)
def dot(S,x,y,w,h,col,a,z=0,blend='over'): S.points([[x,y]],[[w,h]],(*col,a),z=z,blend=blend)
def veil(S,y0,y1,col,a,z=0,up=False):
    """a soft curtain of dark, 0 at y0 and full at y1"""
    S.sprite(S.ramp,S.cam[0],(y0+y1)/2,scale=1,sx=2600/8/max(S.cam[3],.2),sy=(y1-y0)/256,z=z,flat=1.,flatcol=col,opacity=a)
def ring(S,c,r,w=5.,gl=1.6,op=1.,sy=1.,a0=-90,a1=270):
    n=400; a=np.radians(np.linspace(a0,a1,n)); d=np.stack([np.cos(a),np.sin(a)*sy],1); c=np.asarray(c,float)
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
def effigy(S,x,y,h,t,p,rot=0.,z=0,still=False,legs=0.):
    """x, y: the middle of the litter, resting on the poles"""
    s=h/640.; r=math.radians(rot); R=lambda a,b:(x+math.cos(r)*a*s-math.sin(r)*b*s,y+math.sin(r)*a*s+math.cos(r)*b*s); beat=int(math.floor(p*2+1e-6)); sway=0. if still else 1.4*(1 if beat%2 else -1)
    dot(S,x,y-h*.62,h*1.7,h*1.9,(.05,.008,.012),.66,z=z); n='col_1'
    dot(S,*R(0,-h*.80/s),h*1.02,h*1.12,(.030,.006,.012),.60,z=z); dot(S,*R(14,-h*.97/s),h*.86,h*.62,(.022,.004,.010),.86,z=z)      # calm dark air behind his head and arms
    S.sprite(S.cope,*R(0,-44),scale=1,sx=470*s/(.46*1960),sy=88*s/(.21*882),z=z,rot=rot,crop=(.20,.395,.66,.605),anchor=(.43,.5),shadow=.45,tint=(.86,.66,.62))
    for q_ in(-205,-70,70,205) if legs else (): line(S,S.beam,(x+q_*s,y-4*s),(x+q_*s*1.02,y+legs),15*s,z=z,tint=(.52,.32,.18) if abs(q_)>100 else (.26,.15,.10),shadow=.35)      # it has four feet: they set it down
    for yy,wd,hh in((-88,500,17),(-3,500,17)): S.sprite(S.beam,*R(0,yy),scale=1,sx=wd*s/928,sy=hh*s/74,rot=rot,z=z,tint=(.86,.55,.24),bright=1.05,shadow=.4)
    X,Y=R(0,-93); M=put(S,n,X,Y,h,rot=rot+sway*.6,z=z,shadow=.55,tint=(.80,.76,.72),contrast=1.08)
    dot(S,*R(0,-92),250*s,40*s,(.02,.006,.006),.75,z=z); S.sprite(S.cope,*R(0,-106),scale=1,sx=312*s/(.46*1960),sy=46*s/(.21*882),crop=(.20,.395,.66,.605),anchor=(.43,.5),z=z,rot=rot,tint=(.95,.70,.62),shadow=.5)
    for yy in(-130,-84): S.sprite(S.beam,*R(0,yy),scale=1,sx=330*s/928,sy=20*s/74,rot=rot,z=z,tint=(.92,.60,.27),bright=1.05,shadow=.5)      # a chest round his feet: he stands in it, heavy
    for k in('eL','eR'): dot(S,*pt(S,M,n,k),24*s,24*s,(1.,.62,.18),.35,z=z,blend='add')
def pole(S,x,y,rot,w,tn,s=.62): r=math.radians(rot); d=560*s; line(S,S.beam,(x-math.cos(r)*d,y-math.sin(r)*d),(x+math.cos(r)*d,y+math.sin(r)*d),w,tint=tn,shadow=.5,shadow_off=(4,8),shadow_blur=7)
# ------------------------------------------------ A: the city
XC,YC,SC=(38.,-488.,.625); ZC=700.                                                # raw city pixels -> stage
HX,HY=-742.,424.                                                                  # where the Marotte lies
E0,ES,VE=0.,4.625,300.                                                                # the statue stops here, at this time, carried this fast
def ex(t): return E0+VE*max(0.,ES-t)
STOP,FH,OFF=390.,242.,390.; DOWN,BW=4.875,5.0; EYE1,EYES,LOOKR=2.125,2.5,3.375; TURN,SEE_=5.375,5.5               # the man in blue stops at TS; TT: all turn to the statue; BW: all bow
def A(S,t):
    p=step(t); fall=keys(t,[(0,-1500),(.26,-640,lin),(.64,14,ease_out),(.8,0)]); u=keys(t,[(.9,0),(L0,1),(LOOKR,1),(LOOKR+.9,0)]); push=smoother(prog(t,LOOKR,LOOKR+.9)); zm=1+1.2*u+.08*push; cx=-628*u; cy=fall+150*u+22*push; S.camera(cx,cy,0,zm); q=math.exp(-(t-L0)*9) if t>L0 else 0; S.shake=(0,9*q*math.cos((t-L0)*70)); S.sun=(.62+.03*min(t,5),.30)
    hx=XC-1730*SC
    S.sprite(S.skyt,-60,-320,w=3300,z=5000)
    dot(S,250,-150,2300,900,(.95,.30,.06),.20,z=4000,blend='add')
    S.sprite(S.city,XC,YC-170*SC/.8,scale=SC/.8,anchor=(.5,0),z=ZC,bright=1.14); S.sprite(S.cityR,XC,YC,scale=SC,anchor=(.5,0),z=ZC,bright=1.14)
    E=S.T_*SC; E=np.stack([E[:,0]+hx,E[:,1]+YC,E[:,2]],1); n=len(E); idx=np.arange(n); un=np.array([rnd('o',i) for i in idx]); first=28; dist=np.hypot(E[:,0]-E[first,0],E[:,1]-E[first,1]); wake=EYES+dist/1100*.62+un*.12; wake[first]=EYE1
    op=p>=wake; bl=np.array([rnd('b',i,math.floor(p*8))<.006 for i in idx]); op&=~(bl&(p>LOOKR+1)); op&=~((idx!=first)&(p>=LOOKR+.25+.5*un)&(np.array([rnd('cm',i) for i in idx])<np.where(E[:,2]<np.median(E[:,2]),.72,.30))); e=ex(p); tgt=(e-20,-250); L=toward((HX,HY-60)); Ri=toward(tgt)
    look=L if p<LOOKR else mixlook(L,Ri,1.22) if p<LOOKR+.125 else Ri                        # they look at her for a breath; then the statue comes
    slots(S,E[S.nb:],(.78,.62,.52),ZC); eyes(S,E,look,op,tint=(1.,.92,.80),z=ZC,glow=.05)
    for i,(bx,by,bh) in enumerate(((-392,-118,250),(352,-60,250),(640,-70,230),(-640,20,190))): S.sprite(S.banner,bx,by,h=bh,anchor=(.5,0),z=ZC,wave=(4,150,p*3+i*1.7,1),wave_pin='top',shadow=.5,tint=(.92,.80,.72))
    veil(S,60,430,(.035,.012,.018),.93,z=300); dot(S,120,330,2400,460,(.55,.12,.03),.16,z=200,blend='add')
    # the rampart, the people, the statue
    for i_ in(-1,0,1): S.sprite(S.street,1003*i_,366,w=1006,sy=1.5,anchor=(.5,0),bright=.86,tint=(.95,.86,.84),flip=i_%2==1)      # the same brick street as in the near picture
    S.sprite(S.sq,0,366,scale=1,sx=2900/8,sy=.5,tint=(.10,.04,.035),opacity=.8)
    stop=p>=ES; bow=pick(p,[(0,0.),(BW,.45),(BW+.125,1.)]); beat=0 if stop or p*2%1>=.5 else 5; ly=222-beat+pick(p,[(0,0.),(DOWN-.125,16.),(DOWN,34.)])
    fr=int(p*8+.01)%8; dm=1-.40*keys(p,[(BW+.25,0),(BW+.5,1)])      # when all are down, the light is his
    def man(i,x,y,h,who,b=None,tn=1.):
        if p<L0 or not -1150<x<1200: return
        foot(S,x,y,h); c=shade(i); k=f'{b or "m"}{fr}' if not stop else (f'{b}0' if b else 's') if p<DOWN else 's' if p<BW else 'j' if p<BW+.125 else 'k'; put(S,f'{who}_{k}',x,y,h,flip=(x>e+8) if p>=BW else True,tint=(c[0]*tn*.92*dm,c[1]*tn*.85*dm,c[2]*tn*.80*dm),sat=.66)
    for i,o in enumerate((-505,-300,-95,110,300,575,760,945,1130,1315)): c=abs(o)<420; man(i,e+o,396,212,BE[i%5] if c else BA[(i*3+2)%11],'b' if c else None,.36)
    if L0<=p and e<1350: pole(S,e,ly-10,0,13,(.34,.21,.13)); effigy(S,e,ly,520,t,p,0,still=stop,legs=152); pole(S,e,ly+16,0,16,(.60,.38,.23))
    for i,o in enumerate((-400,-200,0,200,650,850,1050,1250)): c=abs(o)<450; man(50+i,e+o,413,238,('vil_overseer','vil_redhood','vil_pilgrim','vil_yellow')[i] if c else ('vil_orange','sol_red','vil_rosegown','vil_redlady')[i-4],'b' if c else None,1.12)
    for i,(o,n_) in enumerate(((-700,'trm_red'),(-565,'trm_pink'))): man(90+i,e+o,414,246,n_)
    poetA(S,t,p,e)
    # near things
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
    """he marches with the others, sees a daisy between the stones, stops, turns his back on the statue and forgets everything; when all bow, he alone stands upright"""
    y=432; x=max(e+OFF,STOP); fx=STOP+reach(S,FH)[0]; tn=dict(tint=(1.08,1.02,1.),sat=1.08); moving=x>STOP
    dot(S,STOP+45,y-110,330,330,(.03,.010,.014),.66*smooth(prog(t,BW,BW+.5)))
    foot(S,x,y,FH,.85); n,fl=('poet_w%d'%(int(p*8+.01)%8),True) if moving else pick(p,[(0,('poet_stop',True)),(TURN,('poet_stop',False)),(SEE_,('poet_see',False))])
    tuft(S,fx,y+4,FH,0); put(S,n,x,y,FH,flip=fl,shadow=.45,**tn); ground_flower(S,fx,y+4,FH,p,2*math.sin(p*1.4)); tuft(S,fx,y+4,FH,1)
def heap(S,t,p):
    z=-120; UP=-46; jump=L0<=p<L0+.25; S.sprite(S.heap,-630,600+UP*.6,w=960,flip=True,anchor=(.5,1),z=z,shadow=.6,tint=(.9,.75,.75)); d=dict(z=z,shadow=.5,rim=.04,edge=.95); hp=lambda i:(-26 if p<L0+.12 else -12)*(rnd('j',i)*.8+.4) if jump else 0
    S.sprite(S.easel,-930,470+UP+hp(1),h=430,rot=-38,anchor=(.5,1),tint=(.62,.50,.45),sat=.8,**d); S.sprite(S.basket,-950,540+UP+hp(2),h=190,rot=14,anchor=(.5,1),tint=(.60,.46,.42),sat=.7,**d)
    for i,(k,x,y,w,r) in enumerate(((3,-852,478,120,-16),(4,-640,524,120,12),(1,-585,530,86,74),(2,-778,512,120,-8),(0,-890,530,190,10))): S.sprite(S.hats[k],x,y+UP+hp(i+3),w=w,rot=r+(6 if jump else 0),tint=(.74,.60,.55),sat=.85,**d)
    S.sprite(S.book,-694,536+UP+hp(9),w=130,rot=-14,tint=(.72,.58,.52),sat=.8,**d); S.sprite(S.pot,-520,540+UP,w=100,rot=28,tint=(.7,.55,.5),**d)
def marotte(S,t,p,cx,cy):
    k=dict(shadow=.45,rim=.4)
    if t<L0:
        u=smooth(prog(t,.06,L0)); X=u*HX+cx*(1-u); Y=cy+u*u*(HY-40-cy); h=300+40*u; n=int(p*8+.01) if t>.03 else -1; spin(S,X,Y,h,-156-sum(30+1.2*i for i in range(n)) if n>=0 else -126,t,26+n)   # goes on from the last pose of s07: 26th pose, turning the same way
        return
    q=p-L0; f='shock' if q<.875 else 'worry'; if_=q<.12
    rot=keys(q,[(0,22),(.125,-14),(.25,-6),(.5,2),(.875,2),(1.,-8),(1.125,-17)]); sq=.72 if if_ else 1.1 if q<.25 else 1; sh=0
    S.marS.draw(HX,HY+keys(q,[(0,6),(.125,-26),(.25,0)]),340,t=t,pose=dict(head=sh+keys(q,[(0,20),(.25,16),(.875,14),(1.,-6),(1.125,-20)]),crest=keys(q,[(0,-26),(.875,-20),(1.,16),(1.25,8)]),earL=7*math.sin(p*5),earR=6*math.sin(p*4),thread=6*math.sin(p*4)),face=f,swap=dict(eyes='left') if f=='worry' else {},rot=rot,squash=sq,seed=2,flip=True,z=0,**k)
    b=t-L0
    if b<.9:
        g=np.random.default_rng(3).random((40,4)); an=np.pi*(1+g[:,0]); d=(1-np.exp(-b*5))*(40+190*g[:,1]); k_=np.clip(1-b/.9,0,1); S.points(np.stack([HX+np.cos(an)*d,HY+np.sin(an)*d*.55+40*b],1),(18+40*g[:,2])*(1+b),(.30*k_,.17*k_,.11*k_,.55*k_))
        if b<.375: burst(S,HX,HY-80,int(b*8+.01))
def burst(S,x,y,k):
    """the knock of the landing, as an engraver would cut it: a few short tapering strokes, new on each pose"""
    for i in range(13):
        a=math.pi*(1.02+.96*(i+.5+rnds(-.3,.3,'bu',i,k))/13); r0=(70,120,165)[k]+rnds(-12,12,'b0',i,k); r1=r0+(95,75,40)[k]*rnds(.6,1.15,'b1',i,k); c,s_=math.cos(a),math.sin(a); w=(4.2,3.2,2.)[k]; n=(-s_*w/2,c*w/2); A0,B0=(x+c*r0,y+s_*r0),(x+c*r1,y+s_*r1)
        S.mesh(S.sq,np.array([[[A0[0]-n[0],A0[1]-n[1]],[B0[0]-n[0]*.15,B0[1]-n[1]*.15]],[[A0[0]+n[0],A0[1]+n[1]],[B0[0]+n[0]*.15,B0[1]+n[1]*.15]]]),tint=(.98,.70,.36),opacity=(.95,.8,.5)[k])
def spin(S,X,Y,h,deg,t,n):
    """the whole Marotte turning about its middle"""
    s=h/2262.; r=math.radians(deg); ax,ay=0,-.52*h; S.mar.draw(X-(math.cos(r)*ax-math.sin(r)*ay),Y-(math.sin(r)*ax+math.cos(r)*ay),h,t=t,rot=deg,pose=dict(head=16*math.sin(n*1.7),crest=24*math.sin(n*2.1),earL=26*math.sin(n*1.3),earR=-26*math.sin(n*1.9),thread=40*math.sin(n*1.1)),face='shock',seed=9,shadow=.5,shadow_off=(10,16),shadow_blur=18,rim=.5)
# ------------------------------------------------ B: the man in blue
SB=1.15; BX,BY=-640-GREAT[0]*SB,-318-GREAT[1]*SB; PX,PY,PH=-110.,470.,650.; SW=9.0; BACK=(8.0,8.5); FIND,RING,BEAM,FEET=8.75,9.0,9.5,9.75; LAST=12.125; G0,G1,GE=9.75,13.125,13.25; SCARE=9.625     # SW: all eyes turn to him; G0-G1: the gold climbs; GE: his eyes go last
ACT=[(TB,'see'),(6.5,'grip'),(6.875,'pop'),(7.0,'free'),(7.25,'nose'),(7.375,'in2'),(RING+.125,'look'),(FEET,'feet'),(10.75,'lift1'),(10.875,'hold3'),(LAST,'hold')]     # few pictures, each held: he sees it, takes it, breaks it off, breathes it in; he is seen; on his feet; afraid; a last look at the daisy
GO=99.                                                                              # nobody marches on
def lev_(p): return keys(p,[(G0,0),(10.25,.12),(10.75,.26),(TB2,.46),(11.875,.70),(12.75,.70),(G1,1.)],)
BOWB=[('vil_overseer',-1110),('vil_redhood',-880),('vil_pilgrim',-650),('vil_yellow',-430),('vil_orange',410),('sol_red',690),('vil_rosegown',960)]; OFFB=10.5      # the same neighbours as in the wide picture
def shine(p,x): return keys(p,[(BEAM,0),(BEAM+.125,.7),(10.5,1.1),(13.,1.5),(13.4,1.2)])*rnds(.93,1.05,'sh',int(p*8))*math.exp(-max(0,abs(x-PX)-330)/1100)
def crowdB(S,p):
    """all bowed to the statue, which stands to the left. When the beam comes they turn their backs on him, bent and afraid, and stay so"""
    k_=int((p-OFFB)*8+.01); go=max(0.,p-OFFB-.125); up_=p>=SCARE+.125; mid=SCARE<=p<SCARE+.125      # bowed; the beam: heads up; they see it, afraid, and stand; then they creep away
    for i,x in enumerate((-1130,-930,-760,-540,300,560,840,1060,1240)):
        sg=1 if x>PX else -1; sb='k' if p<SCARE else 'j' if mid else 'v' if p<OFFB+.25 else f'm{k_%8}'; put(S,f"{BA[(i*4+4)%11]}_{sb}",x+sg*360*go,332,340,flip=True if p<SCARE else sg>0 if p<OFFB+.125 else sg<0,tint=(.24,.17,.165),sat=.35,contrast=.8,shadow=.2)
    y,h=396,432
    for i,(n,x) in enumerate(BOWB):
        st='k' if p<SCARE else 'j' if mid else {'vil_orange':'x2','vil_pilgrim':'x2'}.get(n,'v') if p<OFFB else 'v' if p<OFFB+.25 else f'c{k_%8}'
        c=shade(len(n)*3+int(x/50)); tn=.66+.16*smooth(prog(p,SCARE,SCARE+.25)); c=(tn*c[0],tn*c[1]*.95,tn*c[2]*.90); sg=1 if x>PX else -1; x+=sg*(500+25*(i%3))*go-(0 if not up_ or go>0 else -sg*14); L=shine(p,x)*math.exp(-go*.6); fl=True if p<SCARE else sg>0 if p<OFFB+.125 else sg<0; foot(S,x,y,h); put(S,f'{n}_{st}',x,y,h,flip=fl,tint=c,sat=.62+.2*(tn-.66)/.16)
        if up_ and p>=OFFB+.125 and L>.01: put(S,f'{n}_{st}_r',x,y,h,flip=fl,blend='add',shadow=0,opacity=min(1,L*.62),tint=(1.18,.90,.58))
def rays(S,P,yl,o,k,lev):
    """gilded rays, as painters laid them: leaf on red bole, straight and flaming by turns, no two alike. They come down in front of him and end where the gold is climbing"""
    P=np.array(P,float); n=9; hi=PX+108-92*smooth(prog(lev,.35,.75)); lo=PX-108+30*smooth(prog(lev,.5,.8))
    for i in range(n):
        big=i%2==0; u=(i+.5)/n+rnds(-.035,.035,'rx',i); b=np.array([lo+(hi-lo)*u,yl+rnds(-2,9,'ry',i,k)]); d=b-P; L=np.hypot(*d); d/=L; nn=np.array([-d[1],d[0]]); s=np.linspace(0,1,20); a0=46+(0 if big else rnds(60,190,'ra',i)); r=a0+(L-a0)*s; w=1.6+(rnds(6.5,10.5,'rw',i) if big else rnds(2.6,4.,'rw',i))*s; w*=np.where(s>.97,.35,1.); c=P[None]+d[None]*r[:,None]; u0=(i*.137)%.38; uv=np.stack([np.stack([u0+s*.62,np.zeros(20)],1),np.stack([u0+s*.62,np.ones(20)],1)])
        S.mesh(S.ray,np.stack([c-nn*w[:,None]/2,c+nn*w[:,None]/2]),uv=uv,tint=(1.34,1.16,.80),opacity=o*(rnds(.80,1.,'ro',i,k) if big else rnds(.5,.85,'ro',i,k))); dot(S,b[0],b[1],44,28,(1.,.66,.24),.45*o,blend='add')
def litterB(S,p):
    """what stands beside him in the wide picture still stands there: the end of the litter, its pole, the hem of the golden statue"""
    k=PH/FH; X=PX-STOP*k; Y=PY+(222+34-432)*k*.8; q=520/640*k; tn=(.40,.29,.22)
    dot(S,X,Y-500,1500,1500,(.03,.008,.012),.5); S.sprite(S.cope,X,Y-44*q,scale=1,sx=470*q/(.46*1960),sy=88*q/(.21*882),crop=(.20,.395,.66,.605),anchor=(.43,.5),shadow=.45,tint=(.42,.27,.26))
    for yy in(-88,-3): S.sprite(S.beam,X,Y+yy*q,scale=1,sx=500*q/928,sy=17*q/74,tint=tn,shadow=.4)
    for q_ in(-205,-70,70,205): line(S,S.beam,(X+q_*q,Y),(X+q_*q,Y+150*k),15*q,tint=(.26,.17,.11),shadow=.4)
    put(S,'col_1',X,Y-93*q,520*k,shadow=.5,tint=(.30,.27,.25)); S.sprite(S.beam,X,Y-84*q,scale=1,sx=300*q/928,sy=30*q/74,tint=tn,shadow=.5); pole(S,X,Y+16*k,0,16*k,(.34,.22,.14),s=.62*k)
def beam_(S,P,yl,o):
    P=np.array(P,float); c=np.array([PX+4,(PY+8+yl)/2]); d=c-P; nn=np.array([-d[1],d[0]])/np.hypot(*d); hw=70+.36*(PY-yl); S.mesh(S.glowt,np.stack([np.stack([P-nn*12,c-nn*hw]),np.stack([P+nn*12,c+nn*hw])]),uv=np.array([[[.1,0],[.9,0]],[[.1,1],[.9,1]]]),tint=(1.,.60,.20),opacity=.20*o,blend='add')
def B(S,t):
    p=step(t); back=smoother(prog(t,*BACK)); z,cx,cy,Z=(430*(1-back),(PX+45)*(1-back)-24*back,(PY-318)*(1-back)+6*back,1.) if t<TB2 else (430,PX+78,PY-535,1.62); S.camera(cx,cy,z,Z); S.sun=(.2,.35)
    for y_ in(-860,-560,-260,40): S.sprite(S.wall,-700,y_,w=2000,anchor=(.5,0),z=520,bright=.42)
    S.sprite(S.cityR,BX+1150*SB,BY-60,scale=SB,anchor=(0,0),z=500,flat=.35,flatcol=(.06,.03,.035),sat=.9,bright=.55); S.sprite(S.cityR,BX,BY,scale=SB,anchor=(0,0),z=500,flat=.12,flatcol=(.105,.062,.072),sat=.95,bright=.86)
    E=S.T_*SB; E=np.stack([E[:,0]+BX,E[:,1]+BY,E[:,2]*1.12],1); kp=(np.abs(E[:,0])<1250)&(E[:,1]>-760)&(E[:,1]<230)&~((np.abs(E[:,0]-PX-60)<270)&(E[:,1]>-330)); slots(S,E[S.nb:][kp[S.nb:]],(.72,.56,.47),500); E=E[kp]; n=len(E); big=int(np.argmax(E[:,2]-np.abs(E[:,0]+650)*.1)); face=(PX+30,PY-560)
    up=toward((-1500,-500)); me=toward(face); u=1.2 if SW<=p<SW+.12 else 1.
    look=up if p<SW else mixlook(up,me,u); op=np.array([i==big or not(rnd('c',i,math.floor(p*8))<.012 and p<SW-.2) for i in range(n)])
    def lk(E_): L=look(E_).copy(); L.__setitem__(big,(up if p<FIND else me)(E_)[big]*(1.2 if p<RING else 1.)); return L
    sc=np.full(n,1.16 if SW<=p<SW+.12 else 1.09 if SW<=p<SW+.25 else 1.05 if p>=SW else 1.); Es=np.concatenate([E[:,:2],(E[:,2]*sc)[:,None]],1); Eg=Es[big:big+1].copy(); Es[big,2]=.01; dim=1-.5*smooth(prog(t,BACK[0]+.1,BACK[1])); eyes(S,Es,lk,op,tint=(1.*dim,.9*dim,.76*dim),z=500,glow=.05 if p<SW else (.05+.16*math.exp(-(t-SW)*2.2)+.03)*dim)
    eyes(S,Eg*np.array([1,1,1.12 if FIND<=p<FIND+.125 else 1.]),(lambda E_:(up if p<FIND else me)(E_)*(1.2 if p<RING else 1.)),op[big:big+1],tint=(1.12,1.,.82),z=500,glow=.16*(1-dim)/.55)     # the others grow dim, the great one does not
    lit=keys(t,[(RING,0),(RING+.12,1.25),(RING+.3,1),(G1,1),(GE,.0)])      # the great eye: the ring lights up in it, and its rays find his shoes
    bw=E[big,2]; bv=me(E)[big]; h0=.80+.42*rnd('ev',0); bc=(E[big,0]+bv[0]*.225*bw,E[big,1]+h0*.095*bv[1]*bw+.012*bw)
    S.sprite(S.banner,640,-560,h=520,anchor=(.5,0),z=490,wave=(6,300,p*3,1),wave_pin='top',shadow=.5,tint=(.74,.60,.54))
    alone=smooth(prog(t,OFFB,OFFB+.8)); veil(S,-60,330,(.035,.012,.018),.80,z=300); dot(S,PX+90,40,1050,1250,(.030,.011,.015),.34+.16*alone,z=300)
    S.sprite(S.street,0,286,w=2700,sy=1.32,anchor=(.5,0),bright=.8,tint=(.90,.84,.88)); dot(S,PX,420,1900,420,(.85,.36,.10),.10,blend='add')
    lev=lev_(p); yl=PY+16-(PH+40)*lev; gw=keys(t,[(BEAM-.02,0),(10.1,.35),(12.9,1.),(13.6,.7)]); dot(S,PX+10,PY-300,1150,980,(1.,.42,.12),.17*gw,z=280,blend='add')
    if t<TB2: litterB(S,p); crowdB(S,p)
    dot(S,PX,PY+6,1500*(.4+.6*gw),150,(1.,.55,.18),.26*gw,blend='add')
    if lit>.01:
        P=S.project(*bc,500); f=S.cammat(500)[0,0]/S.cammat(0)[0,0]; P0=S.project(0,0,0); P1=S.project(100,0,0); m0=(P1[0]-P0[0])/100; Pw=((P[0]-P0[0])/m0,(P[1]-P0[1])/m0); r_=bw*.175*f*1.13
        hit=(0. if p<BEAM else .55 if p<BEAM+.125 else 1.)*min(1,lit)
        dot(S,PX+16,PY+4,430,90,(1.,.62,.20),.34*hit,blend='add')
        if hit>0: beam_(S,Pw,max(yl,PY-PH*.90),hit)
        S.camera(0,0,0,1); dot(S,*P,r_*10,r_*10,(1.,.55,.14),.22*lit,blend='add'); dot(S,*P,r_*1.7,r_*1.7,(.02,.008,.01),.9); ring(S,P,r_,4.6,1.7*min(1.3,lit),min(1,lit)); S.camera(cx,cy,z,Z)
    poetB(S,t,p,lev,yl)
    if lit>.01 and hit>0: rays(S,Pw,max(yl,PY-PH*.80),hit,int(p*8+.01),lev)
    S.post.update(vig=.55,vcol=(.26,.14,.17),bloom=.5,sat=1.04)
FLW={'pop':(112,98),'stp1':(128,2),'stp2':(134,4),'free':(118,78),'up':(92,30),'nose':(56,66),'in1':(50,60),'in2':(46,56),'out':(54,64),'hear':(72,48),'look':(110,6),'feet':(132,2),'sq':(140,-4),'hv1':(128,2),'hv2':(132,6),'lift1':(176,8),'lift2':(222,-34),'str1':(262,-66),'str2':(276,-84),'hold3':(250,-58),'hold':(250,-58),'holdb':(250,-58)}     # where the head of the daisy is, seen from his eyes
GY0=640.; GY=dict(pop=430.,free=430.,nose=480.,in2=480.,hear=480.,look=480.,feet=480.)      # where on the stem he holds it: one place from the first breath to the last
def poetB(S,t,p,lev,yl):
    a=pick(p,ACT); n='poet_'+a; [(dot(S,PX+q_+5,PY+5,190,46,(.02,.008,.01),.75),dot(S,PX+q_,PY+3,130,22,(.01,.004,.006),.85)) for q_ in(-59,88)]; s=PH/S.J[n]['h']; tr=1.6*(1 if int(p*8)%2 else -1) if a in('hv1','hv2','stp1') else 0; M=mat(PX+tr,PY,0,s,s,*S.J[n]['p']['foot']); k=dict(tint=(1.,.95,.92),sat=1.05); sh=dict(shadow=.5,shadow_off=(9,13),shadow_blur=16); (S.sprite_m(BK+n+'.png',M,**k,**sh) if t<GE else None)
    if t>G0-.02 and n+'_g' in S.J:
        g=S.J[n+'_g']; Mg=M@mat(*S.J[n]['p']['foot'],0,1,1,*g['p']['foot']); m=170; x=np.linspace(-430,430,m); e=np.array([rnds(-1,1,'e',i//3,int(p*8)%3)*6+rnds(-2,2,'f',i,int(p*8))+9*math.sin(i*.13+p*3)+5*math.sin(i*.31) for i in range(m)]); Z=lambda a_,b_:S.mesh(S.sq,np.stack([np.stack([PX+x,a_],1),np.stack([PX+x,b_],1)]))
        with S.group(keep=True) as g1: Z(yl+e,np.full(m,PY+60.))
        S.sprite_m(BK+n+'_g.png',Mg,tint=(.95,.91,.86),**(dict(mask=g1['tex']) if t<GE else sh))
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
    if a in('see','grip'):                                      # it still grows between the stones
        ground_flower(S,PX+hx,PY+4,PH,p,0 if a=='grip' else 1.5*math.sin(p*1.4)); tuft(S,PX+hx,PY+4,PH,1)
        if a=='grip': hand(S,n,M,**k)
    else:
        tuft(S,PX+hx,PY,PH,1); ox,oy=FLW[a]; ec=pt(S,M if a!='hold3' else mat(PX,PY,0,s,s,*S.J['poet_hold']['p']['foot']),n if a!='hold3' else 'poet_hold','eyes'); hc=pt(S,M,n,'hand'); rot,gy=aim(ec[0]+ox-hc[0],ec[1]+oy-hc[1],PH/1651*.70); gy=GY.get(a,GY0); nod=1.5*math.sin(p*3)
        if a in('lift2','str1','str2','hold3','hold','holdb') or lev>.3: dot(S,ec[0]+ox,ec[1]+oy+6,250,250,(.025,.010,.014),.55*smooth(prog(lev,.1,.3)))      # calm, dark air round the flower
        X,Y=grab(S,n,M,PH,rot+nod,gy,fl=None)
        if hc[1]>yl+6: hand(S,n,M,gild=1.,bright=1.05,contrast=1.3)
        else: hand(S,n,M,**k)
        if p<6.875+.6: v=prog(t,6.875-.05,6.875+.6); q=np.random.default_rng(8).random((22,3)); S.points(np.stack([PX+hx+(q[:,0]-.5)*150*(.3+v),PY-8-90*q[:,1]*math.sin(math.pi*min(1,v*1.1))+20*v],1),5+9*q[:,2],(.20,.10,.06,.9*(1-v)))
# ------------------------------------------------ C: the street, the wall, the king at his window. One upright picture; the camera climbs it
SILL,STR=330.,1150.                                                                 # the sill of the window and the paving under it
UP_=(14.375,15.125); SMILE,TURNK=15.0,16.0                                           # the camera goes up to him; he smiles; he turns to the mirror in his room, still smiling
CS=.90; CXY=(-800.-GREAT[0]*CS,556.-GREAT[1]*CS)                                      # the same palace and its great eye, under his window
KX,KY,KH=-70.,-8.,1600.                                                            # where the middle of his face stands
WIN=[dict(t=0,x=0.,pose=dict(torso=-6,head=-15,crest=-10),face='cruel',swap=dict(eyes='golddn',mouth='flat')),
     dict(t=SMILE,x=0.,pose=dict(torso=-9,head=-21,crest=-2),face='cruel',swap=dict(eyes='golddn',mouth='smile'),mv=4,fs=1)]      # one slow smile
WIR=[dict(t=0,x=-8.,pose=dict(torso=4,head=6,crest=-12),face='cruel',swap=dict(mouth='smile')),
     dict(t=TURNK+.125,x=-8.,pose=dict(torso=-4,head=-5,crest=-6),face='cruel',swap=dict(mouth='smile'),mv=3,ant=False)]           # the same man, looking the other way
def C(S,t):
    if t>=TM: mirror(S,t); return
    p=step(t); up=smoother(prog(t,*UP_)); zc=math.exp(math.log(.655)*(1-up)+math.log(1.54)*up); vz=(1/zc-1/1.54)/(1/.655-1/1.54); S.camera(-215*vz+72*(1-vz),372*vz+12*(1-vz),0,zc); S.sun=(.45,.35)      # first both in one picture, him above and the golden man below; then close to his face
    # his room, seen through the arch: the dark, the hanging, and the mirror, waiting
    S.sprite(S.leafwall,0,-150,w=1500,tint=(.22,.15,.11)); S.sprite(S.cope,60,-120,w=1180,tint=(.24,.13,.14),sat=.6); dot(S,-60,-60,900,900,(1.,.5,.14),.12,blend='add'); mx,my,mh=296.,40.,590.; S.sprite(S.sq,mx,my+10,scale=1,sx=mh*.56/8,sy=mh*.84/8,tint=(.02,.008,.012)); S.sprite(S.frame,mx,my,h=mh*1.04,shadow=.6,shadow_off=(-8,12),shadow_blur=18,tint=(.62,.56,.48),glint=.12)
    if t>=TURNK: gl=ramp(t,TURNK+.25,TURNK+.45,0,1); dot(S,mx,my,330,520,(.85,.62,.30),.16*gl,blend='add')
    turn=p>=TURNK; a=beats(t,WIR if turn else WIN,soft=.35,seed=4); P=S.king; q=P.solve(0,0,KH,a['pose'],flip=turn,jitter=0); f=P.point(q,'head',325,655)
    P.draw(KX+a['x']-f[0],KY-f[1],KH,t=t,pose=a['pose'],face=a['face'],swap=a['swap'],flip=turn,show=('robe','crown'),hide=('armL','foreL','handL','tasA','armR','foreR','handR','tasB'),jitter=.3,shadow=.6,shadow_off=(14,16),shadow_blur=20,tint=(1.02,.97,.90),rim=.2,parts_fx=dict(eyes=dict(emit=1.)))
    # the wall in front of him: the arch above the sill, and below it brick down to the street
    S.sprite(S.window,0,SILL-162*.97,scale=.5,sx=1.46,sy=.97,tint=(.80,.76,.74)); veil(S,-900,SILL,(.03,.010,.014),.0)
    xe=CXY[0]+3300*CS; S.sprite(S.sq,-200,SILL+62+450,scale=1,sx=3300/8,sy=900/8,tint=(.05,.022,.022))
    S.sprite_m(S.cityR,mat(CXY[0]+1250*CS,CXY[1]-40,0,CS,CS,0,0),crop=(0,(SILL+106-CXY[1])/CS/2890,1,1),bright=.45,tint=(1.,.92,.90))
    for fl_ in(True,False): S.sprite_m(S.cityR,mat(2*xe-CXY[0] if fl_ else CXY[0],CXY[1],0,-CS if fl_ else CS,CS,0,0),crop=(0,(SILL+66-CXY[1])/CS/2890,1,1),bright=.5 if fl_ else .68,tint=(1.,.92,.90))
    dot(S,0,SILL+92,2800,90,(.02,.008,.01),.55); S.sprite(S.beam,-200,SILL+66,scale=1,sx=3300/928,sy=34/74,tint=(.50,.33,.24),shadow=.6)      # a string-course: here the upper storey begins
    E=S.T_*CS; E=np.stack([E[:,0]+CXY[0],E[:,1]+CXY[1],E[:,2]],1); kp=(E[:,1]>SILL+110)&(E[:,1]<STR-150)&(np.abs(E[:,0]+330)>210)&((np.abs(E[:,0])>520)|(E[:,1]>SILL+260)); E=E[kp]; big=int(np.argmax(E[:,2])); see_=toward((-330,STR-420)); eyes(S,np.delete(E,big,0),see_,np.ones(len(E)-1,bool),tint=(.50,.41,.33),glow=.02); eyes(S,E[big:big+1],see_,np.ones(1,bool),tint=(1.,.86,.66),glow=.10)
    WE=np.array([[-640,-60,120],[690,30,150],[640,-300,96],[-720,-330,90]],float); slots(S,WE[:0],(.60,.44,.38),0); eyes(S,WE,toward((-430,STR-250)),np.ones(len(WE),bool),tint=(.62,.48,.38),glow=.03)
    S.sprite(S.cope,0,SILL+128,scale=1,sx=1000/(.46*1960),sy=190/(.21*882),crop=(.20,.395,.66,.605),anchor=(.43,.5),tint=(.80,.52,.46),shadow=.6,shadow_off=(6,14)); S.sprite(S.beam,0,SILL+22,scale=1,sx=1130/928,sy=52/74,tint=(.98,.66,.44),bright=1.05,shadow=.6)      # the red cloth over his sill
    below(S,p); S.camera(0,0,0,1)
    S.post.update(vig=.62,vcol=(.24,.13,.13),bloom=.5,sat=1.02)
def below(S,p):
    """what he looks down at: the man he turned to gold, alone in the empty street, with his living daisy"""
    G,hp,px=STR,620.,-330.
    dot(S,-200,G-190,3200,300,(.02,.007,.009),.70); [S.sprite(S.street,-200+1720*(i_-.5),G-175,w=1724,sy=1.5,anchor=(.5,0),bright=.88,tint=(.90,.84,.88),flip=bool(i_)) for i_ in(0,1)]; dot(S,px,G+30,1500,240,(.85,.36,.10),.16,blend='add'); dot(S,px+20,G-330,900,800,(.03,.010,.014),.55); dot(S,px,G-270,820,760,(1.,.55,.16),.18,blend='add')
    [dot(S,px+q_,G+4,150,36,(.01,.004,.006),.85) for q_ in(-54,80)]; [S.sprite(S.tuft[i_],px+reach(S,hp)[0],G+2,scale=hp/1651*.86,anchor=(.5,.81),tint=(.80,.70,.62),sat=.8) for i_ in(0,1)]; n='poet_hold_g'; M=put(S,n,px,G,hp,tint=(1.02,.97,.9)); ec=pt(S,M,n,'eyes'); hc=pt(S,M,n,'hand'); q=hp/PH; rot,gy=aim(ec[0]+250*q-hc[0],ec[1]-58*q-hc[1],hp/1651*.70); grab(S,n,M,hp,rot,GY0,fl=S.flowerH)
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
# ------------------------------------------------ D: the mirror. The king on the left; in the glass, on the right, the Fool as he was
FX,FY,FH_=468.,34.,1110.                                                            # the frame: middle and height
QX,QY=452.,-86.; R1=182.                                                            # the middle of the face in the glass, and the circle he draws round it
HK,HR=3340.,2560.
LEAN,GONE,PALM,LOOKD,SET,DRAW,OUT_,MAD,GO_IN=TM+.375,TM+1.125,TM+3.0,TM+3.875,TM+4.875,TM+5.625,TM+7.25,TM+8.625,TM+9.625; IN_=GO_IN+.75      # both lean in, king and reflection, one movement; robe and crown go from the glass; the palm; the Compass comes up; it turns; he takes it back and the face goes out; he is mad; into the ring
# x, y: where the middle of his face is
KB=[dict(t=0,x=-486,y=-40,pose=dict(torso=4,head=7,crest=6),face='cruel',swap=dict(mouth='smile')),
    dict(t=LEAN,x=-424,y=-24,pose=dict(torso=-5,head=-6,crest=-6),face='cruel',swap=dict(mouth='smile'),mv=4,ant=False),              # he likes what he sees
    dict(t=GONE+.5,x=-486,y=-46,pose=dict(torso=6,head=9,crest=12),face='cruel',swap=dict(mouth='frown'),mv=3,ant=False),                # who is that? the smile dies, he draws back
    dict(t=LOOKD,x=-452,y=-6,pose=dict(torso=-3,head=-15,crest=-4),face='cruel',swap=dict(eyes='golddn',mouth='frown'),mv=3,ant=False),  # he looks down at the hand
    dict(t=SET-.125,x=-470,y=-46,pose=dict(torso=2,head=6,crest=8),face='cruel',swap=dict(mouth='frown'),mv=3,ant=False),               # no
    dict(t=MAD,x=-440,y=-40,pose=dict(torso=3,head=-9,crest=-22),face='mad',swap={},mv=3)]
OK_=[dict(t=0,x=44,y=-12,pose=dict(torso=4,head=7,crest=6),face='cruel',swap=dict(mouth='smile')),
    dict(t=LEAN,x=0,y=0,pose=dict(torso=-5,head=-6,crest=-6),face='cruel',swap=dict(mouth='smile'),mv=4,ant=False)]                    # his reflection does what he does
OB=[dict(t=0,x=0,y=0,pose=dict(torso=-5,head=-6,crest=-6,earL=0,earR=0),face='sad',swap=dict(eyes='left')),
    dict(t=GONE+.625,x=0,y=4,pose=dict(torso=2,head=9,crest=-8,earL=12,earR=(-10,-30,10)),face='sad',swap=dict(eyes='left'),mv=4,ant=False),
    dict(t=PALM,x=-14,y=6,pose=dict(torso=-3,head=-3,crest=-6,earL=16,earR=(-14,-30,10)),face='worry',swap=dict(eyes='left'),mv=4)]
PB=[dict(t=0,x=-6,y=900),dict(t=PALM,x=-6,y=446,mv=4)]                                 # his WRIST, seen from the middle of the face: the hand grows out of the cuff
SLIDE=[(OUT_+.25+.125*i,v) for i,v in enumerate((12,34,64,102,148,202,264,334,440))]           # after his face has gone out the hand sinks down the glass, a pose at a time
HO='assets/cut/s08/hold/'; KS=.52
def kingAt(S,where,h,pose,flip,t,jit,glow=None,rx=None,**k):
    """draw him so that the middle of his face is at a given place, with the painter's own hands (bake_hold.py). rx: where the fist stands if not where the pose says (the reflection)"""
    q=dict(pose); L=q.pop('L',None); Lr=q.pop('Lr',0); hd=q.pop('hold',None); P=S.king; M=P.solve(0,0,h,q,flip=flip,jitter=0); a=P.point(M,'head',325,655); X,Y=where[0]-a[0],where[1]-a[1]
    M=P.draw(X,Y,h,t=t,pose=q,flip=flip,jitter=jit,show=('robe','crown'),hide=('armL','foreL','handL','tasA','armR','foreR','handR','tasB'),**k); kk={a_:b_ for a_,b_ in k.items() if a_ in('tint','sat')}; s=h/HK; J=S.HJ; sg=1 if flip else -1      # sg: +1 he looks to the right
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
def old_fool(S,t,dk,lamp,king=False):
    """the Fool of the first scenes: motley, cap without the crown, the Marotte in his hand, his own eyes"""
    g=lambda v:(v*dk,v*dk*.95,v*dk*.88); a=beats(t,OK_ if king else OB,soft=.4,seed=3 if king else 7); P=S.old; q=dict(a['pose']); q=arms(P,{**q,'R':(205,660)}); q['m_stick']=-(q['torso']+q['armR'][0]+q['foreR'])+9; q['m_head']=-6
    q['armL']=6.
    M=P.solve(0,0,HR,q,jitter=0); f=P.point(M,'head',325,655); X,Y=QX+a['x']-f[0],QY+a['y']-f[1]; e_=P.point(M,'armL',104,436); S.elb=(X+e_[0],Y+e_[1]); P.draw(X,Y,HR,t=t,pose=q,face=a['face'],swap=a['swap'],show=('robe','crown') if king else ('marotte',),mface='sad' if t<PALM else 'worry',hide=('foreL','handL','tasA','tasB')+(('armL','armR','foreR','handR') if king else ()),jitter=.3,tint=g(.80),sat=.92,edge=.9,**(dict(parts_fx=dict(eyes=dict(emit=1.))) if king else {}))
def palm(S,t,dk,el=None):
    """his open hand on the glass from inside, on his own arm: ochre sleeve down from the shoulder, blue forearm up from the elbow el, gold cuff, wrist, palm"""
    a=beats(t,PB,soft=0); q=step(t); y0=QY+a['y']; x,y=QX+a['x'],y0+(pick(q,[(0,0)]+SLIDE) if q>=OUT_ else 0.)
    if y>QY+860: return
    on=PALM+.375<=q; slid=q>=SLIDE[0][0]; g=(.80*dk,.725*dk,.63*dk); sc=.50; ro=10 if on else 18; r_=math.radians(ro); R=lambda u,v:(u*math.cos(r_)-v*math.sin(r_),u*math.sin(r_)+v*math.cos(r_)); tips=[R(*v) for v in((123,-188),(65,-266),(12,-289),(-39,-276),(-85,-230))]
    if on: b=smooth(prog(q,PALM+.375,PALM+1.1)); o=1-.75*smooth(prog(q,OUT_+.6,OUT_+1.6)); S.points([[x+R(0,-150)[0],y0+R(0,-150)[1]]],[[330+60*b,370+70*b]],(.78,.76,.72,(.08+.18*b)*dk*o),img=S.mist,rot=8)      # the warmth of his hand clouds the glass
    if slid:                                                                         # five wet tracks where the fingers were
        for i,(dx,dy) in enumerate(tips): S.points([[x+dx,(y0+y)/2+dy+20]],[[22,max(30,y-y0+40)]],(.02,.012,.016,.72*dk))
    w=np.array([x,y]); el=np.array([QX-250.,QY+760.] if el is None else el,float); el=np.array([el[0]*.7+x*.3,max(el[1],y+260)])
    S.sprite(S.palm,x,y+12,scale=sc,rot=180+ro,anchor=(299/600,26/800),edge=.85,tint=g,sat=.98,contrast=1.06,shadow=.55 if not on else .34,shadow_off=(10,14) if not on else (3,5),shadow_blur=14 if not on else 6)
    d=el-w; an=math.degrees(math.atan2(d[1],d[0])); S.sprite_m(HO+'sleeveL.png',mat(x,y,an-180,-max(.52,(np.hypot(*d)+60)/752),.36,*S.HJ['sleeveL']['cuff']),edge=.85,shadow=.45,shadow_off=(-5,9),shadow_blur=10,tint=(.80*dk,.76*dk,.70*dk),sat=.92)
    if on and not slid:                                                              # the glass presses the finger tips flat and pale
        for dx,dy in tips: dot(S,x+dx*.94,y+(dy+24),38,42,(1.,.93,.84),.30*dk)
def leg(S,n,h,d,w=.30,img=None,**k):
    """one leg of the Compass from the hinge h to the point d; its length follows, as when it turns towards us"""
    J=S.HJ[n]; v=(d[0]-h[0],d[1]-h[1]); L=math.hypot(*v); S.sprite_m(HO+(img or n)+'.png',mat(h[0],h[1],math.degrees(math.atan2(-v[0],v[1])),w,L/J['len'])@mat(0,0,-J['ang'],1,1,*J['pivot']),**k)
A0=math.radians(212)                                                                # where the drawing point starts on the ring
KA,CX,CY=.76,-520.,-110.                                                               # the pictures of his arm (bake_kingarm.py): size of one pixel, place of the left upper corner
_F=json.load(open(os.path.join(ROOT,'assets/cut/s08/hold/hold.json')))['fist']
def grip(p):
    """where the Compass and the fist are: middle point, drawing direction, hinge, lean, matrix of the fist, wrist"""
    lift=np.array(pick(p,[(0,(-330,470)),(SET+.125,(-210,250)),(SET+.25,(-80,60)),(SET+.375,(-22,14)),(SET+.5,(0,0)),(MAD,(-60,90)),(MAD+.125,(-190,300)),(MAD+.25,(-330,520))]),float); c=np.array([QX,QY])+lift
    ph=A0+2*math.pi*drawn(p); u=np.array([math.cos(ph),math.sin(ph)]); h=c+np.array([-138.,128.])+u*np.array([62.,50.]); lean=52+13*math.cos(ph-math.radians(315)); Mf=mat(h[0],h[1],lean,-KS,KS,*_F['hinge']); return c,u,h,lean,Mf,(Mf@np.array([*_F['wrist'],1.]))[:2]
def king_arm(p):
    """top of the shoulder, elbow, end of the cuff. The upper arm hangs from the shoulder, the elbow is low, the forearm goes up to the hand"""
    w=grip(p)[5]; S0=np.array([-332.,256.]); L1,L2=272.,392.; d=w-S0; n=float(np.hypot(*d)); a=math.acos(min(1.,max(-1.,(L1*L1+n*n-L2*L2)/(2*L1*n)))) if n<L1+L2 else 0.; b=math.atan2(d[1],d[0])+a; E=S0+L1*np.array([math.cos(b),math.sin(b)])
    if w[1]>240: E=np.array([w[0]-190.,w[1]+190.])                                  # the hand is still low: the elbow is below the picture
    v=(w-E)/np.hypot(*(w-E)); return S0,E,w+v*16
def compass(S,t,dk):
    """he holds it in his fist from first to last. One point stands in the middle of the face; the hinge leans out towards us, over his hand; hand, arm and the other point go round together, a pose at a time: HE draws. The ring closes, and the face goes out"""
    p=step(t)
    if p<SET or p>=MAD+.375: return
    c,u,h,lean,Mf,w=grip(p); k=dict(tint=(dk,dk*.95,dk*.88)); gd=dict(edge=0.,contrast=1.12,shadow=.5,shadow_off=(8,14),shadow_blur=12,glint=.12*dk,**k)
    leg(S,'legB',h,c+R1*u,**gd); leg(S,'legA',h,c,img='legA_c2',**gd); S.sprite_m(HO+'fist_c1.png',Mf,edge=.85,shadow=.45,shadow_off=(-7,13),shadow_blur=15,**k)
    S.sprite_m('assets/cut/s08/karm/'+S.KJ[str(round(p*8))]+'.png',mat(CX,CY,0,KA,KA,0,0),shadow=.5,shadow_off=(-4,16),shadow_blur=18,**k)      # his own red sleeve with the white fur
    S.sprite_m('assets/cut/fool/compass/joint.png',mat(h[0],h[1],lean,-.35,.35,144,129),**gd)
def drawn(p): return min(1.,max(0.,(p-DRAW+.125)/(OUT_-DRAW))) if p>=DRAW else 0.
def mirror(S,t):
    p=step(t); e=ramp(t,GO_IN,IN_,0,1,lambda u:ease_io(u,1.9)); Z=(300/R1)**e; k=1-smooth(prog(t,GO_IN,IN_-.05)); cx,cy=18.,-4.; X,Y=QX-(QX-cx)*k/Z,QY-(QY-cy)*k/Z; S.camera(X,Y,0,Z); S.sun=(.6,.35)
    dk=1-smooth(prog(t,GO_IN+.1,IN_-.1)); g=lambda v:(v*dk,v*dk*.94,v*dk*.86); lamp=pick(p,[(0,1.),(OUT_,.30),(OUT_+.125,0.)]); fr=drawn(p)
    if dk>0:
        S.sprite(S.leafwall,-200,-520,w=2300,tint=g(.40)); S.sprite(S.cope,-330,60,h=1330,tint=(.34*dk,.215*dk,.22*dk),sat=.55,shadow=.6); S.sprite(S.cope,-330+1330*1960/882*.995,60,h=1330,tint=(.34*dk,.215*dk,.22*dk),sat=.55)
        dot(S,-420,-60,1300,1200,(1.,.50,.16),.10*dk,blend='add'); dot(S,FX+30,FY+60,1250,1500,(.02,.008,.01),.62*dk); S.sprite(S.column,-905,640,h=1500,anchor=(.5,1),tint=g(.55),shadow=.6)
        mw=FH_*1100/1500
        with S.group(keep=True) as m: S.sprite(S.glass,FX,FY,h=FH_)
        with S.group(keep=True) as r:
            S.sprite(S.sq,FX,FY,scale=1,sx=mw/7,sy=FH_/7,tint=(.020*dk,.010*dk,.014*dk)); S.sprite(S.cope,FX+60,FY-10,h=FH_*1.15,tint=g(.17),sat=.5); dot(S,FX,FY,mw*1.9,FH_*1.1,(.012,.006,.01),.35); dot(S,QX,QY+60,760,900,(.75,.52,.34),.10*dk,blend='add')
            out=1-.45*(1-lamp); king_=pick(p,[(0,1.),(GONE,.72),(GONE+.125,.46),(GONE+.25,.24),(GONE+.375,.10),(GONE+.5,0.)])
            if king_<1: old_fool(S,t,dk*out,lamp)
            if king_>0:                                                                # first the glass shows him as he is; then the robe and the crown go out of it, and he is who he was
                with S.group(keep=True) as gr: old_fool(S,t,dk,lamp,True)
                S.layer(gr,opacity=king_)
            if lamp<1: disc(S,(QX,QY),R1,(.004,.002,.004),1-lamp)
            palm(S,t,dk*(1-.12*(1-lamp)),S.elb)
            for x0,x1,o_ in((-330,-190,.075),(-150,-110,.055)): S.mesh(S.sq,np.array([[[FX+x0,FY+520],[FX+x1,FY+520]],[[FX+x0+470,FY-560],[FX+x1+470,FY-560]]]),tint=(.95,.86,.74),opacity=o_*dk)      # the sheen of the glass lies over all that is in it
        S.layer(r,mask=m['tex']); S.sprite(S.frame,FX,FY,h=FH_*1.04,shadow=.6,shadow_off=(-14,18),shadow_blur=30,tint=g(.70),glint=.10*dk)
    if fr>0:                                                                      # the thin gold ring
        fl=1+(1.5*math.exp(-(t-OUT_)*4) if t>=OUT_ else .15); a0=math.degrees(A0); c=(QX,QY); wd=5.; R_=R1*Z; P=S.project(QX,QY)
        S.camera(0,0,0,1)
        if t>=IN_: P=(0.,0.); R_=300.
        ring(S,P,R_,wd,1.6*fl,1.,a0=a0,a1=a0+360*fr); S.camera(X,Y,0,Z)
    if dk>0:
        a=beats(t,KB,soft=.4,seed=3); q=a['pose']; q['tasL']=q['tasR']=4+2*math.sin(p*5); lit=.35*fr+.65*(1-lamp)
        with S.group(keep=True) as gk: kingAt(S,(a['x'],a['y']),HK,q,True,t,.3,face=a['face'],swap=a['swap'],tint=(dk*1.0,dk*.95,dk*.88),rim=.2*dk,parts_fx=dict(eyes=dict(emit=1.))); compass(S,t,dk)
        S.layer(gk)      # his arm lies in front of the robe and gets the same light
        if lit>0:
            with S.group(mask=gk['tex'],blend='add'): dot(S,a['x']+430,QY+30,1000,1150,(1.,.62,.20),.24*lit*dk)      # the light of the ring on him
    v=smooth(prog(t,IN_-.45,IN_)); S.post.update(vig=.62-.20*v,vcol=(.24+.06*v,.13+.07*v,.13+.07*v),bloom=.5-.08*v,sat=1.02)
def disc(S,c,r,col,a):
    n=120; an=np.linspace(0,2*np.pi,n); rim=np.stack([c[0]+np.cos(an)*r,c[1]+np.sin(an)*r],1); S.mesh(S.sq,np.stack([np.tile(np.array(c,float),(n,1)),rim]),tint=col,opacity=a)
def draw(S,t):
    if t<TB: A(S,t)
    elif t<TC: B(S,t)
    else: C(S,t)
