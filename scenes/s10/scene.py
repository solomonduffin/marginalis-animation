"""s10 THE FLOOD, 18 s. One painted page (starry lapis, torn open), one skin road out of the hole.
0-6.5 the lip: the Fool on the broken top of his tower sees what he did; a rabbit walks past him; the snail cavalry. 6.5-9 the musicians. 9-12.75 the tug of war over the scroll of music, then the wide view. 12.75-14.75 the Marotte against the stream. 14.75-18 the hellmouth eats the border; the giant snail, whose shell never stops."""
import sys,os,skia; sys.path.insert(0,"scenes/s10")
from world import *
DUR=30.5
from act1 import act1,END
CAST=('snail','snail_knight','rabbit','rabbit_horn','rabbit_spear','hellmouth','dog','pig','cat','bull','elephant','cock','sheep','centaur','boar','neck','knight','snailman')
HH=('sulker','stocking','whome','violet','helper','golden','lute','sitter','sewer','worrier','laundry','giant','simurgh')
def setup(S):
    for n in CAST+HH: setattr(S,n,Puppet(S,'assets/cut/cast/'+n))
    for n,q in (('stocking','legL'),('stocking','legR'),('stocking','torso'),('stocking','tail'),('sulker','legs'),*(('bull',q) for q in('body','head','horn','armR','legL','legR','tail')),*(('cat',q) for q in('body','armR','legL','legR','tail'))): getattr(S,n).parts[q]['img']=f'../../s10/clean_{n}_{q}.png'
    S.stocking.parts['hip']=dict(img='../../s10/hip.png',pivot=[80,90],z=.5,parent='torso',at=[252,545])
    for n in('body','staff'): S.elephant.parts[n]['img']=f'../../s10/eleph_{n}.png'
    S.stocking.parts['legR']['pivot']=[S.stocking.parts['legR']['pivot'][0]+60,S.stocking.parts['legR']['pivot'][1]]
    S.cat.parts['drum']['img']='../../s10/cat_drum.png'
    S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]; dm.SHELL=C+'shell_big.png'      # the painted shell (bake_shell.py); s11 uses the same one
    S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=Puppet(S,'assets/cut/fool/motley'); S.fool.parts['foreLo']['img']='../../s10/foreL_halt.png'; S.twb=S.tex(C+'tower_back.png'); S.twf=S.tex(C+'tower_front.png'); S.skyt=S.tex(P+'sky.jpg'); S.sky2=S.tex(P+'sky2.jpg'); S.sky3=S.tex(P+'sky3.jpg'); S.golden.parts['head']['faces'].update({n:f'../../s10/golden_{n}.png' for n in('wide','half','oh')}); S.scroll=S.tex(C+'scroll.png'); S.helper.parts['body']['img']='../../s10/tug_angel_body.png'; q=S.helper.parts['head']; q['z']=-.5; q['img']='../../s10/tug_angel_head.png'; q['faces']={n:'../../s10/tug_angel_head'+('' if n=='calm' else '_'+n)+'.png' for n in q['faces']}; [S.tex(C+f[10:]) for f in q['faces'].values()]; [S.tex(C+f'tug_{w}_{n}.png') for w in('devil','angel') for n in('limb','thumb','palm','tips','fist','open')]; S.tex(C+'tug_folds.png'); S.bare=S.tex(C+'scroll_bare.png'); S.ivy=names('ivy'); S.vin=plan(S,VP,seed=7,width=300,style='ivy'); S.viv=plan(S,VM,seed=3,width=230,style='ivy')
    S.fool2=Puppet(S,'assets/cut/fool/motley'); [S.fool2.parts[n].update(z=z) for n,z in(('armR',8.3),('foreR',9.2),('foreRo',9.2),('tasB',8.25))]      # both arms before the robe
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
# ------------------------------------------------ 0 - 6: the lip
BOX1=(-1000,120,1300,760); H1=(-110,-790,1000.)
def crawl_k(t,rate): n=math.floor(t*rate); u=(t*rate)%1; return n+(0 if u<.6 else smooth((u-.6)/.4))
def riders(S,k,x,y,h,ro,c,pose,fx):
    """the three of the cavalry, each his own: k 0 the knight on the blue snail, 1 a knight on a red one, 2 a hare with a boar spear on a brown garden snail"""
    if k<2: return [(S.snail_knight,x,y,h,dict(flip=True,rot=ro,pose=pose,seed=20+k,face='angry',**({} if k==0 else dict(parts_fx=dict(shell=dict(tint=(2.0,.86,.46)),rider=dict(tint=(1.25,.92,.70)),lance=dict(tint=(1.3,.85,.6))))),**fx))]
    hs=h*.66; r=math.radians(ro); a,b=-.215*hs,-.755*hs; bob=pose.get('rider',(0,0,0)); q={n:v for n,v in pose.items() if n not in('rider','lance','riderhead','shield')}
    return [(S.rabbit_spear,x+a*math.cos(r)-b*math.sin(r),y+a*math.sin(r)+b*math.cos(r)+bob[2],h*.52,dict(air=True,rot=ro+8+bob[0],pose=dict(spear=34,legL=-16,legR=-14,armR=-8,earL=10*math.sin(c*9),earR=-9*math.sin(c*9)),seed=27,face='angry',**fx)),(S.snail,x,y,hs,dict(flip=True,rot=ro,pose=q,seed=22,face='angry',**fx))]
def ghosts(S,t,p,L):
    """what is coming: the same three riders, sharp cut paper against the light. They grow out of the white heart, come down, and march in behind the lip, where the first lance pokes up"""
    if p<.5 or p>=4.5: return
    g=keys(p,[(.5,.035),(.625,.075),(.75,.12),(.875,.17),(1.0,.215),(2.0,.34),(3.25,.50),(4.375,.62)],lambda u:u); cx=keys(p,[(.5,-104),(.625,-92),(1.0,20),(2.0,110),(3.25,120),(4.375,-40)],lambda u:u); cy=keys(p,[(.5,-322),(.625,-312),(1.0,-215),(2.0,-150),(3.25,-72),(3.875,-34),(4.375,640,ease_in)],lambda u:u)
    it=[]
    for k,x,y,h in ((2,-610,-30,560),(1,-60,20,640),(0,560,80,760)): it+=riders(S,k,cx+x*g,cy+y*g,h*g,0,p+k,dm.charge(p+.4*k,1.2),dict(jitter=.6))
    with S.group(keep=True) as gg:
        for q,x,y,h,k in it: k={a:b for a,b in k.items() if a!='air'}; q.draw(x,y,h,t=p,**k)
    lit(S,gg,L,amb=(.40,.25,.60),rw=5,rim=.95,dark=.0,hem=0,inhole=True,rr=3.6)
T2,T3,T35,T4=6.5,9.0,12.75,14.75; D=.75
# ------------------------------------------------ the Fool on what is left of his tower
TX,TY=-575,92; FH=480
def foolpose(p):
    """pose, face, swap. He faces the light (screen right). armL + foreLo is the open hand on the light side, armR holds the Compass"""
    q=lambda **k:k
    A=q(root=(9,0,0),torso=7,head=9,armL=84,foreLo=42,armR=-68,foreR=-40,h_compass=76,crest=16,earL=14,earR=-16)       # thrown back, an open hand against the light
    A2=dict(A,root=(12,0,0),head=13,armL=92,foreLo=52)
    B=q(root=(2,0,0),torso=4,head=-14,armL=52,foreLo=100,armR=-84,foreR=-34,h_compass=112,crest=-6,earL=4,earR=-4)      # what have I done: holds the Compass away from himself and looks at it
    B2=dict(B,head=-17,foreR=-39,h_compass=120)
    E0=q(root=(3,0,0),torso=2,head=2,armL=52,foreLo=(70,0,0,1.25,1.25),armR=-70,foreR=-36,h_compass=88,crest=8,earL=10,earR=-12)
    E=q(root=(-3,4,0),torso=-3,head=6,armL=80,foreLo=(98,0,0,1.5,1.5),armR=-66,foreR=-34,h_compass=80,crest=12,earL=12,earR=-14)       # HALT: the arm straight out, the open palm upright in the clear light. The hare walks past under it
    E2=dict(E,root=(-1,2,0),foreLo=(92,0,0,1.5,1.5))
    E3=dict(E,root=(-4,2,0),head=-10,armL=74,foreLo=(98,0,0,1.5,1.5))
    F=q(root=(-9,-6,0),torso=-9,head=-6,armL=70,foreLo=10,armR=-26,foreR=-30,h_compass=72,crest=-8)                   # an open hand out after it: wait
    F2=dict(F,root=(-11,-10,0),armL=76,foreLo=14)
    G=q(root=(-2,-4,0),torso=-2,head=-15,armL=26,foreLo=2,armR=-26,foreR=-20,h_compass=52,crest=-18,earL=-10,earR=10)  # nobody looked. the hand sinks
    H=q(root=(10,8,0),torso=9,head=10,armL=88,foreLo=58,armR=-80,foreR=-38,h_compass=62,crest=16,earL=16,earR=-18)     # the cavalry
    J=q(root=(5,4,0),torso=6,head=-4,armL=60,foreLo=96,armR=-74,foreR=-38,h_compass=88)
    pose=pick(p,[(0,A),(.75,A2),(.875,A),(1.0,B),(1.5,E0),(1.625,E),(1.75,E2),(1.875,E),(2.375,E3),(2.75,E),(2.875,F),(3.0,F2),(3.125,F),(3.625,G),(4.375,H),(5.25,J),(5.5,H)])
    face=pick(p,[(0,'shock'),(1.0,'worry'),(1.5,'angry'),(2.375,'wonder'),(2.75,'worry'),(3.625,'sad'),(4.375,'shock'),(5.5,'worry'),(6.0,'shock')])
    sw=pick(p,[(0,dict(eyes='wide')),(1.0,dict(eyes='right')),(1.5,dict(eyes='left')),(2.375,dict(eyes='down')),(2.75,dict(eyes='left')),(3.625,dict(eyes='down')),(4.375,dict(eyes='wide')),(5.5,dict(eyes='left'))])
    return pose,face,sw
def fool_item(p):
    ps,f,sw=foolpose(p); return (S_[0].fool,TX-34,TY+16,FH,dict(pose=add(dangle(p,1.6,1.5),ps),face=f,swap=sw,flip=True,show=('robe','crown','compass','openL'),seed=2,parts_fx=dict(robe=dict(wave=(20,760,-p*9,1),wave_pin='top'),crown=dict(glint=.5))))
def tower_far(S,p,x,y,k,L,**lk):
    """the same tower and the same Fool, small, at the edge of the tear: this is where the Marotte is going. (x,y) = middle of the wheel"""
    with S.group(keep=True) as g:
        S.sprite(S.twb,x,y-150*k,w=660*k,anchor=(.5,0)); i=int(p*8+.01)//5%3
        q=[dict(root=(9,0,0),head=9,armL=84,foreLo=42,armR=-68,foreR=-40,h_compass=76),dict(root=(3,0,0),head=-10,armL=52,foreLo=100,armR=-84,foreR=-34,h_compass=112),dict(root=(-6,-6,0),head=-6,armL=74,foreLo=10,armR=-30,foreR=-34,h_compass=70)][i]
        S.fool.draw(x-34*k,y+16*k,FH*k*1.12,t=p,pose=add(dangle(p,1.4,1.5),q),face=('shock','worry','sad')[i],flip=True,show=('robe','crown','compass','openL'),seed=2); S.sprite(S.twf,x,y-150*k,w=660*k,anchor=(.5,0))
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps(); dropsh(S,g,(9,14),.42,S.hm,2.6)
    lit(S,g,L,**{**dict(rw=4,rim=.7,dark=.16,amb=(.94,.86,.86),inhole=True,rr=2.2),**lk})
def rabbit1(t,p):
    """where the rabbit is: (layer, x, y, h, pose, face, rot). layer 0 behind the tower, 1 on the tower in front of him, 2 on the road"""
    ear=lambda a,b:dict(earL=a,earR=b); h=250; bx=TX-206
    if p<1.75:
        y=keys(p,[(1.125,TY+170),(1.25,TY+96),(1.375,TY+52,ease_out),(1.5,TY+48),(1.625,TY+14)],lambda u:u); return 0,bx,y,h,ear(-14 if p<1.5 else 10,12),'blink' if abs(p-1.5)<.01 else 'calm',0
    if p<2.75:
        n=round((p-1.75)*8); x=lerp(bx+30,TX+176,n/7); y=TY+[8,56,68,74,75,70,60,46][n]; return 1,x,y,h+4,dict(root=(-6,0,-30,.96,1.07),legL=-16,legR=18,**ear(22,-20)) if n==0 else bwalk(p,2.,1.1),'calm',0
    if p<3.0: n=round((p-2.75)*8); return 2,(TX+268,-196)[n],(TY-10,170)[n],(268,300)[n],dict(root=(-8,0,0,.95,1.08),legL=-18,legR=18,**ear(-24,24)),'calm',(-4,8)[n]
    if p<3.625+D:
        n=round((p-3.0)*8); x=(-140,-140,-90,-45,-10)[min(n,4)]; sq=.84 if n==0 else 1.05 if n==1 else 1.; f=pick(p,[(3.0,'calm'),(3.5,'blink'),(3.625,'us'),(4.125,'blink'),(4.25,'us')])
        w=bwalk(p,2.,1.1) if 1<n<4 else dict(root=(0,0,0,2-sq,sq),head=(-7 if p>=3.625 else 0),eye=(0,0,0)+((1.5,1.5) if p>=3.625 else (1,1)),**ear(*pick(p,[(3.0,(-18,16)),(3.125,(8,-7)),(3.25,(0,0)),(3.625,(16,-12)),(4.125,(4,-2)),(4.25,(30,6))]))); return 2,x,318,330,w,f,0
    # the lance arrives
    u=p-3.625-D
    if u<.375: return 2,(-20,6,20)[int(u*8+.01)],(236,150,250)[int(u*8+.01)],332,dict(legL=-18,legR=18,armR=-15,head=-8,root=(6,0,0,.95,1.08),**ear(*((58,46),(70,52),(50,30))[int(u*8+.01)])),'shock',(4,10,6)[int(u*8+.01)]
    v=u-.375; hp=dm.hop(v+.0,1.9,95); s=v/1.35; return 2,lerp(30,1250,s**1.15),lerp(318,640,s),lerp(335,640,s),hp,'shock',4
D=.75
KN=[dict(t0=2.267+D,rate=1.5,up=2.5,at=[(-800,640,430,-6),(-540,556,430,-6),(-252,530,430,-5),(-205,338,440,-4),(80,408,545,8),(480,530,700,10),(950,680,840,10)]),
    dict(t0=2.933+D,rate=1.5,up=2.5,at=[(-900,700,390,-6),(-520,640,390,-6),(-270,545,390,-7),(-200,322,400,-4),(120,398,490,7),(430,490,620,10),(800,600,780,10)]),
    dict(t0=3.35+D,rate=1.5,up=2.5,at=[(-560,740,400,-6),(-400,680,400,-6),(-330,560,400,-8),(-150,322,410,-5),(-90,344,440,2),(120,410,520,8)])]
def knights(t,p):
    """three riders up behind the lip, over it, down to the right, at a snail's charge. returns (behind?,args)"""
    out=[]
    for i,k in enumerate(KN):
        if p<k['t0']: continue
        c=min(crawl_k(p-k['t0'],k['rate']),len(k['at'])-1.001); j=int(c); f=c-j; x,y,h,ro=[lerp(q,w,f) for q,w in zip(k['at'][j],k['at'][j+1])]; ro-=30*math.sin(math.pi*f) if j==2 else 0; out.append((c<k['up'],i,x,y,h,ro,k['rate'],k['t0']))
    return out
def lip(S,t):
    p=step(t); S.hm=None; S_[0]=S
    z=keys(t,[(0,1.34),(1.6,1.56),(2.3,1.52),(3.5,1.27),(4.35,1.30),(5.0,1.0,ease_out),(6.5,.96)]); cx=keys(t,[(0,-300),(1.6,-345),(2.3,-330),(3.5,-205),(4.35,-200),(5.0,-30,ease_out),(6.5,10)]); cy=keys(t,[(0,-90),(1.6,-118),(2.3,-96),(3.5,8),(4.35,12),(5.0,20,ease_out),(6.5,36)]); S.camera(cx,cy,0,z); shake(S,t,3.625+D,7)
    for i in range(4): shake(S,t,4.95+.5*i,3.5)
    sky(S,140,150,2700,bright=.92); L=S.project(-110,-330); r=rabbit1(t,p); kn=knights(t,p)
    def ride(be): return [a for bh,i,x,y,h,ro,rate,t0 in kn[::-1] if bh==be for a in riders(S,i,x,y,h,ro,p-t0,dm.charge(p-t0,rate),{})]
    with S.group(keep=True) as g:
        rift(S,H1[0],H1[1]+430,600*math.exp(2.9*(1-smooth(prog(t,.04,.85)))),white=1-smooth(prog(t,.04,.30)),side=1.); ghosts(S,t,p,L)       # the white runs back into its heart
        it=ride(True)
        if it: wave(S,p,it,L,None,0,drop=0,amb=(.86,.78,.92),rim=.95,dark=.10,inhole=True)
    if getattr(S,'cpu',0):
        with S.group(keep=True) as m: S.disc(H1[0],H1[1],H1[2],(1,1,1))
        S.layer(g,mask=m['tex'])
    else: S.hm=tear(S,H1[0],H1[1],H1[2],t,.85,5,g,neat=True)
    S.sprite(P+'road_lip.png',(BOX1[0]+BOX1[2])/2,(BOX1[1]+BOX1[3])/2,w=BOX1[2]-BOX1[0],tint=(1.05,1.02,.98)); rm=road_mask(S,'road_lip',BOX1)
    if not getattr(S,'cpu',0): pour(S,S.project(-110,120),760,.20,mask=rm['tex'])
    dusk(S,.30,-.35)
    rb=(S.rabbit,r[1],r[2],r[3],dict(pose=r[4],face=r[5],rot=r[6],seed=3)); tw=lambda im:S.sprite(im,TX,TY-150,w=660,anchor=(.5,0))
    if t>.7: gust(S,t,(-110,-330),11,420,1250,86,(5,100),2.6,3)
    for a in ride(False): wave(S,p,[a],L,rm,.46,hm=S.hm,contact=.45)
    # the broken tower at the edge of the tear, and him on it
    if r[0]==0 and p>=1.125: wave(S,p,[rb],L,None,0,drop=0,hm=S.hm,rw=5)
    with S.group(keep=True) as gb: tw(S.twb)
    if not getattr(S,'cpu',0): gb['tex'].build_mipmaps(); dropsh(S,gb,(16,26),.40,S.hm,3.2)
    lit(S,gb,L,rw=5,rim=.7,dark=.12,amb=(.96,.90,.90)); foot_at(S,TX-34,TY+16,120)
    wave(S,p,[fool_item(p)],L,None,0,hm=S.hm,rw=5,rim=.9,dark=.10,off=(9,14),drop=.34,amb=(1.05,1.02,1.0))
    if r[0]==1: foot_at(S,r[1],r[2],56); wave(S,p,[rb],L,None,0,hm=S.hm,rw=5,off=(8,12),amb=(1.10,1.05,1.0))
    with S.group(keep=True) as gf: tw(S.twf)
    if not getattr(S,'cpu',0): gf['tex'].build_mipmaps(); dropsh(S,gf,(22,34),.46,S.hm,3.4)
    lit(S,gf,L,rw=6,rim=.75,dark=.22,amb=(.96,.89,.88))
    if r[0]==2: wave(S,p,[rb],L,rm,.46,hm=S.hm,amb=(1.10,1.05,1.0))
    S.post.update(fade=1-smooth(prog(t,0.,.34)),fcol=VIO,vig=.26,vcol=(.30,.22,.36),bloom=.34,paper=.22,sat=1.06)
def foot_at(S,x,y,w): S.points([(x,y)],[(w*2.2,w*.44)],(.04,.02,.07,.55))
POUR='uniform vec2 c; uniform float r; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.)-c; q.y*=q.y>0.?.9:1.; float d=length(q)/r; float a=atan(q.x,q.y); float n=vnoise(vec2(a*7.,T*.35))*.5+vnoise(vec2(a*19.,T*.6+3.))*.5; vec3 k=mix(vec3(.72,.55,1.),vec3(.55,.85,1.),smoothstep(.4,.7,n)); return vec4(k*exp(-d*2.1)*(.62+.75*smoothstep(.35,.8,n)),1.); }'
def pour(S,c,r,k,mask=None):
    """light spilling down the page in slow shafts"""
    if getattr(S,'cpu',0): return
    with S.group(mask=mask,opacity=k,blend='screen'): S.shader(POUR,dict(c=(c[0],c[1]),r=r),res=.5)
# ------------------------------------------------ 6 - 9.25: the musicians
WARM=dict(elephant=dict(tint=(1.16,1.0,.88),contrast=.92,sat=.85),bull=dict(tint=(1.36,1.04,.79),sat=1.),cat=dict(tint=(1.30,1.06,.86),sat=.85),centaur=dict(tint=(1.6,1.1,.72)),snail_knight=dict(tint=(1.25,1.05,.85)))
BOX2=(-1200,60,1200,640); BLAST=7.575; STOP=7.0
def ground2(x): return 352+.088*x+8*math.sin(x*.004)
def band(S,t):
    p=step(t); S.hm=None; cx=keys(t,[(6,-90),(9.25,70)],lambda u:u); S.camera(cx,0,0,1.02); shake(S,t,BLAST,8,.7); sky(S,120,0,2400,img=S.sky2,bright=.80,z=260)
    rift_corner(S,t,-880,-360,690,.62)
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
def rift_corner(S,t,x,y,r,k,side=-1.,seed=11):
    """k: how wide the white heart is, as a part of the hole"""
    with S.group(keep=True) as g: rift(S,x,y,r*k,side=side)
    if getattr(S,'cpu',0): S.disc(x,y,r,(.85,.8,1.))
    else: S.hm=tear(S,x,y,r,t,.9,seed,g,neat=True)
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
def fore2(S,t,p):
    for x,y,h,r,f in((-820,560,330,16,False),(560,640,300,-12,True)): S.sprite('assets/cut/page/sprig_ivy_a.png',x,y,h=h,rot=r+2*math.sin(p*2+x),flip=f,anchor=(.5,.8),z=-420,bright=.46,tint=(.8,.75,1.1),sharp=1.5)
# ------------------------------------------------ 9 - 12.75: the tug of war over the scroll of music
# WHO PULLS: a green devil on the road (right), a white angel in the air (left). WHO SINGS: the big one alone in the bare sky, mouth wide open, red notes out of it. WHO IS HIT: the devil's own friend, alone on the right, when the angel simply opens its hands.
# 9.0-10.75 it is a big two-shot: she leans back on the left, he digs his heels in on the right, the scroll taut between them across the light. 10.75-11.25 the one pull back to the whole page.
BOX3=(-760,60,1300,760); HD_=(390,-22,418.); HW=(-385,-185,372.); REL,HIT=10.0,10.25
def quarrel(S,t):
    p=step(t); S.hm=None; S_[0]=S; e=lambda u:smoother(u); S.camera(keys(t,[(9.0,378),(9.75,392),(9.83,398),(10.25,640,e),(10.75,650),(11.25,60,e),(12.75,52)]),keys(t,[(9.0,90),(9.83,88),(10.25,126,e),(10.75,128),(11.25,10,e),(12.75,14)]),0,keys(t,[(9.0,1.98),(9.75,2.08),(9.83,2.10),(10.25,1.72,e),(10.75,1.76),(11.25,.965,e),(12.75,.985)])); shake(S,t,HIT,10,.4); sky(S,66,0,2470,img=S.sky3,bright=.76)
    q=keys(t,[(10.75,0.),(11.25,1.,e)]); H3=tuple(lerp(a,b,q) for a,b in zip(HD_,HW))        # the light goes back with the page: on the screen it only grows smaller
    with S.group(keep=True) as g:
        rift(S,H3[0],H3[1],H3[2]*.66,side=1.)
        if t>10.75: tower_far(S,p,-585,-14,.235,S.project(H3[0],H3[1]),rw=3)
    if getattr(S,'cpu',0): S.disc(*H3,(.85,.55,.9))
    else: S.hm=tear(S,*H3,t,.9,5,g,neat=True)
    S.hr=S.hm
    # margin and frame
    margin(S,452,p,1.,vy=-40); S.sprite(C+'bar2.png',-60,452,h=74,anchor=(.5,.5),shadow=.45,shadow_off=(4,12))
    S.sprite(P+'road_wide.png',(BOX3[0]+BOX3[2])/2,(BOX3[1]+BOX3[3])/2,w=BOX3[2]-BOX3[0]); rm=road_mask(S,'road_wide',BOX3); pour(S,S.project(H3[0],H3[1]),900,.22,mask=rm['tex']); L=S.project(H3[0],H3[1])
    if S.hm:        # paper shadows fall never on the light, but always on the road that runs in front of it
        with S.group(keep=True) as S.hr:
            with S.group(mask=rm['tex'],invert=True): S.layer(S.hm)
    parade3(S,t,p,rm,L); gust(S,t,(H3[0],H3[1]),13,250,1500,64,(-50,150),3.2,8); tug(S,t,p,rm,L); marotte3(S,t,p,L)
    S.post.update(vig=.24,vcol=(.28,.23,.40),bloom=.34,paper=.26,sat=1.06)
MID=[(-430,112,46),(-350,143,66),(-230,160,86),(-60,186,112),(180,212,150),(440,258,196),(700,340,262),(930,470,350),(1180,640,460)]
def onroad(u):
    x=clamp(u)*(len(MID)-1.001); i=int(x); f=x-i; return tuple(lerp(a,b,f) for a,b in zip(MID[i],MID[i+1]))
def parade3(S,t,p,rm,L):
    if p<HIT: return            # nobody else is in the two-shot
    """the rest of the parade queues behind the quarrel"""
    who=['rabbit_horn','boar','neck','pig','centaur','dog','snail','cat','sheep','rabbit','sheep']; it=[]
    for i,n in enumerate(who):
        u=.355-i*.092+(p-9.0)*.018+.09*prog(p,11.0,12.75)
        if u<=0.01 or u>=1: continue
        x,y,h=onroad(u); fl=n in('snail_knight','neck','snail'); k=.62 if n in('snail','boar') else 1.
        see=i<4 and HIT<=p<HIT+.75; p_=HIT if see else p        # the first four stop and stare at the blow
        ps=dm.snail_crawl(p+i) if n=='snail' else dm.gallop(p_+i*.3) if n in('centaur','boar') else bwalk(p_,1.7,1.,i*.21)
        if see: ps=add(ps,dict(earL=34,earR=-30,armR=22) if n=='rabbit_horn' else dict(head=-8))
        it.append((getattr(S,n),x,y,h*k*1.28,dict(pose=ps,flip=fl,seed=60+i,face='shock' if see else 'happy' if i%3==0 else None,**WARM.get(n,{}))))
    wave(S,p,grounded(S,p,it[::-1]),L,rm,.42,shk=.7,rw=4,hm=S.hm)
def tugstate(p):
    """everything in the tug of war at pose time p. devil: (x, y, lean of the body, face, front leg, back leg, lift). angel: (x, y, lean, face)"""
    k=int(round((p-9.0)*8)); pull=[20,34,40, -14,-34,-42, 26,54][k] if k<8 else 0; o=dict(pull=pull,free=p>=REL,k=k)
    D_=[(588,350,15,'effort',22,-6),(596,350,22,'effort',27,-3),(600,350,25,'effort',29,-2),(578,350,2,'worry',30,6),(562,350,-7,'shock',34,14),(556,350,-9,'worry',34,16),(590,350,26,'effort',24,-6),(602,350,38,'effort',20,-8),
        (606,346,56,'shock',34,-10),(622,306,76,'shock',52,-22),(616,368,92,'shock',-16,14),(618,342,84,'shock',26,-24),(618,368,90,'shock',-8,8)]
    if k<13: o['devil']=D_[k]
    else:
        q=max(0.,1-(p-10.625)/.5); w=14*math.sin(p*17)*q; r=pick(p,[(0,86),(10.875,80),(11.0,60),(11.125,36),(11.25,14),(11.375,2)])
        if p>=11.5: r=4*math.sin(p*4.8)
        o['devil']=(pick(p,[(0,618),(11.0,606),(11.125,594),(11.25,586)]),pick(p,[(0,372),(11.0,366),(11.25,358)]),r,pick(p,[(0,'shock'),(10.625,'worry'),(11.25,'shock'),(11.5,'happy')]),w-2,-w+4)
    A_=[(186,226,-17,'wonder'),(194,226,-11,'wonder'),(200,226,-8,'wonder'),(178,226,-29,'smile'),(166,226,-37,'smile'),(162,226,-39,'blink'),(184,226,-22,'smile'),(190,226,-27,'smile')]
    if k<8: x,y,r,f=A_[k]
    else:
        x,y,r=pick(p,[(0,(186,226,-12)),(10.125,(180,226,-6)),(HIT,(178,226,-3)),(10.875,(226,240,5)),(11.0,(300,262,9)),(11.125,(382,288,10)),(11.25,(424,304,9)),(11.375,(432,306,5))]); f=pick(p,[(0,'smile'),(HIT,'wonder'),(11.125,'smile'),(11.75,'blink'),(11.875,'smile')])
        if p>=11.5: r=3+3*math.sin(p*4.8+.6)
    o['angel']=(x,y,r,f); return o
def tugribbon(p,o,hA,hD):
    """control points of the scroll. Grips: number 5 (angel), number 6 (devil)"""
    q=p-9.0; w=lambda i,a:a*math.sin(q*7+i*1.7); s=o['pull']; f=smooth(prog(p,10.875,11.25)); B=[(-385,-185),(-350,-330),(-250,-385),(-130+.2*s,-318+w(3,5)),(-14+.4*s,lerp(-196,-236,f)+w(4,3))]
    if not o['free']: d=np.array(hD)-np.array(hA); d/=np.hypot(*d); return B+[tuple(hA),tuple(hD),tuple(o['side']),tuple(np.array(o['side'])+np.array([128-.25*s,16+w(7,16)+.2*s]))]        # under his arm and out behind him
    k=int(round((p-REL)*8)); cr=crown(p); H=[(150,-70),(330,34),(530,60),(730,cr-54),(910,cr-68),(1034,cr-22)]        # k 2: the blow, flat on the crown of his head; it stays there while he staggers
    if k<2: g1,g0=np.array(o['g1']),np.array(o['g0']); e=g0-g1; return B+[[(168,-66),(340,64),(540,140)],[(160,-66),(340,56),(600,150)]][k]+[tuple(g1),tuple(g0),tuple(g0+np.array([(46,-74),(28,-178)][k]))]        # he still has the end in his fists and swings it over his head as he falls
    dc=math.exp(-2.2*(p-HIT)); a=smooth(prog(p,10.75,11.125)); wv=[(w(1,4),w(2,8)),(w(2,4),w(3,12)*dc),(0,w(4,14)*dc),(0,0),(0,0),(0,w(7,9))]
    W=[(150,-128+w(1,9)),(330,-52+w(2,12)),(540,-40+w(3,13)),(740,-84+w(4,14)),(920,-74+w(5,16)),(1090,20+w(6,18))]        # afterwards it floats off, over everybody
    return B+[(lerp(h[0]+v[0],z[0],a),lerp(h[1]+v[1],z[1],a)) for h,v,z in zip(H,wv,W)]
FX,FY,FH_=968,362,356        # the friend
def squat(p): return pick(p,[(0,1.),(10.125,1.04),(HIT,.84),(10.375,.91),(10.5,1.03),(10.625,.98),(10.75,1.)])
def crown(p): return FY-.87*FH_*squat(p)        # the top of his head between the horns
def note(S,x,y,z,ro,stem,kind):
    """one square note, painted on a scrap of vellum: 'red' when it is sung, 'ink' when it is knocked off the scroll"""
    if z>.03: S.sprite(C+f"note_{kind}_{'b' if stem else 'a'}.png",x,y,scale=.165*z,rot=ro,anchor=(.5,.3),shadow=.42,shadow_off=(5,9),edge=.4)
def tug(S,t,p,rm,L):
    o=tugstate(p); wing=14*math.sin(p*(19 if not o['free'] else 9)); x,y,r,f=o['angel']; X,Y,R,F,LL,LR=o['devil']
    k=o['k']; back=clamp((r+45)/45) if r<0 else 1.
    # her arms follow the scroll while she holds it; at 10.0 both hands simply open
    ar,al=(-r*.55+2,-r*.55+6) if k<8 else pick(p,[(0,(-14,52)),(10.125,(-9,46)),(HIT,(-4,38)),(10.5,(-2,32)),(10.875,(-4,10)),(11.0,(4,4))])
    wb=26 if k<8 else 10; wing=wb*math.sin(p*(25 if k<8 else 9)); ka=dict(rot=r,face=f,seed=92,pose=dict(wingL=-10+wing*.7,wingR=12-wing*.7,armR=ar,armL=al,head=(-.35*r if k<8 else 4)))
    kd=dict(rot=R,face=F,seed=91,pose=dict(legL=LL,legR=LR,arms=(-R*.30 if k<8 else (-58,-74,-40,-62,-46)[min(k-8,4)] if p<10.875 else 10*math.sin(p*9.6)),head=(-R*.40 if k<8 else (-26,-34,16,-14,8)[min(k-8,4)] if p<10.875 else 5*math.sin(p*9.6)),tail=(26 if 8<=k<13 else 14)*math.sin(p*13)))
    HA,HD=352,352
    yg=grounded(S,p,[(S.stocking,X,Y,HD,kd)])[0][2]
    if k<8: Y=yg
    Ma=S.helper.solve(x,y,HA,ka['pose'],False,r,1.,1.,92,p); Md=S.stocking.solve(X,Y,HD,kd['pose'],False,R,1.,1.,91,p); arm=k<17; hA=hD=None; G=grips(S,o,Ma,Md,p) if arm else None
    if k<8: hA,hD=G['aN'],G['dN']
    # one plays, one sings. The singer has the bare part of the sky for herself; only the blow stops her, for four poses
    hit=p-HIT; hush=0<=hit<.5; n_=int(round(p*8)); gf='oh' if hush else ('wide','wide','half','wide','wide','wide','half','blink')[n_%8]; sw=0 if hush else math.sin(p*2.4); GH=310
    gx,gy=560,-300+152*smooth(prog(p,10.75,11.25))+4*sw; up=(-10 if gf=='wide' else -5 if gf in('half','blink') else 9); gp=dict(armL=16+5*sw,armR=-2-5*sw if not hush else 12,wingL=-19+4*sw,wingR=19-4*sw,head=(up,0,-14,1.5,1.5)); gr=1.6*sw+(5 if hush else 0)
    ch=[(S.lute,-150,60,176,dict(face='blink' if (n_//3)%2 else 'sing',rot=2*math.sin(p*2.4),seed=94,pose=dict(hand=7*math.sin(p*9)))),(S.golden,gx,gy,GH,dict(face=gf,rot=gr,seed=96,pose=gp))]
    if p<HIT: ch=[]             # out of the two-shot: she is heard, not seen
    wave(S,p,ch,L,None,0,rw=5,drop=.36,hm=S.hr,off=(12,24),amb=(1.06,1.02,.98))
    # what she sings comes out of her mouth, small, and grows as it goes
    Mg=S.golden.solve(gx,gy,GH,gp,False,gr,1.,1.,96,p); mx,my=S.golden.point(Mg,'head',286,312)
    for i in range(6):
        a=((p*.55+i/6)%1); born=p-a/.55
        if HIT<=born<HIT+.5: continue           # nothing comes out while she is startled
        note(S,mx+16+330*a,my+2-12*a-24*math.sin(a*8.5),(.80+.50*min(1,a*2.4))*min(1,a*16+.45)*min(1,(1-a)*7),16*math.sin(a*8+i),i%2,'red')
    # the friend: he only stands there. Nobody in front of him, nobody behind him
    sr=pick(p,[(0,0),(9.375,-3),(9.75,2),(REL,-5),(10.125,-8),(HIT,5),(10.375,9),(10.5,-6),(10.625,5),(10.75,-3),(10.875,2),(11.0,0)]); sr=sr+3.5*math.sin(p*4.8) if p>=12. else sr; sf=pick(p,[(0,'peek'),(9.25,'happy'),(9.625,'peek'),(REL,'happy'),(10.125,'shock'),(10.875,'sad'),(11.25,'sulk'),(12.0,'peek'),(12.375,'happy')])
    hd=pick(p,[(0,(0,0,0)),(10.125,(-14,0,-6)),(HIT,(10,0,26,1.12,.80)),(10.375,(6,0,16,1.07,.88)),(10.5,(-8,0,0)),(10.625,(6,0,0)),(10.75,(-4,0,0)),(10.875,(0,0,0)),(11.25,(8,0,0)),(12.0,(-6,0,0))])
    ears=(6*math.sin(p*8),-6*math.sin(p*8)) if hit<0 else (34,-34) if hit<.2 else (-18+16*math.sin(p*25),18-16*math.sin(p*25)) if p<11. else (-26,24)
    friend=lambda:wave(S,p,[(S.sulker,FX,FY,FH_,dict(flip=True,rot=sr,face=sf,squash=squat(p),seed=93,pose=dict(earL=ears[0],earR=ears[1],head=hd,torso=(-7 if hit<0 else 0))))],L,rm,.42,shk=.7,hm=S.hr,amb=(1.10,1.05,1.0))
    def soles():
        if k<9 or p>=11.25: # a shadow under each sole: he stands on the road
            for n in('legL','legR'): u,v=max((S.stocking.point(Md,n,a,b) for a,b in S.stocking.soles[n]),key=lambda q:q[1]); S.points([(u+6,v-3)],[(84,17)],(.05,.02,.06,.62))
    devil=lambda:wave(S,p,[(S.stocking,X,Y,HD,dict(kd,hide=('arms',)) if arm else kd)],L,rm,.42,shk=.7,hm=S.hr,amb=(1.08,1.04,1.))
    if arm: tugarms(S,p,G,'back',L)
    if k<8:
        soles(); dg=devil(); keep=S.hr
        if keep:                # the shadow of the strip falls on him, too
            with S.group(keep=True) as S.hr:
                with S.group(mask=dg['tex'],invert=True): S.layer(keep)
    ribbon(S,p,o,tugribbon(p,o,hA,hD),L,friend)
    if k>=8:
        soles(); devil()
        if arm: tugarms(S,p,G,'mid',L)
    foot_at(S,x+14,y-3,46)
    if 10<=k<13: S.points([(X+60+66*i,384-(k-10)*9-6*(i%2)) for i in range(5)],[(58+16*(k-10),20) for i in range(5)],(.86,.80,.68,.55-.14*(k-10)))
    wave(S,p,[(S.helper,x,y,HA,dict(ka,hide=('armR','armL')) if arm else ka)],L,None,0,rw=5,drop=.36,hm=S.hr,off=(16,30),amb=(1.08,1.03,1.))
    if arm: tugarms(S,p,G,'front',L)
    # the blow knocks notes off the page: up into the bare sky, never over his face or the scroll
    if 0<=hit<.9:
        for i in range(9):
            a=math.radians(-132+12.5*i+7*rnd('na',i)); d=70+130*rnd('nq',i)+(330+260*rnd('nb',i))*hit; note(S,934+math.cos(a)*d*1.15,crown(HIT)-70+math.sin(a)*d+430*hit*hit,1.15*min(1,(.9-hit)*5),700*(hit+.04)*(rnd('nc',i)-.5),i%3==0,'ink')
def limb(S,w,a,b,L1,L2,bend,hw):
    """one painted arm from the shoulder a to the wrist b; the elbow falls to the side `bend` (+1: to the right of the way from a to b)"""
    a,b=np.array(a,float),np.array(b,float); d=max(1.,np.hypot(*(b-a))); k=max(1.,d/(.985*(L1+L2))); L1*=k; L2*=k; e=(b-a)/d; nn=np.array([-e[1],e[0]])*bend; c=(L1*L1-L2*L2+d*d)/(2*d); h=math.sqrt(max(0.,L1*L1-c*c)); E=a+e*c+nn*h
    n=40; q=[]
    for u in np.linspace(0,1,n):
        s=u*(L1+L2); r=min(L1,L2)*.42
        if s<L1-r: v=a+(E-a)*s/L1
        elif s>L1+r: v=E+(b-E)*(s-L1)/L2
        else: f=(s-L1+r)/(2*r); p0,p1=E+(a-E)*r/L1,E+(b-E)*r/L2; v=p0*(1-f)**2+2*E*f*(1-f)+p1*f*f
        q.append(v)
    q=np.array(q); T=np.gradient(q,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); sg=-1 if e[0]<0 else 1; N=N*sg        # light from above on both
    g=np.stack([q-N*hw,q,q+N*hw],1); uv=np.stack([np.repeat(np.linspace(.004,.996,n)[:,None],3,1),np.repeat(np.array([[0.,.5,1.]]),n,0)],-1); S.mesh(C+f'tug_{w}_limb.png',g,uv=uv); return T[-1]
FS=dict(devil=1.10,angel=.84); LB=dict(devil=(54,56,17.),angel=(47,46,19.5))         # size of the fists; arm lengths and half width
def grips(S,o,Ma,Md,p):
    """where the four fists are: N the near hand (rear), F the far hand, one ahead of the other on the tight strip. The one who is winning has bent arms, the other one is pulled straight"""
    k=o['k']; P_=lambda P,M,n,x,y:np.array(P.point(M,n,x,y)); G=dict(k=k,p=p,sdN=P_(S.stocking,Md,'torso',398,178),sdF=P_(S.stocking,Md,'torso',118,170),saN=P_(S.helper,Ma,'body',318,322),saF=P_(S.helper,Ma,'body',436,300))
    if k<8:
        rd_=[88,80,74,106,114,116,86,76][k]; ra=[88,96,100,74,66,64,86,100][k]; u=np.array([1.,.3]); u/=np.hypot(*u)
        for _ in range(4): aF=G['saF']+u*ra+np.array([0,10]); dF=G['sdF']-u*rd_+np.array([0,30]); u=(dF-aF)/np.hypot(*(dF-aF))
        G.update(u=u,aF=aF,aN=aF-u*31,dF=dF,dN=dF+u*40); o['grip']=[G['aF'],G['aN'],G['dF'],G['dN']]; dN=G['dN']; v=P_(S.stocking,Md,'torso',352,380)-dN; o['side']=dN+v*.35+u*np.dot(v,u)*.65+u*16
    elif k<10:
        dF=G['sdF']+np.array([(-52,-62),(-14,-88)][k-8]); dN=dF+np.array([(36,-14),(38,-16)][k-8]); G.update(dF=dF,dN=dN); o.update(tail=1,g1=dF,g0=dN,grip=[dF,dN])
    return G
def hand(S,w,n,q,ang,flip=False,s=1.): S.sprite(C+f'tug_{w}_{n}.png',q[0],q[1],scale=.1*FS[w]*s,rot=ang,flip=flip)
def tugarms(S,p,G,part,L):
    k=G['k']; deg=lambda v:math.degrees(math.atan2(v[1],v[0])); up=lambda v:deg(v)+90.
    def wrist(w,q,ang,sx): c,s_=math.cos(math.radians(ang)),math.sin(math.radians(ang)); vx,vy=23*FS[w]*sx,13*FS[w]; return np.array(q)+np.array([c*vx-s_*vy,s_*vx+c*vy])
    with S.group(keep=True) as g:
        for w in('angel','devil') if part!='mid' else('angel',):
            if w=='angel' and part=='back' and k>=8: continue
            c=w[0]; sx=1 if w=='devil' else -1; L1,L2,hw=LB[w]; sN,sF=G[f's{c}N'],G[f's{c}F']
            if c+'N' in G and (k<8 or c=='d'):
                qN,qF=G[c+'N'],G[c+'F']; an=deg(qN-qF) if c=='d' else deg(qF-qN); bend=-1 if c=='d' else 1
                if part=='back': limb(S,w,sF,wrist(w,qF,an,sx),L1,L2,bend,hw); hand(S,w,'palm',qF,an,sx<0); hand(S,w,'thumb',qN,an,sx<0)
                else: hand(S,w,'tips',qF,an,sx<0); limb(S,w,sN,wrist(w,qN,an,sx),L1,L2,bend,hw); hand(S,w,'fist',qN,an,sx<0)
            else:                       # open and empty
                if c=='a': j=min(k-8,8); vF=[(90,-24),(88,-30),(84,-34),(84,-30),(82,-26),(80,-20),(78,-14),(82,-6),(86,2)][j]; vN=[(84,14),(80,18),(78,16),(76,22),(74,26),(72,30),(70,34),(74,34),(80,34)][j]
                else: j=min(k-10,6); vF=[(-58,-86),(-80,-58),(-52,-86),(-68,-72),(-60,-80),(-84,-52),(-94,-26)][j]; vN=[(18,-96),(-20,-88),(2,-97),(-12,-90),(-6,-94),(-62,-76),(-84,-46)][j]
                for far in((False,) if part=='front' else (True,)):
                    a,v=(sF,vF) if far else (sN,vN); b=a+np.array(v,float); T=limb(S,w,a,b,L1,L2,1 if c=='a' else (-1 if far else 1),hw); ang=up(T)+(0 if c=='a' else (-10 if far else 12)); r=math.radians(ang); s=1.12; q=b+np.array([math.sin(r),-math.cos(r)])*14*FS[w]*s; hand(S,w,'open',q,ang,(c=='a')!=far,s)
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
    dropsh(S,g,(9,16),.34,S.hr if part=='back' else None); lit(S,g,L,rw=4,rim=.18 if part=='front' else .5,dark=.10,hem=.25 if part=='front' else .5,amb=(1.06,1.03,1.))
S_=[None]
def ribbon(S,p,o,ctl,L,mid=None):
    """mid(): who stands between the scroll and its shadow, so that the shadow does not fall on his face"""
    n=170; us=np.linspace(0,1,n); m=len(ctl)-1; Pt=np.array([bez(ctl,u) for u in us])
    if not o['free']:                                      # pulled tight: a straight line from hand to hand, trembling
        f=us*m-5; k=(f>0)&(f<1); a,b=np.array(ctl[5],float),np.array(ctl[6],float); q=f[k][:,None]; nn=np.array([-(b-a)[1],(b-a)[0]])/np.hypot(*(b-a)); Pt[k]=a+(b-a)*q+nn*(np.sin(math.pi*q)*(5 if o['pull']<0 else 2)+1.6*np.sin(q*22+p*40)*np.sin(math.pi*q))
        h=us*m-6; k=h>0; q=(np.clip(h[k],0,2)/2)[:,None]; A,B_,C_=(np.array(ctl[i],float) for i in(6,7,8)); K_=2*B_-(A+C_)/2; Pt[k]=A*(1-q)**2+2*K_*q*(1-q)+C_*q*q        # the loose end: one calm curve from his rear fist, under his arm and out
    T_=np.gradient(Pt,axis=0); T_/=np.maximum(np.hypot(*T_.T),1e-6)[:,None]; N=np.stack([-T_[:,1],T_[:,0]],1); s=np.r_[0,np.cumsum(np.hypot(*np.diff(Pt,axis=0).T))]
    w=1.2+50*smooth_a(us/.62); tw=np.cos(us*13-p*1.6)*.42+.66; tw=np.clip(tw,.2,1.); tight=smooth_a((us-.40)/.12); tw=tw*(1-tight)+1.*tight
    if not o['free']:
        w=w*(1-.46*tight)
        w=w*(1-(.06 if o['pull']<0 else .16)*tight)
    gr=o.get('grip',())          # gathered into folds inside every fist
    for q in gr: dd=np.hypot(*(Pt-np.array(q)).T); w=np.minimum(w,w+(8.2-w)*np.exp(-(dd/30.)**2)*(us>.3))
    if 'side' in o and not o['free']: dd=np.hypot(*(Pt-np.array(o['side'])).T); w=np.minimum(w,w+(15-w)*np.exp(-(dd/52.)**2)*(us>.8))
    if 'tail' in o: w=np.where(us>.9,np.minimum(w,36),w)
    W_=13210.; sc=196./np.maximum(2*w,26); U=np.cumsum(np.r_[0,np.diff(s)]*sc)/W_; U=U-o['pull']*2./W_+.30-(p-9)*.012
    g=np.stack([Pt-N*(w*tw)[:,None],Pt,Pt+N*(w*tw)[:,None]],1); uv=np.stack([np.repeat(U[:,None],3,1),np.repeat(np.array([[.01,.5,.99]]),n,0)],-1); sh=.62+.46*np.repeat(tw[:,None],3,1)
    with S.group(keep=True) as k:
        if p<HIT: S.mesh(S.scroll,g,shade=sh,uv=uv)
        else: c=int(.80*n); S.mesh(S.bare,g[c:],shade=sh[c:],uv=uv[c:]); S.mesh(S.scroll,g[:c+1],shade=sh[:c+1],uv=uv[:c+1])      # the end that struck him has lost its notes
        for q in gr: i=int(np.argmin(np.hypot(*(Pt-np.array(q)).T)+(us<.3)*1e4)); S.sprite(C+'tug_folds.png',q[0],q[1],w=74,rot=math.degrees(math.atan2(T_[i][1],T_[i][0])))
    if not getattr(S,'cpu',0): k['tex'].build_mipmaps()
    dropsh(S,k,(14,30),.40,S.hr)
    if mid: mid()
    lit(S,k,L,rw=4,rim=.6,dark=.10,hem=.5)
def smooth_a(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def marotte3(S,t,p,L):
    if p<10.875: return
    a=p-10.75; hopn=a*2.0; G=514+pick(p,[(0,170),(11.0,50),(11.125,0)]); f=hopn%1; j=math.sin(math.pi*min(1,f/.75)) if f<.75 else 0; k=math.floor(hopn)+smooth(min(1,f/.75)); x=250-k*150; y=G-j*44; sq=.88 if f>=.75 else 1.04
    wave(S,p,[(S.mar,x,y,244,dict(rot=-8+14*(f-.4)*(1 if f<.75 else 0),face='worry',squash=sq,pose=dict(crest=-16*j+8,earL=18*j-6,earR=-18*j+6,thread=16*math.sin(p*7)),seed=8))],L,None,0,rw=4,amb=(1.08,1.02,.98))
# ------------------------------------------------ 12.75 - 14.75: the Marotte against the stream
#        x    jump rot  squash face
AG=[(700,46,-14,1.05,'worry'),(600,0,-4,.84,'worry'),(588,0,3,.94,'worry'),(480,84,-16,1.07,'worry'),(372,0,-3,.86,'shock'),(392,20,14,1.02,'shock'),(460,50,34,1.05,'shock'),(535,12,42,.98,'shock'),(556,0,26,.92,'shock'),(556,0,-6,1.02,'angry'),(552,0,-1,1.,'angry'),(552,0,6,.98,'angry'),(552,0,-4,1.,'angry'),(546,0,8,.82,'angry'),(425,112,-18,1.08,'angry'),(285,14,-8,1.02,'angry')]
KNOCK=.625
def against(S,t):
    p=step(t); S.hm=None; n=min(len(AG)-1,int((p-T35)*8+.01)); u=(p-T35); S.camera(keys(t,[(T35,120),(T4,50)],lambda v:v),34,0,1.13); sky(S,60,20,2400,bright=.70,z=200); rift_corner(S,t,-420,-318,660,.60,side=.8); L=S.project(-420,-318); tower_far(S,p,-600,-14,.42,L)
    S.sprite(P+'road_side.png',0,350,w=2400); rm=road_mask(S,'road_side',BOX2); pour(S,L,1500,.18,mask=rm['tex']); dusk(S,.22,-.45); shake(S,t,T35+KNOCK,8,.4)
    far=[('pig',-1420,280),('rabbit_horn',-1230,262),('sheep',-860,300),('cat',-490,336),('dog',760,330)]
    wave(S,p,grounded(S,p,[(getattr(S,a),x+300*u,ground2(x+300*u)-22,h,dict(pose=bwalk(p,2.,1.,i*.3),seed=80+i,face='happy' if i%2 else 'calm',**WARM.get(a,{}))) for i,(a,x,h) in enumerate(far)]),L,rm,.40,shk=.7,hm=S.hm,amb=(1.02,1.,1.))
    ex=108+1400*(u-KNOCK); 
    if ex<1300: wave(S,p,grounded(S,p,[(S.elephant,ex,486,820,dict(pose=add(bwalk(p,2.4),dict(trunk=-6)),face='calm',seed=71,**WARM['elephant']))]),L,rm,.46,shk=.7,hm=S.hm,rw=8,off=(18,28),amb=(1.06,1.,.98))
    gust(S,t,(-420,-250),8,460,1900,84,(0,120),2.8,6); x,j,ro,sq,f=AG[n]; gy=496+(14 if 6<=n<=13 else 0); foot_at(S,x,gy,70*(1-j/160)); q=dict(crest=-.14*j+(-14 if ro>20 else 6),earL=.2*j-6+(16 if ro>20 else 0),earR=-.2*j+6-(16 if ro>20 else 0),thread=18*math.sin(p*7),head=(-.35*ro))
    wave(S,p,[(S.mar,x,gy-j,770,dict(rot=ro,face=f,squash=sq,pose=q,seed=8,sat=.84,contrast=.94))],L,None,0,rw=8,hm=S.hm,off=(16,24),drop=.42,amb=(1.10,1.03,.98))
    S.post.update(vig=.24,vcol=(.26,.22,.40),bloom=.34,paper=.26,sat=1.06)
# ------------------------------------------------ 14.75 - 18: the border is eaten; the giant snail
VP=[(1500,-300),(1200,-190),(900,-60),(560,-20),(200,-70),(-150,0),(-480,-40)]; VM=[(-1350,150),(-700,185),(0,130),(700,185),(1350,150)]
BITE=[14.5,15.0]; TIPX=[-150,70,290]; G4=346
def vk(S,x):
    """how much of the vine is left when its end is at x"""
    if not hasattr(S,'vt'): ks=np.linspace(0,1,240); S.vt=(ks,np.array([S.vin.tip(k)[:2] for k in ks]))
    i=int(np.argmin(np.abs(S.vt[1][:,0]-x)+(0 if True else 0))); return S.vt[0][i],S.vt[1][i]
def margin(S,y,p,sc=1.,ivy=True,vy=-60):
    S.sprite(P+'margin.jpg',0,y,w=3000,anchor=(.5,0)); 
    if ivy: S.viv.draw(1.,0,y+vy,sc,glint=.6)
def foot(S,ps):
    """soft contact shadows on the frame bar"""
    S.points([(a,b) for a,b,_ in ps],[(w*2.4,w*.42) for _,_,w in ps],(.02,.01,.06,.55))
def border(S,t):
    p=step(t); S.hm=None; cx=keys(t,[(14.25,-40),(15.2,30),(17.0,0)]); S.camera(cx,0,0,1.); shake(S,t,15.0,4,.4); shake(S,t,15.5,6,.4); shake(S,t,16.0,8,.4); shake(S,t,16.5,8,.4); sky(S,0,-40,2400,bright=.64,z=200); rift_corner(S,t,-1120,-420,520,.6)
    margin(S,400,p); S.sprite(C+'bar2.png',0,392,h=112,shadow=.5,shadow_off=(4,16)); 
    L=S.project(-1120,-420); H=620
    x=keys(p,[(14.25,-340),(14.5,-210),(14.625,-190),(15.0,10),(15.125,30),(15.75,30),(16.125,-140,ease_out),(18,-160)],lambda u:u); n=sum(p>=b-1e-6 for b in BITE); k,tp=vk(S,TIPX[n])
    run=15.75<=p<16.25; jit=14*math.sin(p*20)*run
    if p<15.1: pose=add(dm.trot(p,2.2),dm.chomp(p-14.19,2.0))
    else: gulp=pick(p,[(15.1,.93),(15.25,1.06),(15.375,1.)]); pose=dict(root=(0,0,0,2-gulp,gulp),head=pick(p,[(15.1,-30),(15.375,-10),(15.75,6),(16.25,-2)]),flames=4*math.sin(p*8),demon=(0,0,-6*(p>15.7)),woman=(0,0,-14*(p>15.7)),legL=jit,legR=-jit,legL2=-jit,legR2=jit)
    fc=pick(p,[(0,'calm'),(14.5,'happy'),(14.75,'calm'),(15.0,'happy'),(15.125,'smug'),(15.375,'us'),(15.5,'blink'),(15.625,'us'),(15.75,'shock')])
    with S.group(keep=True) as gv: S.vin.draw(k,0,0,1.,glint=.85,tint=(1.18,1.15,1.1))
    if not getattr(S,'cpu',0): gv['tex'].build_mipmaps(); S.layer_sprite(gv,10,18,opacity=.45,flat=1.,flatcol=(.02,.02,.10),sharp=1.6,screen=True)
    lit(S,gv,L,rw=4,rim=.5,dark=.0)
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
    q=prog(t,16.6,17.5); S.post.update(vig=.26*(1-q),vcol=(.26,.22,.40),bloom=.34+.08*q,paper=.28+.17*q,sat=1.06-.01*q,contrast=1.+.02*q)
HF=1540*3600/1574.    # the snail's height at which its shell is exactly shell_fill(3600)
VSH=1400.             # px per second: the spiral centre moves left in a straight line at this speed, and s11 carries it on
def giant(S,t,p,L):
    """slides past the lens at one steady speed while the lens falls into the spiral. At t=18.0 the centre would be exactly at (0,0); s11 goes on with x=-VSH*t"""
    S.camera(0,0,0,1); X=VSH*(18.0-t)
    if t>=17.6: S.shake=(0,0); dm.shell_fill(S,3600,x=X,screen=True); return
    zq=smooth(prog(t,16.3,17.5)); H=1480*(HF/1480)**zq; dx,dy=dm.spiral_offset(H); Y=lerp(300,0,smooth(prog(t,16.4,17.4))); q=smooth(prog(t,16.4,17.3)); a=.5*(1-q)
    S.shake=(S.shake[0]*(1-q),S.shake[1]*(1-q)); ps=dm.snail_crawl(p,1.0,a); ps['shell']=0; ps['foot']=0        # the shell itself does not rock: one steady slide
    wave(S,p,[(S.snail,X-dx,Y-dy,H,dict(pose=ps,face=pick(p,[(0,'us'),(16.375,'blink'),(16.5,'us')]),jitter=.4*(1-q),seed=1))],L,None,0,off=(26,44),drop=.42*(1-.3*q),rw=13,rim=.85*(1-q),dark=.26*(1-q),hem=.8*(1-q),amb=(1.,1.,1.))
    k=smooth(prog(t,17.1,17.5))
    if k>0: dm.shell_fill(S,1574*H/1540,x=X,y=Y,opacity=k,screen=True)
def draw(S,t):
    if t<END: act1(S,t); return
    if t<T2: lip(S,t)
    elif t<T3: band(S,t)
    elif t<T35: quarrel(S,t)
    elif t<T4: against(S,t)
    else: border(S,t)

