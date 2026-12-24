"""s10 THE FLOOD, version 2 (24 December), 30.5 s: chaos comes in and he can do nothing about it.
act1.py 0-14.9: they rush out over him; he hauls the flap; the Compass; it rips open twice as wide. hell.py 14.9-19.6: the hellmouth and the devils.
here: 19.6-22.75 the band and the bull (as before, old clock); 22.75-25.125 the angels; 25.125-30.5 the Marotte, the giant snail, whose shell never stops. Version 1: v1/scene.py"""
import sys,os,skia; sys.path.insert(0,"scenes/s10")
from world import *
DUR=30.5
from act1 import act1,END
from hell import hell,D1
from act1 import ktear
D2,D3=22.75,25.125
CAST=('snail','snail_knight','rabbit','rabbit_horn','rabbit_spear','hellmouth','dog','pig','cat','bull','elephant','cock','sheep','centaur','boar','neck','knight','snailman')
HH=('sulker','stocking','whome','violet','helper','golden','lute','sitter','sewer','worrier','laundry','giant','simurgh')
VM=[(-1350,150),(-700,185),(0,130),(700,185),(1350,150)]
def setup(S):
    for n in CAST+HH: setattr(S,n,Puppet(S,'assets/cut/cast/'+n))
    for n,q in (('stocking','legL'),('stocking','legR'),('stocking','torso'),('stocking','tail'),('sulker','legs'),*(('bull',q) for q in('body','head','horn','armR','legL','legR','tail')),*(('cat',q) for q in('body','armR','legL','legR','tail'))): getattr(S,n).parts[q]['img']=f'../../s10/clean_{n}_{q}.png'
    S.stocking.parts['hip']=dict(img='../../s10/hip.png',pivot=[80,90],z=.5,parent='torso',at=[252,545])
    for n in('body','staff'): S.elephant.parts[n]['img']=f'../../s10/eleph_{n}.png'
    S.stocking.parts['legR']['pivot']=[S.stocking.parts['legR']['pivot'][0]+60,S.stocking.parts['legR']['pivot'][1]]
    S.cat.parts['drum']['img']='../../s10/cat_drum.png'
    S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]; dm.SHELL=C+'shell_big.png'      # the painted shell (bake_shell.py); s11 uses the same one
    S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=Puppet(S,'assets/cut/fool/motley'); S.fool.parts['foreLo']['img']='../../s10/foreL_halt.png'; S.twb=S.tex(C+'tower_back.png'); S.twf=S.tex(C+'tower_front.png'); S.skyt=S.tex(P+'sky.jpg'); S.sky2=S.tex(P+'sky2.jpg'); S.sky3=S.tex(P+'sky3.jpg'); S.golden.parts['head']['faces'].update({n:f'../../s10/golden_{n}.png' for n in('wide','half','oh')}); S.ivy=names('ivy'); S.viv=plan(S,VM,seed=3,width=230,style='ivy')
    S.fool2=Puppet(S,'assets/cut/fool/motley'); [S.fool2.parts[n].update(z=z) for n,z in(('armR',8.3),('foreR',17.8),('foreRo',18.),('handR',18.2),('h_compass',18.1),('foreL',17.9),('foreLo',18.),('handL',18.3),('tasB',8.25))]      # both arms before the robe
    S.eth=Puppet(S,'assets/cut/cast/ethiopian_green')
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
def foot_at(S,x,y,w): S.points([(x,y)],[(w*2.2,w*.44)],(.04,.02,.07,.55))
POUR='uniform vec2 c; uniform float r; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.)-c; q.y*=q.y>0.?.9:1.; float d=length(q)/r; float a=atan(q.x,q.y); float n=vnoise(vec2(a*7.,T*.35))*.5+vnoise(vec2(a*19.,T*.6+3.))*.5; vec3 k=mix(vec3(.72,.55,1.),vec3(.55,.85,1.),smoothstep(.4,.7,n)); return vec4(k*exp(-d*2.1)*(.62+.75*smoothstep(.35,.8,n)),1.); }'
def pour(S,c,r,k,mask=None):
    """light spilling down the page in slow shafts"""
    if getattr(S,'cpu',0): return
    with S.group(mask=mask,opacity=k,blend='screen'): S.shader(POUR,dict(c=(c[0],c[1]),r=r),res=.5)
# ------------------------------------------------ 19.6 - 22.75: the band and the bull. All times inside are the old ones (6.5 to 9.0); OLD turns the new clock into the old one
OLD=[(0,6.5),(.5,7.0),(1.0,7.5),(1.25,7.5),(1.325,7.575),(2.35,8.499),(2.5,8.625),(3.125,8.99)]
def old(u): return keys(u,OLD,lambda v:v)
WARM=dict(elephant=dict(tint=(1.16,1.0,.88),contrast=.92,sat=.85),bull=dict(tint=(1.36,1.04,.79),sat=1.),cat=dict(tint=(1.30,1.06,.86),sat=.85),centaur=dict(tint=(1.6,1.1,.72)),snail_knight=dict(tint=(1.25,1.05,.85)))
BOX2=(-1200,60,1200,640); BLAST=7.575; STOP=7.0
def ground2(x): return 352+.088*x+8*math.sin(x*.004)
def band(S,t):
    p=step(t); S.hm=None; cx=keys(t,[(6,-90),(9.25,70)],lambda u:u); S.camera(cx,0,0,1.02); shake(S,t,BLAST,8,.7); sky(S,120,0,2400,img=S.sky2,bright=.80,z=260)
    T=ktear(S,-900,-330,372,t,grow=1.); S.hm=T.group        # the same tear, twice as wide since 11.75
    # gold stars that hang ahead of the trumpet, then fall off the page
    stars2(S,t,p); 
    S.sprite(P+'road_side.png',0,350,w=2400); rm=road_mask(S,'road_side',BOX2); pour(S,S.project(-880,-300),1500,.18,mask=rm['tex'])
    stop=min(p,STOP); x0=lerp(-60,95,prog(stop,6.5,STOP)); st=p>=STOP; L=S.project(-880,-360)
    play=lambda n,**k: (dm.play(p,n,2.) if st else add(bwalk(p,2.0,.9,.06*(ord(n[0])%5)),{a:v for a,v in dm.play(p,n,2.).items() if a in('armR','drum','horn','armL','bellR')}))
    bx=dict(root=(0,0,0)); f='calm'
    if st: bx=keys(p,[(7.0,dict(root=(0,0,0),head=0,armR=0)),(7.25,dict(root=(-8,-6,0,.96,1.04),head=-12,armR=-10),ease_out),(7.5,dict(root=(-13,-12,0,.93,1.07),head=-13,armR=-11)),(7.625,dict(root=(12,26,0,1.08,.94),head=8,armR=6)),(7.75,dict(root=(7,14,0,1.04,.97),head=5,armR=4)),(8.5,dict(root=(6,12,0,1.03,.98),head=5,armR=4)),(8.625,dict(root=(-3,-4,0),head=-4,armR=16))]); f=pick(p,[(7.0,'calm'),(7.125,'blink'),(7.6,'shock'),(8.625,'us')])
    hs=1.+(.16*(1 if p<8.55 else 0)*(1+.35*math.sin(p*40)) if p>=BLAST-.08 else 0); 
    bull=add(bwalk(p,2.,.9) if not st else {},bx); bull['horn']=(0,0,0,1+(hs-1)*.8,hs+(hs-1)*1.2)
    row=[('rabbit_horn',-1290,280),('pig',-1090,300),('sheep',-905,340),('cat',-700,386),('dog',-480,398)]; it=[]
    for i,(n,dx,h) in enumerate(row):
        q=play(n); lag=(p-STOP-.125*(5-i)) ; X=x0+dx*.93+(26*math.exp(-max(0,lag)*3) if lag>0 else 0); fc='calm'
        if p>=BLAST+.05: q=add(q,dict(root=(-7*math.exp(-(p-BLAST)*2),0,0),earL=-20,earR=18)); fc=pick(p,[(0,'shock'),(8.5,'blink' if i%2 else 'happy'),(8.625,'happy')])
        elif st: fc='us' if n=='cat' and p>7.25 else 'calm'
        it.append((getattr(S,n),X,ground2(X)-(8 if i%2 else 26),h,dict(pose=q,face=fc,seed=40+i,**WARM.get(n,{}))))
    X=x0; it.append((S.bull,X,ground2(X)+26,640,dict(pose=bull,face=f,seed=46,**WARM['bull'])))
    dusk(S,.26,-.45); wave(S,p,grounded(S,p,it),L,rm,.44,shk=.8,hm=S.hm,amb=(1.10,1.07,1.05))
    stars2(S,t,p,front=True); gust(S,t,(-1010,-560),7,560,2300,80,(8,62),3.0,5)
    puff(S,t,p)
    S.post.update(vig=.22,vcol=(.26,.22,.40),bloom=.34,paper=.26,sat=1.06)
ST=[(rnd('sx',i),rnd('sy',i),rnd('ss',i),rnd('sr',i)) for i in range(60)]
def _spots():
    o=[]
    for i,(a,b,c,d) in enumerate(ST):
        x=260+780*a; y=-440+520*b
        if ((x-470)/530)**2+((y+185)/300)**2<.93 and all((x-u)**2+(y-v)**2>112**2 for u,v,_,_ in o): o.append((x,y,.52+.3*c,d*60-30))
    return o
SPOT=_spots()
def grounded(S,p,items):
    """finds the lowest point of the feet in this pose and sets the figure down on its ground line"""
    out=[]
    for P_,x,y,h,k in items:
        ls=[n for n in P_.parts if n.startswith('leg')]
        if ls:
            if not hasattr(P_,'soles'):
                P_.soles={}
                for n in ls:
                    im=skia.Image.open(os.path.join(P_.dir,P_.parts[n]['img'])).toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]; hy=im.shape[0]; P_.soles[n]=[(xx,float(np.where(im[:,xx]>128)[0].max())) for xx in range(0,im.shape[1],max(1,im.shape[1]//24)) if (im[:,xx]>128).any()]
            M=P_.solve(x,y,h,k.get('pose'),k.get('flip',False),k.get('rot',0),1.,1.,k.get('seed',0),p); low=max(P_.point(M,n,a,b)[1] for n in ls for a,b in P_.soles[n]); lift=max(0.,-(k.get('pose') or {}).get('root',(0,0,0))[2])*h/P_.h if isinstance((k.get('pose') or {}).get('root',0),tuple) else 0.
            y0=y; y=y+(y-low)-lift*.6; k=dict(k,gy=y0)
        out.append((P_,x,y,h,k))
    return out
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
def puff(S,t,p):
    """what the horn blows out: a cone of gold leaves and flecks, straight at the stars"""
    u0=p-BLAST
    if not 0<=u0<1.5: return
    rows=[]; pts=[]
    for i in range(46):
        u=u0-.75*rnd('pb',i)**1.5
        if not 0<=u<.62: continue
        a=math.radians(-24+62*(rnd('pa',i)-.5)); d=30+1500*u*(.55+.6*rnd('pc',i))*(1-.45*u); x,y=462+math.cos(a)*d,-128+math.sin(a)*d+260*u*u; rows.append((S.ivy[int(rnd('pd',i)*len(S.ivy))],x,y,rnd('pe',i)*360+u*700*(1 if i%2 else -1),(58+62*rnd('pf',i))*min(1,.35+u*4)*min(1,(.62-u)*7)))
    if rows: leaves(S,rows,glint=1.,shadow=.3)
HF=1540*3600/1574.    # the snail's height at which its shell is exactly shell_fill(3600)
VSH=1400.             # px per second: the spiral centre moves left in a straight line at this speed, and s11 carries it on
VS=18.0-DUR      # the giant's own clock ends at 18.0
def giant(S,t,p,L):
    """slides past the lens at one steady speed while the lens falls into the spiral. At t=18.0 the centre would be exactly at (0,0); s11 goes on with x=-VSH*t"""
    S.camera(0,0,0,1); X=VSH*(18.0-t)
    if t>=17.6: S.shake=(0,0); dm.shell_fill(S,3600,x=X,screen=True); return
    zq=smooth(prog(t,16.3,17.5)); H=1480*(HF/1480)**zq; dx,dy=dm.spiral_offset(H); Y=lerp(300,0,smooth(prog(t,16.4,17.4))); q=smooth(prog(t,16.4,17.3)); a=.5*(1-q)
    S.shake=(S.shake[0]*(1-q),S.shake[1]*(1-q)); ps=dm.snail_crawl(p,1.0,a); ps['shell']=0; ps['foot']=0        # the shell itself does not rock: one steady slide
    wave(S,p,[(S.snail,X-dx,Y-dy,H,dict(pose=ps,face=pick(p,[(0,'us'),(16.375,'blink'),(16.5,'us')]),jitter=.4*(1-q),seed=1))],L,None,0,off=(26,44),drop=.42*(1-.3*q),rw=13,rim=.85*(1-q),dark=.26*(1-q),hem=.8*(1-q),amb=(1.,1.,1.))
    k=smooth(prog(t,17.1,17.5))
    if k>0: dm.shell_fill(S,1574*H/1540,x=X,y=Y,opacity=k,screen=True)
# ------------------------------------------------ 22.75 - 25.1: angels rise out of the light, quite calm, and leave upwards
AN=[(-30,0.,430,'smile'),(-330,.10,372,'smile'),(285,.16,372,'smile'),(-610,.24,318,'blink'),(575,.30,318,'smile')]
def angels(S,t):
    p=step(t); u=t-D2; q=step(u); S.hm=None; S.camera(0,lerp(40,-70,smoother(prog(u,0,2.4))),0,1.0); sky(S,0,-90,2560,img=S.sky3,bright=.86); T=ktear(S,0,300,300,t,grow=1.); S.hm=T.group; L=S.project(0,300); it=[]
    for i,(x,lag,h,f) in enumerate(AN):
        v=q-lag; y=430-300*v-28*v*v; x_=x*(.62+.17*min(v,2.4)); k=.72+.13*min(v,2.4); it.append((S.golden,x_,y,h*k*1.12,dict(face=f,seed=100+i,jitter=.4,gild=.82,glint=.5,pose=dict(wingL=8*math.sin(q*2.1+i*.4),wingR=-8*math.sin(q*2.1+i*.4),armL=6+5*math.sin(q*1.3+i),armR=-6-5*math.sin(q*1.3+i),head=2*math.sin(q+i)))))
    for a in it[::-1]: wave(S,p,[a],L,None,0,rw=5,rim=.7,drop=.36,hm=S.hm,off=(14,26),amb=(1.12,1.06,.98))
    S.post.update(vig=.22,vcol=(.26,.22,.40),bloom=.42,paper=.26,sat=1.06)
# ------------------------------------------------ 25.1 - 30.5: the Marotte sees him; she hops to him against the stream; the giant snail comes between
def tower_far(S,p,x,y,k,L):
    """the same tower, the same Fool: both hands on his head. (x,y) middle of the wheel"""
    from act1 import onhead
    with S.group(keep=True) as g:
        S.sprite(S.twb,x,y-150*k,w=660*k,anchor=(.5,0)); h=560*k*1.04; X,Y=x+10*k,y+16*k; b=dict(root=(3*math.sin(p*2),0,0),head=6,torso=-3); b.update(onhead(S.fool2,X,Y,h,b,False,0,2,p)); S.fool2.draw(X,Y,h,t=p,pose=add(dangle(p,.6,1.),b),face='worry',swap={'eyes':'wide'},show=('robe','crown','openL','openR'),sleeves='front',seed=2); S.sprite(S.twf,x,y-150*k,w=660*k,anchor=(.5,0))
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps(); dropsh(S,g,(9,14),.42,S.hm,2.6)
    lit(S,g,L,rw=4,rim=.7,dark=.10,amb=(1.04,.98,.96),inhole=True,rr=2.2)
#      from   x    jump rot squash
MH=[(0.,(500,0,6,1.)),(.125,(500,0,3,1.)),(.25,(498,0,-7,1.)),(1.375,(498,0,-2,.86)),(1.5,(440,74,-16,1.07)),(1.625,(350,82,-10,1.05)),(1.75,(290,0,-2,.86)),(1.875,(290,0,-7,1.)),(2.25,(290,0,-2,.86)),(2.375,(230,74,-16,1.07)),(2.5,(140,82,-10,1.05)),(2.625,(80,0,-2,.86)),(2.75,(80,0,-7,1.)),(3.25,(80,0,-2,.88)),(3.375,(20,70,-16,1.07)),(3.5,(-60,78,-10,1.05)),(3.625,(-120,0,-2,.86)),(3.75,(-120,0,-7,1.))]
def against(S,t):
    p=step(t); u=p-D3; tu=t-D3; S.hm=None; S.camera(keys(tu,[(0,70),(1.3,70),(3.6,-40)]),30,0,1.10); sky(S,60,20,2400,bright=.76,z=200); T=ktear(S,-470,-250,330,t,grow=1.); S.hm=T.group; L=S.project(-470,-250); tower_far(S,p,-520,70,.60,L)
    S.sprite(P+'road_side.png',0,360,w=2400); rm=road_mask(S,'road_side',BOX2); pour(S,L,1500,.18,mask=rm['tex']); dusk(S,.22,-.45)
    far=[('pig',-1500,280),('sheep',-1090,300),('cat',-250,326),('dog',690,330)]          # the stream goes the other way, behind her
    wave(S,p,grounded(S,p,[(getattr(S,a),x+190*u,ground2(x+190*u)-10,h,dict(pose=bwalk(p,1.5,1.,i*.3),seed=80+i,face='calm',**WARM.get(a,{}))) for i,(a,x,h) in enumerate(far)]),L,rm,.40,shk=.7,hm=S.hm,amb=(1.02,1.,1.))
    x,j,ro,sq=pick(u,MH); gy=506; foot_at(S,x,gy,70*(1-j/160)); q=dict(crest=-.14*j+6,earL=.2*j-6,earR=-.2*j+6,thread=14*math.sin(p*5),head=(-.35*ro))
    wave(S,p,[(S.mar,x,gy-j,800,dict(rot=ro,face='worry',swap=dict(eyes='left',brows='sad'),squash=sq,pose=q,seed=8,sat=.84,contrast=.94))],L,None,0,rw=8,hm=S.hm,off=(16,24),drop=.42,amb=(1.10,1.03,.98))
    ts=t+VS; [shake(S,ts,a,7,.4) for a in(15.5,16.0,16.5)]
    if ts>=15.6: giant(S,ts,step(ts),L)
    q=prog(ts,16.6,17.5); S.post.update(vig=.26*(1-q),vcol=(.26,.22,.42),bloom=.34+.08*q,paper=.28+.17*q,sat=1.06-.01*q,contrast=1.+.02*q)
def draw(S,t):
    if t<END: act1(S,t)
    elif t<D1: hell(S,t)
    elif t<D2: band(S,old(t-D1))
    elif t<D3: angels(S,t)
    else: against(S,t)
