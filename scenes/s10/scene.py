"""s10 THE FLOOD, 18 s. One painted page (starry lapis, torn open), one skin road out of the hole.
0-6 the lip: a rabbit, then the snail cavalry. 6-9.2 the musicians. 9.2-13 the quarrel on its long speech scroll; the Marotte hops the other way. 13-18 the hellmouth eats the border; the giant snail."""
import sys,os; sys.path.insert(0,'scenes/s10')
from world import *
DUR=18.0
T2,T3,T4=6.0,9.25,13.0
CAST=('snail','snail_knight','rabbit','rabbit_horn','rabbit_spear','hellmouth','dog','pig','cat','bull','wolf','elephant','cock','sheep','centaur','boar','neck','knight','snailman')
HH=('laundry','sewer','worrier','sulker','whome','stocking','giant','violet','helper','golden','trumpeter','lute')
def setup(S):
    for n in CAST+HH: setattr(S,n,Puppet(S,'assets/cut/cast/'+n))
    S.mar=Puppet(S,'assets/cut/fool/marotte'); S.skyt=S.tex(P+'sky.jpg'); S.sky2=S.tex(P+'sky2.jpg'); S.scroll=S.tex(C+'scroll.png'); S.scrollb=S.tex(C+'scroll_back.png'); S.ivy=names('ivy'); S.vin=plan(S,VP,seed=7,width=300,style='ivy'); S.viv=plan(S,VM,seed=3,width=230,style='ivy')
def sky(S,x=0,y=0,w=2400,img=None,**k): S.sprite(img or S.skyt,x,y,w=w,glint=.55,**k)
def shake(S,t,t0,a,dur=.5):
    if t0<=t<t0+dur: u=(t-t0)/dur; e=a*(1-u)**2; S.shake=(S.shake[0]+e*math.sin(t*61),S.shake[1]+e*math.cos(t*73))
def gust(S,t,c,n,d0,d1,size,spread=(-200,380),life=2.4,seed=0,glint=.6,**k):
    """border leaves blown out of the hole, towards us"""
    p=step(t); rows=[]
    for i in range(n):
        a=((p+rnd('g',seed,i)*life)/life); j=math.floor(a); u=a-j; th=math.radians(lerp(*spread,rnd('h',seed,i,j))); d=lerp(d0,d1,u**1.6); x=c[0]+math.cos(th)*d+30*math.sin(u*9+i); y=c[1]+math.sin(th)*d*.8+190*u*u
        rows.append((S.ivy[int(rnd('q',seed,i,j)*len(S.ivy))],x,y,rnd('r',seed,i,j)*360+u*260*(1 if i%2 else -1),size*(.22+u*1.0),bool(i%2),min(1.,u*7)))
    leaves(S,rows,glint=glint,shadow=.3,**k)
# ------------------------------------------------ 0 - 6: the lip
BOX1=(-1000,120,1300,760); H1=(-110,-790,1000.)
def crawl_k(t,rate): n=math.floor(t*rate); u=(t*rate)%1; return n+(0 if u<.6 else smooth((u-.6)/.4))
def ghosts(S,t,p):
    """dark shapes swelling in the white, before anything arrives"""
    a=keys(t,[(.12,0),(1.2,.62),(1.9,.5),(3.2,.0)])
    if a<=0: return
    g=keys(p,[(0,.12),(1.1,.62,ease_out),(3.2,.95)]); col=(.33,.18,.60)
    F=[(S.snail_knight,-560,240,520,dict(flip=True,seed=31)),(S.hellmouth,470,300,560,dict(seed=32,pose=dm.trot(p))),(S.snail,-90,120,300,dict(flip=True,seed=33)),(S.bull,-250,330,480,dict(seed=34,pose=dm.beast_walk(p))),(S.trumpeter,190,150,470,dict(seed=35)),(S.giant,800,280,620,dict(seed=36))]
    for q,x,y,h,k in F: q.draw(x*(.35+.65*g),-90+(y+90)*g+40,h*g,t=p,flat=.90,flatcol=col,opacity=a*(.55 if abs(x)>400 else .8),sharp=3.2,**k)
def rabbit1(t,p):
    """where the rabbit is: (behind?, x, y, h, pose, face, rot)"""
    pose={}; f='calm'; ear=lambda a,b:dict(earL=a,earR=b)
    if p<2.0:
        y=keys(p,[(.75,640),(.875,470),(1.0,436),(1.25,440),(1.375,400,ease_out),(1.5,392),(1.625,402),(1.75,470,ease_in),(1.875,440)]); 
        pose=ear(-14 if p<1.125 else 10,12 if p<1.25 else -8); f='blink' if abs(p-1.5)<.01 else 'calm'
        if p>=1.75: return False,keys(p,[(1.75,-60),(1.875,-34)]),keys(p,[(1.75,210),(1.875,170)]),330,dict(root=(-8,0,0,.96,1.08),legL=-16,legR=18,**ear(22,-20)),'calm',0
        return True,-96,y,330,pose,f,0
    if p<3.625:
        sq=.86 if p<2.125 else 1.05 if p<2.25 else 1.; f=pick(p,[(2.0,'calm'),(2.625,'front'),(3.0,'front_blink'),(3.125,'front')])
        pose=dict(root=(0,0,0,2-sq,sq),**ear(*pick(p,[(2.0,(-18,16)),(2.125,(8,-7)),(2.25,(0,0)),(3.375,(-10,10)),(3.5,(-15,16))]))); return False,-20,318,330,pose,f,0
    # the lance arrives
    u=p-3.625
    if u<.375: return False,(-20,6,20)[int(u*8+.01)],(236,150,250)[int(u*8+.01)],332,dict(legL=-18,legR=18,armR=-15,root=(6,0,0,.95,1.08),**ear(-24,24)),'front_shock',(4,10,6)[int(u*8+.01)]
    v=u-.375; hp=dm.hop(v+.0,1.9,95); s=v/1.35; return False,lerp(30,1250,s**1.15),lerp(318,640,s),lerp(335,640,s),hp,'shock',4
KN=[dict(t0=2.267,rate=1.5,up=2.5,at=[(-800,640,430,-6),(-540,556,430,-6),(-252,530,430,-5),(-215,338,440,-4),(80,408,545,8),(480,530,700,10),(950,680,840,10)]),
    dict(t0=2.933,rate=1.5,up=2.5,at=[(-900,700,390,-6),(-820,640,390,-6),(-640,545,390,-7),(-470,322,400,-4),(-200,372,470,6),(170,450,580,10),(600,560,740,10)]),
    dict(t0=3.6,rate=1.5,up=2.5,at=[(-700,700,370,-6),(-560,640,370,-6),(-600,530,370,-8),(-640,312,375,-5),(-420,340,430,3),(-60,390,520,8)])]
def knights(t,p):
    """three riders up behind the lip, over it, down to the right, at a snail's charge. returns (behind?,args)"""
    out=[]
    for i,k in enumerate(KN):
        if p<k['t0']: continue
        c=min(crawl_k(p-k['t0'],k['rate']),len(k['at'])-1.001); j=int(c); f=c-j; x,y,h,ro=[lerp(q,w,f) for q,w in zip(k['at'][j],k['at'][j+1])]; out.append((c<k['up'],i,x,y,h,ro,k['rate'],k['t0']))
    return out
def lip(S,t):
    p=step(t); S.hm=None; z=keys(t,[(0,1.06),(1.5,1.02),(2.65,1.62),(3.55,1.68),(4.25,1.0,ease_out),(6.0,.95)]); cx=keys(t,[(0,-60),(1.5,-60),(2.65,-80),(3.55,-90),(4.25,-20,ease_out),(6.0,60)]); cy=keys(t,[(0,-20),(1.5,10),(2.65,130),(3.55,132),(4.25,24,ease_out),(6.0,44)]); S.camera(cx,cy,0,z); shake(S,t,3.625,7); 
    for i in range(4): shake(S,t,4.2+.5*i,3.5)
    sky(S,140,150,2700,bright=.92); wh=1-smooth(prog(t,.15,1.9))
    S.x_ghost=0
    with S.group(keep=True) as g:
        rift(S,H1[0],H1[1]+430,900,white=wh); ghosts(S,t,p)
        r=rabbit1(t,p); kn=knights(t,p); it=[]
        for be,i,x,y,h,ro,rate,t0 in kn[::-1]:
            if be: it.append((S.snail_knight,x,y,h,dict(flip=True,rot=ro,pose=dm.charge(p-t0,rate),face='angry',seed=20+i)))
        if r[0]: it.append((S.rabbit,r[1],r[2],r[3],dict(pose=r[4],face=r[5],seed=3)))
        L=S.project(-110,-330); wave(S,p,it,L,None,0,drop=0,amb=(.80,.74,.94),wash=1.,rim=1.,dark=.10)
    if getattr(S,'cpu',0):
        with S.group(keep=True) as m: S.disc(H1[0],H1[1],H1[2],(1,1,1))
        S.layer(g,mask=m['tex'])
    else: S.hm=tear(S,H1[0],H1[1],H1[2],t,.85,5,g)
    S.sprite(P+'road_lip.png',(BOX1[0]+BOX1[2])/2,(BOX1[1]+BOX1[3])/2,w=BOX1[2]-BOX1[0],tint=(1.,.985,.99)); rm=road_mask(S,'road_lip',BOX1)
    if not getattr(S,'cpu',0): pour(S,S.project(-110,120),760,.42*(1-.0*wh),mask=None)
    it=[]
    for be,i,x,y,h,ro,rate,t0 in kn[::-1]:
        if not be: it.append((S.snail_knight,x,y,h,dict(flip=True,rot=ro,pose=dm.charge(p-t0,rate),face='angry',seed=20+i)))
    rb=(S.rabbit,r[1],r[2],r[3],dict(pose=r[4],face=r[5],rot=r[6],seed=3)); L=S.project(-110,-330)
    if not r[0]: it=it+[rb]
    dusk(S,.42)
    if t>.5: gust(S,t,(-110,-330),11,420,1250,86,(5,175),2.6,3)
    for a in it: wave(S,p,[a],L,rm,.46,hm=S.hm)
    S.post.update(fade=1-smooth(prog(t,0.,.55)),fcol=VIO,vig=.38,vcol=(.22,.16,.36),bloom=.42,paper=.22,sat=1.06)
def lens(S,t):
    """now and then something enormous crosses close to the lens; the cuts hide behind it"""
    p=step(t); S.camera(0,0,0,1); S.shake=(0,0)
    if 5.55<t<6.45: u=prog(t,5.55,6.45); S.sprite('assets/cut/cast/snail_knight/shell.png',lerp(-2700,2700,u),60,w=2750,rot=9*math.sin(p*5)+30*u,bright=.42,tint=(.75,.72,1.1),sharp=2.2,screen=True)
    if 8.95<t<9.57: u=prog(t,8.95,9.57); S.boar.draw(lerp(-4900,4900,u),1930+120*math.sin(p*11),2900,t=p,rot=4*math.sin(p*11),pose=dm.gallop(p,2.2),bright=.50,tint=(.95,.80,1.0),sharp=1.8,seed=77)
    if 12.52<t<13.4: S.sprite('assets/cut/cast/violet/wingR.png',keys(t,[(12.52,3100),(13.0,230),(13.4,-2900)],lambda u:u),-40,w=3700,rot=-24+26*prog(t,12.52,13.4)+4*math.sin(p*9),bright=.44,tint=(.85,.78,1.05),sharp=2.0,screen=True)
POUR='uniform vec2 c; uniform float r; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.)-c; q.y*=q.y>0.?.9:1.; float d=length(q)/r; float a=atan(q.x,q.y); float n=vnoise(vec2(a*7.,T*.35))*.5+vnoise(vec2(a*19.,T*.6+3.))*.5; vec3 k=mix(vec3(.72,.55,1.),vec3(.55,.85,1.),smoothstep(.4,.7,n)); return vec4(k*exp(-d*2.1)*(.62+.75*smoothstep(.35,.8,n)),1.); }'
def pour(S,c,r,k,mask=None):
    """light spilling down the page in slow shafts"""
    if getattr(S,'cpu',0): return
    with S.group(mask=mask,opacity=k,blend='screen'): S.shader(POUR,dict(c=(c[0],c[1]),r=r),res=.5)
# ------------------------------------------------ 6 - 9.25: the musicians
BOX2=(-1200,60,1200,640); BLAST=7.95
def ground2(x): return 352+.088*x+8*math.sin(x*.004)
def band(S,t):
    p=step(t); S.hm=None; cx=keys(t,[(6,-60),(9.25,110)],lambda u:u); S.camera(cx,0,0,1.02); shake(S,t,BLAST,8,.7); sky(S,120,0,2400,img=S.sky2,bright=.80,z=260)
    rift_corner(S,t,-1010,-560,560,.8)
    # gold stars that hang ahead of the trumpet, then fall off the page
    stars2(S,t,p); 
    S.sprite(P+'road_side.png',0,350,w=2400); rm=road_mask(S,'road_side',BOX2); pour(S,S.project(-1010,-420),1500,.34)
    stop=min(p,7.375); x0=lerp(-330,95,prog(stop,6.0,7.375)); st=p>=7.375; L=(-1080,-560)
    play=lambda n,**k: (dm.play(p,n,2.) if st else add(dm.beast_walk(p,2.0,.9),{a:v for a,v in dm.play(p,n,2.).items() if a in('armR','drum','horn','armL','bellR')}))
    bx=dict(root=(0,0,0)); f='calm'
    if st: bx=keys(p,[(7.375,dict(root=(0,0,0),head=0,armR=0)),(7.625,dict(root=(-6,-4,0,.97,1.03),head=-10,armR=-8),ease_out),(7.875,dict(root=(-9,-6,0,.95,1.05),head=-10,armR=-8)),(7.95,dict(root=(8,16,0,1.05,.97),head=6,armR=4)),(8.75,dict(root=(6,12,0,1.03,.98),head=5,armR=4)),(8.875,dict(root=(0,0,0),head=0,armR=0))]); f=pick(p,[(7.375,'calm'),(7.5,'blink'),(7.95,'shock'),(8.875,'us')])
    hs=1.+(.16*(1 if p<8.8 else 0)*(1+.35*math.sin(p*40)) if p>=BLAST-.08 else 0); 
    bull=add(dm.beast_walk(p,2.,.9) if not st else {},bx); bull['horn']=(0,0,0,1+(hs-1)*.8,hs+(hs-1)*1.2)
    row=[('rabbit_horn',-1190,330),('sheep',-1010,392),('cat',-800,432),('pig',-585,398),('dog',-372,456)]; it=[]
    for i,(n,dx,h) in enumerate(row):
        q=play(n); lag=(p-7.375-.125*(5-i)) ; X=x0+dx*.93+(26*math.exp(-max(0,lag)*3) if lag>0 else 0); fc='calm'
        if p>=BLAST+.05: q=add(q,dict(root=(-7*math.exp(-(p-BLAST)*2),0,0),earL=-20,earR=18)); fc=pick(p,[(0,'shock'),(8.625,'blink' if i%2 else 'happy'),(8.75,'happy')])
        elif st: fc='us' if n=='cat' and p>7.6 else 'calm'
        it.append((getattr(S,n),X,ground2(X)+(8 if i%2 else -14),h,dict(pose=q,face=fc,seed=40+i)))
    X=x0; it.append((S.bull,X,ground2(X)+26,640,dict(pose=bull,face=f,seed=46)))
    dusk(S,.38); wave(S,p,it,L,rm,.44,shk=.8,hm=S.hm,amb=(1.10,1.07,1.05))
    stars2(S,t,p,front=True); gust(S,t,(-1010,-560),7,560,2300,80,(8,62),3.0,5)
    # leaves of the border near the lens
    fore2(S,t,p)
    S.post.update(vig=.42,vcol=(.24,.20,.40),bloom=.40,paper=.28,sat=1.06)
def rift_corner(S,t,x,y,r,k):
    with S.group(keep=True) as g: rift(S,x,y,r*1.15)
    if getattr(S,'cpu',0): S.disc(x,y,r,(.85,.8,1.))
    else: S.hm=tear(S,x,y,r,t,.9,11,g)
ST=[(rnd('sx',i),rnd('sy',i),rnd('ss',i),rnd('sr',i)) for i in range(60)]
def _spots():
    o=[]
    for i,(a,b,c,d) in enumerate(ST):
        x=260+780*a; y=-440+520*b
        if ((x-470)/530)**2+((y+185)/300)**2<.93 and all((x-u)**2+(y-v)**2>112**2 for u,v,_,_ in o): o.append((x,y,.52+.3*c,d*60-30))
    return o
SPOT=_spots()
def stars2(S,t,p,front=False):
    mouth=(430,-60)
    for i,(x,y,s,r) in enumerate(SPOT):
        d=math.hypot(x-mouth[0],y-mouth[1]); th=BLAST+.05+d/1500.; 
        if p<th:
            if not front: star(S,i,x,y,s,r+(5*math.sin(p*50+i) if p>BLAST-.05 else 0),glint=.6)
            continue
        if not front: star(S,i,x,y,s*.96,r,flat=1.,flatcol=(.05,.10,.24),opacity=.55)     # the place where it had been painted
        else:
            u=p-th; g=ground2(x)-8+((i*37)%5)*9; v0=-260-200*rnd('v',i); vx=140+260*rnd('w',i); Y=y+v0*u+1500*u*u; 
            tl=(-v0+math.sqrt(v0*v0+4*1500*(g-y)))/(2*1500); X=x+vx*min(u,tl)
            if u>tl: w=u-tl; b=abs(math.sin(w*9))*math.exp(-w*5)*70; Y=g-b; X+=60*min(w,.5); ro=r+tl*400; sq=.45 if b<8 else .9
            else: ro=r+u*400; sq=1.
            S.sprite(C+f'star{i%14:02d}.png',X,Y,scale=s*1.12,rot=ro if sq>.9 else ro%30,sy=sq,glint=.9,shadow=.35,shadow_off=(3,7))
def fore2(S,t,p):
    for x,y,h,r,f in((-820,560,330,16,False),(560,640,300,-12,True)): S.sprite('assets/cut/page/sprig_ivy_a.png',x,y,h=h,rot=r+2*math.sin(p*2+x),flip=f,anchor=(.5,.8),z=-420,bright=.46,tint=(.8,.75,1.1),sharp=1.5)
# ------------------------------------------------ 9.25 - 13: the quarrel
BOX3=(-760,60,1300,760); H3=(-470,-190,300.)
RIB=[(-470,-170),(-350,-330),(-120,-410),(150,-370),(340,-250),(520,-150),(800,-150),(1250,-330)]
def quarrel(S,t):
    p=step(t); S.hm=None; z=keys(t,[(9.25,1.12),(10.9,1.0),(12.9,1.34)]); S.camera(keys(t,[(9.25,-80),(10.9,0),(12.9,-200)]),keys(t,[(9.25,-45),(10.9,0),(12.9,125)]),0,z); sky(S,0,0,2300,bright=.86)
    with S.group(keep=True) as g: rift(S,H3[0],H3[1],H3[2]*1.2)
    if getattr(S,'cpu',0): S.disc(*H3,(.85,.8,1.))
    else: S.hm=tear(S,*H3,t,.9,5,g)
    pour(S,S.project(H3[0],H3[1]),900,.40)
    # margin and frame
    margin(S,452,p,1.); S.sprite(C+'bar.png',-60,452,h=74,anchor=(.5,.5),shadow=.45,shadow_off=(4,12))
    S.sprite(P+'road_wide.png',(BOX3[0]+BOX3[2])/2,(BOX3[1]+BOX3[3])/2,w=BOX3[2]-BOX3[0]); rm=road_mask(S,'road_wide',BOX3); L=S.project(H3[0],H3[1])
    parade3(S,t,p,rm,L); scroll3(S,t,p,L)
    q=np.array(S.project(H3[0],H3[1])); S.points([q],[[430,430]],(1.02,.97,1.10,.92),screen=True); S.points([q],[[900,900]],(.50,.40,.62,.30),blend='add',screen=True)
    gust(S,t,(H3[0],H3[1]),16,250,1500,64,(-50,150),3.2,8)
    marotte3(S,t,p,L)
    if p<10.9: near3(S,t,p)
    S.post.update(vig=.40,vcol=(.24,.20,.40),bloom=.42,paper=.28,sat=1.06)
def near3(S,t,p):
    x=lerp(560,1560,prog(p,9.25,10.75)); S.elephant.draw(x,1010,1240,t=p,pose=dm.beast_walk(p,1.5),flip=False,bright=.46,tint=(.80,.76,1.12),sharp=.9,seed=71)
MID=[(-430,112,46),(-350,143,66),(-230,160,86),(-60,186,112),(180,212,150),(440,258,196),(700,340,262),(930,470,350),(1180,640,460)]
def onroad(u):
    x=clamp(u)*(len(MID)-1.001); i=int(x); f=x-i; return tuple(lerp(a,b,f) for a,b in zip(MID[i],MID[i+1]))
def parade3(S,t,p,rm,L):
    who=['bull','snail_knight','cock','wolf','rabbit_spear','boar','neck','pig','centaur','dog','snail','cat','sheep','rabbit','sheep']; it=[]
    for i,n in enumerate(who):
        u=.92-i*.125+(p-9.25)*.060
        if u<=0 or u>=1: continue
        x,y,h=onroad(u); fl=n in('snail_knight','neck','snail'); k=.78 if n in('snail','snail_knight','cock','boar') else 1.
        ps=dm.charge(p+i,1.) if n=='snail_knight' else dm.snail_crawl(p+i) if n=='snail' else dm.gallop(p+i*.3) if n in('centaur','boar') else dm.beast_walk(p+i*.21,1.7)
        it.append((getattr(S,n),x,y,h*k,dict(pose=ps,flip=fl,seed=60+i,face='happy' if i%3==0 else None)))
    wave(S,p,it[::-1],L,rm,.42,shk=.7,rw=4,hm=S.hm)
def ribpt(u,t):
    q=bez(RIB,u); a=.35+u; return q+np.array([14*math.sin(u*9-t*2.4),24*a*math.sin(u*11-t*3.1)])
PAIRS=[(('whome',0),('helper',0)),(('sulker',1),('golden',0)),(('stocking',0),('violet',1)),(('laundry',0),('trumpeter',0)),(('sewer',1),('lute',0)),(('worrier',1),('helper',0))]
FACE={'whome':('who','innocent'),'sulker':('shock','sulk'),'stocking':('shock','effort'),'laundry':('shock','worry'),'sewer':('shock','worry'),'worrier':('shock','worry'),'helper':('wonder','sad'),'golden':('sing','smile'),'violet':('sing','sad'),'trumpeter':(None,None),'lute':('sing','blink')}
def quarrellers(p,t):
    out=[]
    for i,pr in enumerate(PAIRS):
        for side,(nm,fl) in enumerate(pr):
            u=.83-i*.195+(p-9.25)*.125+(.032 if side==0 else -.036)
            if u<.03 or u>.985: continue
            q=ribpt(u,p); d=ribpt(min(1,u+.01),p)-ribpt(max(0,u-.01),p); d/=max(1e-6,np.hypot(*d)); nn=np.array([-d[1],d[0]]); h=52+470*u**1.35; c=q-nn*(.24 if side==0 else -.20)*h
            ts=9.7+i*.62+side*.9; ro=11*math.sin(p*1.9+i*2.1+side)+math.degrees(math.atan2(d[1],d[0]))*.45+(360*smooth(prog(p,ts,ts+1.1))*(1 if side==0 else -1) if i in(1,2,3,4) and (i+side)%2 else 0); r=math.radians(ro); hh_=h*.48
            ps,talk=hh.argue(p+i*.37,side,.75,i,1.25); f=.42 if nm in('whome','worrier','sewer','helper') else 1.; ps={a:(v*f if not isinstance(v,tuple) else v) for a,v in ps.items()}; k=1. if nm in('golden','violet','trumpeter','lute') else .6
            ps=add(ps,dict(wingL=13*math.sin(p*13+i)*k,wingR=-13*math.sin(p*13+i)*k,legL=9*math.sin(p*9+i),legR=-8*math.sin(p*8+i),tail=14*math.sin(p*6+i)))
            out.append((getattr(S_[0],nm),float(c[0]-hh_*math.sin(r)),float(c[1]+hh_*math.cos(r)),h*(.94 if side else 1.),dict(pose=ps,rot=ro,face=FACE[nm][0 if talk else 1],flip=bool(fl),seed=90+i*2+side)))
    return out[::-1]
S_=[None]
def scroll3(S,t,p,L):
    n=130; hd=keys(p,[(9.25,.46),(10.6,1.0,lambda u:u)]); us=np.linspace(0,hd,n); Pt=np.array([ribpt(u,p) for u in us]); T_=np.gradient(Pt,axis=0); T_/=np.maximum(np.hypot(*T_.T),1e-6)[:,None]; N=np.stack([-T_[:,1],T_[:,0]],1); s=np.r_[0,np.cumsum(np.hypot(*np.diff(Pt,axis=0).T))]
    w=8+76*us**1.35; tw=np.cos(us*13-p*1.6)*.5+.62; tw=np.clip(tw,.12,1.); off=(p-9.25)*170; tex=S.scroll; W_=13210.; sc=196./np.maximum(2*w,1); U=np.cumsum(np.r_[0,np.diff(s)]*sc)/W_; U=U-off*2.2/W_+.30
    g=np.stack([Pt-N*(w*tw)[:,None],Pt,Pt+N*(w*tw)[:,None]],1); uv=np.stack([np.repeat(U[:,None],3,1),np.repeat(np.array([[.01,.5,.99]]),n,0)],-1); sh=.62+.46*np.repeat(tw[:,None],3,1)
    with S.group(keep=True) as k: S.mesh(tex,g,shade=sh,uv=uv)
    if not getattr(S,'cpu',0): k['tex'].build_mipmaps()
    dropsh(S,k,(16,34),.36,S.hm)
    S_[0]=S; Q=quarrellers(p,t); lit(S,k,L,rw=4,rim=.5,dark=.10)
    with S.group(keep=True) as gs:
        for q,x,y,h,kw in Q: q.draw(x,y,h,t=p,**kw)
    if not getattr(S,'cpu',0): gs['tex'].build_mipmaps()
    dropsh(S,gs,(14,30),.40,S.hm,2.0)
    for i in range(0,len(Q),4): wave(S,p,Q[i:i+4],L,None,0,rw=5,drop=0)
def marotte3(S,t,p,L):
    if p<10.75 or p>13: return
    a=p-10.75; hopn=a*2.0; G=508; f=hopn%1; j=math.sin(math.pi*min(1,f/.75)) if f<.75 else 0; k=math.floor(hopn)+smooth(min(1,f/.75)); x=520-k*245; y=G-j*96; sq=.90 if f>=.75 else 1.04
    face=pick(p,[(0,'worry'),(11.75,'sad'),(12.25,'worry')]); wave(S,p,[(S.mar,x,y,345,dict(rot=-8+14*(f-.4)*(1 if f<.75 else 0),face=face,squash=sq,pose=dict(crest=-16*j+8,earL=18*j-6,earR=-18*j+6,thread=16*math.sin(p*7)),seed=8,flip=False))],L,None,0,rw=4,amb=(1.08,1.02,.98)); return x
# ------------------------------------------------ 13 - 18: the border is eaten; the giant snail
VP=[(1500,-300),(1200,-190),(900,-60),(560,-20),(200,-70),(-150,0),(-480,-40)]; VM=[(-1350,150),(-700,185),(0,130),(700,185),(1350,150)]
BITE=[13.25,13.75,14.25,14.75]; TIPX=[-370,-150,70,290,530]; G4=346
def vk(S,x):
    """how much of the vine is left when its end is at x"""
    if not hasattr(S,'vt'): ks=np.linspace(0,1,240); S.vt=(ks,np.array([S.vin.tip(k)[:2] for k in ks]))
    i=int(np.argmin(np.abs(S.vt[1][:,0]-x)+(0 if True else 0))); return S.vt[0][i],S.vt[1][i]
def margin(S,y,p,sc=1.,ivy=True):
    S.sprite(P+'margin.jpg',0,y,w=3000,anchor=(.5,0)); 
    if ivy: S.viv.draw(1.,0,y-60,sc,glint=.6)
def foot(S,ps):
    """soft contact shadows on the frame bar"""
    S.points([(a,b) for a,b,_ in ps],[(w*2.4,w*.42) for _,_,w in ps],(.02,.01,.06,.55))
def border(S,t):
    p=step(t); S.hm=None; cx=keys(t,[(13,-90),(14.75,70),(15.2,70),(17.0,0)]); S.camera(cx,0,0,1.); shake(S,t,15.0,5,.4); shake(S,t,15.6,7,.4); shake(S,t,16.3,8,.4); sky(S,0,-40,2400,bright=.80,z=200); rift_corner(S,t,-1120,-420,520,.7)
    margin(S,400,p); S.sprite(C+'bar.png',0,392,h=112,shadow=.5,shadow_off=(4,16)); pour(S,S.project(-1120,-420),1500,.34)
    L=S.project(-1120,-420); H=620
    x=keys(p,[(13,-560),(13.25,-430),(13.375,-410),(13.75,-210),(13.875,-190),(14.25,10),(14.375,30),(14.75,230),(14.875,245),(15.375,245),(15.75,50,ease_out),(18,30)],lambda u:u); n=sum(p>=b-1e-6 for b in BITE); k,tp=vk(S,TIPX[n])
    trotting=p<14.8
    if trotting: pose=add(dm.trot(p,2.2),dm.chomp(p-12.94,2.0))
    else: gulp=pick(p,[(14.8,.93),(15.0,1.06),(15.125,.97),(15.25,1.)]); pose=dict(root=(0,0,0,2-gulp,gulp),head=pick(p,[(14.8,-30),(15.375,-6),(15.5,4),(16,-2)]),flames=4*math.sin(p*8),demon=(0,0,-6*(p>15.3)),woman=(0,0,-14*(p>15.3)),legL=14*math.sin(p*20)*(15.375<=p<15.875),legR=-14*math.sin(p*20)*(15.375<=p<15.875),legL2=-14*math.sin(p*20)*(15.375<=p<15.875),legR2=14*math.sin(p*20)*(15.375<=p<15.875))
    fc=pick(p,[(0,'calm'),(13.25,'happy'),(13.5,'calm'),(13.75,'happy'),(14.0,'calm'),(14.25,'happy'),(14.5,'calm'),(14.75,'happy'),(15.0,'smug'),(15.125,'us'),(15.375,'shock')])
    with S.group(keep=True) as gv: S.vin.draw(k,0,0,1.,glint=.85,tint=(1.18,1.15,1.1))
    if not getattr(S,'cpu',0): gv['tex'].build_mipmaps(); S.layer_sprite(gv,10,18,opacity=.45,flat=1.,flatcol=(.02,.02,.10),sharp=1.6,screen=True)
    lit(S,gv,L,rw=4,rim=.5,dark=.0,wash=.4)
    foot(S,[(x-105,G4+40,88),(x+75,G4+42,88)])
    wave(S,p,[(S.hellmouth,x,G4,H,dict(flip=True,pose=pose,face=fc,seed=6))],L,None,0,hm=S.hm,off=(15,24))
    # crumbs
    rows=[]
    for j,b in enumerate(BITE):
        u=p-b
        if 0<=u<.95:
            q=vk(S,TIPX[j])[1]
            for i in range(7): a,c,d,e=rnd('l',j,i),rnd('m',j,i),rnd('n',j,i),rnd('o',j,i); rows.append((S.ivy[int(e*len(S.ivy))%len(S.ivy)],q[0]+40+(a-.35)*420*u,q[1]-40-(260+260*c)*u+900*u*u,d*360+u*500*(a-.5),44+34*e))
    if rows: leaves(S,rows,glint=.8)
    if t>=14.9: giant(S,t,p,L)
    q=prog(t,16.4,17.5); S.post.update(vig=.40*(1-q)+.35*q,vcol=(.24,.20,.40) if t<17.5 else (.42,.30,.22),bloom=.42+.13*q,paper=.28+.27*q,sat=1.06-.06*q)
HF=1540*3600/1574.    # the snail's height at which its shell is exactly shell_fill(3600)
def giant(S,t,p,L):
    """slides past the lens, then the lens falls into the spiral; poses stay stepped, the light fades to neutral"""
    S.camera(0,0,0,1)
    if t>=17.5: S.shake=(0,0); dm.shell_fill(S,3600,screen=True); return
    e=1-(1-prog(t,15.05,17.2))**1.6; zq=smooth(prog(t,16.1,17.5)); H=1480*(HF/1480)**zq; dx,dy=dm.spiral_offset(H); X=lerp(3080,0,e); Y=lerp(150,0,smooth(prog(t,15.05,17.2))); q=smooth(prog(t,16.2,17.2)); a=.8*(1-q)
    S.shake=(S.shake[0]*(1-q),S.shake[1]*(1-q))
    wave(S,p,[(S.snail,X-dx,Y-dy,H,dict(pose=add(dm.snail_crawl(p,.8,a)),face=pick(p,[(0,'calm'),(15.875,'us'),(16.25,'blink'),(16.375,'us')]),jitter=.4*(1-q),seed=1))],L,None,0,off=(26,44),drop=.42*(1-.3*q),rw=13,rim=.85*(1-q),wash=.7*(1-q),dark=.26*(1-q),hem=.8*(1-q),amb=(1.,1.,1.))
    k=smooth(prog(t,16.95,17.4))
    if k>0: dm.shell_fill(S,1574*H/1540,x=X,y=Y,opacity=k,screen=True)
def draw(S,t):
    if t<T2: lip(S,t)
    elif t<T3: band(S,t)
    elif t<T4: quarrel(S,t)
    else: border(S,t)
    lens(S,t)
