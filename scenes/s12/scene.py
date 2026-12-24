"""s12 THE TEN THOUSAND FORMS. 25 s. IN: red sun (0,-60) r 220, dark roofs. OUT: lapis field #101F5C full of small gold stars (first frame of s13)."""
import os,sys,math
H_=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H_); sys.path.insert(0,os.path.join(H_,'..','t_world'))
from kit import *
import numpy as np
from moves import stride,flap,bow,look,tailwave,Screenfold
from form import Form,AX
DUR=25.
A='assets/cut/s12/'; PL='assets/plates/s12/'
STOP,TURN,RISE=12.0,12.25,13.375
CAST=('oni','red_one','cloak_one','rake_dog','mask_lady','tengu_toy','nurikabe','lantern','div','simurgh','persian_wings','elephant_blue','elephant_pink','lord_plain','lord_jaguar','lord_feather','borgia_earth','ethiopian_green','ethiopian_halo','nasca_dancer','paracas_flyer')
def setup(S):
    S.P={n:Puppet(S,f'assets/cut/cast/{n}') for n in CAST}; S.fold=Screenfold(S); S.foldb=Screenfold(S); S.foldb.p=[A+f'back{i}.png' for i in range(5)]; [S.tex(q) for q in S.fold.p+S.foldb.p+[PL+'dome.png']]; S.form=Form(S); S.fool=Puppet(S,'assets/cut/fool/motley'); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.rab=[Puppet(S,f'assets/cut/cast/{n}') for n in ('rabbit','rabbit_horn','rabbit_spear')]; S.st=dict(np.load(PL+'stars.npz')); S.star=S.tex('assets/cut/s13/parts/star.png')
    for f in ('silk.jpg','blue.jpg','stripA.png','stripB.png','stripP.png','stripE.png','rays0.png','rays1.png','rays2.png'): S.tex(PL+f)
# ---------------------------------------------------------------- camera (smooth)
def camera(t):
    x=keys(t,[(0,-430),(1.5,-430),(5.4,-250),(7.4,-110),(9.4,-30),(11.9,0)]); y=keys(t,[(0,50),(1.5,50),(5.4,-44),(7.4,-14),(11.9,0),(13.4,0),(18.8,-205),(21.6,-205),(23.9,-820)])
    z=math.exp(keys(t,[(0,math.log(2.)),(1.5,math.log(1.98)),(5.4,math.log(1.34)),(7.4,math.log(1.15)),(11.9,0.),(13.3,0.),(21.6,math.log(.972))]))
    return x,y,z
def dusk(t): return smooth(prog(t,13.4,18.4))
def night(t,k=1.): d=dusk(t)*k; return (lerp(1.,.80,d),lerp(1.,.74,d),lerp(1.,.72,d))
# ---------------------------------------------------------------- people
BACK=dict(J=(.80,.775,.705),M=(.845,.775,.655),P=(.80,.735,.585),E=(.79,.70,.53),N=(.70,.60,.47))
def turned(p):
    """(horizontal squash, is the back showing) : three poses, everybody together"""
    k=round((p-TURN)*8); return (1.,False) if k<0 else [(.55,False),(.10,False),(.55,True),(1.,True)][min(k,3)]
DEEP=lambda t,z:lerp(1.,{ZA:1.,ZB:.80,ZC:.60}.get(z,.86),dusk(t))
def person(S,name,x,y,h,t,p,flip=False,seed=1,paper='J',u=0.,move=1.,z=0,q=None,f=None,rate=1.,**fx):
    sx,bk=turned(p); P=S.P[name]
    if bk: q,_=bow(name,round(u*8)/8); f='down'; flip=not flip
    elif p>=STOP: q=q or stride(name,STOP*1.0+seed*.37,rate); f=f or look(STOP+seed*.5)
    else: q=q or stride(name,p+seed*.37,rate,move); f=f or look(p+seed*.5)
    if sx<1: q=add(q,{'root':(0,0,0)}); r=q['root']; q['root']=(*r[:3],sx,1.)
    fx={**dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35),**fx}; tn=tuple(DEEP(t,z)*c for c in night(t)); fx['tint']=tuple(a*b for a,b in zip(fx.get('tint',(1,1,1)),tn)); vr=.94+.12*rnd('paper',seed,name)
    if bk: fx.update(flat=.84,flatcol=tuple(a*b*vr for a,b in zip(BACK[paper],tn)),sat=.5,rim=.5,shadow=.38+.2*dusk(t))
    return P.draw(x,y,h,t=t,pose=q,face=f,flip=flip,seed=seed,z=z,jitter=0. if p>=STOP and p<15.4 else .8,**fx)
def single(S,name,x,y,h,t,p,seed,paper='J',u=0.,z=0,rock=5.,**fx):
    """the four other demons of the scroll: one piece each, they hop"""
    sx,bk=turned(p); w=(min(p,STOP)+seed*.31)*2*math.pi*1.; tn=night(t); fx={**dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35,tint=(1.12*tn[0],1.08*tn[1],1.04*tn[2]),sat=1.4,contrast=1.14),**fx}
    if bk: vr=.94+.12*rnd('paper',seed,name); fx.update(flat=.84,flatcol=tuple(a*b*vr for a,b in zip(BACK[paper],tn)),sat=.5,rim=.5,shadow=.38+.2*dusk(t))
    U=round(u*8)/8; S.sprite(A+name+'.png',x,y-abs(math.sin(w))*h*.07*(1-U)+h*.10*U,h=h,rot=(rock*math.sin(w)*(1-U)+7*U)*(-1 if bk else 1),anchor=(.5,.97),flip=bk,sx=sx,sy=1-.10*U,z=z,**fx)
def parade(p): return keys(min(p,STOP),[(0,0),(2.6,400),(5.4,700),(9.0,900),(12.0,1010)],ease=lambda u:u)
ZA,ZT,ZB,ZC=260,120,60,-160
YA,YB,YC=216,338,486
ROW=[('oni',70,240,0,1.25),('red_one',240,185,0,1.),('lantern',352,150,1,0),('cloak_one',425,238,0,1.1),('*tongue',585,200,0,1),('*frog',725,178,0,1),('mask_lady',862,226,0,1.1),('*wand',1160,214,0,1),('nurikabe',1395,174,1,.9),('tengu_toy',1610,230,1,1.2),('rake_dog',1745,226,1,1.2),('*spear',1960,236,0,1)]
def wave_u(x,p,t0=15.6): return smooth(prog(p,t0+abs(x)/1000*1.5,t0+1.5+abs(x)/1000*1.5))
def tierA(S,t,p):
    d=parade(p); dy=ramp(t,.1,1.3,150,0,smoother); tn=night(t)
    S.sprite(PL+'stripA.png',-60-d*.10,YA-12+dy,anchor=(.5,0),scale=.92,z=ZA,shadow=.35,shadow_off=(0,-5),shadow_blur=12,tint=(tn[0]*1.08,tn[1]*1.03,tn[2]*.94))
    for i,(n,off,h,fl,rt) in enumerate(ROW):
        x=off-d+(0 if i<11 else 0); 
        if x>1250 or x<-1250: continue
        u=wave_u(x,p); y=YA+6+dy
        if n[0]=='*': single(S,n[1:],x,y,h,t,p,i,u=u,z=ZA)
        elif n=='lantern': k=min(p,STOP); person(S,n,x,y-128+10*math.sin(k*2.2)+110*u,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,q=dict(body=6*math.sin(k*2),hair=10*math.sin(k*2-.8)))
        else: person(S,n,x,y,h,t,p,flip=bool(fl),seed=i,u=u,z=ZA,rate=rt)
# ---------------------------------------------------------------- the peoples of the book that folds
FX,FY,FH=-762,-448,292
def foldpage(S,t,p):
    u=prog(p,4.9,8.2); 
    if p<4.75: return
    dy=keys(p,[(4.75,-420),(5.125,0,back_out)]); sx,bk=turned(p)
    if p<TURN: S.fold.draw(FX,FY+dy,FH,u,z=520); return
    # every leaf shows its back, like everybody else
    F=S.foldb if bk else S.fold; w=FH*1000/960*(1-.12*.12)
    if sx==1.: F.draw(FX,FY,FH,1.,z=520); return
    for i in range(5):
        c=FX+w*(i+.5); yy=FY+FH*(.5+.02*i); S.sprite(F.p[i],c,yy,h=FH,sx=sx,z=520,shadow=.3)
LORDS=[('lord_jaguar',5.75,(-560,-230),-742,262,1),('lord_feather',6.375,(-250,-240),-500,268,2),('borgia_earth',7.0,(-46,-300),-262,226,3),('lord_plain',7.625,(330,-230),330,262,4),('nasca_dancer',8.125,(620,-230),585,250,5)]
def tierB(S,t,p):
    if p<4.9: return
    dy=keys(t,[(4.9,340),(5.75,0)],ease=smoother); tn=night(t); S.sprite(PL+'stripB.png',0,YB-10+dy,anchor=(.5,0),scale=.86,z=ZB,shadow=.4,shadow_off=(0,-6),shadow_blur=14,tint=tn)
    for n,t0,(x0,y0),x1,h,sd in LORDS:
        if p<t0: continue
        v=prog(p,t0,t0+.25); j=prog(p,t0+.375,t0+1.0); land=p>=t0+1.0; x=lerp(x0,x1,smooth(j)); y=lerp(y0+h*.28,YB+6,j**1.6)-math.sin(math.pi*j)*70; hh=lerp(h*.52,h,smooth(j)); u=wave_u(x1,p)
        # out of the page: first flat and thin like the drawing, then it straightens, jumps, lands
        q=None
        if not land: w=dict(borgia_earth=('legL','legR','armL','armR')).get(n,('legL','legR','torso','head')); q={w[0]:18*math.sin(math.pi*j),w[1]:-20*math.sin(math.pi*j)}
        sq=1.
        if land and p<t0+1.125: sq=.84
        if land:
            wk=x1-34*max(0,min(p,STOP)-(t0+1.4))/3.5; x=wk
        person(S,n,x,y,hh,t,p,seed=sd,paper='N' if n=='nasca_dancer' else 'M',u=u,z=ZB,q=q,f='up' if j<1 and not land else None,squash=sq,move=.7,flip=n=='nasca_dancer',opacity=1.,shadow=.38 if j>0 or land else .12)
# ---------------------------------------------------------------- the winged, and the near row
def tierC(S,t,p):
    if p<8.4: return
    tn=night(t); dy=keys(t,[(8.4,330),(9.2,0)],ease=smoother); dy2=keys(t,[(9.5,330),(10.3,0)],ease=smoother)
    S.sprite(PL+'stripE.png',-28,YC-10+dy2,anchor=(0,0),scale=1.04,z=ZC,shadow=.45,shadow_off=(0,-7),shadow_blur=16,tint=tn)
    S.sprite(PL+'stripP.png',44,YC-8+dy,anchor=(1,0),scale=.82,z=ZC,shadow=.45,shadow_off=(0,-7),shadow_blur=16,tint=tn)
    k=min(p,STOP)
    xb=keys(p,[(8.75,-1300),(10.75,-800),(12,-742)],ease=lambda u:u); xp=keys(p,[(9.0,-1180),(10.75,-520),(12,-430)],ease=lambda u:u)
    person(S,'elephant_blue',xb,YC+10,330,t,p,seed=21,paper='P',u=wave_u(xb,p),z=ZC,rate=1.1)
    person(S,'elephant_pink',xp,YC+10,322,t,p,flip=True,seed=22,paper='P',u=wave_u(xp,p),z=ZC,rate=1.1)
def hop(t,rate=1.6,height=70):
    u=(t*rate)%1; j=math.sin(math.pi*min(1,u/.7)) if u<.7 else 0; l=math.sin(2*math.pi*(t-.125)*rate); g=u>=.7
    return dict(root=(5*j,0,-height*j,1+.05*g,1-.07*g),legL=-20*j,legR=22*j,armR=-10*j,head=-5*j,earL=16*l,earR=-13*l,tail=14*l)
RAB=((0,10.0,1240,168,196,.0),(1,10.375,1300,452,176,.375),(2,10.75,1330,752,204,.16))
def rabbits(S,t,p):
    """the rabbits of our own margins come last, late as usual, and stop like everybody else"""
    for i,t0,x0,x1,h,ph in RAB:
        if p<t0: continue
        sx,bk=turned(p); k=min(p,STOP); x=lerp(x0,x1,prog(k,t0,11.75)); tn=tuple(DEEP(t,ZC)*c for c in night(t)); u=round(wave_u(x1,p)*8)/8
        q=hop(k-11.75+.72/1.6+.02,1.6,64) if k<11.75 else dict(earL=6,earR=-5)
        fx=dict(shadow=.38,shadow_off=(4,7),shadow_blur=9,rim=.35,tint=tn)
        if bk: q=dict(root=(5*u,0,0,1+.05*u,1-.13*u),head=26*u,earL=-20*u,earR=-26*u,armR=24*u,tail=-8*u); vr=.95+.05*i; fx.update(flat=.84,flatcol=tuple(a*b*vr for a,b in zip((.87,.80,.66),tn)),sat=.5,rim=.5,shadow=.38+.2*dusk(t))
        if sx<1: r=q.get('root',(0,0,0,1,1)); q['root']=(*r[:3],sx*(r[3] if len(r)>3 else 1),r[4] if len(r)>4 else 1)
        f='asleep' if bk else pick(p,[(0,'happy'),(11.75,'calm'),(12.0,'front_shock')]) if i==0 else pick(p,[(0,'calm'),(12.0,'shock')])
        S.rab[i].draw(x,YC+14,h,t=t,pose=q,face=f,flip=not bk,seed=60+i,z=ZC-20,jitter=0. if STOP<=p<15.4 else .8,**fx)
def flyers(S,t,p):
    k=min(p,STOP); low=lambda a,b:smooth(prog(p,a,b))
    # simurgh: one long sweep from right to left over everybody, comes to rest at the left
    if p>=8.6:
        x=keys(k,[(8.6,1500),(10.6,120),(12.0,-640)],ease=lambda u:u); y=keys(k,[(8.6,-200),(10.4,-300),(12.0,-215)]); v=low(14.6,17.4); y+=v*470; x-=v*150; u=v
        person(S,'simurgh',x,y-14*math.sin(k*4.4)*(p<STOP),285,t,p,seed=31,paper='P',u=u,z=-60,q=add(flap('simurgh',k,.8),tailwave(k)),f='left')
    for n,t0,X,Y,h,sd,pp,sc in (('ethiopian_green',9.6,352,-70,235,32,'E',.8),('ethiopian_halo',10.0,756,-30,262,33,'E',.7),('persian_wings',9.0,-815,-52,112,34,'P',.9)):
        if p<t0: continue
        g=ease_out(prog(k,t0,t0+1.5),2.4); y=lerp(-760,Y,g); x=X+(1-g)*160; y-=16*math.sin(2*math.pi*k*sc) if p<STOP else 16*math.sin(2*math.pi*STOP*sc)*(1-low(14.4,16.)); v=low(14.4+sd%3*.3,17.3+sd%3*.3); y+=v*{32:430,33:392,34:330}[sd]
        person(S,n,x,y,h,t,p,seed=sd,paper=pp,u=v,z=-40,q=flap(n,k+sd*.2,sc),f=look(k+sd,('fwd','left','fwd','right') if pp=='E' else ('calm','left','calm','right')))
# ---------------------------------------------------------------- the tower and the Fool
TX,TY=0,-20
def tower(S,t,p):
    tn=night(t,.8); f=dict(anchor=(.5,0),scale=.215,z=ZT,tint=(tn[0]*1.10,tn[1]*1.0,tn[2]*.88),sat=.55); S.sprite(A+'tower_floor.png',TX,TY-38,**f)
    turn=p>=16.5; fo=dict(tint=night(t,.35))
    back=keys(p,[(16.5,0),(19.0,1)]) if turn else 0
    q=dict(armR=-16,foreR=-14,h_compass=64,armL=10,foreL=6,head=2*math.sin(p*1.3),torso=0,crest=0)
    face=pick(p,[(0,'happy'),(3.,'delight'),(7.,'laugh'),(9.,'delight'),(12.375,'curious'),(13.5,'worry'),(14.5,'wonder')]); hide=(); sw={}
    if p<12.25: q=add(q,dict(armL=30+22*math.sin(p*5),foreL=24*math.sin(p*5-.6),torso=3*math.sin(p*2.5)))
    elif not turn: q.update(crest=pick(p,[(12.25,0),(12.75,-20),(13.25,16),(14.0,-26)]),head=pick(p,[(12.25,0),(13.0,-9),(13.625,9),(14.25,-4),(15.25,-14)]))
    else: q.update(head=-4-13*back,torso=-4*back,crest=16*back,armL=5,foreL=2,armR=-6,foreR=-4,h_compass=60+5*math.sin(p*1.1)*(1-back*.7)); hide=('eyes','brows','mouth'); fo.update(flat=.55*back+.1,flatcol=(.93,.86,.70),sat=.9,tint=(1.05,1.02,.95))
    sh=('robe','crown','compass') if p<18.75 else ('crown','compass') if p<19.75 else ('compass',)
    S.fool.draw(TX+2,TY+24,136,t=t,pose=add(q,dangle(p,amp=1. if p<12.25 else .25)),face=face,hide=hide,show=sh,flip=turn,seed=5,z=ZT,shadow=.35,rim=.4,parts_fx={'h_compass':dict(emit=.25),'robe':dict(flat=0.,sat=1.05),'crown':dict(flat=0.,gild=.5,tint=(1.1,1.05,.95))},jitter=0 if 12.25<p<14 else .6,**fo)
    R_='assets/cut/fool/motley/'
    for pt,t0,x0,y0,w,vx,sp in (('robe',18.75,0,-58,57,-16,-20),('crown',19.75,1,-119,27,40,220)): # first the robe slides off by itself, then the crown; nobody looks
        v=p-t0
        if 0<=v<1.6 and pt=='crown': S.sprite(R_+S.fool.parts[pt]['img'],TX+x0+vx*v,TY+24+y0+max(0,v-.2)**2*300,w=w,rot=14*min(1,v/.125)+sp*max(0,v-.2),z=ZT-5,tint=(1.1,1.05,.95),gild=.6,emit=.3,shadow=.3)
        elif 0<=v<.75: S.sprite(R_+S.fool.parts[pt]['img'],TX+x0+vx*v,TY+24+y0+60*v+90*v*v,w=w,rot=sp*v,sy=1-.35*v,z=ZT,tint=night(t,.3))
    S.sprite(A+'tower_front.png',TX,TY-38,**f)
# ---------------------------------------------------------------- the Universal Form (smooth 24; it has its own calm camera)
K0=.272; HY=190.; IN0,IN1=21.75,25.0; MEND=5.0
def near(t): return smoother(prog(t,IN0,IN1+.05))
def form(S,t):
    if t<RISE: return
    main=list(S.cam); u=near(t); M=math.exp(math.log(MEND)*u); S.camera(0,HY*smoother(prog(u,0,.75)),0,M); g=smooth(prog(t,23.4,24.7))
    F=S.form; rise=smoother(prog(t,RISE,19.0)); Y=HY+(1-rise)*1120; k=K0; al=1-g
    dm=smoother(prog(t,RISE,18.3)); 
    if g<1:
        S.sprite(PL+'blue.jpg',0,-960,anchor=(.5,0),w=2700,tint=(.52,.61,.80)) if dm>=1 else S.sprite(PL+'dome.png',0,lerp(400,-940,dm),anchor=(.5,0),w=2800,tint=(.52,.61,.80),shadow=.5,shadow_off=(0,-8),shadow_blur=40,shadow_col=(.10,.06,.04)); ga=smooth(prog(t,14.6,19.5)); breath=lambda ph:.5+.5*math.sin(2*math.pi*(t-16.)/4.6-ph)
        for i,(sc,ph) in enumerate(((.86,0.),(1.04,.9),(1.22,1.8))):
            b=breath(ph); S.sprite(PL+f'rays{i}.png',0,Y-60,scale=sc*(.965+.035*b)*lerp(.55,1.,ga),opacity=ga*(.5+.5*b)*.95,bright=1.+.6*b,gild=.5,rot=(1.5 if i%2 else -1.5)*t*.35)
        S.points([(0,Y-80)],2300,(.95,.60,.20,.06*ga*(.6+.4*breath(.4))),blend='add')
        if M<3.4:
            o=[smoother(prog(t,16.4,20.6)),smoother(prog(t,17.3,21.3)),smoother(prog(t,18.0,21.9))]
            hz=(.20,.27,.36); fx=[dict(shadow=.45,shadow_off=(3,8),shadow_blur=14,bright=1.1,sat=1.1),dict(shadow=.4,shadow_off=(3,8),shadow_blur=14,flat=.04,flatcol=hz,sat=1.08),dict(shadow=.35,shadow_off=(3,8),shadow_blur=16,flat=.17,flatcol=hz,bright=.93)]
            for r in (2,1,0):
                for sd in 'LR': F.fan(sd,r,o[r],0,Y,k,t,dict(fx[r]))
    F.body(0,Y,k,bright=1.06,sat=1.05,shadow=.5*al,shadow_off=(0,10),shadow_blur=24)
    if M>1.02: F.part('breast',0,Y-F.YH*k,k,bright=1.06,sat=1.05,opacity=smooth(prog(M,1.02,1.4)))
    if M<3.4: F.heads(0,Y,k,lambda r:smoother(prog(t,15.6+(3-r)*.55,18.9+(3-r)*.55)),dict(shadow=.32,shadow_off=(3,4),shadow_blur=8,bright=1.1,sat=1.08))
    # the stars inside: the brown strands turn to night, the very stars of the next scene kindle between them
    n=smooth(prog(t,19.7,21.7)); st=smooth(prog(t,19.4,21.3))
    if st>0:
        with S.group(keep=True) as h: F.part('hair',0,Y-F.YH*k,k)
        with S.group(mask=h['tex'] if g<=0 else None):
            F.part('hair',0,Y-F.YH*k,k,opacity=n)
            if g>0: S.points([(0,HY)],9000,(.063,.122,.361,g))
            if g>0: S.draw2d(flat_lapis,key='lapis',screen=True,opacity=g)
            stars(S,t,M/MEND,st)
    S.camera(*main)
def flat_lapis(c): import skia; c.drawColor(skia.Color4f(.063,.122,.361,1.))
def stars(S,t,z,a):
    """what s13 draws on its first frame, seen from further away"""
    d=S.st; xy=d['xy']*z; T=t-25.; tw=(.78+.32*np.sin(T*1.7+d['ph'])*np.sin(T*.63+d['ph']*3))*a; sz=d['sz']*z**.7; m=(np.abs(xy[:,0])<1000)&(np.abs(xy[:,1])<570); xy,tw,sz,ro=xy[m],tw[m],sz[m],d['ro'][m]
    k=S.cam[3]; oy=HY-0; w=(xy/k)+np.array([0,S.cam[1]]); s=1/k # drawn through the Form's camera, so give stage sizes
    S.points(w,sz*2.6*s,np.stack([.9*tw,.62*tw,.22*tw,.16+0*tw],1),blend='add'); S.points(w,sz*.42*s,np.stack([1.5*tw,1.15*tw,.6*tw,a+0*tw],1)); S.points(w,sz*1.9*s,np.stack([1.7*tw,1.32*tw,.70*tw,a+0*tw],1),rot=ro,img=S.star)
def marotte(S,t,p):
    """the only one, with the Fool, who keeps its colours; it looks at the Fool, not at the sky"""
    if p<8.6: return
    k=min(p,STOP); x=keys(k,[(8.6,1000),(12.0,92)],ease=lambda u:u); hop=abs(math.sin((k-7.)*math.pi*1.6)); go=p<STOP
    q=dict(root=(6*math.sin((k-7.)*math.pi*3.2) if go else 0,0,-hop*26 if go else 0),head=(4*math.sin(k*9) if go else pick(p,[(12,0),(12.75,-7),(13.5,7),(14.25,16)])),crest=6*math.sin(k*9) if go else 12)
    tn=night(t,.35); S.mar.draw(x,YC+170,470,t=t,pose=q,face=pick(p,[(8.6,'worry'),(12.25,'curious'),(13.5,'wonder'),(17.0,'sad')]),z=ZC+6,seed=9,flip=False,shadow=.4,rim=.4,tint=tn,jitter=0 if 12<p<14.2 else .6)
# ----------------------------------------------------------------
def roofs(S,t):
    """what is left of the besieged town: black against the sun, it sinks away"""
    if t>1.7: return
    dy=ramp(t,.15,1.6,0,470,ease_in); S.draw2d(ground_dark,key='gdark',y=dy,screen=True)
    for f,x,h,y in ROOFS: S.sprite(f'assets/cut/s11/{f}.png',x,y+dy,h=h,anchor=(.5,1),screen=True,flat=.93,flatcol=(.11,.035,.045),shadow=0)
ROOFS=(('pcity',-700,330,600),('jtown',560,330,600),('rtower',-330,300,600),('dome',210,270,600),('chapel',-60,215,600),('gatehouse',860,360,640),('towerA',-930,430,640))
def edge_x(t): return keys(t,[(.12,1090),(1.5,-1120)],ease=lambda u:ease_io(u,1.8))
def dusk_town(S,t):
    """the evening sky of the town lies over a painted scroll; it is rolled away, and the sun was on the scroll all the time"""
    if t>=1.5: return
    e=edge_x(t); S.sprite('assets/plates/s11/sky_dusk.png',0,-107,w=2230,screen=True,crop=(0,0,clamp((e+1115)/2230),1))
    if t>.12: S.sprite(PL+'silk.jpg',e,0,w=62,h=None,screen=True,crop=(.2,0,.2+62/2900,1),anchor=(.2+31/2900,.5)) if False else None; S.draw2d(lambda c:roll(c,27),key='roll',x=e,y=0,w=260,h=1120,screen=True)
def ground_dark(c):
    import skia; c.drawRect(skia.Rect.MakeLTRB(-960,440,960,540),skia.Paint(Color4f=skia.Color4f(.05,.02,.025,1)))
def roll(c,r):
    import skia
    P=skia.Paint(AntiAlias=True); P.setShader(skia.GradientShader.MakeLinear([(r,0),(r+70,0)],[skia.Color4f(.05,.03,.03,.42).toColor(),skia.Color4f(.05,.03,.03,0).toColor()])); c.drawRect(skia.Rect.MakeLTRB(r-4,-560,r+70,560),P)
    cs=[(.30,.25,.20),(.66,.61,.52),(.88,.85,.77),(.80,.76,.68),(.50,.45,.38),(.26,.21,.17)]; P=skia.Paint(AntiAlias=True); P.setShader(skia.GradientShader.MakeLinear([(-r,0),(r,0)],[skia.Color4f(*q,1).toColor() for q in cs],[0,.16,.42,.62,.86,1])); c.drawRect(skia.Rect.MakeLTRB(-r,-560,r,560),P)
    P=skia.Paint(AntiAlias=True,Color=skia.Color(90,70,52,90),StrokeWidth=1.2,Style=skia.Paint.kStroke_Style)
    for i,u in enumerate((-.72,-.35,.2,.6)): c.drawLine(r*u,-560,r*u+2*math.sin(i*3),560,P)
def draw(S,t):
    p=step(t); x,y,zm=camera(t); cz=ramp(t,21.7,24.0,0,900,ease_in); S.camera(x,y,cz,zm); early=t<1.5
    S.sprite(PL+'silk.jpg',-60,0,w=2900,z=900,tint=(1.10,1.05,.95))
    if not early: sun(S,t)
    if t<18.6: foldpage(S,t,p)
    form(S,t)
    if t>23.9: S.cam=[0.,0.,0.,1.,0.]; S.post.update(bloom=.45,paper=.42+.08*(25-t),vig=.30); return
    tower(S,t,p); tierA(S,t,p)
    if early: dusk_town(S,t); sun(S,t)
    tierB(S,t,p); marotte(S,t,p); flyers(S,t,p); tierC(S,t,p); rabbits(S,t,p); roofs(S,t)
    d=dusk(t)*(1-smooth(prog(t,21.7,23.4)))
    if d>0: S.sprite(PL+'foot.png',0,540,w=1930,h=None,anchor=(.5,1),screen=True,opacity=.7*d)
    S.post.update(bloom=.4,paper=.5,vig=.34)
def sun(S,t):
    f=F_(600); sy=ramp(t,12.9,16.5,0,330,ease_in); S.sprite('assets/plates/s11/sun.png',-430*f,-30+50*f+sy,w=228,z=600,emit=.10*(1-smooth(prog(t,.3,1.4))))
def F_(z): return 1600/(1600+z)
