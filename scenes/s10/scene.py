"""s10 THE FLOOD, 31.5 s: chaos comes in and he can do nothing about it.
act1.py 0-15.75: five beings push out through the hole one by one (burst.py); the Compass; it rips open twice as wide. hell.py 15.75-21.5: the hellmouth, the devil with the hook, the great face; both go out into the land.
here: 21.5-24.625 the band and the bull (inside on its old clock), after its blast there is no star left; 24.625-26.75 the angels; 26.75-31.5 the Marotte, the giant snail, whose shell never stops. far.py: he, small, in every shot of the flood."""
import sys,os,skia; sys.path.insert(0,"scenes/s10")
from world import *
DUR=31.5
import act1 as A1; from act1 import act1,END,ktear
from hell import hell,D1

from far import tower_far
D2,D3=D1+3.125,D1+5.25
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
    S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=Puppet(S,'assets/cut/fool/motley'); S.fool.parts['foreLo']['img']='../../s10/foreL_halt.png'; S.twb=S.tex(C+'tower_back.png'); S.twf=S.tex(C+'tower_front.png'); S.skyt=S.tex(P+'sky.jpg'); S.sky2=S.tex(P+'sky2.jpg'); S.sky0=S.tex(P+'sky0.jpg'); [S.tex(C+n+'.png') for n in('six_hand0','six_hand1','six_pyr','six_wing','six_armsL','six_armsR','six_form','lens_us','lens_past','lens_us_grin','six_palm0','six_eye_shut','six_eye_half','six_eye_him','six_eye_us')]; S.sky3=S.tex(P+'sky3.jpg'); S.golden.parts['head']['faces'].update({n:f'../../s10/golden_{n}.png' for n in('wide','half','oh')}); S.ivy=names('ivy'); S.viv=plan(S,VM,seed=3,width=230,style='ivy')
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
OLD=[(0,6.125),(.875,7.0),(1.25,7.375),(1.375,7.5),(1.45,7.575),(2.475,8.499),(2.6,8.625),(3.125,8.99)]
def old(u): return keys(u,OLD,lambda v:v)
WARM=dict(elephant=dict(tint=(1.16,1.0,.88),contrast=.92,sat=.85),bull=dict(tint=(1.36,1.04,.79),sat=1.),cat=dict(tint=(1.30,1.06,.86),sat=.85),centaur=dict(tint=(1.6,1.1,.72)),snail_knight=dict(tint=(1.25,1.05,.85)))
BOX2=(-1200,60,1200,640); BLAST=7.575; STOP=7.0
VB=440.        # px per second: they really walk now
def ground2(x): return 352+.088*x+8*math.sin(x*.004)
def band(S,t):
    p=step(t); S.hm=None; cx=keys(t,[(6,-46),(9.25,-14)],lambda u:u); S.camera(cx,0,0,1.02); shake(S,t,BLAST,8,.7); sky(S,120,0,2400,img=S.sky2,bright=.80,z=260)
    if p>=BLAST+.05:          # the blast wipes the painted stars out, from the mouth of the horn outwards: after this there are none
        c=S.project(430,-60); r=1500.*(p-BLAST-.05)+120
        with S.group(keep=True) as mk: S.shader(DISC,dict(c=(float(c[0]),float(c[1])),r=float(r))) if not getattr(S,'cpu',0) else S.disc(430,-60,r,(1,1,1))
        with S.group(mask=mk['tex']): sky(S,120,0,2400,img=S.sky0,bright=.90,z=260)
    T=ktear(S,-400,-236,268,t,grow=1.); S.hm=T.group        # the same tear, twice as wide; he at its left edge, as before
    tower_far(S,p,-832,-84,.52,S.project(-400,-236),act=pick(p,[(0,'hands'),(BLAST+.05,'flinch'),(BLAST+.3,'duck'),(8.6,'rise')]))
    # gold stars that hang ahead of the trumpet, then fall off the page
    stars2(S,t,p); 
    S.sprite(P+'road_side.png',0,350,w=2400); rm=road_mask(S,'road_side',BOX2); pour(S,S.project(-400,-230),1500,.18,mask=rm['tex'])
    stop=min(p,STOP); x0=95-(STOP-stop)*VB; st=p>=STOP; L=S.project(-400,-300)
    play=lambda n,h,**k: (dm.play(p,n,2.) if st else add(mwalk(p,VB/(.70*h),.06*(ord(n[0])%5)),{a:v for a,v in dm.play(p,n,2.).items() if a in('armR','drum','horn','armL','bellR')}))
    bx=dict(root=(0,0,0)); f='calm'
    if st: bx=keys(p,[(7.0,dict(root=(0,0,0),head=0,armR=0)),(7.25,dict(root=(-8,-6,0,.96,1.04),head=-12,armR=-10),ease_out),(7.5,dict(root=(-13,-12,0,.93,1.07),head=-13,armR=-11)),(7.625,dict(root=(12,26,0,1.08,.94),head=8,armR=6)),(7.75,dict(root=(7,14,0,1.04,.97),head=5,armR=4)),(8.5,dict(root=(6,12,0,1.03,.98),head=5,armR=4)),(8.625,dict(root=(-3,-4,0),head=-4,armR=16))]); f=pick(p,[(7.0,'calm'),(7.125,'blink'),(7.6,'shock'),(8.625,'us')])
    hs=1.+(.16*(1 if p<8.55 else 0)*(1+.35*math.sin(p*40)) if p>=BLAST-.08 else 0); 
    bull=add(mwalk(p,VB/(.70*640)) if not st else {},bx); bull['horn']=(0,0,0,1+(hs-1)*.8,hs+(hs-1)*1.2)
    row=[('rabbit_horn',-1290,280),('pig',-1090,300),('sheep',-905,340),('cat',-700,386),('dog',-480,398)]; it=[]
    for i,(n,dx,h) in enumerate(row):
        q=play(n,h); lag=(p-STOP-.125*(5-i)) ; X=x0+dx*.93+(26*math.exp(-max(0,lag)*3) if lag>0 else 0); fc='calm'
        if p>=BLAST+.05: q=add(q,dict(root=(-7*math.exp(-(p-BLAST)*2),0,0),earL=-20,earR=18)); fc=pick(p,[(0,'shock'),(8.5,'blink' if i%2 else 'happy'),(8.625,'happy')])
        elif st: fc='us' if n=='cat' and p>7.25 else 'calm'
        it.append((getattr(S,n),X,ground2(X)-(8 if i%2 else 26),h,dict(pose=q,face=fc,seed=40+i,**WARM.get(n,{}))))
    X=x0; it.append((S.bull,X,ground2(X)+26,640,dict(pose=bull,face=f,seed=46,**WARM['bull'])))
    dusk(S,.26,-.45); wave(S,p,grounded(S,p,it),L,rm,.44,shk=.8,hm=S.hm,amb=(1.10,1.07,1.05))
    stars2(S,t,p,front=True); gust(S,t,(-520,-460),7,560,2300,80,(8,62),3.0,5)
    puff(S,t,p)
    S.post.update(vig=.22,vcol=(.26,.22,.40),bloom=.34,paper=.26,sat=1.06)
DISC='uniform vec2 c; uniform float r; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); return vec4(1.,1.,1.,1.-smoothstep(r-90.,r,length(q-c))); }'
ST=[(rnd('sx',i),rnd('sy',i),rnd('ss',i),rnd('sr',i)) for i in range(60)]
def _spots():
    o=[]
    for i,(a,b,c,d) in enumerate(ST):
        x=260+780*a; y=-440+520*b
        if ((x-470)/530)**2+((y+185)/300)**2<.93 and all((x-u)**2+(y-v)**2>112**2 for u,v,_,_ in o): o.append((x,y,.52+.3*c,d*60-30))
    return o
SPOT=_spots()
def mwalk(p,rate,ph=0.,A=44.):
    """a real step for the beasts drawn in mid stride: the back leg swings past the front one. One round = two steps"""
    f=2*math.pi*(p*min(rate,1.9)+ph); s=(1-math.cos(f))/2; v=math.sin(f); return dict(legL=(A*s,0,0,1.,1.-.10*max(0.,v)),legR=(-A*s,0,0,1.,1.-.10*max(0.,-v)),root=(1.5*v,0,0),tail=7*v,head=2*v)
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
            M=P_.solve(x,y,h,k.get('pose'),k.get('flip',False),k.get('rot',0),1.,1.,k.get('seed',0),p); lx,low=max((P_.point(M,n,a,b)[:2] for n in ls for a,b in P_.soles[n]),key=lambda v:v[1]); lift=max(0.,-(k.get('pose') or {}).get('root',(0,0,0))[2])*h/P_.h if isinstance((k.get('pose') or {}).get('root',0),tuple) else 0.
            y0=y; y=y+(y-low)-lift*.6+h*.016; k=dict(k,gy=y0,gx=float(lx))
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
# ------------------------------------------------ 24.625 - 26.75: angels rise out of the light, quite calm, and leave upwards. His hands sink, he stretches one arm after them; they fly on without him
#    puppet    x0   x1  late  height face
AN=[('golden',30,40,0.,690,'smile'),('violet',330,500,.125,470,'smile'),('lute',-262,-318,.25,430,'smile')]
def angels(S,t):
    p=step(t); u=t-D2; q=step(u); S.hm=None; S.camera(0,lerp(30,-44,smooth(prog(u,0.,1.5))),0,1.0); sky(S,0,-90,2560,img=S.sky0,bright=.86); L=S.project(0,300); it=[]
    for i,(n,x0,x1,lag,h,f) in enumerate(AN):
        v=.50+max(0.,q-lag)*1.42; y=700-430*v+34*v*v-175*max(0.,q-.6)**2; x=lerp(x0,x1,ease_out(min(1.,v/2.4))); w=math.sin(q*4.2+i*1.3); hh_=h*lerp(1.05,.86,min(1.,v/2.4)); G_=.80; am=dict(tint=(1.5,1.34,1.02),bright=1.1) if n=='lute' else {}; b=(16,2,-17,-6)[int(q*8+i)%4]; k=dict(wingL=b,wingR=-b,head=5*math.sin(q*1.7+i))          # a slow, full beat of the wings: four poses
        if n=='golden': k.update(armL=10+9*math.sin(q*1.9),armR=-10-9*math.sin(q*1.9))
        it.append((getattr(S,n),x,y,hh_,dict(face=f,seed=100+i,jitter=.4,gild=G_,glint=.5,**am,rot=3*math.sin(q*1.4+i*2),parts_fx=dict(body=dict(wave=(9,520,-p*4-i,1),wave_pin='top')),pose=k)))
    def inside():
        for a in it[::-1]: wave(S,p,[a],L,None,0,rw=5,rim=.7,drop=.0,off=(14,26),amb=(1.12,1.06,.98))
    T=ktear(S,0,300,300,t,grow=1.,between=inside); S.hm=T.group
    for a in it[::-1]:          # what has risen over the edge stands before the page
        with S.group(keep=True) as g: wave(S,p,[a],L,None,0,rw=5,rim=.7,drop=.36,hm=S.hm,off=(14,26),amb=(1.12,1.06,.98))
        S.shader(ABOVE,dict(g=g['tex'],y0=float(S.project(0,330)[1]))) if not getattr(S,'cpu',0) else S.layer(g)
    tower_far(S,p,-509,452,.66,L,act=pick(q,[(0,'hands'),(.5,'sink'),(.75,'reach')]))
    S.post.update(vig=.22,vcol=(.26,.22,.40),bloom=.42,paper=.26,sat=1.06)
ABOVE='uniform sampler2D g; uniform float y0; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); return vec4(c.rgb/max(c.a,.001),c.a*(1.-smoothstep(y0-130.,y0+130.,-p.y*540.))); }'
# ------------------------------------------------ 26.75 - 31.5: the Marotte sees him, far off and small behind the stream of beasts; she hops to him; the elephant walks into her and throws her back: she cannot get through; the giant snail comes between
#      from   x   feet  jump rot squash height.  She is close to us at first and gets smaller: she goes to him
KN=2.5
MH=[(0.,(500,900,46,6,1.04,1240)),(.125,(490,900,0,2,.90,1240)),(.25,(486,900,0,-2,1.,1240)),(.625,(490,900,44,3,1.05,1240)),(.75,(488,900,0,-5,.95,1240)),(.875,(486,900,0,-4,1.,1240)),(1.375,(484,892,0,-3,.86,1225)),(1.5,(412,820,84,-17,1.07,1090)),(1.625,(330,730,92,-11,1.05,960)),(1.75,(262,650,0,-2,.86,850)),(1.875,(258,646,0,-6,1.,845)),(2.125,(256,642,0,-3,.87,840)),(2.25,(200,590,74,-17,1.07,750)),(2.375,(150,545,66,-12,1.05,690)),(KN,(118,520,40,13,.94,660)),(KN+.125,(196,540,58,27,1.03,680)),(KN+.25,(262,560,0,12,.84,700)),(KN+.375,(268,560,0,-8,1.,700))]
#        beast  x at the beginning  height.  They all go to the right at one speed; the elephant is the nearest
STR=[('centaur',240,300),('cock',-70,290),('snail_knight',-1040,330)]; VS_=250.; EL=(-660,470,520)
def against(S,t):
    p=step(t); u=p-D3; tu=t-D3; S.hm=None; S.camera(keys(tu,[(0,30),(1.4,30),(2.5,-40)]),keys(tu,[(0,-24),(1.4,-24),(2.5,6)]),0,keys(tu,[(0,1.42),(1.4,1.42),(2.5,1.20)])); sky(S,60,20,2400,img=S.sky0,bright=.86,z=200); T=ktear(S,-150,-150,170,t,grow=1.); S.hm=T.group; L=S.project(-150,-150); tower_far(S,p,-438,-46,.335,L); shake(S,t,D3+KN,7,.4)
    S.sprite(P+'road_side.png',0,360,w=2400); rm=road_mask(S,'road_side',BOX2); pour(S,L,1200,.18,mask=rm['tex']); dusk(S,.22,-.45)
    hit=KN<=u<KN+.5; it=[(getattr(S,a),x+VS_*u,ground2(x+VS_*u)-4,h,dict(pose=mwalk(p,VS_/(.70*h),i*.3),seed=80+i,face='calm',**WARM.get(a,{}))) for i,(a,x,h) in enumerate(STR)]
    it.append((S.elephant,EL[0]+VS_*u,EL[1],EL[2],dict(pose=add(mwalk(p,VS_/(.70*EL[2]),.1),dict(trunk=-8 if hit else 0)),seed=71,face='calm',**WARM['elephant'])))
    wave(S,p,grounded(S,p,it),L,rm,.40,shk=.7,hm=S.hm,amb=(1.02,1.,1.))
    x,gy,j,ro,sq,hh_=pick(u,MH); foot_at(S,x,gy,.056*hh_*(1-j/160)); up=16 if .625<=u<1.375 or hit else 0; q=dict(crest=-.14*j+6,earL=.2*j-6+up,earR=-.2*j+6-up,thread=14*math.sin(p*5),head=(-.35*ro)); fc=pick(u,[(0,dict(eyes='left',brows='up',mouth='flat')),(.625,dict(eyes='left',brows='up',mouth='o')),(1.375,dict(eyes='left',brows='sad',mouth='wobble'))])          # she looks: is that he? | it is | she goes to him
    wave(S,p,[(S.mar,x,gy-j,hh_,dict(rot=ro,face='worry',swap=fc,squash=sq,pose=q,seed=8,sat=.84,contrast=.94))],L,None,0,rw=8*max(.45,hh_/1240),hm=S.hm,off=(16*hh_/1240,24*hh_/1240),drop=.42,amb=(1.10,1.03,.98))
    ts=t+VS; [shake(S,ts,a,7,.4) for a in(16.0,16.5)]
    if ts>=15.6: giant(S,ts,step(ts),L)
    q=prog(ts,16.6,17.5); S.post.update(vig=.26*(1-q),vcol=(.26,.22,.42),bloom=.34+.08*q,paper=.28+.17*q,sat=1.06-.01*q,contrast=1.+.02*q)
def draw(S,t):
    if t<END: act1(S,t)
    elif t<D1: hell(S,t)
    elif t<D2: band(S,old(t-D1))
    elif t<D3: angels(S,t)
    else: against(S,t)
