"""s10 THE FLOOD, 18 s. One painted page (starry lapis, torn open), one skin road out of the hole.
0-6.5 the lip: the Fool on the broken top of his tower sees what he did; a rabbit walks past him; the snail cavalry. 6.5-9.25 the musicians. 9.25-11.5 the quarrel on its long banderole of music. 11.5-13 the Marotte against the stream. 13-18 the hellmouth eats the border; the giant snail, whose shell never stops."""
import sys,os; sys.path.insert(0,'scenes/s10')
from world import *
DUR=18.0
T2,T3,T35,T4=6.5,9.25,11.5,13.0; D=.75          # D: how much later the cavalry comes since the Fool has his moment
CAST=('snail','snail_knight','rabbit','rabbit_horn','rabbit_spear','hellmouth','dog','pig','cat','bull','wolf','elephant','cock','sheep','centaur','boar','neck','knight','snailman')
HH=('laundry','sewer','worrier','sulker','whome','stocking','giant','violet','helper','golden','trumpeter','lute')
def setup(S):
    for n in CAST+HH: setattr(S,n,Puppet(S,'assets/cut/cast/'+n))
    S.cat.parts['drum']['img']='../../s10/cat_drum.png'
    S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=Puppet(S,'assets/cut/fool/motley'); S.twb=S.tex(C+'tower_back.png'); S.twf=S.tex(C+'tower_front.png'); S.skyt=S.tex(P+'sky.jpg'); S.sky2=S.tex(P+'sky2.jpg'); S.scroll=S.tex(C+'scroll.png'); S.scrollb=S.tex(C+'scroll_back.png'); S.ivy=names('ivy'); S.vin=plan(S,VP,seed=7,width=300,style='ivy'); S.viv=plan(S,VM,seed=3,width=230,style='ivy')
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
    """what is coming: one flat dark group far off in the white. It grows, sharpens, and goes down behind the lip"""
    a=smooth(prog(t,.42,.66))
    if a<=0 or t>5.1: return
    g=keys(p,[(.375,.22),(1.5,.36),(3.5,.60),(5.0,.80)],lambda u:u); cx=keys(p,[(.375,20),(1.75,60),(3.375,490),(5,560)],lambda u:u); cy=keys(p,[(.375,-150),(2.0,-110),(3.75,60),(5.0,420,ease_in)],lambda u:u)
    F=[(S.snail_knight,-560,-70,400,dict(flip=True,seed=31,pose=dm.charge(p+.4,1.2))),(S.snail_knight,-90,0,600,dict(flip=True,seed=33,pose=dm.charge(p+.8,1.2))),(S.bull,470,-30,520,dict(seed=35,pose=dm.beast_walk(p,1.6)))]
    with S.group(keep=True) as gg:
        for q,x,y,h,k in F: q.draw(cx+x*g,cy+y*g,h*g,t=p,flat=1.,flatcol=(.13,.04,.30),**k)
    if not getattr(S,'cpu',0): gg['tex'].build_mipmaps()
    S.layer_sprite(gg,0,0,opacity=.92*a,sharp=keys(t,[(.4,4.6),(1.4,3.4),(3.4,1.2),(4.2,.2)],lambda u:u),screen=True)
# ------------------------------------------------ the Fool on what is left of his tower
TX,TY=-575,92; FH=480
def foolpose(p):
    """pose, face, swap, x shift, squash. He faces the light (screen right). armL is the hand on the light side, armR holds the Compass"""
    q=lambda **k:k
    A=q(root=(9,0,0),torso=7,head=9,armL=76,foreL=34,armR=-62,foreR=-46,h_compass=64,crest=16,earL=14,earR=-16)       # thrown back, a hand against the light
    A2=dict(A,root=(12,0,0),head=13,armL=82)
    B=q(root=(3,0,0),torso=4,head=-13,armL=62,foreL=92,armR=-70,foreR=-58,h_compass=66,crest=-4)                     # what have I done: looks at the Compass
    E=q(root=(8,6,0),torso=8,head=-8,armL=20,foreL=40,armR=-56,foreR=-50,h_compass=66,crest=10,earL=12,earR=-14)      # makes room for the rabbit
    F=q(root=(-7,-8,0),torso=-8,head=-6,armL=74,foreL=6,armR=-30,foreR=-34,h_compass=70,crest=-8)                    # a hand out after it: wait
    G=q(root=(-2,-4,0),torso=-3,head=-13,armL=34,foreL=10,armR=-24,foreR=-26,h_compass=74,crest=-12)                 # nobody looked. the hand sinks
    H=q(root=(10,8,0),torso=9,head=10,armL=78,foreL=96,armR=-74,foreR=-70,h_compass=60,crest=16,earL=16,earR=-18)     # the cavalry
    J=q(root=(5,4,0),torso=6,head=-4,armL=66,foreL=98,armR=-66,foreR=-60,h_compass=66)
    pose=pick(p,[(0,A),(1.125,A2),(1.25,A),(1.75,B),(2.25,E),(2.875,F),(3.625,G),(4.375,H),(5.25,J),(5.5,H)])
    face=pick(p,[(0,'shock'),(1.75,'worry'),(2.25,'shock'),(2.5,'wonder'),(2.875,'worry'),(3.625,'sad'),(4.375,'shock'),(5.5,'worry'),(6.0,'shock')])
    sw=pick(p,[(0,dict(eyes='wide')),(1.75,dict(eyes='right')),(2.25,dict(eyes='down')),(2.875,dict(eyes='left')),(3.625,dict(eyes='down')),(4.375,dict(eyes='wide')),(5.5,dict(eyes='left'))])
    return pose,face,sw
def fool_item(p):
    ps,f,sw=foolpose(p); return (S_[0].fool,TX-34,TY+16,FH,dict(pose=add(dangle(p,1.6,1.5),ps),face=f,swap=sw,flip=True,show=('robe','crown','compass'),seed=2,parts_fx=dict(robe=dict(wave=(20,760,-p*9,1),wave_pin='top'),crown=dict(glint=.5))))
def tower_far(S,p,x,y,k,L,**lk):
    """the same tower and the same Fool, small, at the edge of the tear: this is where the Marotte is going. (x,y) = middle of the wheel"""
    with S.group(keep=True) as g:
        S.sprite(S.twb,x,y-150*k,w=660*k,anchor=(.5,0)); i=int(p*8+.01)//5%3
        q=[dict(root=(9,0,0),head=9,armL=76,foreL=34,armR=-62,foreR=-46,h_compass=64),dict(root=(3,0,0),head=-10,armL=62,foreL=92,armR=-70,foreR=-58,h_compass=66),dict(root=(-6,-6,0),head=-6,armL=74,foreL=6,armR=-30,foreR=-34,h_compass=70)][i]
        S.fool.draw(x-34*k,y+16*k,FH*k*1.12,t=p,pose=add(dangle(p,1.4,1.5),q),face=('shock','worry','sad')[i],flip=True,show=('robe','crown','compass'),seed=2); S.sprite(S.twf,x,y-150*k,w=660*k,anchor=(.5,0))
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps(); dropsh(S,g,(9,14),.42,S.hm,2.6)
    lit(S,g,L,**{**dict(rw=4,rim=.6,dark=.16,wash=.12,amb=(.86,.76,.78)),**lk})
def rabbit1(t,p):
    """where the rabbit is: (layer, x, y, h, pose, face, rot). layer 0 behind the tower, 1 on the tower in front of him, 2 on the road"""
    f='calm'; ear=lambda a,b:dict(earL=a,earR=b); h=292; bx=TX-196
    if p<1.75:
        y=keys(p,[(1.125,TY+190),(1.25,TY+118),(1.375,TY+70,ease_out),(1.5,TY+66),(1.625,TY+30)],lambda u:u); return 0,bx,y,h,ear(-14 if p<1.5 else 10,12),'blink' if abs(p-1.5)<.01 else 'calm',0
    if p<2.75:
        n=round((p-1.75)*8); x=lerp(bx+26,TX+168,n/7); y=TY+[8,50,58,60,60,58,54,44][n]; return 1,x,y,h+6,dict(root=(-6,0,-30,.96,1.07),legL=-16,legR=18,**ear(22,-20)) if n==0 else dm.beast_walk(p,2.,1.15),'calm',0
    if p<3.0: n=round((p-2.75)*8); return 2,(TX+262,-196)[n],(TY-6,170)[n],(304,316)[n],dict(root=(-8,0,0,.95,1.08),legL=-18,legR=18,**ear(-24,24)),'calm',(-4,8)[n]
    if p<3.625+D:
        n=round((p-3.0)*8); x=(-140,-140,-96,-52,-20)[min(n,4)]; sq=.84 if n==0 else 1.05 if n==1 else 1.; f=pick(p,[(3.0,'calm'),(3.5,'front'),(3.875,'front_blink'),(4.0,'front')])
        w=dm.beast_walk(p,2.,1.1) if 1<n<4 else dict(root=(0,0,0,2-sq,sq),**ear(*pick(p,[(3.0,(-18,16)),(3.125,(8,-7)),(3.25,(0,0)),(4.125,(-10,10)),(4.25,(-15,16))]))); return 2,x,318,330,w,f,0
    # the lance arrives
    u=p-3.625-D
    if u<.375: return 2,(-20,6,20)[int(u*8+.01)],(236,150,250)[int(u*8+.01)],332,dict(legL=-18,legR=18,armR=-15,root=(6,0,0,.95,1.08),**ear(-24,24)),'front_shock',(4,10,6)[int(u*8+.01)]
    v=u-.375; hp=dm.hop(v+.0,1.9,95); s=v/1.35; return 2,lerp(30,1250,s**1.15),lerp(318,640,s),lerp(335,640,s),hp,'shock',4
KN=[dict(t0=2.267+D,rate=1.5,up=2.5,at=[(-800,640,430,-6),(-540,556,430,-6),(-252,530,430,-5),(-205,338,440,-4),(80,408,545,8),(480,530,700,10),(950,680,840,10)]),
    dict(t0=2.933+D,rate=1.5,up=2.5,at=[(-900,700,390,-6),(-520,640,390,-6),(-270,545,390,-7),(-215,326,400,-4),(-30,384,470,6),(250,455,580,10),(640,560,740,10)]),
    dict(t0=3.6+D,rate=1.5,up=2.5,at=[(-500,700,370,-6),(-330,640,370,-6),(-290,540,370,-8),(-225,322,375,-5),(-130,350,430,3),(60,400,520,8)])]
def knights(t,p):
    """three riders up behind the lip, over it, down to the right, at a snail's charge. returns (behind?,args)"""
    out=[]
    for i,k in enumerate(KN):
        if p<k['t0']: continue
        c=min(crawl_k(p-k['t0'],k['rate']),len(k['at'])-1.001); j=int(c); f=c-j; x,y,h,ro=[lerp(q,w,f) for q,w in zip(k['at'][j],k['at'][j+1])]; out.append((c<k['up'],i,x,y,h,ro,k['rate'],k['t0']))
    return out
def lip(S,t):
    p=step(t); S.hm=None; S_[0]=S
    z=keys(t,[(0,1.34),(1.6,1.56),(2.3,1.52),(3.5,1.27),(4.35,1.30),(5.0,1.0,ease_out),(6.5,.96)]); cx=keys(t,[(0,-300),(1.6,-345),(2.3,-330),(3.5,-205),(4.35,-200),(5.0,-30,ease_out),(6.5,10)]); cy=keys(t,[(0,-90),(1.6,-118),(2.3,-96),(3.5,8),(4.35,12),(5.0,20,ease_out),(6.5,36)]); S.camera(cx,cy,0,z); shake(S,t,3.625+D,7)
    for i in range(4): shake(S,t,4.95+.5*i,3.5)
    sky(S,140,150,2700,bright=.92); wh=1-smooth(prog(t,.08,1.0)); L=S.project(-110,-330); r=rabbit1(t,p); kn=knights(t,p)
    with S.group(keep=True) as g:
        rift(S,H1[0],H1[1]+430,900,white=wh,side=1.); ghosts(S,t,p); it=[]
        for be,i,x,y,h,ro,rate,t0 in kn[::-1]:
            if be: it.append((S.snail_knight,x,y,h,dict(flip=True,rot=ro,pose=dm.charge(p-t0,rate),face='angry',seed=20+i)))
        wave(S,p,it,L,None,0,drop=0,amb=(.80,.74,.94),wash=1.,rim=1.,dark=.10)
    if getattr(S,'cpu',0):
        with S.group(keep=True) as m: S.disc(H1[0],H1[1],H1[2],(1,1,1))
        S.layer(g,mask=m['tex'])
    else: S.hm=tear(S,H1[0],H1[1],H1[2],t,.85,5,g)
    S.sprite(P+'road_lip.png',(BOX1[0]+BOX1[2])/2,(BOX1[1]+BOX1[3])/2,w=BOX1[2]-BOX1[0],tint=(1.,.985,.99)); rm=road_mask(S,'road_lip',BOX1)
    if not getattr(S,'cpu',0): pour(S,S.project(-110,120),760,.42,mask=rm['tex'])
    dusk(S,.42)
    rb=(S.rabbit,r[1],r[2],r[3],dict(pose=r[4],face=r[5],rot=r[6],seed=3)); tw=lambda im:S.sprite(im,TX,TY-150,w=660,anchor=(.5,0))
    # the broken tower at the edge of the tear, and him on it
    if r[0]==0 and p>=1.125: wave(S,p,[rb],L,None,0,drop=0,hm=S.hm,rw=5)
    with S.group(keep=True) as gb: tw(S.twb)
    if not getattr(S,'cpu',0): gb['tex'].build_mipmaps(); dropsh(S,gb,(16,26),.40,S.hm,3.2)
    lit(S,gb,L,rw=5,rim=.7,dark=.12,amb=(.92,.86,.88)); foot_at(S,TX-34,TY+16,120)
    wave(S,p,[fool_item(p)],L,None,0,hm=S.hm,rw=5,wash=.45,rim=.9,dark=.16,off=(9,14),drop=.34)
    if r[0]==1: foot_at(S,r[1],r[2],64); wave(S,p,[rb],L,None,0,hm=S.hm,rw=5,wash=.5,off=(8,12))
    with S.group(keep=True) as gf: tw(S.twf)
    if not getattr(S,'cpu',0): gf['tex'].build_mipmaps(); dropsh(S,gf,(22,34),.46,S.hm,3.4)
    lit(S,gf,L,rw=6,rim=.75,dark=.22,amb=(.90,.83,.86))
    it=[]
    for be,i,x,y,h,ro,rate,t0 in kn[::-1]:
        if not be: it.append((S.snail_knight,x,y,h,dict(flip=True,rot=ro,pose=dm.charge(p-t0,rate),face='angry',seed=20+i)))
    if r[0]==2: it=it+[rb]
    if t>.7: gust(S,t,(-110,-330),11,420,1250,86,(5,100),2.6,3)
    for a in it: wave(S,p,[a],L,rm,.46,hm=S.hm)
    S.post.update(fade=1-smooth(prog(t,0.,.5)),fcol=VIO,vig=.38,vcol=(.22,.16,.36),bloom=.42,paper=.22,sat=1.06)
def foot_at(S,x,y,w): S.points([(x,y)],[(w*2.2,w*.44)],(.04,.02,.07,.55))
POUR='uniform vec2 c; uniform float r; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.)-c; q.y*=q.y>0.?.9:1.; float d=length(q)/r; float a=atan(q.x,q.y); float n=vnoise(vec2(a*7.,T*.35))*.5+vnoise(vec2(a*19.,T*.6+3.))*.5; vec3 k=mix(vec3(.72,.55,1.),vec3(.55,.85,1.),smoothstep(.4,.7,n)); return vec4(k*exp(-d*2.1)*(.62+.75*smoothstep(.35,.8,n)),1.); }'
def pour(S,c,r,k,mask=None):
    """light spilling down the page in slow shafts"""
    if getattr(S,'cpu',0): return
    with S.group(mask=mask,opacity=k,blend='screen'): S.shader(POUR,dict(c=(c[0],c[1]),r=r),res=.5)
# ------------------------------------------------ 6 - 9.25: the musicians
WARM=dict(elephant=dict(tint=(1.36,1.10,.86)),bull=dict(tint=(1.46,1.05,.74),sat=1.05),cat=dict(tint=(1.6,1.12,.78),sat=.9),centaur=dict(tint=(1.6,1.1,.72)),snail_knight=dict(tint=(1.25,1.05,.85)),wolf=dict(tint=(1.2,1.0,.85)))
BOX2=(-1200,60,1200,640); BLAST=7.95
def ground2(x): return 352+.088*x+8*math.sin(x*.004)
def band(S,t):
    p=step(t); S.hm=None; cx=keys(t,[(6,-90),(9.25,70)],lambda u:u); S.camera(cx,0,0,1.02); shake(S,t,BLAST,8,.7); sky(S,120,0,2400,img=S.sky2,bright=.80,z=260)
    rift_corner(S,t,-880,-360,690,.8)
    # gold stars that hang ahead of the trumpet, then fall off the page
    stars2(S,t,p); 
    S.sprite(P+'road_side.png',0,350,w=2400); rm=road_mask(S,'road_side',BOX2); pour(S,S.project(-880,-300),1500,.34)
    stop=min(p,7.375); x0=lerp(-330,95,prog(stop,6.0,7.375)); st=p>=7.375; L=S.project(-880,-360)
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
        it.append((getattr(S,n),X,ground2(X)+(8 if i%2 else -14),h,dict(pose=q,face=fc,seed=40+i,**WARM.get(n,{}))))
    X=x0; it.append((S.bull,X,ground2(X)+26,640,dict(pose=bull,face=f,seed=46,**WARM['bull'])))
    dusk(S,.38); wave(S,p,it,L,rm,.44,shk=.8,hm=S.hm,amb=(1.10,1.07,1.05))
    stars2(S,t,p,front=True); gust(S,t,(-1010,-560),7,560,2300,80,(8,62),3.0,5)
    # leaves of the border near the lens
    fore2(S,t,p)
    S.post.update(vig=.42,vcol=(.24,.20,.40),bloom=.40,paper=.28,sat=1.06)
def rift_corner(S,t,x,y,r,k,side=-1.):
    with S.group(keep=True) as g: rift(S,x,y,r*1.15,side=side)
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
    p=step(t); S.hm=None; z=keys(t,[(9.25,1.62),(10.0,1.56),(10.75,1.0),(11.5,1.03)]); S.camera(keys(t,[(9.25,400),(10.0,430),(10.75,0),(11.5,-20)]),keys(t,[(9.25,-150),(10.0,-120),(10.75,0),(11.5,16)]),0,z); sky(S,0,0,2300,bright=.86)
    with S.group(keep=True) as g: rift(S,H3[0],H3[1],H3[2]*1.2,side=1.); tower_far(S,p,-585,-14,.235,S.project(H3[0],H3[1]),rw=3)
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
    S.post.update(vig=.40,vcol=(.24,.20,.40),bloom=.42,paper=.28,sat=1.06)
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
        it.append((getattr(S,n),x,y,h*k,dict(pose=ps,flip=fl,seed=60+i,face='happy' if i%3==0 else None,**WARM.get(n,{}))))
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
    n=130; hd=1.0; us=np.linspace(0,hd,n); Pt=np.array([ribpt(u,p) for u in us]); T_=np.gradient(Pt,axis=0); T_/=np.maximum(np.hypot(*T_.T),1e-6)[:,None]; N=np.stack([-T_[:,1],T_[:,0]],1); s=np.r_[0,np.cumsum(np.hypot(*np.diff(Pt,axis=0).T))]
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
    if p<10.5: return
    a=p-10.5; hopn=a*2.0; G=508; f=hopn%1; j=math.sin(math.pi*min(1,f/.75)) if f<.75 else 0; k=math.floor(hopn)+smooth(min(1,f/.75)); x=560-k*150; y=G-j*70; sq=.88 if f>=.75 else 1.04
    wave(S,p,[(S.mar,x,y,250,dict(rot=-8+14*(f-.4)*(1 if f<.75 else 0),face='worry',squash=sq,pose=dict(crest=-16*j+8,earL=18*j-6,earR=-18*j+6,thread=16*math.sin(p*7)),seed=8))],L,None,0,rw=4,amb=(1.08,1.02,.98))
# ------------------------------------------------ 11.5 - 13: the Marotte against the stream
#        x    jump rot  squash face
AG=[(690,46,-14,1.05,'worry'),(560,0,-4,.84,'worry'),(545,0,2,.90,'worry'),(420,80,-16,1.07,'concentrate'),(320,0,-4,.86,'shock'),(375,30,22,1.05,'shock'),(445,8,35,.98,'shock'),(500,0,25,.92,'angry'),(505,0,-6,1.02,'angry'),(500,0,3,.84,'angry'),(400,96,-18,1.08,'concentrate'),(250,0,-3,.85,'concentrate')]
def against(S,t):
    p=step(t); S.hm=None; n=min(len(AG)-1,int((p-T35)*8+.01)); u=(p-T35); S.camera(keys(t,[(T35,120),(T4,60)],lambda v:v),34,0,1.13); sky(S,60,20,2400,bright=.80,z=200); rift_corner(S,t,-420,-250,700,.8,side=.8); L=S.project(-420,-250); tower_far(S,p,-600,-14,.42,L)
    S.sprite(P+'road_side.png',0,350,w=2400); rm=road_mask(S,'road_side',BOX2); pour(S,L,1500,.34,mask=rm['tex']); dusk(S,.30); shake(S,t,T35+.625,8,.4)
    far=[('cock',-1000,262),('sheep',-650,300),('cat',-250,336),('wolf',170,340),('dog',760,330)]
    wave(S,p,[(getattr(S,a),x+300*u,ground2(x+300*u)-22,h,dict(pose=dm.beast_walk(p+i*.3,2.),seed=80+i,face='happy' if i%2 else 'calm',**WARM.get(a,{}))) for i,(a,x,h) in enumerate(far)],L,rm,.40,shk=.7,hm=S.hm,amb=(1.02,1.,1.))
    ex=EX0+EXV*u; wave(S,p,[(S.elephant,ex,470,820,dict(pose=add(dm.beast_walk(p,2.),dict(trunk=-6)),face='calm',seed=71,**WARM['elephant']))],L,rm,.46,shk=.7,hm=S.hm,rw=8,off=(18,28),amb=(1.06,1.,.98))
    gust(S,t,(-420,-250),8,460,1900,84,(0,120),2.8,6); x,j,ro,sq,f=AG[n]; gy=496+(14 if n in(6,7,8,9) else 0); foot_at(S,x,gy,70*(1-j/160)); q=dict(crest=-.14*j+(-14 if ro>20 else 6),earL=.2*j-6+(16 if ro>20 else 0),earR=-.2*j+6-(16 if ro>20 else 0),thread=18*math.sin(p*7),head=(-.35*ro))
    wave(S,p,[(S.mar,x,gy-j,770,dict(rot=ro,face=f,squash=sq,pose=q,seed=8))],L,None,0,rw=8,hm=S.hm,off=(16,24),drop=.42,amb=(1.10,1.03,.98))
    S.post.update(vig=.42,vcol=(.24,.20,.40),bloom=.40,paper=.28,sat=1.06)
EX0,EXV=-390,960.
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
    p=step(t); S.hm=None; cx=keys(t,[(13,-90),(14.75,70),(15.2,70),(17.0,0)]); S.camera(cx,0,0,1.); shake(S,t,15.0,4,.4); shake(S,t,15.5,6,.4); shake(S,t,16.0,8,.4); shake(S,t,16.5,8,.4); sky(S,0,-40,2400,bright=.80,z=200); rift_corner(S,t,-1120,-420,520,.7)
    margin(S,400,p); S.sprite(C+'bar.png',0,392,h=112,shadow=.5,shadow_off=(4,16)); pour(S,S.project(-1120,-420),1500,.34)
    L=S.project(-1120,-420); H=620
    x=keys(p,[(13,-560),(13.25,-430),(13.375,-410),(13.75,-210),(13.875,-190),(14.25,10),(14.375,30),(14.75,230),(14.875,245),(15.75,245),(16.125,60,ease_out),(18,40)],lambda u:u); n=sum(p>=b-1e-6 for b in BITE); k,tp=vk(S,TIPX[n])
    trotting=p<14.8
    if trotting: pose=add(dm.trot(p,2.2),dm.chomp(p-12.94,2.0))
    else: gulp=pick(p,[(14.8,.93),(15.0,1.06),(15.125,.97),(15.25,1.)]); pose=dict(root=(0,0,0,2-gulp,gulp),head=pick(p,[(14.8,-30),(15.25,-10),(15.75,6),(16.25,-2)]),flames=4*math.sin(p*8),demon=(0,0,-6*(p>15.7)),woman=(0,0,-14*(p>15.7)),legL=14*math.sin(p*20)*(15.75<=p<16.25),legR=-14*math.sin(p*20)*(15.75<=p<16.25),legL2=-14*math.sin(p*20)*(15.75<=p<16.25),legR2=14*math.sin(p*20)*(15.75<=p<16.25))
    fc=pick(p,[(0,'calm'),(13.25,'happy'),(13.5,'calm'),(13.75,'happy'),(14.0,'calm'),(14.25,'happy'),(14.5,'calm'),(14.75,'happy'),(15.0,'smug'),(15.25,'us'),(15.5,'blink'),(15.625,'us'),(15.75,'shock')])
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
    if t>=15.6: giant(S,t,p,L)
    q=prog(t,16.6,17.5); S.post.update(vig=.40*(1-q),vcol=(.24,.20,.40),bloom=.42,paper=.28+.17*q,sat=1.06-.01*q,contrast=1.+.02*q)
HF=1540*3600/1574.    # the snail's height at which its shell is exactly shell_fill(3600)
VSH=1400.             # px per second: the spiral centre moves left in a straight line at this speed, and s11 carries it on
def giant(S,t,p,L):
    """slides past the lens at one steady speed while the lens falls into the spiral. At t=18.0 the centre would be exactly at (0,0); s11 goes on with x=-VSH*t"""
    S.camera(0,0,0,1); X=VSH*(18.0-t)
    if t>=17.6: S.shake=(0,0); dm.shell_fill(S,3600,x=X,screen=True); return
    zq=smooth(prog(t,16.3,17.5)); H=1480*(HF/1480)**zq; dx,dy=dm.spiral_offset(H); Y=lerp(300,0,smooth(prog(t,16.4,17.4))); q=smooth(prog(t,16.4,17.3)); a=.5*(1-q)
    S.shake=(S.shake[0]*(1-q),S.shake[1]*(1-q)); ps=dm.snail_crawl(p,1.0,a); ps['shell']=0; ps['foot']=0        # the shell itself does not rock: one steady slide
    wave(S,p,[(S.snail,X-dx,Y-dy,H,dict(pose=ps,face=pick(p,[(0,'us'),(16.375,'blink'),(16.5,'us')]),jitter=.4*(1-q),seed=1))],L,None,0,off=(26,44),drop=.42*(1-.3*q),rw=13,rim=.85*(1-q),wash=.7*(1-q),dark=.26*(1-q),hem=.8*(1-q),amb=(1.,1.,1.))
    k=smooth(prog(t,17.1,17.5))
    if k>0: dm.shell_fill(S,1574*H/1540,x=X,y=Y,opacity=k,screen=True)
def draw(S,t):
    if t<T2: lip(S,t)
    elif t<T3: band(S,t)
    elif t<T35: quarrel(S,t)
    elif t<T4: against(S,t)
    else: border(S,t)

