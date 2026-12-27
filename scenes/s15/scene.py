"""s15 THE FOLDED LAND, version 3 (18 s). The land is made in Blender (world3.py; which picture is what: geo3.py; the paper was solved in sim.py) and finished by ink3.py; the Fool, the villagers and the Marotte are paper puppets put into it here. act3.py says what happens when."""
from kit import *
from kit.hands import fists
import numpy as np, os, sys, json, math, skia
from PIL import Image
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); sys.path.insert(0,os.path.join(R,'scenes/s15'))
import importlib,cv2,geo,geo3,act2,act3
for m_ in (geo,geo3,act2,act3): importlib.reload(m_)
from act3 import *; from kit.tear import crack; from hands15 import fingers; cv2.setNumThreads(4)
D3=os.path.join(R,'out/frames3d')
SUN=np.array([.811,.507,-.292])       # the way the light travels in world.py
def setup(S):
    S.ft=None; S.fool=fingers(S,fists(S,Puppet(S,'assets/cut/fool/motley'))); S.near=near_rig(S); S.mar=Puppet(S,'assets/cut/fool/marotte'); S.folk={n:Puppet(S,'assets/cut/cast/'+n) for n in('vil_green','vil_orange','vil_yellow','vil_redhood','vil_redlady')}; S.home=None
    for n in('legA','legB','joint'): S.tex(f'assets/cut/fool/compass/{n}.png')
def frame(S,n):
    """the finished picture; while one is missing the raw one, then the rough one of fake3.py"""
    for p in (f's15_v3k/{n:05d}.jpg',f's15_v3/{n:05d}.png',f's15_fake/{n:05d}.jpg'):
        if os.path.exists(os.path.join(D3,p)): return os.path.join(D3,p)
    import fake3; os.makedirs(D3+'/s15_fake',exist_ok=True); p=f'{D3}/s15_fake/{n:05d}.jpg'; Image.fromarray(fake3.frame(n)).save(p,quality=88); return p
def shadow(S,g,a,CF):
    """the Fool's own long shadow: every point of the cut-out is carried along the light to the ground he stands on"""
    g['tex'].build_mipmaps()      # a layer used before keeps old small sizes
    c,r,u,f,F=geo.viewc(CF); w=a['world']; n=a['up']; k=c-w; k[2]=0; k/=np.linalg.norm(k); X=np.linspace(a['x']-a['h']*.75,a['x']+a['h']*.75,25); Y=np.linspace(a['y']-a['h']*1.2,a['y']+a['h']*.03,33); gx,gy=np.meshgrid(X,Y)
    d=f[None,None]+gx[...,None]/F*r-gy[...,None]/F*u; q=((w-c)@k)/(d@k); P=c+d*q[...,None]; h=(P-w)@n; Q=P+SUN*(h/max(-(SUN@n),.12))[...,None]; e=Q-c; z=e@f
    if z.min()<.4: return
    S.mesh(g['tex'],np.stack([F*(e@r)/z,-F*(e@u)/z],-1),uv=np.stack([(gx+960)/1920,1-(gy+540)/1080],-1),tint=(.02,.03,.05),opacity=a.get('sh',.62))
# ---------------------------------------------------------------- the 3D frames on the new clock
def pic(S,n): im=Image.open(frame(S,n)).convert('RGB'); im=im if im.size==(1920,1080) else im.resize((1920,1080),Image.BICUBIC); return np.asarray(im)
def put(S,a):
    a=np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)]))
    if S.ft is None: S.ft=S.tex(a,key='s15frame')
    else: S.ft.write(a.tobytes()); S.ft.build_mipmaps()
def finish(S,e=1.,d=0.):
    mix=lambda a,b:a+(b-a)*e; w0=(.42,.30,.22); w1=(.34,.36,.40); S.post.update(bloom=mix(.30,.12),vig=.30+.1*d,paper=mix(.30,.13),grain=.02,sat=1.0,contrast=mix(1.,1.03),sharpen=.10,vcol=tuple(mix(a,b) for a,b in zip(w0,w1)))
def contact(S,x,y,w,h,a=.5): S.draw2d(lambda c:c.drawOval(skia.Rect(x-w,y-h,x+w,y+h),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,0,a*.92),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(h*.5,1.)))),key=None)
# ---------------------------------------------------------------- H: his face over the little valley. HOME
HRX=1.7                                 # the still of N1 is rendered so much larger for this shot
HX,HY,HH=905.,600.,3750.                # the middle of the close view in the picture of N1
FOLK=[('vil_yellow',(1040,655),1.9,(1,-.25),2),('vil_green',(742,756),2.2,(-1,.12),1),('vil_orange',(822,660),2.05,(-1.,-.2),4)]      # who, where the feet stand in the picture of N1, height in the world, where he steps back to, seed
def ground(CF,x,y):
    """the place on the flat land under a point of the picture"""
    p,r,u,f,F=geo.viewc(CF); d=f+(x-960)/F*r-(y-540)/F*u; return p+d*(-p[2]/d[2])
def folk(S,t,CF,mode,k=0,pic=None,V=None):
    """the people of the valley are puppets: they see him and lift their arms (home) | they look at the crack and start back, all together | they stand afraid. pic: turns a point of the picture into the place on the screen (close view)"""
    p=step(t); N0=geo.camN(100.); L=[]
    for n,xy,h,bk,sd in FOLK:
        g=ground(N0,*xy); P=S.folk[n]; up=P.rig['up']; q=1. if mode=='afraid' else 0. if mode=='home' else min(max(round((p-T_FOLK)*8)+1,0),4)/4.
        sc=1. if not k else geo.stands(k,g[0],g[1])
        if sc is None: continue
        h=h*sc
        if mode=='home':
            u=min(max(round((p-GREET)*8)+1,0),3)/3. if t<T1 else 1.; pose={j:v*u for j,v in up.items()}; w=[0,9,-9,9,-9,0][min(max(round((p-GREET-.5)*8)//2+1,0),5)] if u>=1 else 0; pose.update({j:pose[j]+w for j in up if 'arm' in j}); pose.update(head=-4*u,torso=2*u); face='happy' if u>0 else 'calm'; hop=.04*(0<u<1)
            if k: u=0.; pose={j:0. for j in up}; face='calm'; hop=0.
        else:
            u=1-min(q*2,1.); pose={j:v*u for j,v in up.items()}; pose.update(torso=-9*q,head=6*q); hop=[0,.05,0,.05,0][int(q*4)] if q<1 else 0.; face='scared' if q>0 else 'happy'
            if q>0 and 'armR' in P.parts and n!='vil_orange': pose.update(armL=-62*q,foreL=-58*q)      # the arm comes up before him
        g=g+np.array([bk[0],bk[1]*1.8,0.])*.85*q; b=geo.pxc(g,CF); z=0.
        if V is not None: i=float(np.interp(g[1],geo.Y0[:,0],np.arange(geo.NI))); j=float(np.interp(g[0],geo.X0[0],np.arange(geo.NJ))); v=geo.bil(V,i,j); b=geo.pxc(v,CF); z=v[2]
        L.append((float(b[2]),n,b,h,pose,face,sd,g,z,hop))
    for d,n,b,h,pose,face,sd,g,z,hop in sorted(L,key=lambda a:-a[0]):
        H=geo.viewc(CF)[4]*h/d; x,y=float(b[0]),float(b[1]); K=1.
        if pic is not None: (x,y),K=pic(x,y)
        fx=dict(sat=.92,contrast=.98,tint=(.93,.89,.82),shadow=.28,shadow_off=(2*K,3*K),shadow_blur=3*K)
        with S.group(keep=True) as gg: S.folk[n].draw(x,y-hop*H*K,H*K,t=t,pose=pose,face=face,seed=sd,jitter=.4,**fx)
        if pic is None and z<.02: shadow(S,gg,dict(x=x,y=y,h=H,world=np.array([g[0],g[1],0.]),up=np.array([0,0,1.]),sh=.5),CF)
        elif pic is not None:      # the long shadow, on the enlarged picture
            e=pic(*geo.pxc(g+np.array([.811,.507,0])*h*1.55,CF)[:2])[0]; S.draw2d(lambda c,x=x,y=y,e=e,w=H*K*.17:c.drawPath(wedge(x,y,e,w),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.02,.03,.05,.5))),key=None)
        contact(S,x,y,H*K*.16,H*K*.022,.45); S.layer(gg)
def wedge(x,y,e,w):
    """a long shadow, narrow at the feet and at the end"""
    d=np.array([e[0]-x,e[1]-y]); n=np.array([-d[1],d[0]])/(np.hypot(*d)+1e-6); p=skia.Path(); P=[(0,.28),(.18,.34),(.5,.52),(.8,.36),(.93,.30),(1.,.10)]; L=[np.array([x,y])+d*u+n*w*v*.5 for u,v in P]+[np.array([x,y])+d*u-n*w*v*.5 for u,v in P[::-1]]; p.addPoly([skia.Point(float(a),float(b)) for a,b in L],True); return p
def home(S):
    """the background of the close view: made by ink3.py from the large still of version 2 and the new page and sky"""
    if S.home is None: p=os.path.join(D3,'s15_v3k/home.jpg'); a=np.asarray(Image.open(p if os.path.exists(p) else os.path.join(D3,'s15_r1/hr/t100.00.png')).convert('RGB')); a=a if a.shape[1]==1970 else a[465:1575,566:2536]; S.home=S.tex(np.ascontiguousarray(np.dstack([a,np.full(a.shape[:2],255,np.uint8)])),key='s15home')
    return S.home
def pic_(p,size=(1920,1080)): im=Image.open(os.path.join(R,p)).convert('RGB'); im=im if im.size==size else im.resize(size,Image.BICUBIC); return np.asarray(im)
def near_rig(S): return fingers(S,fists(S,Puppet(S,'assets/cut/fool/motley')))
def shotH(S,t):
    q=(t-TH)/(T1-TH); z=1+.02*q; S.camera(); S.sprite(home(S),0,0,w=1970*z,screen=True); CF=geo.camN(100.); K=HRX*z; folk(S,t,CF,'home',pic=lambda x,y:((((x+960)-HX)*K,((y+540)-HY)*K),K))
    B=[dict(t=TH,pose=dict(torso=-8,head=6,armL=8,foreLo=10,armR=-26,foreR=20,earL=4,earR=-3),face='happy',swap=dict(eyes='left'),mv=3),dict(t=T_LAUGH,pose=dict(torso=-8,head=10,armL=30,foreLo=118,armR=-26,foreR=20,earL=4,earR=-3),face='happy',mv=4,fs=2)]
    b=beats(t,B,seed=3); P=S.near; x,y=P.point(P.solve(0,0,HH,pose=dict(torso=-8),rot=-6,jitter=0),'head',573,900)
    P.draw(480-x,-70-y,HH,t=t,pose=b['pose'],rot=-6,jitter=.35,seed=3,face=b['face'],swap=b['swap'],show=('crown','openL'),hide=['crest','tasA','handR','foreR'],shadow=.55,shadow_blur=46,shadow_off=(-30,34),tint=(.97,.93,.87))
    S.post.update(bloom=.12,vig=.36,paper=.13,grain=.02,sat=1.0,contrast=1.03,sharpen=.16,vcol=(.34,.36,.40))
# ---------------------------------------------------------------- N: the crack
HX_=np.linspace(-1.22,1.22,9); HY_=np.array([.16,.05,-.08,-.02,.09,.04,-.07,-.12,-.02])      # the hole lies along the edge of the land (HOLEB is its middle)
def hole(S,CF,t,op=1.,run=1.,wd=.27,seed=4,flip=1):
    """the hole of the film, small, in the ground of the valley: kit/tear.py, short and wide"""
    M=np.array([[geo3.HOLEB[0]+x,geo3.HOLEB[1]+y,0.] for x,y in zip(HX_[::flip],HY_[::flip])]); q=geo.pxc(M,CF); w=wd*np.array([.35,.75,1.,1.1,1.05,.95,1.,.7,.35])*geo.viewc(CF)[4]/q[:,2]; r=float(w.max())*3.4; c=q[4,:2]+[-.35*r,-.32*r]
    crack(S,q[:,:2],t,open=op,run=run,width=np.maximum(w,3.),amb=(.96,.93,.88),seed=seed,jag=.14,r=r,center=c)
def shotN1(S,t):
    S.fool.parts['palmL']['scale']=.42
    p=step(t); CF=geo.camN(100.); a=pic(S,2400); put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920);
    if p>=HOLE: n=int(round((p-HOLE)*8)); hole(S,CF,t,[.30,.66,1.10,1.][min(n,3)],[.55,.85,1.,1.][min(n,3)])
    folk(S,t,CF,'start')
    w=geo.bil(geo.paperN(0),*geo.MAN); q=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo.FH/q[2]; b=beats(t,B1,seed=3); A=dict(x=float(q[0]),y=float(q[1]),h=h,world=w,up=np.array([0,0,1.])); pose=scaled(b['pose'],h)
    if b['i']>0:      # his hand goes to his mouth
        SO=lambda e:S.fool.solve(A['x'],A['y'],h,{**pose,**e},jitter=0,seed=3,t=t); M=SO({}); m=np.array(S.fool.point(M,'head',318,901)); a0=np.array(S.fool.point(M,'foreLo',200,640)); u=[.45,.9,1.][min(int(round((p-T_WORRY)*8)),2)]; pose.update(ik(S.fool,SO,a0*(1-u)+(m+[.004*h,.040*h])*u,'L',-1))
    with S.group(keep=True) as g: S.fool.draw(A['x'],A['y'],h,t=t,pose=pose,face=b['face'],swap=b['swap'],show=CO,seed=3,jitter=.5,sat=.92,contrast=1.02,shadow=.30,shadow_off=(2,3),shadow_blur=4,tint=(.95,.93,.88))
    shadow(S,g,A,CF); M=S.fool.solve(A['x'],A['y'],h,pose,jitter=0,seed=3,t=t)
    for n in('shinL','shinR'): w_,h_=S.tex(os.path.join(S.fool.dir,S.fool.parts[n]['img'])).size; X,Y=S.fool.point(M,n,w_*.5,h_*.96); contact(S,X-.01*h,max(Y,A['y']-.02*h)+2,h*.055,h*.010)      # one under each foot, where the foot is
    S.layer(g); finish(S)
def legs(S,ap_,pl,pr,fx):
    """the Compass between his fist and two points on the ground"""
    d='assets/cut/fool/compass/'
    for n,pv,tp,to in (('legB',(78,-52),(943,2454),pr),('legA',(871,52),(16,2575),pl)):
        v=np.array(tp,float)-pv; u=np.asarray(to,float)-ap_; s=float(np.hypot(*u)/np.hypot(*v)); r=math.atan2(u[1],u[0])-math.atan2(v[1],v[0]); c,q=s*math.cos(r),s*math.sin(r); S.sprite_m(d+n+'.png',np.array([[c,-q,ap_[0]-c*pv[0]+q*pv[1]],[q,c,ap_[1]-q*pv[0]-c*pv[1]],[0,0,1.]]),**fx)
    v=(np.asarray(pl)+pr)/2-ap_; s=float(np.hypot(*(np.asarray(pl)-ap_))/2664.); r=math.atan2(v[1],v[0])-math.pi/2; c,q=s*math.cos(r),s*math.sin(r); S.sprite_m(d+'joint.png',np.array([[c,-q,ap_[0]-c*144+q*129],[q,c,ap_[1]-q*144-c*129],[0,0,1.]]),**fx)
TH0,THS=48.,(74.,100.,126.,152.,178.,202.)      # the sweep of the arc, in degrees on the ground
def sweep(p): return TH0 if p<DRAW else THS[min(int(round((p-DRAW)*8)),5)]
def onarc(a,r=None): r=geo.RAD if r is None else r; a=math.radians(a); return geo.ARC+[r*math.cos(a),r*math.sin(a),0]
def held(chest,h):
    f=np.asarray(chest,float); L=.335*h; ax,hf=math.radians(14),math.radians(7); return (f,*(f+L*np.array([-math.sin(ax+q*hf),math.cos(ax+q*hf)]) for q in(1,-1)))
mixp=lambda A,B,u:tuple(np.asarray(a)*(1-u)+np.asarray(b)*u for a,b in zip(A,B))
def toolsP(p,CF,h,chest):
    """P: hinge, the point that stands, the point that draws"""
    H_=held(chest,h); a=geo.pxc(geo.ARC,CF)[:2]; b=geo.pxc(onarc(sweep(p)),CF)[:2]; on=(a+[0,-.275*h]+(b-a)*.07,a,b); up=lambda A,z:tuple(np.asarray(e)-[0,z] for e in A)
    if p<SET-.125: return H_
    if p<DRAW: return [mixp(H_,up(on,.10*h),.6),up(on,.045*h),on][min(int(round((p-(SET-.125))*8)),2)]
    if p<T_HAPPY-.125: return on
    return mixp(up(on,.09*h),H_,min(.35+int(round((p-(T_HAPPY-.125))*8))*.33,1.))
FAR,OUT=(120.,-10.),(-.012,.03)      # how far the shoulder goes in (pixels of the torso) and the fist out (parts of his height) when he bends down
def man(S,t,CF,B,T_of,right=None,V=None,k=6,holes=()):
    """on his knees, large: the Compass in his left fist all the time, the right hand open"""
    p=step(t); w=geo.bil(geo.paperN(geo.K2),*geo.MAN); q=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo.FH/q[2]; x,y=float(q[0]),float(q[1]); b=beats(t,B,seed=3); pose=scaled(b['pose'],h); P=S.fool; up=B is B2 and p>=BURST
    if up:      # the fold springs up under him and takes him with it
        r=geo.pxc(geo.bil(V,1.0,19.),CF); u=[.45,.85,1.][min(int(round((p-BURST)*8)),2)]; x,y=x+(float(r[0])+.02*h-x)*u,y+(float(r[1])-y)*u
    lean=0. if right is None or up else min(max((-pose['torso']-24)/6.,0.),1.)      # N2, bent forward: his far shoulder lies under the chest, not on its edge, and the arm hangs out from behind it
    far=lambda q:{**q,'armL':(q.get('armL',0.),FAR[0]*lean,FAR[1]*lean)} if lean else q
    SO=lambda e:P.solve(x,y,h,far({**pose,**e}),rot=0,jitter=0,seed=3,t=t); pt=lambda part,a,b_:np.array(P.point(SO({}),part,a,b_))
    if up: f=pt('handL',*P.parts['handL']['pivot']); L=.335*h; T_=(f,*(f+L*np.array([-math.sin(v),math.cos(v)]) for v in(math.radians(150),math.radians(112))))
    else:
        chest=pt('head',*P.parts['head']['pivot'])+[(-.085+OUT[0]*lean)*h,(.135+OUT[1]*lean)*h]; T_=T_of(p,CF,h,chest); pose.update(ik(P,SO,T_[0],'Lc',1)); rest_=T_[0]*.86+(T_[1]+T_[2])*.07+[.035*h,.02*h]; g_=None if right is None else right(p); pose.update(ikR(P,SO,rest_ if g_ is None else rest_*(1-g_[1])+g_[0]*g_[1]))
    pose=far(pose); arm=('armL','foreL') if lean>.3 else ()
    A=dict(x=x,y=y,h=h,world=w,up=np.array([0,0,1.])); fx=dict(sat=.92,contrast=1.02,tint=(.95,.93,.88)); kw=dict(t=t,pose=pose,face=b['face'],swap=b['swap'],show=('crown','openR'),seed=3,jitter=.5,**fx); lay=dict(tint=(.98,.95,.88),shadow=.4,shadow_off=(3,5),shadow_blur=6)
    for e in holes(p,T_) if holes else (): S.draw2d(lambda c,e=e:c.drawOval(skia.Rect(float(e[0])-9,float(e[1])-4,float(e[0])+9,float(e[1])+5),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.05,.03,.04,.85))),key=None)
    with S.group(keep=True) as g:
        if arm: P.draw(x,y,h,hide=[n for n in P.parts if n not in arm],shadow=.3,shadow_off=(3,5),shadow_blur=7,**kw)
        P.draw(x,y,h,hide=('handL',)+arm,shadow=.32,shadow_off=(3,5),shadow_blur=7,**kw); legs(S,*T_,lay); P.draw(x,y,h,hide=[n for n in P.parts if n!='handL'],shadow=.3,shadow_off=(2,3),shadow_blur=4,**kw)
        if not up: P.draw(x,y,h,hide=[n for n in P.parts if n not in('foreRo','palmR')],shadow=.3,shadow_off=(2,3),shadow_blur=4,**kw)      # the open hand lies on it
    if k==geo.KE or k<=geo.K2 or 31<=k<=46: shadow(S,g,A,CF)
    if not up: contact(S,x-.02*h,y+.012*h,h*.17,h*.02)
    S.layer(g)
def arcline(S,CF,a0,a1,al=1.):
    """the arc on the ground: bone-white, like the line of light of the old valley"""
    P=np.array([geo.pxc(onarc(a),CF) for a in np.linspace(a0,a1,max(int(abs(a1-a0)/4),2))]); F=geo.viewc(CF)[4]
    def f(cv):
        for i,k,co in [(i,1.45,(.10,.08,.07,.6)) for i in range(len(P)-1)]+[(i,1.,(1.,.96,.84,1.)) for i in range(len(P)-1)]:
            w=max(F*.04/P[i,2],2.5); dy=w*.4*(k>1); cv.drawLine(float(P[i,0]),float(P[i,1]+dy),float(P[i+1,0]),float(P[i+1,1]+dy),skia.Paint(AntiAlias=True,StrokeWidth=float(w*k),StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(*co[:3],1.) if k==1. else skia.Color4f(*co[:3],.6)))
    S.draw2d(f,key=None,opacity=al,emit=.25)
def shotP(S,t):
    """he kneels in the foreground, draws one arc, and the valley stands up out of the ground: he has made it"""
    p=step(t); k=landP(p); CF=geo.camN(100+geo.K2/24.); a=pic(S,2400+k); put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920);
    if DRAW<=p<RUNS: arcline(S,CF,TH0,sweep(p))
    if k!=geo.KE: folk(S,t,CF,'home',k=k if k!=geo.K2 else 40)
    man(S,t,CF,BP,toolsP,k=k,holes=lambda p,T:(T[1],) if SET+.125<=p<T_HAPPY-.125 else ()); finish(S)
def ikR(P,SO,T):
    """the open right hand (openR)"""
    q=SO(dict(armR=0.,foreRo=0.)); s=np.array(P.point(q,'armR',*P.parts['armR']['pivot'])); e=np.array(P.point(q,'foreRo',220,70)); h=np.array(P.point(q,'foreRo',220,640)); a,b=e-s,h-e; la,lb=np.hypot(*a),np.hypot(*b); D=min(max(np.hypot(*(T-s)),abs(la-lb)+2),la+lb-1); an=lambda v:math.atan2(v[1],v[0]); ph=math.acos(max(-1,min(1,(D*D-la*la-lb*lb)/(2*la*lb)))); be=ph-(an(b)-an(a)); c,z=math.cos(be),math.sin(be); r=a+np.array([c*b[0]-z*b[1],z*b[0]+c*b[1]]); w=lambda x:(math.degrees(x)+180)%360-180; return dict(armR=w(an(T-s)-an(r)),foreRo=w(be))
# ---------------------------------------------------------------- B: from the front. He pulls the land over the hole like a blanket
def poly(L,grow=2.):
    def f(cv):
        pa=skia.Paint(AntiAlias=True,Color=0xffffffff,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=grow)
        for k in L: p=skia.Path(); p.addPoly([skia.Point(float(x),float(y)) for x,y in k],True); cv.drawPath(p,pa)
    return f
def flapB(k,CF):
    """the outline of what he has lifted"""
    V=geo3.sheetB(k); q=geo.pxc(V,CF)[...,:2]; m=[i for i in range(len(V)-1) if geo3.BP[i,0,1]-geo3.YE<geo3.WB]; return [(q[i,j],q[i,j+1],q[i+1,j+1],q[i+1,j]) for i in m for j in range(V.shape[1]-1) if abs(q[i,j,0])<1100]
ARMS=('armL','foreLo','palmL','armR','foreRo','palmR'); PALM=('palmL','palmR')
def sheetpoly(k,CF):
    V=geo3.sheetB(k)[::3]; q=geo.pxc(V,CF)[...,:2]; return [(q[i,j],q[i,j+1],q[i+1,j+1],q[i+1,j]) for i in range(len(V)-1) for j in range(V.shape[1]-1) if abs(q[i,j,0])<1000 and q[i,j,1]<600]
def layer_plate(S,L):
    with S.group(keep=True) as g: S.sprite(S.ft,0,0,w=1920)
    with S.group(keep=True) as m: S.draw2d(poly(L),key=None)
    S.layer(g,mask=m['tex'])
def shotB(S,t):
    z=1+.13*float(geo.ss(t,9.75,10.875)-geo.ss(t,RUNB,RUNB+.6)); S.camera()      # a little nearer while he pulls; back when it runs away
    with S.group(keep=True) as G: paintB(S,t)
    S.layer_sprite(G,60*(z-1),-540*(z-1),w=1920*z); finish(S); S.post.update(sharpen=.10+.35*(z-1))
def paintB(S,t):
    p=step(t); k=landB(p); CF=geo3.camB3(); a=(pic(S,2500+k)*np.array([1.07,1.03,.97])).clip(0,255).astype(np.uint8); put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920); P=S.fool; b=beats(t,BB,seed=3)
    if k==0: hole(S,CF,t,wd=.215,flip=-1)
    u=min(max(round((p-(OVERT+.375))*8)+1,0),4)/4. if p<T_SHOCK else 1.; w=geo3.MANB*(1-u)+geo3.MANB2*u; q=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo3.FHB/q[2]; x,y=float(q[0]),float(q[1]); pose=scaled(b['pose'],h); SO=lambda e:P.solve(x,y,h,{**pose,**e},rot=0,jitter=0,seed=3,t=t)
    M=SO({}); chest=np.array(P.point(M,'head',*P.parts['head']['pivot']))+[.10*h,.14*h]; on=lambda X,Y,z=0.:geo.pxc(np.array([X,Y,z]),CF)[:2]; cx=geo3.HOLEB[0]
    spot=on(cx-1.75,geo3.YE-.30,.1); knee=on(cx+.42,geo3.YE-.45,.95)
    def edge(s): e=geo3.edgeB(min(k,6),cx+s*(.62 if s>0 else .46)); return on(*e)+np.array([0,.022*h if 0<k<5 else 0.])
    pat=lambda s:on(cx+.95+s*.33,geo3.YE+2.1-.1*s,.05); up=np.array([0,-.10*h]); L_=R_=None; mix=lambda A,B,v:A*(1-v)+B*v
    if p<GRIP-.125: L_=knee; R_=chest if p<LAY else mix(chest,spot,min((p-LAY)*8+1,3)/3.)
    elif p<OVERT+.25: v=min((p-(GRIP-.125))*8+1,2)/2.; L_=mix(knee,edge(1),v); R_=mix(spot,edge(-1),v)
    elif p<T_SHOCK: v=min((p-(OVERT+.25))*8+1,3)/3.; z=1. if PAT[0]-.25<=p<PAT[0] or PAT[1]-.25<=p<PAT[1] else 0.; e=edge(1); f=edge(-1); L_=mix(e,pat(1),v)+up*z; R_=mix(f,pat(-1),v)+up*z
    if L_ is not None: pose.update(ik(P,SO,L_,'L',-1)); pose.update(ikR(P,SO,R_))
    A=dict(x=x,y=y,h=h,world=w*[1,1,0],up=np.array([0,0,1.])); fx=dict(t=t,pose=pose,face=b['face'],swap=b['swap'],show=('crown','openL','openR'),seed=3,jitter=.5,sat=.92,contrast=1.02,tint=(.97,.94,.88),shadow_blur=6)
    with S.group(keep=True) as g: P.draw(x,y,h,shadow=.32,shadow_off=(3,5),**fx)
    shadow(S,g,A,CF); contact(S,x-.02*h,y+.012*h,h*.19,h*.02)
    # the Compass: in his hand, then laid down beside him on the page
    c0=chest; c1=spot; v=0. if p<LAY else min((p-LAY)*8+1,3)/3.; hin=mix(c0,c1,v) if p<GRIP-.125 else c1; hang=[hin+[-.075*h,.33*h],hin+[.075*h,.33*h]]; lie=[on(cx-3.15,geo3.YE-.55),on(cx-3.0,geo3.YE-.16)]; T_=(hin,mix(hang[0],lie[0],v),mix(hang[1],lie[1],v)); lay=dict(tint=(.98,.95,.88),shadow=.42,shadow_off=(2,4),shadow_blur=4)
    if v>=1: legs(S,*T_,lay)
    P.draw(x,y,h,hide=ARMS if k>4 or k==0 else PALM,shadow=.32,shadow_off=(3,5),**fx)
    if v<1: legs(S,*T_,lay)
    if 0<k<7: yc=float(on(cx,geo3.YE+geo3.WB)[1]); layer_plate(S,[[(-970,yc),(970,yc),(970,560),(-970,560)]]); hole(S,CF,t,wd=.215,flip=-1); layer_plate(S,flapB(k,CF))      # the hole is nearer to us than his foot
    if k>=9: layer_plate(S,sheetpoly(k,CF))
    ht=[n for n in P.parts if n not in (ARMS if k>4 or k==0 else PALM)]; P.draw(x,y,h,hide=ht,shadow=.38,shadow_off=(4,7),**fx)
# ---------------------------------------------------------------- F: the people fold too, and wave on
CR=(0.,.27,.50,.71,1.30)      # where the creases are, in heights of the figure from the feet up
FF=[('vil_redlady',(-690,330),3.3,.75,6),('vil_green',(-235,455),3.5,0.,1),('vil_yellow',(270,395),3.3,.375,2),('vil_redhood',(735,470),3.3,1.125,4)]      # who, where the feet stand in the first picture, height, when he creases, seed
def spots():
    CF=geo3.camF3(0); o=[]
    for f in FF: g=ground(CF,f[1][0]+960,f[1][1]+540); o.append((float(np.interp(g[1],geo.Y0[:,0],np.arange(geo.NI))),float(np.interp(g[0],geo.X0[0],np.arange(geo.NJ)))))
    return o
def angle(u):
    """degrees each panel is tilted, u poses after the crease"""
    return 0. if u<0 else [16,40,48,46,46,46,46,54,60,60,60,60,68,74,74,79,83][min(int(u),16)]
def shotF(S,t):
    p=step(t); f=min(max(int(round((t-TF)*24)),0),geo3.NF-1); q=geo3.state(2600+f); CF=q['cam']; put(S,pic(S,2600+f)); S.camera(); S.sprite(S.ft,0,0,w=1920); V=geo.fold(geo3.clockF(round((p-TF)*24))); L=[]
    for (n,_,h,c,sd),(i,j) in zip(FF,spots()):
        v=geo.bil(V,i,j); b=geo.pxc(v,CF); L.append((float(b[2]),n,b,h,c,sd))
    for d,n,b,h,c,sd in sorted(L,key=lambda a:-a[0]):
        H=geo.viewc(CF)[4]*h/d; x,y=float(b[0]),float(b[1])+.02*H; P=S.folk[n]; up=P.rig['up']; w=[0,11,0,-11][int(round(p*8)//2+sd)%4]; pose={**up}; pose.update({j_:up[j_]+w for j_ in up if 'arm' in j_ or 'fore' in j_}); pose.update(head=-4+3*(w>0),torso=2); th=math.radians(angle(round((p-TF-.375-c)*8)))
        with S.group(keep=True) as gg: P.draw(x,y,H,t=t,pose=pose,face='happy',seed=sd,jitter=.4,sat=.95,contrast=1.,tint=(.97,.93,.86))
        contact(S,x,y,H*.2,H*.03,.5); S.draw2d(lambda c_,e=geo.pxc(v+np.array([.811,.507,0])*0,CF):None,key=None) if 0 else None
        card(S,gg,x,y,H,th,sd)
    finish(S)
def card(S,g,x,y,H,th,sd):
    """a figure as a folding card: panels tilt to us and away by turns; seen a little from the left and from above"""
    if th<=0: S.layer(g); return
    g['tex'].build_mipmaps(); c,s_=math.cos(th),math.sin(th); W=.62*H; yy=0.; z=0.; X0,X1=x-W,x+W; sl=.035*H*(1 if sd%2 else -1); uv=lambda a,b:np.array([(a+960)/1920,1-(b+540)/1080]); pr=lambda a,b,z_:np.array([x+(a-x)*(1+z_*.30/H)+z_*.62,y+(b)*(1+z_*.10/H)+z_*.16]); Q=[]
    for i in range(len(CR)-1):
        l=(CR[i+1]-CR[i])*H; sg=1 if i%2==0 else -1; z1=z+sg*l*s_; y1=yy-l*c; e0=sl*(0 if i==0 else 1); e1=sl*(0 if i==len(CR)-2 else 1); t0,t1=y-CR[i]*H,y-CR[i+1]*H
        Q.append((max(z,z1),np.array([[pr(X0,y1-e1*c,z1),pr(X1,y1+e1*c,z1)],[pr(X0,yy-e0*c,z),pr(X1,yy+e0*c,z)]]),np.array([[uv(X0,t1-e1),uv(X1,t1+e1)],[uv(X0,t0-e0),uv(X1,t0+e0)]]),sg)); yy,z=y1,z1
    for zz,P_,U,sg in Q:
        k=1.+.14*s_ if sg<0 else 1-.66*s_
        for dy,co,o in ((5,(.03,.02,.02),.35*s_),(0,(k*1.0,k*.98,k*(1.0 if sg<0 else 1.06)),1.)): S.mesh(g['tex'],P_+[dy*.8,dy],uv=U,tint=co,opacity=o)
# ---------------------------------------------------------------- R: left behind
def silR(q):
    X=geo.ap(q['M'],q['V'].reshape(-1,3)); e=geo.pxc(X,q['cam']); return e,[e[t_,:2] for t_ in geo.TR if e[t_,2].min()>.3]
def shotR(S,t):
    p=step(t); f=min(max(int(round((t-TR)*24)),0),geo3.FR-1); q=geo3.state(2700+f); CF=q['cam']; a=pic(S,2700+f); lw=float(geo.ss(t,17.75,17.93))
    if lw>0: a=(a*(1-lw)+pic_('out/frames3d/s15_rk/00431.jpg')*lw).astype(np.uint8)      # LASTP: the ball of the last picture of version 2, with which s36 begins
    put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920); d=float(geo.ss(q['t'],15.2,18.9)); fade=float(geo.ss(t,16.95,17.6)); e,T_=silR(q); dk=np.array([1.,1.,1.])*(1-.42*min(d,1.))*(1-fade)+.0; tint=tuple(dk*[.98,.96,.95])
    c=np.array([(e[:,0].min()+e[:,0].max())/2,(e[:,1].min()+e[:,1].max())/2]); v=e[:,:2]-c; an=np.degrees(np.arctan2(v[:,0],-v[:,1])); ph=72.; r=float(np.hypot(*v.T)[np.abs(an-ph)<9].max()) if (np.abs(an-ph)<9).any() else 200.
    if p<GO+.5:
        up=pick(p,[(0,1.),(GO,.80),(GO+.125,.58),(GO+.25,.34),(GO+.375,-.35)]); HH_=700.; hd=224.; dr=np.array([math.sin(math.radians(ph)),-math.cos(math.radians(ph))]); hp=c+dr*(r-20+(up-.42)*hd*1.15); see=p>=T_REACH+.25; M=S.mar.solve(0,0,HH_,flip=True,rot=46); o=S.mar.point(M,'head',*S.mar.parts['head']['pivot'])
        with S.group(keep=True) as g: S.mar.draw(hp[0]-o[0],hp[1]-o[1],HH_,t=t,rot=46,pose=add(dict(head=4 if see else -12,crest=-10),dangle(t,.5)),face='sad',swap={'eyes':'left'},flip=True,seed=8,jitter=.4,shadow=.3,shadow_off=(1.5,2.5),shadow_blur=2,tint=(tint[0]*1.05,tint[1],tint[2]*.94))
        n_=np.array([-dr[1],dr[0]]); half=[c+dr*r*.35+n_*900,c+dr*r*.35-n_*900,c-dr*1500-n_*900,c-dr*1500+n_*900]      # nothing of her stick on the far side
        with S.group(keep=True) as m: S.draw2d(poly(T_+[half],1.),key=None)
        S.layer(g,mask=m['tex'],invert=True)
    if fade<.99:
        w=geo3.MANR; b=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo3.FHB/b[2]; x,y=float(b[0]),float(b[1]); B=beats(t,BR,seed=3); pose=scaled(B['pose'],h); P=S.fool; P.parts['palmL']['scale']=.42*1.35; A=dict(x=x,y=y,h=h,world=w,up=np.array([0,0,1.]),sh=.55*(1-d))
        with S.group(keep=True) as g: P.draw(x,y,h,t=t,pose=pose,face=B['face'],swap=B['swap'],show=('crown','openL','openR'),seed=3,jitter=.5,sat=.92,contrast=1.02,tint=tint,shadow=.3,shadow_off=(3,5),shadow_blur=6)
        shadow(S,g,A,CF); contact(S,x-.02*h,y+.012*h,h*.17,h*.02,.5*(1-fade)); on=lambda X,Y:geo.pxc(np.array([X,Y,0.]),CF)[:2]; a0=np.radians(51.5); ri=np.array([math.cos(a0),-math.sin(a0)]); fo=np.array([math.sin(a0),math.cos(a0)]); G=lambda u_,v_:on(*(w[:2]+ri*u_+fo*v_)); legs(S,G(-.55,-.45),G(-1.75,-.75),G(-1.8,-.25),dict(tint=tint,shadow=.4,shadow_off=(2,4),shadow_blur=4)); S.layer(g); P.parts['palmL']['scale']=.42
    finish(S,1.,d)

def draw(S,t):
    shotP(S,t) if t<TH else shotH(S,t) if t<T1 else shotN1(S,t) if t<T2 else shotB(S,t) if t<TF else shotF(S,t) if t<TR else shotR(S,t)
