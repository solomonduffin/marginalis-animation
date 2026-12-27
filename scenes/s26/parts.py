"""s26: the things of the scene that are not in the kit: pieces of the page, tower, Compass in the crack, hell's mouth, the one who wipes his feet, the great ones, the valley from above."""
from kit import *
from kit.flow import *
from kit import flow as FL, gags, chaosfool as CF, tear as TR
import numpy as np, skia, json, math, contextlib, os
C_='assets/cut/s26/'; C10='assets/cut/s10/'; TX,TY=0.,80.; CAST='assets/cut/cast/'; RD=C_+'reader_'
def setup(S):
    S_[0]=S
    S.SH=json.load(open(C_+'shards.json')); [S.tex(f'{C_}s{k}_{i:02d}.png') for i in range(len(S.SH)) for k in 'hb']
    S.tex(C_+'six_wing2.png'); S.tex(C_+'s09end.png')
    for n in('tower_back','tower_front','hell_up','hell_low_cut','six_wing','six_eye_us','six_eye_him','six_eye_half','six_eye_shut','six_form','six_armsL','six_armsR'): S.tex(C10+n+'.png')
    S.hellp=np.load(C10+'hell_paths.npy',allow_pickle=True).item(); S.tex(C_+'claw.png'); S.tex(C_+'s09end.png'); S.golden=Puppet(S,CAST+'golden'); S.oni=Puppet(S,CAST+'oni'); S.simurgh=Puppet(S,CAST+'simurgh'); S.land=S.tex('assets/plates/s26/below.jpg') if os.path.exists('assets/plates/s26/below.jpg') else None
    S.pman=Puppet(S,CAST+'ploughman_rig'); S.phorse=Puppet(S,CAST+'ploughhorse_rig')
@contextlib.contextmanager
def turned(S,x,y,ro):
    """everything inside is turned by ro degrees about (x,y): the camera is turned the other way for it alone"""
    c0=list(S.cam); a=math.radians(ro); O=np.array([x,y],float); d=np.array(c0[:2])-O; n=O+np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])@d; S.cam=[n[0],n[1],c0[2],c0[3],c0[4]+ro]
    try: yield
    finally: S.cam=c0
def tower(S,x,y,w,part,d=.86): S.sprite(C10+f'tower_{part}.png',x,y,scale=w/1584.,anchor=(.5,.245),tint=(d*1.05,d*.90,d*1.0),contrast=1.06,sat=.95,shadow=.5,shadow_off=(8,10),shadow_blur=16)
def torn_top(S,x,y,w,fn):
    '''the top of the tower as it was torn off: fn() draws tower and man, everything below a ragged line is gone, with a pale broken edge along it'''
    q=np.random.default_rng(7); X=np.linspace(-.62,.62,23)*w; Y=np.array([.40*w+(.13*w if i%2 else 0)+q.uniform(-.06,.06)*w-.10*w*abs(X[i]/w)*2 for i in range(23)])
    def pa(k):
        z=skia.Path(); z.moveTo(-3*w,-4*w); z.lineTo(-3*w,float(Y[0])); [z.lineTo(float(a),float(b)+k) for a,b in zip(X,Y)]; z.lineTo(3*w,float(Y[-1])); z.lineTo(3*w,-4*w); z.close(); return z
    W_=lambda c,k:c.drawPath(pa(k),skia.Paint(AntiAlias=True,Color=skia.ColorWHITE))
    with S.group(keep=True) as A: S.draw2d(lambda c:W_(c,0),key='s26tornA',w=3.2*w,h=5*w,x=x,y=y)
    with S.group(keep=True) as B: S.draw2d(lambda c:W_(c,.045*w),key='s26tornB',w=3.2*w,h=5*w,x=x,y=y)
    with S.group(keep=True) as G: fn()
    S.shader('uniform sampler2D g,a,b; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); float A=texture(a,v).a,B=texture(b,v).a; float n=fbm(p*40.); vec3 k=c.rgb/max(c.a,1e-3); k=mix(vec3(.74,.60,.47)*(.6+.8*n),k,A); return vec4(k,c.a*max(A,B)); }',dict(g=G['tex'],a=A['tex'],b=B['tex']))
def glow(S,x,y,r,c,a=1.): S.points([[x,y]],[[2*r,2*r]],(*[v*a for v in c],a),blend='add')
# ------------------------------------------------ 1a: his circle lights up all at once; the pieces
def circle(S,t,hit):
    """his circle IS the tear: a line of light runs round, the skin splits along it, a ragged slit with raw edges and the light of the hole in it. After the blow it gapes wide"""
    p=step(t); f,w=pick(p,[(0,(.0,0.)),(.125,(.34,9.)),(.25,(.66,13.)),(.375,(1.,17.)),(.5,(1.,26.)),(hit,(1.,46.)),(hit+.125,(1.,40.)),(hit+.25,(1.,34.))]); m=241; lit=math.exp(-max(0.,t-hit)*4.)
    if f<=0: return
    for s in((1,-1) if f<1 else (1,)):
        a=-math.pi/2+s*np.linspace(0,(math.pi if f<1 else 2*math.pi)*f,m); d=np.stack([np.cos(a),np.sin(a)],1); tap=np.clip((1-np.linspace(0,1,m))*9,0,1)**.7 if f<1 else np.ones(m)
        n1,n2=(sum(math.sin(k_)*0+np.sin(a*k_+k_*sd)*q for k_,q in((7,.5),(19,.4),(43,.35),(97,.25))) for sd in(1.,2.3))
        for k0,k1,c,o,bl in((3.0,.5,(.40,.16,.9),.34*lit,'add'),(1.9,.85,(.90,.74,.60),1.,'over'),(1.12,.60,(.14,.04,.10),1.,'over'),(.90,.55,(.20+1.15*lit,.05+1.05*lit,.36+1.3*lit),1.,'over'),(.34,.40,(.55+.8*lit,.25+.9*lit,1.0+.6*lit),1.,'over')):
            h0,h1=w*tap*(k0+k1*n1),w*tap*(k0+k1*n2); S.mesh(S.sq,np.stack([np.array([TX,TY])+d*(1000-h0)[:,None],np.array([TX,TY])+d*(1000+h1)[:,None]]),tint=c,opacity=o,blend=bl)
def cracks(S,p):
    '''before the hit: from the slit of his circle the skin splits on, inwards to him and a little outwards, white light inside, longer at every pose'''
    u=pick(p,[(0,0.),(.25,.30),(.375,.65),(.5,1.)]); P=[]
    if u<=0: return
    for i in range(13):
        a=6.2832*(i+rnd('cr',i)*.7)/13; out=i%4==3; r0,r1=1000.,1000+(u*300 if out else -u*(440+330*rnd('cl',i))); n=11; L_=[]
        for j in range(n): f=j/(n-1); r=r0+(r1-r0)*f; b=a+(rnd('cj',i,j)-.5)*.11*min(1.,abs(r1-r0)/420)*(1000/max(r,400)); L_.append((TX+r*math.cos(b),TY+r*math.sin(b),(1-f)*(13+12*u)+1.5))
        P.append(L_)
    def fn(c):
        for col,m in(((.16,.05,.10),2.1),((1.,.93,1.),1.)):
            for L_ in P:
                for A,B in zip(L_[:-1],L_[1:]): c.drawLine(A[0],A[1],B[0],B[1],skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col,1),StrokeWidth=A[2]*m,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap))
    S.draw2d(fn,key=f's26crb{u}',w=3400,h=2800,res=.6)
def column(S,k,w=1600.,x=5.,y=-84.,br=1.,o=1.):
    '''the column of light exactly as s09 drew it, cut out of its last picture; k = how much broader it is by now. Above the painting it shoots on over frame and border'''
    h=w*1080/1920; top=y-h/2; ul=lambda v:.432+(v-.1)/.612*.036; ur=lambda v:.566-(v-.1)/.612*.018; c=.504
    def strip(ya,yb,va,vb,wa,wb,n=9):
        s=np.linspace(0,1,n); v=va+(vb-va)*s; Y=ya+(yb-ya)*s; W=(wa+(wb-wa)*s)*k; L,R=ul(v),ur(v); S.mesh(C_+'s09end.png',np.stack([np.stack([x+(c-.5)*w+(L-c)*w*W,Y],1),np.stack([x+(c-.5)*w+(R-c)*w*W,Y],1)],1),tint=(br,br,br),uv=np.stack([np.stack([L,v],1),np.stack([R,v],1)],1),opacity=o)
    strip(-1200.,top+.10*h,.62,.10,1.75,1.); 
    if k>1: strip(top+.08*h,top+.712*h,.08,.712,1.,1.)
_g=np.linspace(-.5,.5,9)
def shard(S,i,X,Y,k,ax,an,rz,bend=.5,o=1.,dim=1.):
    """piece i with its middle at (X,Y), k times as large, turned by an about the axis ax (in its plane) and by rz in the plane, bent like stiff skin"""
    q=S.SH[i]; w,h=q['w'],q['h']; U,V=np.meshgrid(_g,_g); x,y=U*w,V*h; r=max(w,h)*.5; ca,sa=math.cos(ax),math.sin(ax); s=(x*ca+y*sa); v=(-x*sa+y*ca); zb=bend*r*((v/r)**2)*.55; c,n=math.cos(an),math.sin(an); v2=v*c-zb*n; z2=v*n+zb*c; f=1/(1-np.clip(z2*k,-9e3,1300)/2600.)
    x2=(s*ca-v2*sa); y2=(s*sa+v2*ca); cz,sz=math.cos(rz),math.sin(rz); P=np.stack([X+(x2*cz-y2*sz)*k*f,Y+(x2*sz+y2*cz)*k*f],-1); slope=np.gradient(z2,axis=0)/(h/8); sd=np.clip(.92-.42*math.sin(an)*math.cos(ax+rz)-.5*np.abs(slope)*.4,.35,1.25)
    im=f'{C_}s{"h" if c>0 else "b"}_{i:02d}.png'; sh=np.array([14,26.])*min(3,k); S.mesh(im,P+sh,tint=(.03,.01,.02),opacity=.42*o); S.mesh(im,P,shade=sd*dim,tint=(1.02,.93,.86) if c>0 else (1.0,.90,.86),opacity=o)
def shards(S,t,cover=True):
    L=[]
    for i,q in enumerate(S.SH):
        dx,dy=q['x']-TX,q['y']-TY; r=math.hypot(dx*.86,dy*1.16)
        if r>900: continue
        t0=.02+.16*r/900; u=t-t0; h=[rnd('sh',i,j) for j in range(6)]
        if u<=0: L.append((0,i,q['x'],q['y'],1.,0,0,0,0)); continue
        k=1+1.7*(.4+h[0])*u**1.35+5.*max(0,h[0]-.75)*u*u; v=(900+1300*h[1])*(1-math.exp(-u*1.9))/1.0; a=math.atan2(dy,dx)+(h[2]-.5)*.5; L.append((k,i,q['x']+math.cos(a)*v*1.15,q['y']+math.sin(a)*v,k,6.28*h[3],(3.+5*h[4])*u*(1 if h[5]>.5 else -1),(h[5]-.5)*3.*u,.35+.9*min(1,u*2)))
    for z,i,X,Y,k,ax,an,rz,b in sorted(L): shard(S,i,X,Y,k,ax,an,rz,b)
def cover(S,u):
    """one great piece comes over the lens: the cut"""
    e=u**1.7; shard(S,3,-1500+1500*e,700-620*e,1.4+7.5*e,.6,-1.15*(1-u),-.5+.5*u,.35,dim=1-.42*min(1,u*2))      # it comes into the shadow of the lens: no flash before the cut
def claw(S,t,t0):
    """the giant hand of s09, as large as the frame: it comes down over him, he stands between its fingers with his palm up; it does not want him at all. It moves on, takes the devil with the hook and lifts him out of the picture"""
    q=pick(step(t)-t0,[(-9,None),(0,(300,-700,1500,203)),(.125,(20,-520,1800,197)),(.25,(-180,-350,1960,193)),(.375,(-215,-318,1990,191)),(.5,(-225,-322,1990,193)),(.625,(-340,-250,1960,197)),(.75,(-420,-170,1900,201)),(.875,(-380,-350,1900,205))])
    if q: S.sprite(C_+'claw.png',q[0],q[1],h=q[2],rot=q[3],anchor=(.55,.36),shadow=.6,shadow_off=(-40,60),shadow_blur=60,tint=(1.02,.70,.86),contrast=1.2,rim=.5)
# ------------------------------------------------ the Compass
def stuck(S,x,y,L,sway=0.,crack=True,lean=-74.):
    """it stands in a crack of the floor: its points at (x,y), length L"""
    a=math.radians(lean+sway); V=[(-96,-10),(-60,4),(-34,-8),(-6,-3),(20,8),(52,-6),(88,4),(56,14),(22,18),(-4,8),(-32,6),(-60,16)]; p=skia.Path(); p.moveTo(*V[0]); [p.lineTo(*v) for v in V[1:]]; p.close()
    def fn(c): c.drawPath(p,skia.Paint(Color4f=skia.Color4f(.09,.03,.05,1),AntiAlias=True)); c.drawPath(p,skia.Paint(Color4f=skia.Color4f(.95,.74,.55,1),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.2))
    if crack: S.draw2d(fn,key='s26crack2',w=220,h=60,x=x,y=y,sx=L/360.,sy=L/330.,res=2)
    inked(S,lambda:CF._shears(S,(x+L*.95*math.cos(a),y+L*.95*math.sin(a)),math.degrees(a)+270,13.,L))
def inked(S,fn,w=2.2,mul=(.98,.86,.62)):
    with S.group(keep=True) as g: fn()
    S.shader(CF.INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(1.,.2),w=w*S.ss,lit=0.,sh=.2,hot=(1,1,1),cool=(.5,.36,.5),inkc=(.075,.035,.05),mul=mul))
CL=236.
def inhand(dr,d='R',L=CL,k=.30):
    '''the Compass in his fist, the same size as on the floor afterwards'''
    a=math.radians(dr+90); return lambda f:CF._shears(S_[0],(f[d][0]-k*L*math.cos(a),f[d][1]-k*L*math.sin(a)),dr,15,L)
S_=[None]
def compass(S,t,fx,fy,slip):
    """it slides out of his hand, down the tipping floor, jumps up at the edge and sticks upright in a crack"""
    p=step(t); u=p-slip; L=CL
    if u<0: return
    y=fy+22
    if u>=.5-1e-6:
        stuck(S,fx+166,y-6,L,16*math.exp(-(u-.5)*2.6)*math.cos((u-.5)*24))
        if u<.75:          # the blow: short gold strokes round the points
            def fn(c):
                for i in range(9): a=math.radians(-172+i*20.5); r0,r1=34+10*(i%2),78+34*(i%2); c.drawLine(r0*math.cos(a),r0*math.sin(a),r1*math.cos(a),r1*math.sin(a),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1.,.86,.42,1),StrokeWidth=7,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap))
            S.draw2d(fn,key='s26spark',w=260,h=260,x=fx+166,y=y-8,sx=.8+u-.5,sy=.8+u-.5,res=2)
        return
    x,lift,a=pick(u,[(0,(fx+20,40,-14)),(.125,(fx+52,4,7)),(.25,(fx+96,0,4)),(.375,(fx+150,72,-46))]); r=math.radians(a); inked(S,lambda:CF._shears(S,(x+L*.5*math.cos(r),y-lift+L*.5*math.sin(r)),a+270,15.,L))
# ------------------------------------------------ hell's mouth of s10
HI=(1100.,640.); RED='''uniform sampler2D g; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); float l=clamp(dot(c.rgb,vec3(.42,.42,.16))*1.15,0.,1.3); float h=smoothstep(.0,.5,c.b-c.r); vec3 k=mix(vec3(.09,.012,.02),vec3(.66,.055,.025),smoothstep(.02,.34,l)); k=mix(k,vec3(1.0,.30,.05),smoothstep(.30,.66,l)*(1.-.45*h)); k=mix(k,vec3(1.08,.72,.26),smoothstep(.68,1.0,l)); return vec4(k,1.); }'''
def mouth(S,t,snap):
    u=step(t)-snap; q=pick(u,[(-9,None),(-.625,(1840,40,-38,16)),(-.5,(1480,30,-36,15)),(-.375,(1230,16,-30,12)),(-.25,(1120,0,-26,9)),(-.125,(1085,-6,-23,8)),(0,(975,0,-57,31)),(.125,(990,8,-55,30)),(.25,(1010,0,-42,19)),(.375,(1030,-6,-56,30)),(.5,(1150,-70,-57,31)),(.625,(1500,-170,-56,30)),(.75,None)])
    if q is None: return
    x,y,a,b=q; HS=.88; o=(x,y+90)
    def rot(P,a): r=math.radians(a); c,s=math.cos(r),math.sin(r); v=np.asarray(P,float)-np.array(HI); return np.stack([v[:,0]*c-v[:,1]*s,v[:,0]*s+v[:,1]*c],1)*HS+np.array(o)
    U,Lo=rot(S.hellp['up'],a),rot(S.hellp['lo'],b)
    def fn(c):
        w=skia.Path(); w.moveTo(*map(float,U[0])); [w.lineTo(*map(float,v)) for v in U[1:]]; [w.lineTo(*map(float,v)) for v in Lo[1:]]; w.close(); c.drawPath(w,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE))
    with S.group(keep=True) as M: S.draw2d(fn,w=3400,h=2200)
    with S.group(keep=True) as F: S.shader('vec4 image(vec2 p){ return vec4(.05,.012,.02,1.); }',{}); TR.flames(S,o[0]-130,o[1]-20,520,t*1.6,1.,0.,1.,26)
    with S.group(mask=M['tex']): S.shader(RED,dict(g=F['tex']))
    # it catches one of its own: he flees, the jaws shut on him, his legs go on running
    if u>=-.375:
        v_=pick(u,[(-.375,(330,60,-16)),(-.25,(250,40,-26)),(-.125,(210,36,-34)),(0,(200,60,-74)),(.125,(216,72,-60)),(.25,(330,70,-86)),(.375,(560,60,-90)),(.5,None)])
        if v_: X,Y,ro=v_; one(S,t,'div_white_lifter',X,Y,330,rot=ro,face=-1,gait='run' if u<0 else 'cheer',rate=3.4,anchor='mid',light=night(at=(TX,TY),amb=(.62,.56,.60),key=(1.3,1.2,1.1),rim=(2.,1.6,1.8)),amp=1.6)
    for n,r in(('low_cut',b),('up',a)): S.sprite(C10+f'hell_{n}.png',o[0],o[1],scale=HS,rot=r,anchor=(HI[0]/1340,HI[1]/1240),edge=0,tint=(1.15,.92,.80),contrast=1.1,shadow=.5,shadow_off=(-16,22),shadow_blur=22)
# ------------------------------------------------ the running jokes, by depth
GM=(1.22,1.08,.90)
def scrap(S,i,x,y,k,rz=0.,back=True,an=.25,bend=.5): shard(S,i,x,y,k,.2,(math.pi if back else 0)+an,rz,bend)
def gagsfront(S,t,L):
    """each of them on a pale scrap of the page or against the light of the hole, with a line of ink round it: without that they looked like ghosts over the crowd"""
    k=L.fx(0); p=step(t)
    if 1.75<t<3.6: u=t-1.75; inked(S,lambda:gags.knitter(S,520+75*u,-120-55*u,190,t,'fly',wind=(-1.,.35),**k),mul=GM)
    if 2.125<t<5.: x,y=-560+6*math.sin(p*4),-300-24*(p-2.125); S.sprite(C_+'sb_16.png',x-20,y-46,w=300,rot=-4+3*math.sin(p*3),tint=(.62,.50,.44),shadow=.4); inked(S,lambda:(gags.queue(S,[(x+6,y+4),(x-130,y-8)],84,t,'stand',n=3,ropes=False,**k),gags.official(S,x+84,y+6,100,t,'count',flip=True,**k)),mul=(1.,.88,.74))
    if 2.375<t<4.5:
        u=p-2.375; X=-500-90*min(u,1.1); Y=170-60*min(u,1.1)+(0 if u<1.1 else 900*(u-1.1)**2); inked(S,lambda:gags.umbrella(S,X,Y,230,t,'fly' if u<1.1 else 'drop',rot=-14+20*u,**k),mul=GM)
    X=-900+gags.cloth_x(t,.8,60); inked(S,lambda:gags.cloth(S,X,470+10*math.sin(p*6),165,t,'walk',**k),mul=(.62,.86,.60))
HK=4.
def hook(S,t,L):
    """the black devil of s10 with his hook: rises over the lower edge of the picture beside the tower, bends over to him and strikes with the hook. His hind part stays below the frame"""
    u=step(t)-HK
    if u<0: return
    q=pick(u,[(0,(-690,1180,760,16)),(.125,(-640,1010,790,8)),(.25,(-600,880,820,-4)),(.375,(-600,850,840,-15)),(.5,(-560,850,870,20)),(.625,(-556,856,870,22)),(.75,(-600,850,880,4)),(.875,(-620,850,890,-7)),(1.,(-600,850,890,-3)),(1.25,(-590,870,850,4)),(1.375,(-560,800,850,-8)),(1.5,(-520,665,860,-17)),(1.75,None)])
    if q is None: return
    x,y,h,r=q
    one(S,t,'hook_black',x,y,h,rot=r+2*math.sin(step(t)*11),face=1,gait='still',light=L(key=(1.7,1.5,1.6),amb=(.44,.38,.48),rim=(3.6,2.9,3.4),hz=(1,2,0),nr=(1e4,2e4,0)),shadow=.6)
def gagsnear(S,t,L):
    k=L.fx(600); u=t-5.5; inked(S,lambda:gags.fish(S,560+70*u,470,150,t,'file',**k),mul=GM)
    S.sprite('assets/cut/hell3/wing_ship.png',560+110*u,-250-10*u,h=300,rot=172,z=500,**L.fx(500))
def gagswhole(S,t,L):
    """grey child on the inside of a torn flap; rope-dancer on the gold bar of the frame, stops at its corner; Simurgh against the stream, loses the feather of 1e; broom"""
    k=L.fx(0); p=step(t); gags.broom(S,1850,900,190,t,'sweep',heap='gold',flip=True,bright=.9)
    if p>=9.25: S.sprite(C_+'sb_28.png',1330,1010,w=390*pick(p-9.25,[(0,.4),(.125,.85),(.25,1.)]),rot=8+3*math.sin(p*5),tint=(.72,.60,.52),shadow=.5)
    if p>=9.5: inked(S,lambda:gags.child(S,1330,1100,230,t,'stand',**k),mul=(1.05,1.0,.95))
    if 9.625<=p<11.5:
        q=pick(p-9.625,[(i*.125,v) for i,v in enumerate([1500,1290,1110,970,870,800,760,735,725,760,860,1030,1270,1590,1990])]); f=p*.9; w=math.sin(f*2*math.pi*1.1); y=-330-22*w
        S.simurgh.draw(q,y,400,t=t,pose=dict(wingL=24*w,wingR=-24*w,head=-4*w,tailA=8*math.sin(f*5),tailB=10*math.sin(f*5-.6),tailC=8*math.sin(f*5-1.1),tailA2=16*math.sin(f*5-1.),tailC2=16*math.sin(f*5-1.6)),face='left' if p<10.6 else 'shock',seed=1,rot=0 if p<10.6 else -16,**{**k,'edge':.6})
        if p>=10.375: v=p-10.375; feather(S,700-150*v+50*math.sin(v*5),-230+230*v,150,40*math.cos(v*5)-20)
# ------------------------------------------------ the crowd: arms of a wheel, big ones, pairs that hold on to each other
def arm(cx,cy,a1,turn=58.,r=(170.,1400.),h=(24.,420.),w=(46.,380.),sx=1.22,sy=.86,n=6):
    """the way of one arm of the wheel: a spiral out of the light at (cx,cy); it leaves at a1 degrees (0 right, 90 down)"""
    o=[]
    for i in range(n): s=i/(n-1); q=r[0]*(r[1]/r[0])**s; a=math.radians(a1-turn*(1-s)); o.append((cx+q*math.cos(a)*sx,cy+q*math.sin(a)*sy,w[0]*(w[1]/w[0])**s,h[0]*(h[1]/h[0])**s))
    return tuple(o)
def big(S,t,name,tw,ang,L,size=900,cx=TX,cy=TY,grow=.95,out=.45,rot=0.,gait=None,rate=1.8,bow=60.,far=1.15):
    """one whole creature comes out of the light, readable all the way, at tw it is `size` high and leaves towards ang. name: a figure, or a list of figures that hold on to each other: (name, dx, dy, height, turn, face) in parts of the size"""
    p=step(t); u=(p-(tw-grow))/grow
    if u<=0 or p>tw+out: return
    H=30*(size/30.)**min(u,1.)*(1. if u<1 else 1+1.0*(u-1)); a=math.radians(ang-bow*(1-min(u,1))); d=H*far*(.35+.65*min(1,u))*(1 if u<1 else 1+1.5*(u-1)); x,y=cx+d*math.cos(a)*1.15,cy+d*math.sin(a)*.9; w=rot+7*math.sin(p*7+ang)
    G=[(name,0,0,1.,0,1 if math.cos(a)>=0 else -1)] if isinstance(name,str) else name; f0=1 if math.cos(a)>=0 else -1; c,s=math.cos(math.radians(w)),math.sin(math.radians(w))
    for i,(n,dx,dy,h,r,f) in enumerate(G):
        dx=dx*(f0 if len(G)>1 else 1); one(S,t,n,x+(dx*c-dy*s)*H,y+(dx*s+dy*c)*H,H*h,rot=w+r*f0,face=f*(f0 if len(G)>1 else 1),gait=gait,rate=rate,anchor='mid',light=L,seed=i+int(tw*8),amp=1.7)
RIDE=[('red_hound',0,.18,.72,-6,1),('jp_small_oni',-.04,-.22,.62,8,1)]                     # one rides the red dog
DRAG=[('kk_ear_and_bear',-.52,.10,.72,-70,1),('kk_pink_oneeye',.08,0,1.,6,1)]                      # one drags another along by the leg
EAT=[('kk_black_hare',.50,.02,.46,24,-1),('fish_mouths',0,0,.95,0,1)]                        # the fish has the hare by the foot
CARRY=[('sk_reader_bow',.02,-.46,.50,4,-1),('div_akvan_bearer',0,.1,1.,0,1)]                 # a div carries a skeleton that goes on reading
BITE=[('cape_knife',.42,.16,.50,18,-1),('hell_hound',-.05,0,1.,0,1)]
# ------------------------------------------------ 1c
HD=7.5
def palm_at(g): return (g['L'][0]-14,g['L'][1]-104)
def jam(S,t,g,L):
    """those who run against his palm: they push, slide off over the finger tips or under the wrist, and run on"""
    if step(t)>=HD: return
    X,Y=palm_at(g); p=step(t); N=('cock_runner','kk_flag_goblin','in_archer','kk_ear_dog','sk_leaf_dancer','kk_mallet','vigne_yellow','strap_head')
    for i in range(6):
        c=p*.85+i/6; f=c%1.; k=(int(c)*6+i)%len(N); s=1 if i%2 else -1; e=max(0,(f-.55)/.45); x=X-118-150*max(0,.25-f)*4+(210*e*e if s>0 else 150*e*e)+9*math.sin(p*31+i); y=Y+10+s*(14+(250 if s>0 else 250)*f**1.3)
        one(S,t,N[k],x,y,185*(.75+.25*min(1,f*4)),rot=(-10*s-60*s*-1*e if s>0 else -10*s-60*e)*1.,face=1,gait='run',rate=3.6,anchor='mid',light=L(nr=(1e4,2e4,0),hz=(1,2,0)),sq=-.12,amp=1.7,seed=i)
def splat(S,t,g,L):
    """one flies straight into his palm, is flat for two poses, slides off over the finger tips. Nobody else even looks"""
    u=step(t)-5.75; X,Y=palm_at(g)
    q=pick(u,[(-9,None),(-.125,(-330,60,190,.0,-14)),(0,(-34,6,210,-.38,0)),(.125,(-40,2,214,-.46,6)),(.25,(-44,-60,205,-.30,-20)),(.375,(-20,-190,190,0,-70)),(.5,(150,-300,190,.1,-130)),(.625,(380,-330,200,0,-190)),(.75,None)])
    if q: one(S,t,'puffer',X+q[0],Y+q[1],q[2],rot=q[4],face=1,sq=q[3],anchor='mid',light=L,gait='fall')
W0=5.875
def cuff(g): r=np.array(g['R']); d=r-np.array(g['head']); return r-np.array([.17*d[0],.10*d[1]])+(0,-14)
def wiper(S,t,g,L):
    """the white one comes out of the stream in one leap, lands on the red sleeve just before the ermine, wipes his feet on it, left, right, left, right, steps on the shoulder and stands on the crown, very pleased"""
    u=step(t)-W0
    if u<0 or u>1.875: return
    H=np.array(g['head']); cf=cuff(g); sh=np.array([H[0]+175,H[1]+205]); cr=H+(10,-58)
    q=pick(u,[(0,(*(cf+(430,-520)),46,190)),(.125,(*(cf+(250,-400)),30,230)),(.25,(*(cf+(90,-190)),12,262)),(.375,(*cf,-4,270)),(.5,(*(cf+(20,-4)),-13,270)),(.625,(*(cf+(-18,-4)),13,270)),(.75,(*(cf+(20,-4)),-13,270)),(.875,(*(cf+(-18,-4)),13,270)),
        (1.,(*(sh+(20,-10)),-12,270)),(1.125,(*sh,4,270)),(1.25,(*(cr+(46,-34)),-10,270)),(1.375,(*cr,4,270)),(1.5,(*(cr+(0,-10)),-6,270)),(1.625,(*cr,6,270)),(1.75,(*(cr+(-90,-170)),-24,270)),(1.875,(*(cr+(-330,-400)),-60,270))])
    one(S,t,'in_dog_dragon',q[0],q[1],q[3],rot=q[2],face=-1,gait='cheer',rate=2.6,light=L(key2=(0,0,0),amb=(.74,.70,.74),nr=(1e4,2e4,0),hz=(1,2,0)),amp=1.1 if u<1. else .7,shadow=.25 if u<1. else 0.)
def prints(S,t,g):
    """what he wipes off: dark foot marks on the white ermine, one more at each stroke"""
    n=int(pick(step(t)-W0,[(-9,0),(.5,1),(.625,2),(.75,3),(.875,4)])); x,y=cuff(g)
    if n<1 or step(t)>=HD: return
    def fn(c):
        for i in range(n):
            c.save(); c.translate((-44,14,-16,40)[i],(20,30,44,52)[i]); c.rotate((-24,18,-8,30)[i]); c.scale(1.35,1.35); P=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.16,.09,.06,.92)); c.drawOval(skia.Rect.MakeXYWH(-8,-14,16,30),P); [c.drawCircle(-9+6*k,-20,3.6,P) for k in range(4)]; c.restore()
    S.draw2d(fn,key=f's26pr{n}',w=180,h=160,x=x,y=y,res=2)
def horns(S,t,t0):
    """the great grinning horned head of s10: up from below in five sizes, looks at him, then at us, grins, comes nearer and nearer until the cut"""
    q=pick(step(t)-t0,[(-9,None),(0,(-560,470,400,18,'lens_wait')),(.125,(-530,300,760,10,'lens_us')),(.25,(-500,120,1130,3,'lens_us_grin')),(.375,(-490,60,1280,-5,'lens_us_grin')),(.5,(-480,20,1380,1,'lens_us_grin')),(.625,(-470,-20,1500,-5,'lens_us_grin'))])
    if q: S.sprite(C10+'lens_us_grin.png',q[0]+22,q[1]+34,h=q[2]*1.02,rot=q[3],anchor=(.5,.62),tint=(0,0,0),opacity=.55); inked(S,lambda:S.sprite(C10+q[4]+'.png',q[0],q[1],h=q[2],rot=q[3],anchor=(.5,.62),edge=1.,tint=(1.36,1.18,1.12),contrast=1.2),w=4.5,mul=(1.,.96,.94))
# ------------------------------------------------ 1d: the great ones. They pass INSIDE the stream: the crowd makes way for them (great_at -> part=) and one arm of the wheel runs in front of them
def win(t,a,d=.9): u=(t-a)/d; return None if u<0 or u>1 else u
G0,G1,G2,G3,GE=8.,8.75,9.5,10.375,11.625
def swell(u): return .16+.84*min(1,(u*3.4))**.8          # they come out of the light fast and are then large and clear
def reader_at(t):
    u=win(t,G0,1.)
    if u is None: return
    e=swell(u); out=max(0,(u-.80)/.20)**2; return TX-40*e-900*out,TY-250*e-200*out,2300*e*(1+.35*out),u
def angel_at(t):
    u=win(t,G1,1.)
    if u is None: return
    e=swell(u); out=max(0,(u-.76)/.24)**2; return TX+880*e+560*out,TY-270*e-640*out,(260+1240*e)*(1+1.0*out),u
def many_at(t):
    u=win(t,G2,1.125)
    if u is None: return
    e=swell(u); out=max(0,(u-.82)/.18)**2; return TX-1290*e-500*out,TY-90*e+160*out,1900*e*(1+.9*out),u
def makeway(t):
    o=[]; q=reader_at(t); o+=[(q[0]-q[2]*.60,q[1]+q[2]*.22,q[2]*.26)] if q else []; q=angel_at(t); o+=[(q[0],q[1],q[2]*.52)] if q else []; q=many_at(t); o+=[(q[0],q[1],q[2]*.40)] if q else []; return o
VICT=(-1490.,960.,400.)
def taken(S,t,L):
    """the one the Reader reads: he stands there and shouts; the leaf comes down on him; when it lifts he is only a drawing on the page"""
    p=step(t); u=(p-G0)/1.
    if not 0<=p-G0<3.6: return
    if u<.62: one(S,t,'kk_pink_oneeye',*VICT,face=1,gait='cheer',rate=3.,light=L(amb=(.7,.64,.7),nr=(1e4,2e4,0),hz=(1,2,0)),amp=1.5,seed=2)
    else: S.sprite(FL.index()['kk_pink_oneeye']['src'],VICT[0],VICT[1],h=VICT[2],anchor=(.5,1.),flip=False,shadow=0,sat=0.,contrast=1.5,tint=(.80,.62,.50),blend='mul')
def arm_pt(x,y,h,s,rot,u,v):
    """a point (u,v) of the picture of the left arms, after the arms were turned; s=-1 the right arms"""
    a=math.radians(rot); dx,dy=(u-.5)*h*1959/1512,(v-1130/1420)*h; dx*=1 if s>0 else -1; return x+dx*math.cos(a)-dy*math.sin(a),y+h*.30+dx*math.sin(a)+dy*math.cos(a)
ROWS=(0.,.173,.267,.357,.452,.545)
def many(S,t,q,L):
    """rows of heads, each row turning against the next; the arms open and shut and have already caught three"""
    x,y,h,u=q; p=step(t); op=min(1,max(0,u-.05)*2.6); sw=16*math.sin(p*5.2); lean=7+3*math.sin(p*4)
    def fn():
        with turned(S,x,y+h*.30,lean):
            for n,s in(('armsL',1),('armsR',-1)):
                r=s*(44*(1-op)+sw*.7-4); S.sprite(C10+f'six_{n}.png',x,y+h*.30,h=h,rot=r,anchor=(.5,1130/1420),shadow=.6,tint=(.86,.74,.78),contrast=1.2)
            if op>.5:
                for n,s,pu,pv,hh,sd in(('kk_hat_frog',1,.19,.34,.25,1),('hat_devil',1,.09,.56,.22,2)):
                    r=s*(44*(1-op)+sw*.7-4); X,Y=arm_pt(x,y,h,s,r,pu,pv); one(S,t,n,X,Y+h*.05,h*hh,rot=20*math.sin(p*9+sd),face=s,gait='fall',rate=3.4,anchor='mid',light=L(nr=(1e4,2e4,0),hz=(1,2,0),amb=(.6,.52,.58)),amp=1.8,seed=sd)
            top=y+h*.30-h*1130/1420
            S.sprite(C10+'six_form.png',x,y+h*.30,h=h,anchor=(.5,1130/1420),shadow=.7,shadow_off=(22,40),shadow_blur=34,tint=(.98,.84,.86),contrast=1.2)
            for i in range(1,5):
                a,b=ROWS[i],ROWS[i+1]; o=h*.013*math.sin(p*7+i*2.1); S.sprite(C10+'six_form.png',x+o,top+a*h,h=(b-a)*h,anchor=(.5,0.),crop=(0,a,1,b),shadow=0,tint=(.98,.84,.86),contrast=1.2)
    with S.group(keep=True) as g: fn()
    S.shader("""uniform sampler2D g; uniform vec2 c; uniform float r; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 k=texture(g,v); if(k.a<.004) return vec4(0.); vec2 d=vec2(2.4,2.4)/R; vec2 to=normalize(c-p); float e=0.,s=0.; for(int i=1;i<=7;i++){ vec2 o=to*float(i)*d*1.8/vec2(R.x/R.y,1.)*vec2(1.,1.)*R.y/R.y; e+=1.-texture(g,v+o).a; s+=1.-texture(g,v-o*2.6).a; } e/=7.; s/=7.; vec3 q=k.rgb/k.a; float f=clamp(length(c-p)/r,0.,1.); float l=dot(q,vec3(.3,.59,.11)); q=mix(q,vec3(l),.12*f); q*=mix(1.35,.62,smoothstep(.10,1.,f)); q*=1.-.45*s; q+=vec3(1.5,1.2,1.5)*pow(e,1.6)*(.18+l)*(1.-.4*f); return vec4(q*k.a,k.a); }""",dict(g=g['tex'],c=light_at(S),r=1.5))
    for j,dx,dy,r_ in((16,-.27,.30,.10),(19,.25,.33,-.12),(15,-.02,.40,.0)): scrap(S,j,x+dx*h,y+(dy+.12)*h,h*.46/S.SH[j]['w'],r_,back=False,an=.35,bend=.9)
def light_at(S):
    """the heart of the hole in the units of a shader: y up, -1 to 1"""
    v=S.project(TX,TY,0); return (float(v[0])/540.,-float(v[1])/540.)
EYES=((24,28,32,36,40,44,48,51),(.305,.249,.210,.220,.285,.353,.375,.366),(.053,.070,.085,.066,.010,.098,.173,.175))
def reader(S,t,x,y,w,u):
    """a being of gilt leaves; the round window of its first leaf is its eye: it opens, looks for him, looks at him"""
    i=min(51,int(24+u*46)); f=f'{RD}{i:03d}.png'; tw,th=S.tex(f).size; ro=-13+5*u; S.sprite(f,x,y,w=w,anchor=(.985,.03),rot=ro,shadow=.8,shadow_off=(26,46),shadow_blur=40,bright=2.0,contrast=1.08,glint=1.)
    ex,ey=(np.interp(i,EYES[0],EYES[j]) for j in(1,2)); a=math.radians(ro); dx,dy=(ex-.985)*w,ey*w-.03*th/tw*w; X,Y=x+dx*math.cos(a)-dy*math.sin(a),y+dx*math.sin(a)+dy*math.cos(a); r=.034*w; o=min(1.,max(0.,(u-.12)*7)); q=math.atan2(330-Y,60-X); glow(S,X,Y,r*3.4,(1.,.74,.30),.55*o)
    def fn(c):
        P=lambda *k:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*k,1)); c.save(); c.scale(1,max(.08,o)); c.drawCircle(0,0,100,P(.07,.04,.05)); c.drawCircle(0,0,91,P(.98,.93,.80)); L_=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.45,.28,.16,1),StrokeWidth=2.4)
        for k in range(40): b=k*.15708; c.drawLine(math.cos(b)*(66+9*(k%3)),math.sin(b)*(66+9*(k%3)),math.cos(b)*91,math.sin(b)*91,L_)
        m,n=math.cos(q)*30,math.sin(q)*30; c.drawCircle(m,n,52,P(.10,.05,.06)); c.drawCircle(m,n,46,P(.93,.58,.12)); L_.setColor4f(skia.Color4f(.45,.16,.05,1)); L_.setStrokeWidth(3)
        for k in range(26): b=k*.24166; c.drawLine(m+math.cos(b)*25,n+math.sin(b)*25,m+math.cos(b)*45,n+math.sin(b)*45,L_)
        c.drawCircle(m,n,24,P(.03,.015,.03)); c.drawCircle(m-12,n-14,8,P(1.,1.,.96)); c.restore()
    if o>0: S.draw2d(fn,w=230,h=230,x=X,y=Y,sx=r/100,sy=r/100,res=1.6)
def great(S,t,L):
    p=step(t); q=reader_at(t); taken(S,t,L)
    if q:          # the Reader: a being made of a row of gilt leaves; the first leaf is its face, the round window its eye. A leaf comes down on a devil, and he is gone
        x,y,w,u=q; reader(S,t,x,y,w,u)
    q=angel_at(t)
    if q:
        x,y,h,u=q; ao=keys(step(t)-G1,[(0,-34),(.25,-34),(.5,34,ease_out),(1.,26)]); glow(S,x,y-h*.05,h*(.95+.25*(ao>0)),(1.0,.62,.18),.42+.16*(ao>0)); S.golden.draw(x,y+h*.45,h,t=t,pose=dict(armL=ao,armR=-ao,wingL=30*math.sin(t*8),wingR=-30*math.sin(t*8)),face='smile',gild=1.,glint=.8,shadow=.8,shadow_off=(20,36),shadow_blur=34,rot=24*u-10,emit=.06,contrast=1.3)
    q=many_at(t)
    if q: many(S,t,q,L)
def eye_at_lens(S,t):
    """opens over his head, looks at him, then at us, and comes at us until the eye alone is as high as the picture. At the end the good valley lies in its pupil: that is where they are going"""
    u=win(t,G3,GE-G3)
    if u is None: return
    e=u**2.4; w=(300+520*min(1,u*7))+7400*e; x,y=TX+90*math.sin(u*2.4)*(1-u),TY-40-440*(1-u**3); glow(S,x,y,w*.42,(.75,.72,1.1),.55*(1-e)); S.sprite(C_+'six_wing2.png',x,y,w=w,anchor=(.497,.416),shadow=.75,shadow_off=(18,36),shadow_blur=36,rot=-8+14*u,bright=1.12); r=w*.118
    S.sprite(C10+('six_eye_shut' if u<.15 else 'six_eye_half' if u<.23 else 'six_eye_him' if u<.48 else 'six_eye_us')+'.png',x,y,h=r)
    k=pick(step(t)-G3,[(-9,0),(.875,.30),(1.,.40),(1.125,.47)])
    if k: S.sprite(C_+'pupil.png',x,y,h=r*k,shadow=0)
# ---- what they do to the page while they are at it: large, on the bare border, each with a beginning and an end
def ripper(S,t,L):
    """three of them have the lower left corner of the page and tear it off"""
    u=clamp((step(t)-8.25)/2.6); x0,y0=-1640.,1235.; k=int(u*21)/21.; W,H=560+200*k,430+130*k; n=np.linspace(0,1,9); lift=k*1.0
    A=np.array([x0,y0-H]); B=np.array([x0+W,y0]); C0=np.array([x0,y0]); N=np.array([W,-H]); N=np.array([H,-W])/np.hypot(H,W)*1.; tip=C0+(np.array([H,-W])/np.hypot(H,W))*(W*H/np.hypot(W,H))*2*lift
    S.mesh(S.table,np.array([[A,(A+B)/2],[C0,B]]),tint=(.62,.46,.40),opacity=min(1,lift*3)); G=np.stack([np.stack([(A*(1-v)+B*v)*(1-s)+tip*s for v in n]) for s in n]); sd=np.stack([np.full(9,1.02-.42*s+.10*math.sin(s*9)) for s in n]); S.mesh(C_+'sb_28.png',G+np.array([22,34.]),tint=(.02,.01,.02),opacity=.5*lift); S.mesh('assets/cut/page/vellum.png',G,shade=sd,tint=(.80,.68,.56))
    for i,(n_,s,dx) in enumerate((('vigne_red',.92,-150),('kk_grin_cat',.70,60),('div_white_lifter',.98,150))):
        jerk=26*abs(math.sin(step(t)*6+i)); one(S,t,n_,tip[0]+dx+jerk*.6,tip[1]+190+40*i,330,rot=16,face=-1,gait='walk',rate=1.4,light=L,seed=i)
def overedge(S,t,L):
    """at the right edge of the page the ground is at an end. One after the other finds out"""
    p=step(t)
    for i,n in enumerate(('skate_letter','kk_ear_and_bear','div_yellow_lifter','frog_dance','fish_walker','vigne_yellow')):
        u=p-7.75-.625*i; x=980+620*u; y=560+30*math.sin(i*2.1)
        if u<0: continue
        if x<1640: one(S,t,n,x,y,300,face=1,gait='run',rate=2.,light=L,seed=i); continue
        v=(x-1640)/620.
        if v<.25: one(S,t,n,1655,y,300,rot=9*math.sin(p*20),face=1,gait='cheer',rate=3.,light=L,seed=i); continue
        v-=.25; one(S,t,n,1680+330*v,y+90*v+1500*v*v,300*(1-.25*min(1,v)),rot=40+420*v,face=1,gait='fall',rate=3.,light=L,anchor='mid',seed=i)
TAB=[dict(id='haul',job='haul',x=-1000,y=-690,h=250,n=5,thing='egg_cart',face=-1,go=.8,seed=0),dict(id='tug',job='tug',x=560,y=1010,h=240,n=6,thing='lantern',seed=1),dict(id='stack',job='stack',x=1250,y=-470,h=210,n=7,seed=13)]
# ------------------------------------------------ 1e: far below
def feather(S,x,y,h,rot):
    """a white wing feather: a bent quill, a narrow and a broad vane, two splits, down at its foot"""
    n=60; v=np.linspace(0,1,n); qx=34*np.sin(v*2.2)-20; qy=200-400*v; L=20*np.sin(np.pi*np.clip((v-.16)/.84,0,1))**.55; R=52*np.sin(np.pi*np.clip((v-.14)/.86,0,1)**1.15)**.6
    for c_,w in((.34,.35),(.60,.45)): R*=1-w*np.exp(-((v-c_)/.018)**2)
    P=lambda m,k:[(float(qx[i]+m*k[i]),float(qy[i]-abs(k[i])*.55)) for i in range(n)]
    def fn(c):
        I=lambda w,a=1.,col=(.33,.27,.26):skia.Paint(Color4f=skia.Color4f(*col,a),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w); l,r=P(-1,L),P(1,R); p=skia.Path(); p.moveTo(*l[8]); [p.lineTo(*q) for q in l[8:]]; [p.lineTo(*q) for q in r[::-1][:n-8]]; p.close(); c.drawPath(p,skia.Paint(Color4f=skia.Color4f(.985,.965,.92,1),AntiAlias=True))
        c.save(); c.clipPath(p,doAntiAlias=True)
        for i in range(8,n): q=skia.Path(); q.moveTo(qx[i],qy[i]+8); q.quadTo(qx[i]+R[i]*.6,qy[i]-R[i]*.15,*r[i]); q.moveTo(qx[i],qy[i]+8); q.quadTo(qx[i]-L[i]*.6,qy[i]-L[i]*.2,*l[i]); c.drawPath(q,I(1.3 if i%3 else 2.2,.5,(.50,.50,.60)))
        c.restore(); c.drawPath(p,I(2.4)); g=skia.Path(); g.moveTo(qx[0]-4,qy[0]+10); [g.lineTo(qx[i],qy[i]) for i in range(n)]; c.drawPath(g,I(5.5)); c.drawPath(g,I(2.6,1.,(.90,.80,.62)))
        for k in range(9): q=skia.Path(); s=1 if k%2 else -1; q.moveTo(qx[6],qy[6]+k*3-10); q.quadTo(qx[6]+s*16,qy[6]+k*3-2,qx[6]+s*(20+k),qy[6]+k*4+8); c.drawPath(q,I(2.,.9,(.93,.90,.86)))
    S.draw2d(fn,key='s26feather',w=200,h=460,x=x+h*.10,y=y+h*.16,rot=rot,sx=h/400,sy=h/400,res=2,tint=(0,0,0),opacity=.28); S.draw2d(fn,key='s26feather',w=200,h=460,x=x,y=y,rot=rot,sx=h/400,sy=h/400,res=2)
def below(S,u):
    S.camera(0,0,0,1.+.05*u,1.2-1.*u)
    if S.land is None: return
    S.sprite(S.land,0,0,w=2300); p=step(u)
    furrow(S,-432.,110.,-432+62*p); gags_plough(S,-432+62*p,110.,p); X=250+70*math.sin(u*2.2+.6); Y=-330+250*u; feather(S,X,Y,190-34*u,46*math.cos(u*2.2+.6)-14); e=clamp((u-.46)/.915)
    if e>0: S.shader("""uniform vec4 q; vec4 image(vec2 p){ float y=p.y+p.x*.045; float bump=(fbm(p*2.2)-.5)*.035+(fbm(p*14.)-.5)*.030; float d=y+bump-q.x; float a=smoothstep(-.010,.022,d); vec3 c=mix(vec3(1.),vec3(.34,.27,.46)*(.85+.3*fbm(p*2.)),a); return vec4(c,1.); }""",dict(q=(1.12-.62*e,u,0.,0.)),blend='mul')
    S.post.update(vig=.32,bloom=.30,paper=.30,contrast=1.14,sat=1.10)
def furrow(S,x0,y,x):      # the fresh dark furrow behind the plough
    if x-x0<4: return
    n=max(2,int((x+66-x0)/7)); X=np.linspace(x0-40,x+62,n); j=np.array([rnd('fu',int(a//7)) for a in X]); S.mesh(S.sq,np.stack([np.stack([X,y-1-4*j],1),np.stack([X,y+7+4*j],1)]),tint=(.27,.13,.06),opacity=.8); S.mesh(S.sq,np.stack([np.stack([X,y-6-3*j],1),np.stack([X,y-1-3*j],1)]),tint=(.80,.50,.26),opacity=.8)
def gags_plough(S,x,y,p):
    w=math.sin(p*5); S.phorse.draw(x+190,y,132,t=p,pose=dict(foreN=14*w,foreF=-14*w,hindN=-12*w,hindF=12*w),rot=-4,shadow=.4,edge=.9); S.sprite('assets/cut/s02/v2/plough.png',x+66,y+5,h=60,anchor=(.5,1),shadow=.35); S.pman.draw(x-21,y+9,116,t=p,rot=8,pose=dict(legL=12*w,legR=-12*w),shadow=.4,edge=.9)
