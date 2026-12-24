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
STOP,TURN,RISE=10.25,12.5,13.375   # they have all come; he closes his circle and they turn away; it rises
FA,FB=10.25,12.0                    # the closer shot of the Fool on his tower
CAST=('oni','red_one','cloak_one','rake_dog','mask_lady','tengu_toy','nurikabe','lantern','div','simurgh','persian_wings','elephant_blue','elephant_pink','lord_plain','lord_jaguar','lord_feather','borgia_earth','ethiopian_green','ethiopian_halo','nasca_dancer','paracas_flyer')
def setup(S):
    S.P={n:Puppet(S,f'assets/cut/cast/{n}') for n in CAST}; S.fold=Screenfold(S); S.foldb=Screenfold(S); S.foldb.p=[A+f'back{i}.png' for i in range(5)]; [S.tex(q) for q in S.fold.p+S.foldb.p+[PL+'dome.png']]; S.form=Form(S); S.W=World(S,turned,night,BACK,TURN); [S.tex(A+f'ftower_{n}.png') for n in('front','back')]; S.fool=Puppet(S,'assets/cut/fool/motley'); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.rab=[Puppet(S,f'assets/cut/cast/{n}') for n in ('rabbit','rabbit_horn','rabbit_spear')]; S.st=dict(np.load(PL+'stars.npz')); S.star=S.tex('assets/cut/s13/parts/star.png')
    for f in ('silk.jpg','blue.jpg','stripA.png','stripB.png','stripP.png','stripE.png','rays0.png','rays1.png','rays2.png'): S.tex(PL+f)
# ---------------------------------------------------------------- camera (smooth)
def camera(t):
    if FA<=t<FB: u=smooth(prog(t,FA,FB)); return lerp(-8,8,u),lerp(-66,-74,u),lerp(2.42,2.62,u)
    x=keys(t,[(0,-430),(1.1,-430),(4.6,-372),(8.3,0)]); y=keys(t,[(0,50),(1.0,50),(2.2,80),(4.6,76),(8.3,26),(13.4,26),(17.6,-252),(21.85,-256),(24.0,-860)])
    z=math.exp(keys(t,[(0,math.log(2.)),(.85,math.log(2.)),(2.2,math.log(2.72)),(4.6,math.log(2.62)),(8.3,math.log(1.10)),(13.4,math.log(1.10)),(17.6,math.log(.985)),(21.6,math.log(.972))]))
    return x,y,z
def dusk(t): return smooth(prog(t,13.4,17.6))
def night(t,k=1.): d=dusk(t)*k; return (lerp(1.,.80,d),lerp(1.,.74,d),lerp(1.,.72,d))
# ---------------------------------------------------------------- people
BACK=dict(J=(.80,.775,.705),M=(.845,.775,.655),P=(.80,.735,.585),E=(.79,.70,.53),N=(.70,.60,.47))
def turned(p):
    """(horizontal squash, is the back showing) : three poses, everybody together"""
    k=round((p-TURN)*8); return (1.,False) if k<0 else [(.55,False),(.10,False),(.55,True),(1.,True)][min(k,3)]
INK=lambda name:.57 if name.startswith('ethiopian') else .67 if name in('persian_wings','simurgh','elephant_blue','elephant_pink') else .73 # how blank a back is; the rest is ink that shows through
DEEP=lambda t,z:lerp(1.,{ZA:1.,ZB:.80,ZC:.60}.get(z,.86),dusk(t))
def person(S,name,x,y,h,t,p,flip=False,seed=1,paper='J',u=0.,move=1.,z=0,q=None,f=None,rate=1.,**fx):
    sx,bk=turned(p); P=S.P[name]
    if q is None and not bk: w_=2*math.pi*(min(p,STOP)+seed*.37)*rate; y-=h*.05*abs(math.sin(w_))*move; wad={'root':(4.2*math.sin(w_)*move,0,0)}
    else: wad=None
    if bk: q,_=bow(name,round(u*8)/8); f='down'; flip=not flip
    elif p>=STOP: q=q or stride(name,STOP+seed*.37,rate,.6); f=('shock' if p>=11.75+.125*(seed%3) else 'up' if p>=10.375+.125*(seed%4) else f or look(STOP+seed*.5))
    elif 0: pass
    else: q=q or stride(name,p+seed*.37,rate,move); f=f or look(p+seed*.5)
    if wad: q=add(q,wad)
    if sx<1: q=add(q,{'root':(0,0,0)}); r=q['root']; q['root']=(*r[:3],sx,1.)
    fx={**dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35),**fx}; tn=tuple(DEEP(t,z)*c for c in night(t)); fx['tint']=tuple(a*b for a,b in zip(fx.get('tint',(1,1,1)),tn)); vr=.94+.12*rnd('paper',seed,name)
    if bk: fx.update(flat=INK(name),flatcol=tuple(a*b*vr for a,b in zip(BACK[paper],tn)),sat=.32,rim=.5,shadow=.38+.2*dusk(t))
    return P.draw(x,y,h,t=t,pose=q,face=f,flip=flip,seed=seed,z=z,jitter=0. if TURN<=p<14.8 else .8,**fx)
def single(S,name,x,y,h,t,p,seed,paper='J',u=0.,z=0,rock=5.,**fx):
    """the four other demons of the scroll: one piece each, they hop"""
    sx,bk=turned(p); w=(min(p,STOP)+seed*.31)*2*math.pi*1.; tn=night(t); fx={**dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35,tint=(1.12*tn[0],1.08*tn[1],1.04*tn[2]),sat=1.4,contrast=1.14),**fx}
    if bk: vr=.94+.12*rnd('paper',seed,name); fx.update(flat=INK(name),flatcol=tuple(a*b*vr for a,b in zip(BACK[paper],tn)),sat=.32,rim=.5,shadow=.38+.2*dusk(t))
    U=round(u*8)/8; S.sprite(A+name+'.png',x,y-abs(math.sin(w))*h*.07*(1-U)+h*.10*U,h=h,rot=(rock*math.sin(w)*(1-U)+7*U)*(-1 if bk else 1),anchor=(.5,.97),flip=bk,sx=sx,sy=1-.10*U,z=z,**fx)
def parade(p): return keys(min(p,STOP),[(0,150),(1.4,372),(4.7,880),(10.25,1250)],ease=lambda u:u)
ZA,ZT,ZB,ZC=260,120,60,-160
YA,YB,YC=216,338,486
ROW=[('oni',322,240,0,1.25),('red_one',492,190,0,1.),('lantern',606,150,1,0),('cloak_one',676,242,0,1.1),('*frog',806,190,0,1),('mask_lady',914,232,0,1.1),('*tongue',1066,200,0,1),('*wand',1400,214,0,1),('nurikabe',1635,174,1,.9),('tengu_toy',1850,230,1,1.2),('rake_dog',1985,226,1,1.2),('*spear',2200,236,0,1)]
def wave_u(x,p,t0=14.9): return smooth(prog(p,t0+abs(x)/1000*1.5,t0+1.5+abs(x)/1000*1.5))
def tierA(S,t,p):
    d=parade(p); dy=0; tn=night(t)
    S.W.shore(t,p,YA-14,ZA)
    for i,(n,off,h,fl,rt) in enumerate(ROW):
        x=off-(keys(p,[(0,150),(1.4,372),(2.75,580),(4.25,600),(5.2,925),(10.25,1250)],ease=lambda u:u) if n=='oni' and p<STOP else d)
        if x>1250 or x<-1250: continue
        u=wave_u(x,p); y=YA+6+dy
        if n[0]=='*': single(S,n[1:],x,y,h,t,p,i,u=u,z=ZA)
        elif n=='lantern': k=min(p,STOP); person(S,n,x,y-128+10*math.sin(k*2.2)+110*u,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,q=dict(body=6*math.sin(k*2),hair=10*math.sin(k*2-.8)))
        elif n=='oni' and 2.75<=p<4.25: # he stops, looks round at us, blinks, grins, and walks on
            q=pick(p,[(2.75,dict(head=-5)),(3.0,dict(head=7,robe=2,hand=-12)),(3.75,dict(head=10,robe=3,hand=20,jaw=(5,0,24)))]); f=pick(p,[(2.75,'left'),(3.0,'calm'),(3.375,'blink'),(3.5,'calm'),(3.75,'happy')]); person(S,n,x,y,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,rate=rt,q=q,f=f,move=0.)
        else: person(S,n,x,y,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,rate=rt)
def near_ones(S,t,p):
    """close to the camera, half out of the picture: one with a rake at the bottom, the torn lantern at the top; and two small ones far off in the mist"""
    if .9<p<6.2:
        for i,(n,x0,v,h,y) in enumerate((('spear',120,58,112,128),('wand',330,58,104,134))): single(S,n,x0-v*(p-.9),y,h,t,p,40+i,z=520,rock=4.,flat=.34,flatcol=(.86,.74,.52),shadow=.12,rim=.15)
def nearest(S,t,p):
    x=70-430*(p-1.375)
    if 1.25<=p<4.6: person(S,'rake_dog',x,452,430,t,p,flip=True,seed=50,z=-260,move=1.2,tint=(.80,.74,.70),shadow=.45,shadow_off=(14,18),shadow_blur=26,rim=.2)
    x=60-250*(p-3.5)
    if 3.375<=p<7.: k=p; person(S,'lantern',x,58+12*math.sin(k*2.4),215,t,p,seed=51,z=-160,flip=True,q=dict(body=8*math.sin(k*2.2),hair=12*math.sin(k*2.2-.8)),f=pick(p,[(3.,'left'),(4.0,'calm'),(4.375,'happy')]),tint=(.92,.86,.80),shadow=.45,shadow_off=(10,14),shadow_blur=20)
# ---------------------------------------------------------------- the peoples of the book that folds
FX,FY,FH=-812,-452,236
def foldpage(S,t,p):
    u=prog(p,4.875,7.4)
    if p<4.75: return
    dy=keys(p,[(4.75,-420),(5.125,0,back_out)]); sx,bk=turned(p)
    if p<TURN: S.fold.draw(FX,FY+dy,FH,u,z=520); return
    # every leaf shows its back, like everybody else
    F=S.foldb if bk else S.fold; w=FH*1000/960*(1-.12*.12)
    if sx==1.: F.draw(FX,FY,FH,1.,z=520); return
    for i in range(5):
        c=FX+w*(i+.5); yy=FY+FH*(.5+.02*i); S.sprite(F.p[i],c,yy,h=FH,sx=sx,z=520,shadow=.3)
LORDS=[('lord_jaguar',5.125,(-690,-260),-590,262,1),('lord_feather',5.625,(-440,-260),-392,268,2),('borgia_earth',6.125,(-200,-300),-205,226,3),('lord_plain',6.625,(60,-250),318,262,4),('nasca_dancer',7.125,(330,-250),560,250,5)]
def tierB(S,t,p):
    if p<4.75: return
    dy=keys(t,[(4.75,340),(5.5,0)],ease=smoother); tn=night(t); q=round(clamp((p-TURN)*8/3,0,1)*3)/3; S.sprite(PL+'stripB.png',0,YB-10+dy,anchor=(.5,0),scale=.86,z=ZB,shadow=.4,shadow_off=(0,-6),shadow_blur=14,tint=tn,flat=.62*q,flatcol=tuple(a*b for a,b in zip(BACK['M'],tn)),sat=1-.5*q)
    for n,t0,(x0,y0),x1,h,sd in LORDS:
        if p<t0: continue
        v=prog(p,t0,t0+.25); j=prog(p,t0+.375,t0+1.0); land=p>=t0+1.0; x=lerp(x0,x1,smooth(j)); y=lerp(y0+h*.28,YB+6,j**1.6)-math.sin(math.pi*j)*70; hh=lerp(h*.52,h,smooth(j)); u=wave_u(x1,p)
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
        sx,bk=turned(p); k=min(p,STOP); x=lerp(x0,x1,prog(k,t0,10.125)); tn=tuple(DEEP(t,ZC)*c for c in night(t)); u=round(wave_u(x1,p)*8)/8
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
        x=keys(k,[(7.0,1500),(8.9,120),(10.25,-500)],ease=lambda u:u); y=keys(k,[(7.0,-200),(8.7,-300),(10.25,-190)]); v=low(14.6,17.4); y+=v*470; x-=v*150; u=v
        person(S,'simurgh',x,y-14*math.sin(k*4.4)*(p<STOP),285,t,p,seed=31,paper='P',u=u,z=-60,q=add(flap('simurgh',k,.8),tailwave(k)),f='left')
    for n,t0,X,Y,h,sd,pp,sc in (('ethiopian_green',7.875,470,-46,200,32,'E',.8),('ethiopian_halo',8.25,752,-20,250,33,'E',.7),('persian_wings',7.5,-700,-120,112,34,'P',.9)):
        if p<t0: continue
        g=ease_out(prog(k,t0,t0+1.5),2.4); y=lerp(-760,Y,g); x=X+(1-g)*160; y-=16*math.sin(2*math.pi*k*sc) if p<STOP else 16*math.sin(2*math.pi*STOP*sc)*(1-low(14.4,16.)); v=low(14.4+sd%3*.3,17.3+sd%3*.3); y+=v*{32:400,33:372,34:380}[sd]
        person(S,n,x,y,h,t,p,seed=sd,paper=pp,u=v,z=-40,q=flap(n,k+sd*.2,sc),f=look(k+sd,('fwd','left','fwd','right') if pp=='E' else ('calm','left','calm','right')))
# ---------------------------------------------------------------- the tower and the Fool
TX,TY=0,-20; FH=150; RB=18.625      # RB: the robe slides off by itself
q_=lambda **k:k
PROUD=q_(root=(-2,0,0),torso=-3,head=-9,armL=38,foreL=58,armR=-34,foreR=-74,h_compass=52,crest=10)
PROUD2=q_(root=(3,0,0),torso=3,head=9,armL=34,foreL=62,armR=-38,foreR=-70,h_compass=52,crest=-8)
WIND=q_(root=(5,0,3,1.03,.965),torso=8,head=8,armL=22,foreL=44,armR=8,foreR=-34,h_compass=30,crest=-22,earL=12,earR=-12)
LIFT=q_(root=(-5,0,-3,.985,1.045),torso=-5,head=-13,armL=66,foreL=28,armR=-108,foreR=-52,h_compass=74,crest=24,earL=-14,earR=14)
LIFT2=q_(root=(-3,0,0),torso=-3,head=-9,armL=60,foreL=30,armR=-102,foreR=-50,h_compass=74,crest=14)
SINK=q_(root=(0,0,0),torso=0,head=-6,armL=26,foreL=20,armR=-58,foreR=-40,h_compass=66,crest=-14)
LOOKR=q_(root=(3,0,0),torso=4,head=12,armL=16,foreL=10,armR=-30,foreR=-24,h_compass=70,crest=14)
CALLL=q_(root=(-7,-3,0),torso=-7,head=-9,armL=62,foreLo=34,armR=-18,foreR=-16,h_compass=74,crest=-12)
DROP=q_(root=(0,0,2),torso=2,head=-13,armL=16,foreLo=8,armR=-12,foreR=-10,h_compass=76,crest=-26,earL=10,earR=-10)
GLOW=q_(root=(2,0,0),torso=3,head=10,armL=12,foreL=6,armR=-12,foreR=-10,h_compass=76,crest=4)
ACTS=[(0,PROUD),(10.625,PROUD2),(11.0,WIND),(11.25,LIFT),(11.5,LIFT2),(13.0,SINK),(13.375,LOOKR),(13.875,CALLL),(14.75,DROP),(15.375,GLOW)]
MOOD=[(0,('smug',{})),(4.,('delight',{})),(7.,('smug',{})),(10.25,('smug',dict(eyes='left'))),(10.625,('smug',dict(eyes='right'))),(11.0,('concentrate',{})),(11.25,('power',{})),(12.75,('smug',dict(eyes='closed'))),(13.0,('curious',dict(eyes='left'))),(13.375,('worry',dict(eyes='right'))),(13.875,('worry',dict(eyes='left',mouth='o'))),(14.75,('sad',dict(eyes='down'))),(15.375,('wonder',dict(eyes='right'))),(15.75,('wonder',dict(eyes='up')))]
def fool_at(p):
    """pose, face, swap, groups. He faces screen left; the Compass is in his right hand (screen right)"""
    q=dict(pick(p,ACTS)); f,sw=pick(p,MOOD); sh=('robe','crown','compass') if p<RB else ('crown','compass')
    if 13.875<=p<15.375: sh=sh+('openL',)
    if p<4.7: q=add(q,dict(head=2*math.sin(p*2.6)))
    elif p<10.25: q=add(q,dict(head=5*math.sin(p*2.1),armL=6*math.sin(p*3.1),torso=2*math.sin(p*1.7))) # he receives them, one people after another
    return q,f,sw,sh
def tower(S,t,p):
    tn=night(t,.8); k=292/792; f=dict(w=292,anchor=(393/792,0),z=ZT,tint=(tn[0]*1.08,tn[1]*1.0,tn[2]*.90),shadow=.4,shadow_off=(6,9),shadow_blur=12,rim=.25); y0=TY+18-182*k
    S.sprite(A+'ftower_back.png',TX,y0,**f); turn=p>=16.25; q,face,sw,sh=fool_at(p); hide=(); pf={'h_compass':dict(emit=.25,glint=.4),'crown':dict(glint=.5)}; fo=dict(tint=night(t,.12)); sq=1.
    if turn:                                                    # he notices last. From behind: the hood, no face; he keeps his colours
        b=keys(p,[(16.375,0),(17.375,1)]); q=dict(head=-3-14*b,torso=-4*b,crest=18*b,armL=8+6*b,foreL=4,armR=-9-5*b,foreR=-6,h_compass=72+4*math.sin(min(p,17.5)*1.1)*(1-b)); hide=('eyes','brows','mouth'); pf['head']=dict(flat=.80,flatcol=(.70,.50,.25))
        if p<16.375: q['root']=(0,0,0,.42,1.)
        if p>=RB: q=add(q,dict(armL=4,armR=-4))
    M=S.fool.draw(TX,TY+24,FH,t=t,pose=add(q,dangle(min(p,17.5) if p<RB else p,amp=1. if p<12.5 else .3)),face=face,swap=sw,hide=hide,show=sh,flip=turn,seed=5,z=ZT,shadow=.4,rim=.4,parts_fx=pf,jitter=0 if 12.5<p<13 or 17.5<=p<RB else .6,**fo); S.tip=S.fool.point(M,'h_compass',*TIP)
    v=p-RB; R_='assets/cut/fool/motley/'
    if 0<=v<1.: S.sprite(R_+S.fool.parts['robe']['img'],TX-14*v,TY+24-64+40*v+230*v*v,w=63,rot=-16*v,sy=1-.45*v,z=ZT,tint=night(t,.2),shadow=.3)
    S.sprite(A+'ftower_front.png',TX,y0,**f)
TIP=(3,1168)
# ---------------------------------------------------------------- his circle: the same thin ring of light as always
def ring(S,x,y,r,a=1.,z=0,arc=1.,a0=-90.,w=1.5,emit=1.5):
    if a<=0 or r<2: return
    def fn(c):
        R=skia.Rect.MakeLTRB(-r,-r,r,r); P=lambda col,wd,bl=0: skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,Color4f=skia.Color4f(*col),StrokeCap=skia.Paint.kRound_Cap,**({'ImageFilter':skia.ImageFilters.Blur(bl,bl)} if bl else {})); g=lambda p: c.drawOval(R,p) if arc>=1 else c.drawArc(R,a0,360*arc,False,p)
        g(P((.28,.13,.02,.55*a),w*3.2,w*1.1)); g(P((1.,.72,.20,.55*a),w*5,w*2.4)); g(P((.93,.62,.12,a),w*1.7)); g(P((1.,.93,.62,a),w*.8))
    s=int(2*r+60); S.draw2d(fn,x=x,y=y,w=s,h=s,z=z,emit=emit*a*.5)
RC=(0,16,452)                                                   # the great circle: round all of them
def circle(S,t,p):
    """drawn round the point of the Compass, it grows over everybody's heads and closes round the whole page; when it is closed they turn their backs"""
    if p<11.375 or p>=14.0 or not hasattr(S,'tip'): return
    k=S.cam[3]
    if p<11.75: ring(S,*S.tip,20,1.,ZT,arc=min(1,(p-11.375+.125)/.25),a0=90,w=1.0)
    elif p<FB: u=ease_in(prog(t,11.75,FB),2.2); x,y=S.tip; ring(S,lerp(x,RC[0],u*.4),lerp(y,RC[1],u*.4),lerp(20,300,u),1.,ZT,w=1.1)
    else:
        u=back_out(prog(t,12.0,12.375),1.3); ring(S,RC[0],RC[1],lerp(250,RC[2],u),1-smooth(prog(t,13.0,13.75)),0,w=lerp(1.9,1.4,prog(t,12.5,13.)))
# ---------------------------------------------------------------- the Universal Form (smooth 24; it has its own calm camera)
K0=.272; HY=190.; IN0,IN1=21.95,25.0; MEND=19.6; HX_,HY_=70.4,109.1 # an open place of pure night at the Form's own left side, where the heart is
def near(t): return smoother(prog(t,IN0,IN1+.05))
def form(S,t):
    if t<RISE: return
    main=list(S.cam); u=near(t); M=math.exp(math.log(MEND)*u); q=(1-smoother(prog(u,.35,1)))/M; S.camera(HX_*(1-q),HY_*(1-q),0,M); g=smooth(prog(t,24.45,24.8))
    F=S.form; rise=smoother(prog(t,RISE,17.5)); Y=HY+(1-rise)*780; k=K0; al=1-g
    dm=smoother(prog(t,RISE,17.3)); 
    if g<1:
        S.sprite(PL+'blue.jpg',0,-960,anchor=(.5,0),w=2700,tint=(.52,.61,.80)) if dm>=1 else S.sprite(PL+'dome.png',0,lerp(400,-940,dm),anchor=(.5,0),w=2800,tint=(.52,.61,.80),shadow=.5,shadow_off=(0,-8),shadow_blur=40,shadow_col=(.10,.06,.04)); ga=smooth(prog(t,14.4,17.6)); breath=lambda ph:.5+.5*math.sin(2*math.pi*(t-16.)/4.6-ph)
        for i,(sc,ph) in enumerate(((.86,0.),(1.04,.9),(1.22,1.8))):
            b=breath(ph); S.sprite(PL+f'rays{i}.png',0,Y-60,scale=sc*(.965+.035*b)*lerp(.55,1.,ga),opacity=ga*(.5+.5*b)*.95,bright=1.+.6*b,gild=.5,rot=(1.5 if i%2 else -1.5)*t*.35)
        S.points([(0,Y-80)],2300,(.95,.60,.20,.06*ga*(.6+.4*breath(.4))),blend='add')
        if M<7:
            o=[smoother(prog(t,18.75,20.7)),smoother(prog(t,19.0,20.95)),smoother(prog(t,19.25,21.2))]
            hz=(.20,.27,.36); fx=[dict(shadow=.45,shadow_off=(3,8),shadow_blur=14,bright=1.1,sat=1.1),dict(shadow=.4,shadow_off=(3,8),shadow_blur=14,flat=.04,flatcol=hz,sat=1.08),dict(shadow=.35,shadow_off=(3,8),shadow_blur=16,flat=.17,flatcol=hz,bright=.93)]
            for r in (2,1,0):
                for sd in 'LR': F.fan(sd,r,o[r],0,Y,k,t,dict(fx[r]))
    F.body(0,Y,k,bright=1.06,sat=1.05,shadow=.5*al,shadow_off=(0,10),shadow_blur=24)
    if M>1.02: F.part('breast',0,Y-F.YH*k,k,bright=1.06,sat=1.05,opacity=smooth(prog(M,1.02,1.4)))
    if M<7: F.heads(0,Y,k,lambda r:smoother(prog(t,14.9+(3-r)*.3,16.9+(3-r)*.3)),dict(shadow=.32,shadow_off=(3,4),shadow_blur=8,bright=1.1,sat=1.08))
    dk=smooth(prog(t,16.6,18.2))*(1-smooth(prog(u,.05,.35)))
    if dk>0: S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-105,-135,210,270),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.035,.03,.06,.86),ImageFilter=skia.ImageFilters.Blur(34,34))),key='dark',x=2,y=150,w=520,h=560,opacity=dk) # a quiet dark place in the breast, right behind him
    # the stars inside: the brown strands turn to night, the very stars of the next scene kindle between them
    n=smooth(prog(t,19.7,21.5)); st=smooth(prog(t,19.5,21.3))
    if st>0:
        with S.group(keep=True) as h: F.part('hair',0,Y-F.YH*k,k)
        with S.group(mask=h['tex'] if g<1 else None):
            F.part('hair',0,Y-F.YH*k,k,opacity=n)
            if g>0: S.draw2d(flat_lapis,key='lapis',screen=True,opacity=g)
            stars(S,t,math.exp(math.log(5.)*(u-1)),st)
    S.camera(*main)
def flat_lapis(c): import skia; c.drawColor(skia.Color4f(.063,.122,.361,1.))
def stars(S,t,z,a):
    """what s13 draws on its first frame, seen from further away"""
    d=S.st; xy=d['xy']*z; T=t-25.; tw=(.78+.32*np.sin(T*1.7+d['ph'])*np.sin(T*.63+d['ph']*3))*a; sz=d['sz']*z**.7; m=(np.abs(xy[:,0])<1000)&(np.abs(xy[:,1])<570); xy,tw,sz,ro=xy[m],tw[m],sz[m],d['ro'][m]
    k=S.cam[3]; w=(xy/k)+np.array([S.cam[0],S.cam[1]]); s=1/k # drawn through the Form's camera, so give stage sizes
    S.points(w,sz*2.6*s,np.stack([.9*tw,.62*tw,.22*tw,.16+0*tw],1),blend='add'); S.points(w,sz*.42*s,np.stack([1.5*tw,1.15*tw,.6*tw,a+0*tw],1)); S.points(w,sz*1.9*s,np.stack([1.7*tw,1.32*tw,.70*tw,a+0*tw],1),rot=ro,img=S.star)
def marotte(S,t,p):
    """the only one, with the Fool, who keeps its colours; it looks at the Fool, not at the sky"""
    if p<7.5: return
    k=min(p,STOP); x=keys(k,[(7.5,1000),(10.25,118)],ease=lambda u:u); hop=abs(math.sin((k-7.)*math.pi*1.6)); go=p<STOP
    q=dict(root=(6*math.sin((k-7.)*math.pi*3.2) if go else 0,0,-hop*26 if go else 0),head=(4*math.sin(k*9) if go else pick(p,[(10.25,14),(12.75,-7),(13.5,7),(14.25,16)])),crest=6*math.sin(k*9) if go else 12)
    tn=night(t,.35); S.mar.draw(x,YC+170,470,t=t,pose=q,face=pick(p,[(7.5,'worry'),(10.25,'curious'),(12.75,'shock'),(13.5,'wonder'),(17.0,'sad')]),z=ZC+6,seed=9,flip=False,shadow=.4,rim=.4,tint=tn,jitter=0 if 12.5<p<14.2 else .6)
# ----------------------------------------------------------------
def edge_x(t): return keys(t,[(.12,1090),(1.5,-1120)],ease=lambda u:ease_io(u,1.8))
def dusk_town(S,t):
    """the evening over the town (the last picture of s11, one sheet of paper) lies on a painted scroll; it is rolled away, and the sun was on the scroll all the time"""
    if t>=1.5: return
    e=edge_x(t); S.sprite(PL+'end11.png',-960,0,w=1920,anchor=(0,.5),screen=True,crop=(0,0,clamp((e+960)/1920),1)) if e<960 else S.sprite(PL+'end11.png',0,0,w=1920,screen=True)
    S.draw2d(lambda c:roll(c,27),key='roll',x=e,y=0,w=260,h=1120,screen=True)
def roll(c,r):
    import skia
    P=skia.Paint(AntiAlias=True); P.setShader(skia.GradientShader.MakeLinear([(r,0),(r+70,0)],[skia.Color4f(.05,.03,.03,.42).toColor(),skia.Color4f(.05,.03,.03,0).toColor()])); c.drawRect(skia.Rect.MakeLTRB(r-4,-560,r+70,560),P)
    cs=[(.30,.25,.20),(.66,.61,.52),(.88,.85,.77),(.80,.76,.68),(.50,.45,.38),(.26,.21,.17)]; P=skia.Paint(AntiAlias=True); P.setShader(skia.GradientShader.MakeLinear([(-r,0),(r,0)],[skia.Color4f(*q,1).toColor() for q in cs],[0,.16,.42,.62,.86,1])); c.drawRect(skia.Rect.MakeLTRB(-r,-560,r,560),P)
    P=skia.Paint(AntiAlias=True,Color=skia.Color(90,70,52,90),StrokeWidth=1.2,Style=skia.Paint.kStroke_Style)
    for i,u in enumerate((-.72,-.35,.2,.6)): c.drawLine(r*u,-560,r*u+2*math.sin(i*3),560,P)
def draw(S,t):
    p=step(t); x,y,zm=camera(t); cz=ramp(t,21.8,24.0,0,900,ease_in); S.camera(x,y,cz,zm)
    S.sprite(PL+'silk.jpg',-60,0,w=2900,z=900,tint=(1.10,1.05,.95)); c=smooth(prog(zm,1.4,1.9))
    if c>0 and t<9: S.sprite(PL+'silk.jpg',-380,60,w=1180,z=880,tint=(1.10,1.05,.95),opacity=c)
    if t<17.7: S.W.japan_far(t,p); near_ones(S,t,p)
    sun(S,t)
    if t<17.7: S.W.japan_near(t,p); foldpage(S,t,p); S.W.ethiopia(t,p)
    form(S,t)
    if t>24.2: S.cam=[0.,0.,0.,1.,0.]; S.post.update(bloom=.45,paper=.42+.08*(25-t),vig=.30); return
    tower(S,t,p); tierA(S,t,p); nearest(S,t,p)
    dusk_town(S,t)
    tierB(S,t,p); flyers(S,t,p); tierC(S,t,p); marotte(S,t,p); rabbits(S,t,p); circle(S,t,p)
    d=dusk(t)*(1-smooth(prog(t,21.7,23.4)))
    if d>0: S.sprite(PL+'foot.png',0,540,w=1930,h=None,anchor=(.5,1),screen=True,opacity=.7*d)
    g=smooth(prog(t,.15,1.3)); S.post.update(bloom=.4*g,paper=.5*g,vig=.34*g,sharpen=.12*g,grain=.022*g) # frame 0 is the finished last frame of s11, so its finish is not laid on twice
def sun(S,t):
    f=F_(600); sy=ramp(t,13.0,16.0,0,420,ease_in); S.sprite('assets/plates/s11/sun.png',-430*f,-30+50*f+sy,w=228,z=600)
def F_(z): return 1600/(1600+z)
