"""s12 THE TEN THOUSAND FORMS. 25 s. IN: red sun (0,-60) r 220, dark roofs. OUT: lapis field #101F5C full of small gold stars (first frame of s13)."""
import os,sys,math
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_); sys.path.insert(0,os.path.join(H_,'..','t_world'))
from kit import *
import numpy as np
from moves import stride,flap,bow,look,tailwave,Screenfold
from form import Form,AX
from world import World
import skia
DUR=25.
A='assets/cut/s12/'; PL='assets/plates/s12/'
STOP,TURN,RISE=10.25,12.0,13.375    # they have all come; his circle runs over them, from 12.0 on, and they turn to blank paper; it rises
FA,FB=10.25,11.875                  # the closer shot of the Fool on his tower: he lifts the Compass
GA,GB=13.5,17.5                  # the same shot again: nobody looks at him any more; the blue rises behind him and he does not see it. Then he does: he turns round, looks up, and we draw back with his eyes
EDGE,OVER,UP=15.75,15.875,16.375     # he turns: one narrow pose; from behind, his face over the shoulder; from behind, the head laid back
PULL=16.375
CAST=('oni','red_one','cloak_one','rake_dog','mask_lady','tengu_toy','nurikabe','lantern','div','simurgh','persian_wings','elephant_blue','elephant_pink','lord_plain','lord_jaguar','lord_feather','borgia_earth','ethiopian_green','ethiopian_halo','nasca_dancer','paracas_flyer')
def setup(S):
    v,e='out/scenes/s11.mp4',PL+'end11.png' # the last picture of s11 is always the newest one
    if os.path.getmtime(v)>os.path.getmtime(e): import subprocess; subprocess.run([sys.executable,os.path.join(H_,'last11.py')],check=False)
    S.tail=[q for q in (f'out/handover/s11_tail/{i:02d}.jpg' for i in range(18)) if os.path.exists(q)]; S.tail=S.tail if len(S.tail)==18 and os.path.getmtime(S.tail[0])>os.path.getmtime(v)-900 else []; [S.tex(q) for q in S.tail]
    S.P={n:Puppet(S,A+n+'_rig' if n in('oni','lantern') else f'assets/cut/cast/{n}') for n in CAST}; S.fold=Screenfold(S); S.foldb=Screenfold(S); S.foldb.p=[A+f'back{i}.png' for i in range(5)]; [S.tex(q) for q in S.fold.p+S.foldb.p+[PL+'dome.png']]; S.form=Form(S); S.W=World(S,turned,night,BACK,tturn); [S.tex(A+f'ftower_{n}.png') for n in('front','back')]; S.fool=Puppet(S,'assets/cut/fool/motley'); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.foolb=Puppet(S,A+'fool_back'); S.foolo=Puppet(S,'assets/cut/fool/motley'); [S.foolo.parts[n].update(img='../../s12/fool_back/'+n+'.png') for n in('robe','torso','hips','shinL','shinR')]; S.foolo.parts['robe']['pivot']=[587.,51.]; [S.tex(A+f'fool_back/{n}.png') for n in('robe','torso','hips','shinL','shinR')]; S.rab=[Puppet(S,f'assets/cut/cast/{n}') for n in ('rabbit','rabbit_horn','rabbit_spear')]; S.st=dict(np.load(PL+'stars.npz')); S.star=S.tex('assets/cut/s13/parts/star.png')
    for f in ('silk.jpg','blue.jpg','stripA.png','stripB.png','stripP.png','stripE.png','rays0.png','rays1.png','rays2.png'): S.tex(PL+f)
HA,HB=18.375,20.0                   # the third time close to him: the robe falls, he is a small man in blue and tan
HC,HD=21.625,22.375                 # the fourth time: he steps back, shocked, and his heel goes over the broken edge
close=lambda t: HA<=t<HB or HC<=t<HD
LIFT0=22.375                        # his feet leave the floor: he falls upwards, into the night
def RT(t): return lerp(235,1250,prog(t,FB,13.0)**1.3)                  # radius of his circle while it runs outwards
def tturn(x,y):
    """the pose at which the circle passes this place"""
    d=math.hypot(x,y-16); return max(TURN,math.ceil((FB+(13.0-FB)*clamp((d-235)/1015,0,1)**(1/1.3))*8)/8)
# ---------------------------------------------------------------- camera (smooth)
def camera(t):
    if FA<=t<FB: u=smooth(prog(t,FA,FB)); return lerp(-92,-78,u),lerp(-70,-78,u),lerp(2.95,3.12,u)
    if GA<=t<GB: # close, then up to what he sees, then back, about one fixed point
        z0=keys(t,[(GA,3.05),(15.0,3.12),(16.3,2.95)]); x0=keys(t,[(GA,-62),(15.0,-46),(16.0,0)]); y0=keys(t,[(GA,-66),(14.9,-72),(16.2,-150)]); z=math.exp(lerp(math.log(z0),math.log(.985),smoother(prog(t,PULL,GB)))); w=(1/z-1/.985)/(1/z0-1/.985); return x0*w,lerp(-252,y0,w),z
    if HA<=t<HB: u=smooth(prog(t,HA,HB)); return 0.,lerp(-74,-80,u),lerp(3.15,3.40,u)
    if HC<=t<HD: return 17.,-66.,3.30
    x=keys(t,[(0,-430),(1.1,-430),(3.0,-436),(3.8,-438),(5.0,-366),(8.3,0)]); y=keys(t,[(0,50),(1.0,50),(2.2,80),(3.0,72),(3.8,72),(5.0,76),(8.3,26),(13.4,26),(17.5,-252),(21.95,-256),(24.1,-860)])
    z=math.exp(keys(t,[(0,math.log(2.)),(.85,math.log(2.)),(2.2,math.log(2.72)),(3.0,math.log(3.35)),(3.8,math.log(3.42)),(5.0,math.log(2.45)),(8.3,math.log(1.10)),(13.4,math.log(1.10)),(17.5,math.log(.985)),(21.6,math.log(.972))]))
    return x,y,z
def dusk(t): return smooth(prog(t,13.4,17.6))
def night(t,k=1.): d=dusk(t)*k; return (lerp(1.,.97,d),lerp(1.,.95,d),lerp(1.,.93,d))      # the blank crowd keeps its clean cream
# ---------------------------------------------------------------- people
BACK=dict(J=(.80,.775,.705),M=(.845,.775,.655),P=(.80,.735,.585),E=(.79,.70,.53),N=(.70,.60,.47))
def turned(p,T=TURN):
    """(horizontal squash, is the back showing) : three poses; T is the moment the circle passes"""
    k=round((p-T)*8); return (1.,False) if k<0 else [(.55,False),(.10,False),(.55,True),(1.,True)][min(k,3)]
INK=lambda name:.57 if name.startswith('ethiopian') else .67 if name in('persian_wings','simurgh','elephant_blue','elephant_pink') else .73 # how blank a back is; the rest is ink that shows through
DEEP=lambda t,z:lerp(1.,{ZA:1.,ZB:.97,ZC:.93}.get(z,.86),dusk(t))
def person(S,name,x,y,h,t,p,flip=False,seed=1,paper='J',u=0.,move=1.,z=0,q=None,f=None,rate=1.,**fx):
    T=tturn(x,y-h*.5) if p<16 else TURN; sx,bk=turned(p,T); P=S.P[name]; own=f is not None
    if q is None and not bk: w_=2*math.pi*(min(p,STOP)+seed*.37)*rate; y-=h*.05*abs(math.sin(w_))*move; wad={'root':(4.2*math.sin(w_)*move,0,0)}
    else: wad=None
    if bk: q,_=bow(name,round(u*8)/8); f='down'; flip=not flip
    elif p>=STOP: q=q or stride(name,STOP+seed*.37,rate,.6); f=('shock' if p>=T-.25 else f if own and p>=10.375 else 'up' if p>=10.375+.125*(seed%4) else f or look(STOP+seed*.5))
    elif 0: pass
    else: q=q or stride(name,p+seed*.37,rate,move); f=f or look(p+seed*.5)
    if wad: q=add(q,wad)
    if sx<1: q=add(q,{'root':(0,0,0)}); r=q['root']; q['root']=(*r[:3],sx,1.)
    fx={**dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35),**fx}; tn=tuple(DEEP(t,z)*c for c in night(t)); fx['tint']=tuple(a*b for a,b in zip(fx.get('tint',(1,1,1)),tn)); vr=.94+.12*rnd('paper',seed,name)
    if bk: fx.update(flat=INK(name),flatcol=tuple(a*b*vr for a,b in zip(BACK[paper],tn)),sat=.32,rim=.5,shadow=.38+.2*dusk(t))
    return P.draw(x,y,h,t=t,pose=q,face=f,flip=flip,seed=seed,z=z,jitter=0. if TURN<=p<14.8 else .8,**fx)
def single(S,name,x,y,h,t,p,seed,paper='J',u=0.,z=0,rock=5.,**fx):
    """the four other demons of the scroll: one piece each, they hop"""
    sx,bk=turned(p,tturn(x,y-h*.5) if p<16 else TURN); w=(min(p,STOP)+seed*.31)*2*math.pi*1.; tn=night(t); fx={**dict(edge=.85,shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.3,tint=(1.04*tn[0],.98*tn[1],.90*tn[2]),sat=1.6,contrast=1.34),**fx}
    if bk: vr=.94+.12*rnd('paper',seed,name); fx.update(flat=INK(name),flatcol=tuple(a*b*vr for a,b in zip(BACK[paper],tn)),sat=.32,rim=.5,shadow=.38+.2*dusk(t))
    U=round(u*8)/8; S.sprite(A+name+'.png',x,y-abs(math.sin(w))*h*.07*(1-U)+h*.10*U,h=h,rot=(rock*math.sin(w)*(1-U)+7*U)*(-1 if bk else 1),anchor=(.5,.97),flip=bk,sx=sx,sy=1-.10*U,z=z,**fx)
def parade(p): return keys(min(p,STOP),[(0,150),(1.4,372),(4.7,880),(10.25,1250)],ease=lambda u:u)
ZA,ZT,ZB,ZC=260,120,60,-160
YA,YB,YC=216,338,486
ROW=[('oni',322,240,0,1.25),('red_one',492,190,0,1.),('lantern',606,150,1,0),('cloak_one',676,242,0,1.1),('*frog',806,190,0,1),('mask_lady',1036,252,0,1.1),('*tongue',905,200,0,1),('*wand',1400,214,0,1),('nurikabe',1635,174,1,.9),('tengu_toy',1850,230,1,1.2),('rake_dog',1985,226,1,1.2),('*spear',2200,236,0,1)]
def wave_u(x,p,t0=14.9): return smooth(prog(p,t0+abs(x)/1000*1.5,t0+1.5+abs(x)/1000*1.5))
def tierA(S,t,p):
    d=parade(p); dy=0; tn=night(t)
    S.W.shore(t,p,YA-14,ZA)
    for i,(n,off,h,fl,rt) in enumerate(ROW):
        x=off-(keys(p,[(0,150),(1.4,372),(2.375,690),(4.0,696),(5.0,925),(10.25,1250)],ease=lambda u:u) if n=='oni' and p<STOP else d)
        if x>1250 or x<-1250: continue
        u=wave_u(x,p); y=YA+6+dy+(-14+44*u if n=='mask_lady' else 0)
        if n[0]=='*': single(S,n[1:],x,y,h,t,p,i,u=u,z=ZA)
        elif n=='lantern': k=min(p,STOP); person(S,n,x,y-128+10*math.sin(k*2.2)+110*u,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,q=dict(body=6*math.sin(k*2),hair=10*math.sin(k*2-.8)))
        elif n=='mask_lady' and 10.25<=p<tturn(x,y-h*.5): person(S,n,x,y,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,rate=rt,q=dict(stride(n,STOP+i*.37,rt,.3),head=pick(p,[(10.25,-4),(10.5,6),(10.875,13),(11.25,16)])),f=pick(p,[(10.25,'left'),(10.5,'right'),(11.0,'happy')]))
        elif n=='oni' and 2.375<=p<4.: # he stops, turns his face to us, blinks, and looks straight into our eyes, quite still; then a grin, and he walks on
            q=pick(p,[(2.375,dict(head=-4)),(2.625,dict(head=5,robe=1,hand=-12)),(3.375,dict(head=8,robe=2,hand=20,jaw=(5,0,24)))]); f=pick(p,[(2.375,'left'),(2.5,'blink'),(2.625,'us')]); person(S,n,x,y,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,rate=rt,q=q,f=f,move=0.)
        else: person(S,n,x,y,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,rate=rt)
def far_ones(S,t,p):
    """small and dark, far off on the ridge of the gold cloud: three more of them go by in front of the sun"""
    for i,(n,x0,h) in enumerate((('spear',-262,64),('tongue',-30,74),('wand',54,66))):
        x=x0-74*(min(p,STOP)-1.)
        if p>.5 and x>-610: single(S,n,x,62,h,t,p,40+i,z=590,rock=5.,flat=.80,flatcol=(.27,.13,.10),shadow=0,rim=0)
def nearest(S,t,p):
    """close to the camera, out of focus of nobody: a gaunt one with a rake, then a green one who runs after the others"""
    x=120-560*(p-1.25)
    if 1.125<=p<3.75: person(S,'rake_dog',x,436,262,t,p,flip=True,seed=50,z=-260,move=1.2,rate=1.3,tint=(.80,.74,.70),shadow=.45,shadow_off=(14,18),shadow_blur=26,rim=.2)
    x=190-400*(p-3.75)
    if 3.625<=p<7.: single(S,'spear',x,424,322,t,p,52,z=-200,rock=6.,tint=(.96,.90,.84),shadow=.45,shadow_off=(12,16),shadow_blur=22,rim=.2)
# ---------------------------------------------------------------- the peoples of the book that folds
FX,FY,FH=-812,-452,236
def foldpage(S,t,p):
    u=prog(p,4.875,7.4)
    if p<4.75: return
    dy=keys(p,[(4.75,-420),(5.125,0,back_out)])
    if p<TURN: S.fold.draw(FX,FY+dy,FH,u,z=520); return
    # every leaf shows its back, like everybody else
    w=FH*1000/960*(1-.12*.12)
    if p>=14: S.foldb.draw(FX,FY,FH,1.,z=520); return
    for i in range(5):
        c=FX+w*(i+.5); sx,bk=turned(p,tturn(c,FY+FH*.5)); F=S.foldb if bk else S.fold; yy=FY+FH*(.5+.02*i); S.sprite(F.p[i],c,yy,h=FH,sx=sx,z=520,shadow=.3)
LORDS=[('lord_jaguar',5.125,(-690,-292),-590,262,1),('lord_feather',5.625,(-440,-292),-392,268,2),('borgia_earth',6.125,(-200,-288),-205,226,3),('lord_plain',6.625,(235,-292),318,262,4),('nasca_dancer',7.125,(440,-150),560,250,5)]
def tierB(S,t,p):
    if p<4.75: return
    dy=keys(t,[(4.75,340),(5.5,0)],ease=smoother); tn=night(t); fb=tuple(a*b for a,b in zip(BACK['M'],tn)); W_=S.tex(PL+'stripB.png').size[0]*.86; S.W.wash(p,0,W_,YB+70,lambda q,c,first:S.sprite(PL+'stripB.png',0,YB-10+dy,anchor=(.5,0),scale=.86,z=ZB,tint=tn,flat=.62*q,flatcol=fb,sat=1-.5*q,crop=c,**(dict(shadow=.4,shadow_off=(0,-6),shadow_blur=14) if first else {})))
    for n,t0,(x0,y0),x1,h,sd in LORDS:
        if p<t0: continue
        v=prog(p,t0,t0+.25); j=prog(p,t0+.375,t0+1.0); land=p>=t0+1.0; x=lerp(x0,x1,smooth(j)); y=lerp(y0+h*.28,YB+6,j**1.6)-math.sin(math.pi*j)*70-(1-v)**2*120; hh=lerp(h*.52,h,smooth(j)); u=wave_u(x1,p)
        # out of the page: first flat and thin like the drawing, then it straightens, jumps, lands
        q=None
        if not land: w=dict(borgia_earth=('legL','legR','armL','armR')).get(n,('legL','legR','torso','head')); q={w[0]:18*math.sin(math.pi*j),w[1]:-20*math.sin(math.pi*j)}
        sq=1.
        if land and p<t0+1.125: sq=.84
        if land:
            wk=x1-34*max(0,min(p,STOP)-(t0+1.4))/3.; x=wk
        person(S,n,x,y,hh,t,p,seed=sd,paper='N' if n=='nasca_dancer' else 'M',u=u,z=ZB,q=q,f='up' if j<1 and not land else None,squash=sq,move=.7,flip=n=='nasca_dancer',opacity=1.,shadow=.38 if j>0 or land else .12)
# ---------------------------------------------------------------- the winged, and the near row
def tierC(S,t,p):
    if p<6.5: return
    S.W.persia(t,p,ZC,sink=smooth(prog(p,15.2,17.4))); S.W.meadow(t,p,YC-10,ZC)
    k=min(p,STOP)
    xb=keys(k,[(6.875,-1250),(9.0,-800),(10.25,-742)],ease=lambda u:u); xp=keys(k,[(7.0,-1130),(9.0,-540),(10.25,-448)],ease=lambda u:u)
    person(S,'elephant_blue',xb,YC+10,330,t,p,seed=21,paper='P',u=wave_u(xb,p),z=ZC,rate=1.1)
    person(S,'elephant_pink',xp,YC+10,322,t,p,flip=True,seed=22,paper='P',u=wave_u(xp,p),z=ZC,rate=1.1)
def hop(t,rate=1.6,height=70):
    u=(t*rate)%1; j=math.sin(math.pi*min(1,u/.7)) if u<.7 else 0; l=math.sin(2*math.pi*(t-.125)*rate); g=u>=.7
    return dict(root=(5*j,0,-height*j,1+.05*g,1-.07*g),legL=-20*j,legR=22*j,armR=-10*j,head=-5*j,earL=16*l,earR=-13*l,tail=14*l)
RAB=((0,8.375,1240,196,196,.0),(1,8.75,1300,468,176,.375),(2,9.125,1330,752,204,.16))
def rabbits(S,t,p):
    """the rabbits of our own margins come last, late as usual, and stop like everybody else"""
    for i,t0,x0,x1,h,ph in RAB:
        if p<t0: continue
        k=min(p,STOP); x=lerp(x0,x1,prog(k,t0,10.125)); sx,bk=turned(p,tturn(x,YC-80)); tn=tuple(DEEP(t,ZC)*c for c in night(t)); u=round(wave_u(x1,p)*8)/8
        q=hop(k-10.125+.72/1.6+.02,1.6,64) if k<10.125 else dict(earL=6,earR=-5)
        fx=dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35,tint=tn)
        if bk: q=dict(root=(5*u,0,0,1+.05*u,1-.13*u),head=26*u,earL=-20*u,earR=-26*u,armR=24*u,tail=-8*u); vr=.95+.05*i; fx.update(flat=.72,flatcol=tuple(a*b*vr for a,b in zip((.87,.80,.66),tn)),sat=.32,rim=.5,shadow=.38+.2*dusk(t))
        if sx<1: r=q.get('root',(0,0,0,1,1)); q['root']=(*r[:3],sx*(r[3] if len(r)>3 else 1),r[4] if len(r)>4 else 1)
        f='asleep' if bk else pick(p,[(0,'happy'),(10.125,'calm')])
        S.rab[i].draw(x,YC+14,h,t=t,pose=q,face=f,flip=not bk,seed=60+i,z=ZC-20,jitter=0. if TURN<=p<14.8 else .8,**fx)
def flyers(S,t,p):
    k=min(p,STOP); low=lambda a,b:smooth(prog(p,a,b))
    # simurgh: one long sweep from right to left over everybody, comes to rest at the left
    if p>=7.0:
        x=keys(k,[(7.0,1500),(8.9,120),(10.25,-500)],ease=lambda u:u); y=keys(k,[(7.0,-230),(8.6,-345),(9.3,-335),(10.25,-190)]); v=low(14.6,17.4); y+=v*470; x-=v*150; u=v
        person(S,'simurgh',x,y-14*math.sin(k*4.4)*(p<STOP),285,t,p,seed=31,paper='P',u=u,z=-60,q=add(flap('simurgh',k,.8),tailwave(k)),f='left')
    for n,t0,X,Y,h,sd,pp,sc in (('ethiopian_green',7.875,470,-46,200,32,'E',.8),('ethiopian_halo',8.25,752,-20,250,33,'E',.7),('persian_wings',7.5,-700,-120,112,34,'P',.9)):
        if p<t0: continue
        g=ease_out(prog(k,t0,t0+1.5),2.4); y=lerp(-760,Y,g); x=X+(1-g)*160; y-=16*math.sin(2*math.pi*k*sc) if p<STOP else 16*math.sin(2*math.pi*STOP*sc)*(1-low(14.4,16.)); v=low(14.4+sd%3*.3,17.3+sd%3*.3); y+=v*{32:330,33:285,34:380}[sd]
        person(S,n,x,y,h,t,p,seed=sd,paper=pp,u=v,z=-40,q=flap(n,k+sd*.2,sc),f=look(k+sd,('fwd','left','fwd','right') if pp=='E' else ('calm','left','calm','right')))
# ---------------------------------------------------------------- the tower and the Fool
TX,TY=0,-20; FH=150; RB=18.75      # RB: the robe slides off by itself
q_=lambda **k:k
PROUD=q_(root=(-2,0,0),torso=-4,head=-8,armL=26,foreL=12,armR=-52,foreR=-44,h_compass=60,crest=10)
PROUD2=q_(root=(3,0,0),torso=4,head=10,armL=20,foreL=8,armR=-56,foreR=-40,h_compass=60,crest=-8)
WIND=q_(root=(6,0,3,1.03,.96),torso=9,head=6,armL=44,foreL=42,armR=30,foreR=20,h_compass=30,crest=-22,earL=12,earR=-12)
LIFT=q_(root=(-5,0,-3,.985,1.05),torso=-7,head=-13,armL=14,foreL=8,armR=-106,foreR=4,h_compass=0,crest=24,earL=-14,earR=14)
LIFT2=q_(root=(-3,0,0),torso=-4,head=-10,armL=18,foreL=10,armR=-100,foreR=2,h_compass=0,crest=14)
SINK=q_(root=(0,0,0),torso=0,head=-6,armL=18,foreL=10,armR=-92,foreR=-30,h_compass=56,crest=6)
LOOKL=q_(root=(-3,0,0),torso=-5,head=-13,armL=16,foreL=10,armR=-52,foreR=-34,h_compass=66,crest=-14)
LOOKR=q_(root=(4,0,0),torso=5,head=15,armL=16,foreL=10,armR=-28,foreR=-24,h_compass=70,crest=14)
CALLL=q_(root=(-7,-3,0),torso=-8,head=-10,armL=62,foreLo=34,armR=-18,foreR=-16,h_compass=74,crest=-12)
CALL2=q_(root=(-9,-5,0),torso=-9,head=-13,armL=68,foreLo=24,armR=-20,foreR=-18,h_compass=74,crest=-20)
HOLD=q_(root=(1,0,0),torso=2,head=-3,armL=16,foreL=10,armR=-70,foreR=-32,h_compass=60,crest=10)
TURNL=q_(root=(-3,0,0),torso=-4,head=-14,armL=18,foreL=10,armR=-50,foreR=-30,h_compass=66,crest=0)
BENDL=q_(root=(-1,1,-1,1.01,.99),torso=-17,head=-25,robe=11,armL=30,foreLo=10,armR=-22,foreR=-20,h_compass=66,crest=-14)
BENDL2=q_(root=(-2,2,-1,1.015,.985),torso=-21,head=-29,robe=14,armL=46,foreLo=16,armR=-14,foreR=-16,h_compass=66,crest=-20)
FALTER=q_(root=(-2,-2,1),torso=-1,head=-11,armL=34,foreLo=24,armR=-14,foreR=-10,h_compass=76,crest=-26)
DROP=q_(root=(0,0,3),torso=5,head=-22,armL=11,foreLo=4,armR=-10,foreR=-6,h_compass=76,crest=-36,earL=14,earR=-14)
STARE=q_(root=(-2,0,0),torso=-4,head=-14,armL=16,foreLo=6,armR=-14,foreR=-8,h_compass=74,crest=16)
BARE=q_(root=(3,0,4,1.02,.97),torso=6,head=-17,armL=34,foreLo=-46,armR=-20,foreR=-16,h_compass=70,crest=-18,legL=9,shinL=-10,legR=-9,shinR=10)
SMALL=q_(root=(0,0,6,1.01,.97),torso=3,head=11,armL=30,foreLo=-124,armR=-12,foreR=-8,h_compass=76,crest=-8,legL=7,shinL=-8,legR=-8,shinR=10)
SMALL2=q_(root=(-1,0,5,1.01,.975),torso=0,head=15,armL=30,foreLo=-130,armR=-10,foreR=-6,h_compass=77,crest=-2,legL=7,shinL=-8,legR=-8,shinR=10)
GLOW=q_(root=(2,0,-2),torso=3,head=6,armL=12,foreL=6,armR=-12,foreR=-10,h_compass=76,crest=4)
ACTS=[(0,PROUD),(10.5,PROUD2),(10.875,WIND),(11.125,LIFT),(11.375,LIFT2),(13.0,SINK),(13.5,HOLD),(13.625,TURNL),(13.75,BENDL),(14.0,BENDL2),(14.125,CALLL),(14.375,CALL2),(14.5,FALTER),(14.625,DROP),(15.375,GLOW)]
MOOD=[(0,('smug',{})),(4.,('delight',{})),(7.,('smug',{})),(10.25,('smug',dict(eyes='left'))),(10.5,('smug',dict(eyes='right'))),(10.875,('concentrate',{})),(11.125,('power',{})),(12.625,('smug',dict(eyes='closed'))),(13.5,('smug',dict(eyes='left'))),(13.625,('curious',dict(eyes='left'))),(13.75,('curious',dict(eyes='down'))),(13.875,('worry',dict(eyes='down'))),(14.0,('worry',dict(eyes='left'))),(14.125,('worry',dict(eyes='left',mouth='o'))),(14.5,('worry',dict(eyes='left'))),(14.625,('sad',dict(eyes='down'))),(15.375,('worry',dict(eyes='right',mouth='flat'))),(15.625,('shock',dict(eyes='right')))]
def fool_at(p):
    """pose, face, swap, groups. He faces screen left; the Compass is in his right hand (screen right)"""
    q=dict(pick(p,ACTS)); f,sw=pick(p,MOOD); sh=('robe','crown','compass') if p<RB else ('crown','compass')
    if 13.75<=p<LIFT0: sh=sh+('openL',)                      # from the moment he reaches out to her his left hand stays open
    if p<4.7: q=add(q,dict(head=2*math.sin(p*2.6)))
    elif p<10.25: q=add(q,dict(head=5*math.sin(p*2.1),armL=6*math.sin(p*3.1),torso=2*math.sin(p*1.7))) # he receives them, one people after another
    return q,f,sw,sh
BACKSTEP=[(21.75,dict(root=(4,-3,-3,.99,1.02),torso=6,head=(-6,0,4),armL=52,foreLo=40,armR=-58,foreR=-34,h_compass=64,crest=22,legL=-6,shinL=4,legR=7,shinR=-6)),   # a start
 (21.875,dict(root=(-3,-14,5,1.01,.98),torso=8,head=(-12,0,6),armL=66,foreLo=52,armR=-44,foreR=-40,h_compass=70,crest=10,legL=-20,shinL=6,legR=16,shinR=-20)),              # a step back, towards us
 (22.0,dict(root=(-5,-27,13,1.01,.98),torso=10,head=(-16,0,8),armL=74,foreLo=62,armR=-62,foreR=-50,h_compass=60,crest=-6,legL=-16,shinL=20,legR=20,shinR=-6)),               # another
 (22.125,dict(root=(-13,-43,26),torso=-6,head=(-20,0,10),armL=118,foreLo=30,armR=-104,foreR=-20,h_compass=40,crest=-26,legL=-40,shinL=-16,legR=10,shinR=-2)),                 # the heel is over the edge
 (22.25,dict(root=(-34,-50,25),torso=-12,head=(-10,0,6),armL=150,foreLo=16,armR=-140,foreR=-10,h_compass=30,crest=-34,legL=-62,shinL=-10,legR=-8,shinR=26))]                 # he goes
def behind(S,p):
    """pose, puppet, face, swap of the Fool who has turned to it. He is mirrored, so positive degrees go to the left"""
    back=dict(crown=(0,0,70,1.,1.08),crest=(10,0,50))
    if p<OVER: return dict(root=(2,0,0,.40,1.),torso=2,head=6,armL=16,foreL=8,armR=-20,foreR=-12,h_compass=70),S.foolb,None,{}
    if p<UP: k=p>=16.0; return dict(root=(-3,0,0,1.,1.),torso=-3,head=(31 if k else 15,0,6),armL=22 if k else 14,foreL=12,armR=-34 if k else -24,foreR=-24,h_compass=64,crest=20 if k else 4),S.foolo,'wonder',dict(eyes='up' if k else 'right',mouth='o')
    if p>=21.75: return dict(pick(p,BACKSTEP)),S.foolo,'shock',dict(eyes='right' if p<22.0 else 'down',mouth='o')
    if RB<=p<19.5: # the robe goes: he looks after it over his shoulder, then at himself
        return pick(p,[(RB,dict(legL=-9,shinL=7,legR=10,shinR=-8,root=(3,0,3,1.02,.98),torso=4,head=(-16,0,8),armL=34,foreL=22,armR=-32,foreR=-20,h_compass=68,crest=-20)),(19.125,dict(legL=-9,shinL=7,legR=10,shinR=-8,root=(1,0,4,1.01,.985),torso=2,head=(-24,0,12),armL=14,foreL=26,armR=-13,foreR=-8,h_compass=75,crest=-26))]),S.foolo,'shock',pick(p,[(RB,dict(eyes='down')),(19.125,dict(eyes='down',brows='sad',mouth='wobble'))])
    b=keys(p,[(UP,.6),(16.5,.8),(17.0,1.)]); low=p>=RB
    q=dict(root=(-2*b,0,2*b),torso=-3*b,head=(4,0,8+12*b,1.26,1.10-.10*b),armL=20-9*b,foreL=6,armR=-34+22*b,foreR=-22+15*b,h_compass=66+9*b); c=back['crown']; q['crown']=(-4,0,10+44*b,1.,1.+.06*b); q['crest']=(14*b,0,40*b)
    if low: q=add(q,dict(armL=6,armR=-4,legL=-8,shinL=6,legR=9,shinR=-7))
    return q,S.foolb,None,{}
def heap(S,t,p):
    """the robe falls in on itself: the hem stays where it is, the cloth comes down in folds, spreads, and stays on the floor"""
    v=p-RB; sy,sx=pick(v,[(0,(.99,1.)),(.125,(.86,1.03)),(.25,(.60,1.12)),(.375,(.33,1.30)),(.5,(.17,1.52)),(.625,(.23,1.40)),(.75,(.20,1.46))]); n,m=60,15; w,h=61.,124.7; c=1-sy; tn=night(t,.2)
    S.draw2d(lambda q:q.drawOval(skia.Rect.MakeXYWH(-40,-7,80,14),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.10,.03,.02,.62),ImageFilter=skia.ImageFilters.Blur(4,4))),key='heapsh',x=TX+1,y=TY+24,w=130,h=50,res=3,z=ZT,opacity=c)
    u=np.linspace(0,1,m)-.5; r=np.linspace(0,1,n); f=np.sin(r*2*math.pi*4.5+.6); y=-h*sy*(1-r)+f*5.2*c**1.5; bulge=(1+.30*c*np.cos(r*2*math.pi*4.5)*.6)*(.62*c+(1-c)+.75*c*r**.6); X=TX-2+w*sx*u[None]*bulge[:,None]+(4.*c*np.sin(r*19+1.))[:,None]; Y=TY+27+y[:,None]+(3.4*c*np.sin(u*17+r[:,None]*9)+6.*c*(1-4*u**2)*r[:,None]**2)
    sh=1.02-.50*c*(.5-.5*np.cos(r*2*math.pi*4.5+.5))[:,None]*np.ones(m)+.16*c*np.sin(u*17+r[:,None]*9+1); S.mesh(A+'fool_back/robe.png',np.stack([X,Y],-1),shade=np.clip(sh,.3,1.2),z=ZT,tint=tn)
def tower(S,t,p):
    tn=night(t,.8); k=292/792; f=dict(w=292,anchor=(393/792,0),z=ZT,tint=(tn[0]*1.08,tn[1]*1.0,tn[2]*.90),shadow=.4,shadow_off=(6,9),shadow_blur=12,rim=.25); y0=TY+18-182*k
    S.sprite(A+'ftower_back.png',TX,y0,**f); q,face,sw,sh=fool_at(p); P=S.fool; turn=p>=EDGE; pf={'h_compass':dict(emit=.25,glint=.4),'crown':dict(glint=.5)}; fo=dict(tint=tuple(c*(1.+.10*smooth(prog(t,18.3,18.6))) for c in night(t,.10)))
    if turn:                                                    # he notices last. From here on we see him from behind, as small as we are
        q,P,face,sw=behind(S,p)
    if 'openL' in sh: q.setdefault('foreLo',q.get('foreL',0))
    up=dx=0
    if p>=LIFT0:                                              # he falls upwards, feet first, as he comes into the next scene
        P=S.fool; fo['tint']=(1.12,1.10,1.06); v=p-LIFT0; q=dict(FLOAT); q['root']=(keys(p,[(LIFT0,-78),(22.5,-116),(22.75,-150),(23.0,-168),(23.4,-184)]),0,0); up=keys(p,[(LIFT0,62),(22.5,190),(22.75,352),(23.0,478),(23.25,601),(23.5,644),(23.75,600),(24.0,470)],ease=lambda u:u); dx=keys(p,[(LIFT0,46),(22.5,26),(22.75,4),(23.0,0),(23.25,5),(23.6,14)],ease=lambda u:u); face,sw=pick(p,[(LIFT0,('shock',{})),(22.625,('wonder',{}))])
    if p>=21.75: heap(S,t,p)
    M=P.draw(TX+dx,TY+24-up,FH,t=t,pose=add(q,dangle(min(p,17.5) if p<RB else p,amp=1. if p<12.5 else .3)),face=face,swap=sw,show=sh,flip=turn,seed=5,z=ZT,shadow=.4,rim=.4,parts_fx=pf,jitter=0 if TURN<p<13 or 17.5<=p<HA else .6,**fo); S.tip=P.point(M,'h_compass',*TIP)
    if p>=RB and p<21.75: heap(S,t,p)                          # it lies round his feet; when he steps back he steps over it
    S.sprite(A+'ftower_front.png',TX,y0,**f)
    if 22.125<=p<22.75:                                       # three bits of the edge go down with his heel
        for i,(dx_,dy_,r_,vx) in enumerate(((38,25,3.4,9),(44,23,2.2,20),(33,27,1.8,-6))):
            w=p-22.125+.04*i; S.draw2d(lambda c,r_=r_,i=i:stone(c,r_,i),key=f'stone{i}',x=TX+dx_+vx*w,y=TY+dy_+190*w*w+10*w,w=14,h=14,res=8,z=ZT,rot=200*w*(1 if i%2 else -1),shadow=.3,shadow_off=(1,2),shadow_blur=3)
def stone(c,r,i):
    g=np.random.default_rng(40+i); a=np.sort(g.uniform(0,2*math.pi,7)); P=skia.Path(); P.addPoly([skia.Point(float(r*math.cos(q)*g.uniform(.8,1.15)),float(r*.8*math.sin(q)*g.uniform(.8,1.15))) for q in a],True)
    c.drawPath(P,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.80,.62,.42,1))); c.drawPath(P,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.22,.13,.08,1),Style=skia.Paint.kStroke_Style,StrokeWidth=.45)); [c.drawLine(-r*.4+j*r*.35,-r*.3,-r*.1+j*r*.35,r*.4,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.28,.17,.1,.8),StrokeWidth=.3)) for j in range(3)]
TIP=(3,1168)
# ---------------------------------------------------------------- his circle: the same thin ring of light as always
def ring(S,x,y,r,a=1.,z=0,arc=1.,a0=-90.,w=3.,emit=.10):
    """w: width on the screen in pixels, however near the camera is"""
    if a<=0 or r<2: return
    w=w/(S.cam[3]*F_(z))
    def fn(c):
        O=skia.Rect.MakeLTRB(-r,-r,r,r); P=lambda col,wd,bl=0: skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color4f=skia.Color4f(*col),StrokeCap=skia.Paint.kRound_Cap,**({'ImageFilter':skia.ImageFilters.Blur(bl,bl)} if bl else {})); g=lambda p: c.drawOval(O,p) if arc>=1 else c.drawArc(O,a0,360*arc,False,p)
        g(P((.16,.07,.02,.55*a),w*1.5,w*.55)); g(P((.93,.62,.12,a),w)); g(P((1.,.90,.52,a),w*.42))
    d=int(2*r+60); S.draw2d(fn,x=x,y=y,w=d,h=d,z=z,emit=emit*a)
RC=(0,16)
def circle(S,t,p):
    """drawn round the point of the Compass, it grows, runs outwards over all of them and out of the picture; where it passes they turn to blank paper"""
    if p<11.125 or p>=13.125 or not hasattr(S,'tip'): return
    if p<11.5: ring(S,*S.tip,17,1.,ZT,arc=min(1,(p-11.125+.125)/.375),a0=90,w=3.4)
    elif p<FB: u=ease_in(prog(t,11.5,FB),2.); x,y=S.tip; ring(S,lerp(x,RC[0],u*.4),lerp(y,RC[1],u*.4),lerp(17,200,u),1.,ZT,w=3.8)
    else:
        ring(S,RC[0],RC[1],RT(t),1.,0,w=6.,emit=.35)
# ---------------------------------------------------------------- the Universal Form (smooth 24; it has its own calm camera)
K0=.272; HY=190.; IN0,IN1=22.1,25.0; MEND=19.6; HX_,HY_=70.4,109.1 # an open place of pure night at the Form's own left side, where the heart is
def near(t): return smoother(prog(t,IN0,IN1+.05))
FZ,FY0=2.15,62.
def formcam(S,main,t):
    """it is far away and huge: when we stand close to him it is only twice as large, and when we draw back it comes into the picture whole"""
    w=math.log(main[3]/.985)/math.log(2.95/.985); z=FZ**w; v=(1/z-1)/(1/FZ-1); S.camera(1.27*main[0],FY0*v,0,z)
def form(S,t):
    if t<RISE: return
    main=list(S.cam); u=near(t); M=math.exp(math.log(MEND)*u); q=(1-smoother(prog(u,.35,1)))/M; S.camera(HX_*(1-q),HY_*(1-q),0,M) if not (GA<=t<GB or close(t)) else formcam(S,main,t) if t<GB else S.camera(0 if t<HB else 13,145,0,main[3]/.985); M=max(M,S.cam[3] if close(t) else 0); g=smooth(prog(t,24.45,24.8))
    F=S.form; rise=smoother(prog(t,RISE,17.5)); Y=HY+(1-rise)*780; k=K0; al=1-g
    dm=smoother(prog(t,RISE,17.3)); veil=dict(flat=.90*(1-smooth(prog(t,15.5,17.2))),flatcol=(.085,.145,.29)) # it comes out of the blue, and clears as it rises above him
    if g<1:
        S.sprite(PL+'blue.jpg',0,-960,anchor=(.5,0),w=2700,tint=(.52,.61,.80)) if dm>=1 else S.sprite(PL+'dome.png',0,lerp(400,-940,dm),anchor=(.5,0),w=2800,tint=(.52,.61,.80),shadow=.5,shadow_off=(0,-8),shadow_blur=40,shadow_col=(.10,.06,.04)); ga=smooth(prog(t,14.4,17.6)); breath=lambda ph:.5+.5*math.sin(2*math.pi*(t-16.)/4.6-ph)
        for i,ph in ((1,.9),(0,0.)): b=breath(ph); S.sprite(PL+f'sun{i}.png',0,Y-60,w=2520*(.985+.015*b)*lerp(.55,1.,ga),opacity=ga*(.62+.38*b)*lerp(1.,.62,smooth(prog(t,20.,21.))),bright=1.+.5*b,gild=.45,rot=(1. if i else -1.)*(t-20)*.12)   # long rays in one stroke from the shoulders to the edge
        S.points([(0,Y-80)],2300,(.95,.60,.20,.06*ga*(.6+.4*breath(.4))),blend='add')
        if M<7:
            sh_=dict(shadow=.5,shadow_off=(3,8),shadow_blur=14); F.halo(0,Y,k,t,20.55,.045,.5,dict(sh_,flat=.42,flatcol=(.08,.14,.27),sat=1.1,shadow=.35),((1.5,.72,.42),(1.45,1.12,.45),(1.2,1.2,1.2),(1.0,1.12,.52),(1.4,1.05,.72)))
            F.wheel(0,Y,k,t,20.0,.08,.55,dict(sh_,bright=1.22,sat=1.28,contrast=1.04),dict(bright=1.08))
    F.body(0,Y,k,**veil,bright=1.06,sat=1.05,shadow=.5*al,shadow_off=(0,10),shadow_blur=24)
    if M>1.02: F.part('breast',0,Y-F.YH*k,k,bright=1.06,sat=1.05,opacity=smooth(prog(M,1.02,1.4)))
    if M<7: F.heads(0,Y,k,lambda r:smoother(prog(t,14.2+(3-r)*.22,16.6+(3-r)*.28)),dict(**veil,shadow=.32,shadow_off=(3,4),shadow_blur=8,bright=1.1,sat=1.08))
    dk=smooth(prog(t,16.6,18.2))*(1-smooth(prog(u,.05,.35)))
    if dk>0: S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-96,-120,192,240),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0.045,.032,.055,.70),ImageFilter=skia.ImageFilters.Blur(52,52))),key='dark',x=2,y=150,w=620,h=660,opacity=dk) # a quiet dark place in the breast, right behind him
    # the stars inside: the strands are night from the start, the very stars of the next scene kindle between them
    n=1.; st=.72*smooth(prog(t,15.2,17.2))+.28*smooth(prog(t,19.9,21.6))
    if t>RISE:
        with S.group(keep=True) as h: F.part('hair',0,Y-F.YH*k,k)
        with S.group(mask=h['tex'] if g<1 else None):
            F.part('hair',0,Y-F.YH*k,k,opacity=n)
            if g>0: S.draw2d(flat_lapis,key='lapis',screen=True,opacity=g)
            stars(S,t,math.exp(math.log(5.)*(u-1))*(3.3 if close(t) else 1.),st)
    if M<7: X,Y_=(3622-AX)*k,Y+(3352-F.YH)*k; b=F.P['R0']['box']; F.arm_at('R0',X,Y_,k,-40,True,img='w_R0',p=(b[0]+145/F.K,b[1]+171/F.K),crop=(0,0,1,.545),**veil,bright=1.06,sat=1.05,shadow=.4,shadow_off=(2,5),shadow_blur=10)
    S.camera(*main)
def flat_lapis(c): import skia; c.drawColor(skia.Color4f(.063,.122,.361,1.))
def stars(S,t,z,a):
    """what s13 draws on its first frame, seen from further away"""
    d=S.st; xy=d['xy']*z; T=t-25.; tw=(.78+.32*np.sin(T*1.7+d['ph'])*np.sin(T*.63+d['ph']*3))*a; sz=d['sz']*z**.7; m=(np.abs(xy[:,0])<1000)&(np.abs(xy[:,1])<570); xy,tw,sz,ro=xy[m],tw[m],sz[m],d['ro'][m]
    k=S.cam[3]; w=(xy/k)+np.array([S.cam[0],S.cam[1]]); s=1/k # drawn through the Form's camera, so give stage sizes
    S.points(w,sz*2.6*s,np.stack([.9*tw,.62*tw,.22*tw,.16+0*tw],1),blend='add'); S.points(w,sz*.42*s,np.stack([1.5*tw,1.15*tw,.6*tw,a+0*tw],1)); S.points(w,sz*1.9*s,np.stack([1.7*tw,1.32*tw,.70*tw,a+0*tw],1),rot=ro,img=S.star)
JUMP=22.375
LEAP=[(22.375,118,446,440,-10),(22.5,24,368,346,-20),(22.625,-14,364,318,-14),(22.75,-34,364,304,-8),(23.0,-58,362,290,4),(23.25,-52,356,282,10),(23.5,-34,420,282,5),(23.75,-20,730,300,0)] # time, middle on the screen x y, height in pixels, tilt
def onstage(p,sx,sy,z):
    """the place on the stage, at depth z, that is seen at (sx,sy) at the pose p; and the scale there"""
    x,y,zm=camera(p); f=1600/(1600+z-czoom(p)); k=zm*f/F_(z); return (sx+x*f*zm)/k,(sy+y*f*zm)/k,k
def marotte(S,t,p):
    """the only one, with the Fool, who keeps its colours; it looks at the Fool, not at the sky"""
    if p<7.5: return
    k=min(p,STOP); x=keys(k,[(7.5,1000),(10.25,118)],ease=lambda u:u); hop=abs(math.sin((k-7.)*math.pi*1.6)); go=p<STOP
    q=dict(root=(6*math.sin((k-7.)*math.pi*3.2) if go else 0,0,-hop*26 if go else 0),head=(4*math.sin(k*9) if go else pick(p,[(10.25,14),(12.5,-7),(13.5,7),(14.25,16)])),crest=6*math.sin(k*9) if go else 12)
    tn=night(t,.35)
    if p>=JUMP: # it leaps out of the crowd and follows his path, a third of a second behind him; first near and large, then with him before the night
        sx,sy,hp,r=[keys(p,[(a[0],a[i]) for a in LEAP],ease=lambda u:u) for i in(1,2,3,4)]; X,Y,k=onstage(p,sx,sy+hp*.5,ZT); S.mar.draw(X,Y,hp/k,t=t,pose=dict(root=(r,0,0),head=-r*.5+6*math.sin(p*9),crest=-14,earL=16,earR=-12),face='shock' if p<22.75 else 'wonder',z=ZT,seed=9,shadow=.4,rim=.4,tint=(1.10,1.06,1.02),jitter=.6); return
    if p>=JUMP-.25: q['root']=(4,0,34,1.03,.93); tn=(1.05,1.02,1.) # it crouches
    S.mar.draw(x,YC+170,470,t=t,pose=q,face=pick(p,[(7.5,'worry'),(10.25,'curious'),(12.5,'shock'),(13.5,'wonder'),(17.0,'sad'),(18.75,'wonder'),(21.875,'shock')]),z=ZC+6,seed=9,flip=False,shadow=.4,rim=.4,tint=tn,jitter=0 if 12.25<p<14.2 else .6)
# ----------------------------------------------------------------
def edge_x(t): return keys(t,[(.12,1090),(1.5,-1120)],ease=lambda u:ease_io(u,1.8))
def dusk_town(S,t):
    """the evening over the town (the last picture of s11, one sheet of paper) lies on a painted scroll; it is rolled away, and the sun was on the scroll all the time"""
    if t>=1.5: return
    e=edge_x(t); im=S.tail[min(17,int(t*24+.5))] if S.tail else PL+'end11.png' # s11 goes on living on the sheet: its next 18 frames, then still
    S.sprite(im,-960,0,w=1920,anchor=(0,.5),screen=True,crop=(0,0,clamp((e+960)/1920),1)) if e<960 else S.sprite(im,0,0,w=1920,screen=True)
    S.draw2d(lambda c:roll(c,27),key='roll',x=e,y=0,w=260,h=1120,screen=True)
def roll(c,r):
    import skia
    P=skia.Paint(AntiAlias=True); P.setShader(skia.GradientShader.MakeLinear([(r,0),(r+70,0)],[skia.Color4f(.05,.03,.03,.42).toColor(),skia.Color4f(.05,.03,.03,0).toColor()])); c.drawRect(skia.Rect.MakeLTRB(r-4,-560,r+70,560),P)
    cs=[(.30,.25,.20),(.66,.61,.52),(.88,.85,.77),(.80,.76,.68),(.50,.45,.38),(.26,.21,.17)]; P=skia.Paint(AntiAlias=True); P.setShader(skia.GradientShader.MakeLinear([(-r,0),(r,0)],[skia.Color4f(*q,1).toColor() for q in cs],[0,.16,.42,.62,.86,1])); c.drawRect(skia.Rect.MakeLTRB(-r,-560,r,560),P)
    P=skia.Paint(AntiAlias=True,Color=skia.Color(90,70,52,90),StrokeWidth=1.2,Style=skia.Paint.kStroke_Style)
    for i,u in enumerate((-.72,-.35,.2,.6)): c.drawLine(r*u,-560,r*u+2*math.sin(i*3),560,P)
SILK=(1.03,.95,.80)
def czoom(t): return 0. if t<HD else ramp(t,22.0,24.1,0,900,ease_in)
def draw(S,t):
    p=step(t); x,y,zm=camera(t); cz=czoom(t); S.camera(x,y,cz,zm); S.W._dt=None; S.W.t0,S.W.radius,S.W.centre=FB,RT,RC
    S.sprite(PL+'silk.jpg',-60,0,w=2900,z=900,tint=SILK); c=smooth(prog(zm,1.4,1.9))
    if c>0 and t<9: S.sprite(PL+'silk.jpg',-380,60,w=1180,z=880,tint=SILK,opacity=c)
    if GA<=t<17. or FA<=t<FB: S.sprite(PL+'silk.jpg',-135,-60,w=1520,z=880,tint=SILK)
    if t<17.7: S.W.japan_far(t,p)
    sun(S,t)
    if t<11: far_ones(S,t,p)
    if t<17.7: S.W.japan_near(t,p); foldpage(S,t,p); S.W.ethiopia(t,p)
    form(S,t)
    if t>24.2: S.cam=[0.,0.,0.,1.,0.]; S.post.update(bloom=.45,paper=.42+.08*(25-t),vig=.30); return
    tower(S,t,p); tierA(S,t,p); nearest(S,t,p)
    dusk_town(S,t)
    tierB(S,t,p); flyers(S,t,p); tierC(S,t,p); marotte(S,t,p); rabbits(S,t,p); circle(S,t,p)
    d=dusk(t)*(1-smooth(prog(t,21.8,23.4)))
    if 0 and d>0 and not HA<=t<HB: S.sprite(PL+'foot.png',0,540,w=1930,h=None,anchor=(.5,1),screen=True,opacity=.0*d)
    g=smooth(prog(t,.15,1.3)); S.post.update(bloom=.4*g,paper=.5*g,vig=.34*g,sharpen=.12*g,grain=.022*g) # frame 0 is the finished last frame of s11, so its finish is not laid on twice
def sun(S,t):
    f=F_(600); sy=ramp(t,13.0,16.0,0,420,ease_in); T=tturn(-430*f,-30+50*f); k=clamp((step(t)-T)*8+1,0,3)/3.; tn=night(t) # his circle takes the sun as well: a blank paper disc
    S.sprite('assets/plates/s11/sun.png',-430*f,-30+50*f+sy,w=228,z=600,**(dict(flat=.90*k,flatcol=tuple(a*b for a,b in zip((.80,.765,.67),tn)),sat=1-.9*k,shadow=.30*k,shadow_off=(3,6),shadow_blur=10) if k>0 else {}))
def F_(z): return 1600/(1600+z)
