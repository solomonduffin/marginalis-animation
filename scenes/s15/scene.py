"""s15 THE FOLDED LAND, version 3, round 2 (18 s). The land is made in Blender (world3.py; which picture is what: geo3.py; the paper was solved in sim.py) and finished by ink3.py; the Fool, the villagers and the Marotte are paper puppets put into it here. act3.py says what happens when."""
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
    S.ft=None; S.gho=None; S.fool=fingers(S,fists(S,Puppet(S,'assets/cut/fool/motley'))); S.near=near_rig(S); S.folk={n:Puppet(S,'assets/cut/cast/'+n) for n in('vil_green','vil_orange','vil_yellow','vil_redhood','vil_redlady')}; S.home=None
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
    S.mesh(g['tex'],np.stack([F*(e@r)/z,-F*(e@u)/z],-1),uv=np.stack([((gx-S.cam[0])*S.cam[3]+960)/1920,1-((gy-S.cam[1])*S.cam[3]+540)/1080],-1),tint=(.02,.03,.05),opacity=a.get('sh',.62))
def form(S,g,x,h,k=.5):
    """instead of S.layer(g): he has a side towards the sun (left) and a side away from it, with a clear step between them, on the body and along every limb"""
    z=S.cam[3]; X=(x-S.cam[0])*z; d=.022*h*z; S.layer(g)
    with S.group(keep=True) as a: S.layer_sprite(g,-d,-d*.5,w=1920,screen=True)
    S.layer(g,mask=a['tex'],invert=True,tint=(1-.78*k,1-.74*k,1-.62*k),opacity=.85)
    with S.group(keep=True) as b: S.draw2d(lambda c:c.drawPath(half(X,h*z),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,1),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,max(.010*h*z,1.)))),key=None,screen=True)
    S.layer(g,mask=b['tex'],tint=(1-.62*k,1-.58*k,1-.46*k),opacity=.8)
def half(X,H):
    p=skia.Path(); p.addPoly([skia.Point(float(X+a*H),float(b)) for a,b in ((.02,-900),(.05,-200),(.035,0),(.06,200),(.05,900),(1.2,900),(1.2,-900))],True); return p
MARD='assets/cut/s15/mar_drawn.png'; MSZ,MFT,MHD,MHT=(1300,3267),(650.,3227.),(616.5,1050.8),2827.5      # bake15.py: size, foot, the coil under her head, height in the picture
def doll(S,x,y,H,rot=0.,rise=1.,**fx):
    """the Marotte is here only a drawing he makes for himself: one flat piece of painted card, always the same smile. She never moves; only a push or the land moves her. (x,y): foot of the stick; rise: how far she has stood up"""
    S.sprite(MARD,x,y,scale=H/MHT,rot=rot,flip=True,sy=rise,anchor=(MFT[0]/MSZ[0],MFT[1]/MSZ[1]),**{**dict(shadow=.3,shadow_off=(2,3),shadow_blur=4,tint=(.98,.96,.92)),**fx})
def dollat(H,rot,q=MHD):
    """a point of the drawing, seen from the foot of the stick"""
    k=H/MHT; X,Y=-(q[0]-MFT[0])*k,(q[1]-MFT[1])*k; a=math.radians(rot); return np.array([X*math.cos(a)-Y*math.sin(a),X*math.sin(a)+Y*math.cos(a)])
def marotte(S,CF,w,h=2.7,rot=0.,rise=1.):
    """the drawn Marotte in the valley"""
    b=geo.pxc(np.asarray(w,float),CF); H=geo.viewc(CF)[4]*h/b[2]; x,y=float(b[0]),float(b[1]); a=dict(x=x,y=y,h=H*rise,world=np.asarray(w,float),up=np.array([0,0,1.]),sh=.5)
    with S.group(keep=True) as g: doll(S,x,y+.01*H,H,rot,rise)
    if w[2]<.05: shadow(S,g,a,CF)
    contact(S,x,y+.01*H,H*.045,H*.012,.6); S.layer(g)
def wash(S,sh,col,opacity=1.,blend='over',mask=None):
    """one colour through a soft gradient (only the alpha of the gradient counts). Colour and shape apart: a half-transparent colour drawn at once comes out as an added light"""
    with S.group(keep=True) as m: S.draw2d(lambda c:c.drawPaint(skia.Paint(Shader=sh)),key=None,screen=True)
    with S.group(keep=True) as f: S.draw2d(lambda c:c.drawPaint(skia.Paint(Color4f=skia.Color4f(*col,1.))),key=('fill',col),screen=True)
    if mask is None: S.layer(f,mask=m['tex'],opacity=opacity,blend=blend); return
    with S.group(keep=True) as g: S.layer(f,mask=m['tex'])
    S.layer(g,mask=mask['tex'],opacity=opacity,blend=blend)
_al=lambda *A:[skia.Color4f(1,1,1,a).toColor() for a in A]
def violet(S,x,y,rx,ry,a=1.,mask=None,col=(.58,.27,1.)):
    """the light of the hole on the ground round it, or (mask: a kept group) on a figure near it"""
    m=skia.Matrix(); m.setScale(1.,ry/rx,x,y); wash(S,skia.GradientShader.MakeRadial(skia.Point(float(x),float(y)),float(rx),_al(1.,.80,.30,.08,0.),[0.,.3,.6,.82,1.],localMatrix=m),col,a,'screen',mask)
def flatcomp(S,CF,pos,ang,L,z=.02,sh=1,op=.30,tint=(.98,.95,.88)):
    """the Compass lying on the ground, seen in the perspective of the ground, with its shadow on it"""
    cam=list(S.cam); S.camera()
    with S.group(keep=True) as g: legs(S,np.array([0.,-330]),np.array([-330*op,320.]),np.array([330*op,320.]),dict(tint=tint))
    S.cam=cam; g['tex'].build_mipmaps(); a,b=np.meshgrid(np.linspace(-260,260,7),np.linspace(-420,420,9)); c,s_=math.cos(ang),math.sin(ang); u,v=a*L/660,-b*L/660; o=lambda dx,dy,zz:geo.pxc(np.stack([pos[0]+dx+u*c-v*s_,pos[1]+dy+u*s_+v*c,np.full(u.shape,float(zz))],-1),CF)[...,:2]; uv=np.stack([(a+960)/1920,1-(b+540)/1080],-1)
    if sh: S.mesh(g['tex'],o(.09,.055,.0),uv=uv,tint=(.02,.02,.03),opacity=.6); S.mesh(g['tex'],o(0,0,z),uv=uv)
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
HX,HY,HH=905.,600.,2900.                # the middle of the close view in the picture of N1
FOLK=[('vil_yellow',(1040,655),1.9,(1,-.25),2),('vil_green',(716,756),2.2,(-1,.12),1),('vil_orange',(782,652),2.05,(-1.,-.2),4)]      # who, where the feet stand in the picture of N1, height in the world, where he steps back to, seed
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
            if pic is not None and n=='vil_orange': continue      # she would stand behind the head of his friend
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
def near_rig(S):
    P=fingers(S,fists(S,Puppet(S,'assets/cut/fool/motley'))); P.parts['head']['img']='../../s15/head_soft.png'; P.parts['head'].pop('faces',None); S.tex('assets/cut/s15/head_soft.png'); return P
def shotH(S,t):
    q=(t-TH)/(T1-TH); z=1+.02*q; S.camera(); S.sprite(home(S),0,0,w=1970*z,screen=True); CF=geo.camN(100.); K=HRX*z; folk(S,t,CF,'home',pic=lambda x,y:((((x+960)-HX)*K,((y+540)-HY)*K),K))
    b=beats(t,BH,seed=3); P=S.near; p=step(t); x,y=P.point(P.solve(0,0,HH,pose=dict(torso=-8),rot=-6,jitter=0),'head',573,900); x,y=HP[0]-x,HP[1]-y; pose=b['pose']; SO=lambda e:P.solve(x,y,HH,{**pose,**e},rot=-6,jitter=0,seed=3,t=t)
    # she stands beside him, a drawing: he laughs, gives her a push, and she only tips and comes to rest again
    ro=MTIP.get(int(round((p-PUSH_)*8)),0.); mx,my=MXY; nk=np.array([mx,my])+dollat(MH,ro+2); T_=None
    with S.group(keep=True) as gm: doll(S,mx,my,MH,ro+2,shadow=.42,shadow_off=(-14,18),shadow_blur=18,tint=(1.,.98,.94))
    S.layer(gm)
    for a,(q,A) in HANDP:
        if p>=a: T_=(nk if q else np.zeros(2))+A
    if T_ is not None: pose.update(ik(P,SO,T_,'L',1))
    P.draw(x,y,HH,t=t,pose=pose,rot=-6,jitter=.35,seed=3,face=b['face'],swap=b['swap'],show=('crown','openL'),hide=['tasA'],shadow=.55,shadow_blur=40,shadow_off=(-26,30),tint=(.97,.93,.87))
    S.post.update(bloom=.12,vig=.36,paper=.13,grain=.02,sat=1.0,contrast=1.03,sharpen=.16,vcol=(.34,.36,.40))
# ---------------------------------------------------------------- N: the crack
HX_=np.linspace(-1.22,1.22,9); HY_=np.array([.16,.05,-.08,-.02,.09,.04,-.07,-.12,-.02])      # the hole lies along the edge of the land (HOLEB is its middle)
def hole(S,CF,t,op=1.,run=1.,wd=.27,seed=4,flip=1):
    """the hole of the film, small, in the ground of the valley: kit/tear.py, short and wide"""
    M=np.array([[geo3.HOLEB[0]+x,geo3.HOLEB[1]+y,0.] for x,y in zip(HX_[::flip],HY_[::flip])]); q=geo.pxc(M,CF); w=wd*np.array([.35,.75,1.,1.1,1.05,.95,1.,.7,.35])*geo.viewc(CF)[4]/q[:,2]; r=float(w.max())*3.4; c=q[4,:2]+[-.35*r,-.32*r]
    crack(S,q[:,:2],t,open=op,run=run,width=np.maximum(w,3.),amb=(.96,.93,.88),seed=seed,jag=.14,r=r,center=c,spill=.25,shadow=1.3,lip=.8); return q[4,:2],float(q[-1,0]-q[0,0])/2
def shotN1(S,t):
    S.fool.parts['palmL']['scale']=.42
    p=step(t); CF=geo.camN(100.); put(S,pic(S,2400)); u=float(geo.ss(t,6.75,7.4)); S.camera(205+8*u,112+26*u,0,1.28+.24*u); S.sprite(S.ft,0,0,w=1920)
    if p>=HOLE: n=int(round((p-HOLE)*8)); vc=geo.pxc(np.array([*geo3.HOLEB,0.]),CF); vr=[.4,.8,1.15,1.][min(n,3)]; violet(S,(vc[0]-S.cam[0])*S.cam[3],(vc[1]-S.cam[1])*S.cam[3],430*vr,120*vr,.55); hole(S,CF,t,[.30,.66,1.10,1.][min(n,3)],[.55,.85,1.,1.][min(n,3)])
    folk(S,t,CF,'start'); marotte(S,CF,geo3.MARP)
    w=geo.bil(geo.paperN(0),*geo.MAN); q=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo.FH/q[2]; b=beats(t,B1,seed=3); A=dict(x=float(q[0]),y=float(q[1]),h=h,world=w,up=np.array([0,0,1.])); pose=scaled(b['pose'],h)
    if b['i']>0:      # his hand goes to his mouth
        SO=lambda e:S.fool.solve(A['x'],A['y'],h,{**pose,**e},jitter=0,seed=3,t=t); M=SO({}); m=np.array(S.fool.point(M,'head',318,901)); a0=np.array(S.fool.point(M,'foreLo',200,640)); u=[.45,.9,1.][min(int(round((p-T_WORRY)*8)),2)]; pose.update(ik(S.fool,SO,a0*(1-u)+(m+[.004*h,.040*h])*u,'L',-1))
    with S.group(keep=True) as g: S.fool.draw(A['x'],A['y'],h,t=t,pose=pose,face=b['face'],swap=b['swap'],show=CO,seed=3,jitter=.5,sat=.92,contrast=1.02,shadow=.30,shadow_off=(2,3),shadow_blur=4,tint=(1.,.98,.92))
    shadow(S,g,A,CF); M=S.fool.solve(A['x'],A['y'],h,pose,jitter=0,seed=3,t=t)
    for n in('shinL','shinR'): w_,h_=S.tex(os.path.join(S.fool.dir,S.fool.parts[n]['img'])).size; X,Y=S.fool.point(M,n,w_*.5,h_*.96); contact(S,X-.01*h,max(Y,A['y']-.02*h)+2,h*.055,h*.010)      # one under each foot, where the foot is
    form(S,g,A['x'],h)
    if p>=HOLE: violet(S,(vc[0]-S.cam[0])*S.cam[3]+120,(vc[1]-S.cam[1])*S.cam[3]-60,880,520,.30,mask=g)
    finish(S)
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
    form(S,g,x,h)
def arcline(S,CF,a0,a1,al=1.):
    """the arc on the ground: bone-white, like the line of light of the old valley"""
    P=np.array([geo.pxc(onarc(a),CF) for a in np.linspace(a0,a1,max(int(abs(a1-a0)/4),2))]); F=geo.viewc(CF)[4]
    def f(cv):
        for i,k,co in [(i,1.45,(.10,.08,.07,.6)) for i in range(len(P)-1)]+[(i,1.,(1.,.96,.84,1.)) for i in range(len(P)-1)]:
            w=max(F*.04/P[i,2],2.5); dy=w*.4*(k>1); cv.drawLine(float(P[i,0]),float(P[i,1]+dy),float(P[i+1,0]),float(P[i+1,1]+dy),skia.Paint(AntiAlias=True,StrokeWidth=float(w*k),StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(*co[:3],1.) if k==1. else skia.Color4f(*co[:3],.6)))
    S.draw2d(f,key=None,opacity=al,emit=.25)
def ghost(S,k):
    """the page he kneels on was his home: a scraped page keeps the ghost of its picture. It lies where the land has not come back yet"""
    a=pic(S,2400+k)
    if S.gho is None:
        v=pic(S,2440).astype(np.float32); e=pic(S,2400+geo.KE).astype(np.float32); d=np.abs(v-e).max(-1); L=v@np.array([.3,.59,.11],np.float32); B=cv2.GaussianBlur(L,(0,0),5); ln=np.clip((B-L)/np.maximum(B,30)*3.2,0,1); body=np.clip((cv2.GaussianBlur(e@np.array([.3,.59,.11],np.float32),(0,0),3)-cv2.GaussianBlur(L,(0,0),2.2))/110,0,1); wash=np.clip(d/40,0,1); S.gho=((.30*ln+.15*body)*wash,e)
    g,e=S.gho; g=g*(1. if k==geo.KE else {36:.8,37:.55,38:.25,39:0.,40:0.}.get(k,1.)); here=np.clip((26-cv2.GaussianBlur(np.abs(a.astype(np.float32)-e).max(-1),(0,0),2.))/14,0,1) if k!=geo.KE else 1.; m=(g*here)[...,None]; return (a*(1-m*np.array([.62,.78,.95],np.float32))).clip(0,255).astype(np.uint8)
MARP_=np.array([4.1,-17.5,0.])
def shotP(S,t):
    """he kneels in the foreground, draws one arc, and the valley stands up out of the ground: he has his home back"""
    p=step(t); k=landP(p); CF=geo.camN(100+geo.K2/24.); put(S,ghost(S,k) if k!=geo.K2 else pic(S,2400+k)); z=1+.62*(1-float(geo.ss(t,1.25,2.625))); S.camera(960*(1-1/z),*(np.array([60.])*(1-1/z)*2.6),0,z); S.sprite(S.ft,0,0,w=1920)
    if DRAW<=p<RUNS: arcline(S,CF,TH0,sweep(p))
    if k!=geo.KE: folk(S,t,CF,'home',k=k if k!=geo.K2 else 40)
    up_=None if k==geo.KE else geo.stands(k,*MARP_[:2])      # she stands up out of the ground like the trees and the people
    if up_ is not None: marotte(S,CF,MARP_,2.3,rise=up_)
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
    V=geo3.sheetB(k); q=geo.pxc(V,CF)[...,:2]; m=[i for i in range(len(V)-1) if geo3.BP[i,0,1]-geo3.YE<geo3.WB+.03]; W_=geo3.WB*geo3.wide(); return [(q[i,j],q[i,j+1],q[i+1,j+1],q[i+1,j]) for i in m for j in range(V.shape[1]-1) if abs(q[i,j,0])<1100 and geo3.BP[i,0,1]-geo3.YE<W_[j]]
def onskin(k,x,s):
    """where a point of the strip is in state k: x from the middle of the hole, s from the edge; for the pleats: the height of the land over the point x on the ground"""
    V=geo3.sheetB(k); i=int(np.argmin(np.abs(geo3.BP[:,0,1]-geo3.YE-s))); X=V[i,:,0]; return np.array([np.interp(geo3.HOLEB[0]+x,X,V[i,:,c]) for c in range(3)])
def layer_plate(S,L):
    with S.group(keep=True) as g: S.sprite(S.ft,0,0,w=1920)
    with S.group(keep=True) as m: S.draw2d(poly(L),key=None)
    S.layer(g,mask=m['tex'])
def veil(S,y,a=.27):
    """air before everything that is far: the land behind him steps back, the skin and his hands lead"""
    wash(S,skia.GradientShader.MakeLinear(points=[skia.Point(0,-540),skia.Point(0,float(y))],colors=_al(1.,.85,0.),positions=[0.,.55,1.]),(.56,.57,.52),a)
HANDS=('armL','foreL','handL','foreLo','palmL','foreR','handR','foreRo','palmR'); LIE=geo3.LIE; KP_=geo3.KP
LOWX=.07
BOW={3:250.,4:215.,5:200.,6:190.,7:180.,8:320.,9:170.,10:215.,11:200.,12:215.,13:190.}      # how far he bows over the edge (pixels of the torso)
def shotB(S,t):
    """he kneels on his land beside the hole; behind him everything he has made. He turns the edge of the land over the hole, pats it, and the light under it goes out. Then it folds on without him and runs away from under his knees"""
    p=step(t); k=landB(p); n=geo3.picB(round((t-T2)*24)); CF=geo3.state(n)['cam']; put(S,pic(S,n)); S.camera(); S.sprite(S.ft,0,0,w=1920); P=S.fool; P.parts['palmL']['scale']=.42; b=beats(t,BB,seed=3); cx=geo3.HOLEB[0]; YE=geo3.YE; sh_=p>=T_SHOCK; on=lambda X,Y,Z=0.:geo.pxc(np.array([X,Y,Z]),CF)[:2]; mix=lambda A,B,v:np.asarray(A)*(1-v)+np.asarray(B)*v
    folk(S,t,CF,'afraid' if p<T_GLAD+.25 or sh_ else 'home'); veil(S,on(cx,YE+4.5)[1]+30)
    marotte(S,CF,geo3.MARP)
    vc=on(cx,geo3.HOLEB[1]); vw=on(cx+1.2,geo3.HOLEB[1])[0]-vc[0]
    if k<LIE: violet(S,*vc,vw*2.1,vw*.62,.5); hole(S,CF,t,wd=.25)
    y0=.95+geo3.BACK[min(k,KP_-1)]; z0=0.; rot=0.; gone=False      # how far from the edge he kneels
    if k>KP_:      # the folds lift him, shake him, and leave him on the page
        V=geo3.sheetB(k); i=int(np.argmin(np.abs(V[:,int(np.argmin(np.abs(V[0,:,0]-cx-2.05))),1]-YE-y0))); m=np.abs(V[i,:,0]-cx-2.05)<.45; ed=float(np.interp(cx+2.05,V[0,:,0],V[0,:,1]))-YE; gone=ed>y0-.35; z0=0. if gone else .88*float(V[i,m,2].max()); rot=0. if gone else [5,-5,4,-4][(k-KP_)%4]
    w=geo3.MANB+np.array([0.,y0-.95,z0]); q=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo3.FHB/q[2]; x,y=float(q[0]),float(q[1]); pose=scaled(b['pose'],h); low=GRIP-.125<=p and k<3; dr_=0. if p<GRIP-.125 or sh_ else 60. if p<GRIP else (130.,110.,60.)[k] if low else BOW.get(k,190.); pose['torso']=(pose.get('torso',0.),-dr_*.35,dr_)      # he bows towards us, over the edge
    if low: kn=lambda q:np.array(P.point(P.solve(x,y,h,q,jitter=0,seed=3,t=t),'legL',90,630)); d_=kn(scaled(SITB,h))-kn(pose); x,y=x+float(d_[0])+LOWX*h,y+float(d_[1])      # his knees stay where they were
    SO=lambda e:P.solve(x,y,h,{**pose,**e},rot=rot,jitter=0,seed=3,t=t); M=SO({}); knee=np.array(P.point(M,'legL',90,330)); cpos=np.array([cx+3.0,YE+.45,0.]); spot=on(cpos[0]+.10,cpos[1]+.5,.1); hold=np.array([x+.19*h,y-.31*h]); up=np.array([0,-.10*h]); ks=min(k,KP_)
    E=[geo.pxc(np.array([onskin(ks,g+d,s) for d,s in((0,0.),(0,.34),(-.12,0.),(.12,0.))]),CF)[:,:2] for g in ((.80,1.40) if low else geo3.GRIPX)]; grip=GRIP<=p and k<LIE; Lc=Rc=Lo=Ro=None      # Lc, Rc: closed hands or hands that hold the edge; Lo, Ro: open ones
    if p<LAY: Lo=knee; Rc=hold
    elif p<LAY+.5: v=[.3,.7,1.,1.][min(int(round((p-LAY)*8)),3)]; Lo=knee; Rc=mix(hold,spot,v)
    elif p<GRIP: v=[.4,.8][int(p>=GRIP-.125)]; Lc=mix(knee,E[0][0],v); Rc=mix(spot,E[1][0],v)
    elif grip: Lc,Rc=E[0][0]+[0,-.012*h],E[1][0]+[0,-.012*h]
    elif not sh_:
        pt=on(*onskin(ks,geo3.PATX[0]+(.05 if k==KP_ else 0),geo3.WB-geo3.PATX[1])); Lo=pt+[-.01*h,-.035*h]; Ro=on(*onskin(ks if k<KP_ else 13,1.12,.55))+[0,-.035*h]
        if k in(9,11) and p>=PAT[0]-.25: Lo=Lo+up*(1.5 if p>=PAT[0]-.125 else .8)      # up between the pats, high before it comes down
        if k==KP_: Lo=Lo+[0,-.02*h]
    if not sh_: pose.update(ik(P,SO,Lc,'Lc',-1) if Lc is not None else ik(P,SO,Lo,'L',-1)); pose.update(ik(P,SO,Rc,'R',1) if Rc is not None else ikR(P,SO,Ro))
    show=('crown',)+(() if Lc is not None else ('openL',))+(() if Rc is not None else ('openR',)); A=dict(x=x,y=y,h=h,world=w*[1,1,0],up=np.array([0,0,1.])); fx=dict(t=t,pose=pose,rot=rot,face=b['face'],swap=b['swap'],show=show,seed=3,jitter=0. if grip else .5,sat=.92,contrast=1.02,tint=(1.,.98,.92),shadow_blur=6); lay=dict(tint=(1.,.97,.90),shadow=.42,shadow_off=(2,4),shadow_blur=4); hd=(('handL','handR') if grip else ())+(('tasC','tasD') if low else ())
    v=0. if p<LAY else min((p-LAY)*8+1,4)/4.; M=P.solve(x,y,h,pose,rot=rot,jitter=0,seed=3,t=t); S.hands=(Lc,Rc,Lo,M,x,y,h)
    if v>=1 and not sh_: flatcomp(S,CF,cpos,math.radians(62),1.6)
    with S.group(keep=True) as g:
        P.draw(x,y,h,shadow=.32,shadow_off=(3,5),hide=hd,**fx)
        if v<1: H_=held(P.point(M,'handR',*P.parts['handR']['pivot']),h); r=[0.,.35,.9][min(int(round((p-LAY)*8)),2)] if p>=LAY else 0.; c,s_=math.cos(r),math.sin(r); R2=np.array([[c,-s_],[s_,c]]); legs(S,H_[0],H_[0]+R2@(H_[1]-H_[0]),H_[0]+R2@(H_[2]-H_[0]),lay); P.draw(x,y,h,hide=[n for n in P.parts if n!='handR'],shadow=.3,shadow_off=(2,3),**fx)
    if not sh_ or gone: shadow(S,g,A,CF)
    knees(S,x,y,h)
    if sh_: flatcomp(S,CF,cpos,math.radians(62-(0 if gone else 7*(k-KP_-1))),1.6,z=.02 if gone or k==KP_ else .5,sh=int(gone or k==KP_))
    form(S,g,x,h)
    if k<LIE: violet(S,*vc,vw*2.4,vw*1.5,.34*(1. if k<3 else .5),mask=g)
    if 0<k<=LIE: W_=geo3.WB*geo3.wide(); c_=[(float(a),float(b)) for a,b,_ in geo.pxc(np.stack([geo3.BX,YE+W_,0*W_],-1)[W_>0],CF)]; layer_plate(S,flapB(k,CF)+([c_+[(c_[-1][0],560.),(c_[0][0],560.)]] if k<=LIE else []))      # what he turns over stands before his knees
    if grip:      # his fingers come over the edge to our side
        for i,(f_,e) in enumerate(zip(('grip_L','grip_R'),E)):
            a_=np.array(P.point(M,'fore'+'LR'[i],*P.parts['hand'+'LR'[i]]['at'])); d=e[1]-e[0]; L=float(np.hypot(*d)); r=math.degrees(math.atan2(d[1],d[0]))-90 if k else 0.; r=max(-28.,min(28.,r)); w_=.062*h; sy=max(min(L/(.080*h),1.),.55); o=a_ if np.hypot(*(a_-e[0]))>.05*h else e[0]
            S.sprite(f'assets/cut/s15/{f_}.png',float(o[0]),float(o[1]),w=w_,rot=r,sy=sy,anchor=(.5,.16),shadow=.45,shadow_off=(3,5),shadow_blur=5,sat=.92,tint=(1.,.96,.90),edge=.5)
    elif (Lc is not None or Lo is not None) and not sh_ and p>=LAY+.5:
        with S.group(keep=True) as g2: P.draw(x,y,h,hide=[n for n in P.parts if n not in HANDS],shadow=.42,shadow_off=(4,7),**fx)
        form(S,g2,x,h)
    finish(S)
# ---------------------------------------------------------------- F: the people fold too, and wave on
CR=(0.,.27,.50,.71,1.30)      # where the creases are, in heights of the figure from the feet up
FF=[('vil_yellow',(3.0,14.3),4.1,2,2),('vil_green',(5.0,11.),4.5,0,1),('vil_redlady',(5.2,17.),4.4,1,6)]      # who, on which place of the paper he stands (row, ridge: 11 and 17 are crests, 14.3 is the flat strip between them), height, the beat on which he creases first, seed
MARF=(405,300)      # the Marotte beside them, in the first picture
def spots():
    g=ground(geo3.camF3(0),MARF[0]+960,MARF[1]+540); return [f[1] for f in FF]+[(float(np.interp(g[1],geo.Y0[:,0],np.arange(geo.NI))),float(np.interp(g[0],geo.X0[0],np.arange(geo.NJ))))]
def foldclock(t):
    """F: the picture of the folding land at time t. It folds in four beats: a quarter of a second it moves, a quarter it holds"""
    return int(round((geo3.NF-1)/4*sum(float(geo.ss(t,b,b+.25)) for b in BEATF)))
def angle(p,c):
    """degrees each panel is tilted: one crease deeper on every beat of the land, from beat c on"""
    a=0.
    for i,b in enumerate(BEATF):
        n=int(round((p-b)*8))
        if i>=c and n>=0: v=(24.,36.,42.,46.)[i-c]; a=a+(v-a)*(.6 if n==0 else 1.)+(4. if n==1 else 0.)
    return a
MANF=np.array([4.8,-20.6,0.])      # he has stayed behind on the bare page, in front of it all
def shotF(S,t):
    p=step(t); f=foldclock(t); q=geo3.state(2600+f); CF=q['cam']; put(S,pic(S,2600+f)); S.camera(); S.sprite(S.ft,0,0,w=1920); V=geo3.foldF(f); L=[]; sp=spots()
    for (n,_,h,c,sd),(i,j) in zip(FF,sp):
        v=geo.bil(V,i,j); b=geo.pxc(v,CF); L.append((float(b[2]),n,b,h,c,sd))
    v=geo.bil(V,*sp[-1]); L.append((float(geo.pxc(v,CF)[2]),None,v,0,0,0))
    for d,n,b,h,c,sd in sorted(L,key=lambda a:-a[0]):
        if n is None: marotte(S,CF,b,2.9,rot=-9.*sum(p>=b_+.125 for b_ in BEATF)/4.); continue      # the land tips her, nothing else
        H=geo.viewc(CF)[4]*h/d; x,y=float(b[0]),float(b[1])+.02*H; P=S.folk[n]; up=P.rig['up']; a_=min(max((p-TF)*8,0),2)/2.; w=[0,16,0,-16][int(round(p*8)//2+sd)%4]; J=('armR','foreR') if n=='vil_green' else ('armL','foreL'); pose={j_:up[j_]*a_+w*a_*(1 if 'fore' in j_ else .6) for j_ in J if j_ in up}; pose.update(head=-4+3*(w>0),torso=2); th=math.radians(angle(p,c))      # one arm up: it waves, it does not call for help
        K=min(960./(1.32*H),2.2); cam=list(S.cam); S.camera()      # drawn large in the middle of its own layer, so that the folded card stays sharp
        with S.group(keep=True) as gg: P.draw(0,470,H*K,t=t,pose=pose,face='happy',seed=sd,jitter=.4,sat=.95,contrast=1.,tint=(.97,.93,.86))
        S.cam=cam; contact(S,x,y,H*.2,H*.03,.6); card(S,gg,x,y,H,th,sd,K)
    w=MANF; b=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo3.FHB/b[2]; x,y=float(b[0]),float(b[1]); B=beats(t,BF,seed=3); P=S.fool; P.parts['palmL']['scale']=.42*1.15; A=dict(x=x,y=y,h=h,world=w,up=np.array([0,0,1.]))
    with S.group(keep=True) as g: P.draw(x,y,h,t=t,pose=scaled(B['pose'],h),face=B['face'],swap=B['swap'],show=('crown','openL','openR'),seed=3,jitter=.5,sat=.92,contrast=1.02,tint=(1.,.98,.92),shadow=.32,shadow_off=(3,5),shadow_blur=6)
    shadow(S,g,A,CF); knees(S,x,y,h); flatcomp(S,CF,MANF+[-2.0,-.55,0.],math.radians(96),1.75); form(S,g,x,h); P.parts['palmL']['scale']=.42
    finish(S)
def card(S,g,x,y,H,th,sd,K):
    """a figure as a folding card: panels tilt to us and away by turns; seen a little from the left and from above. In its own layer it is K times as large and stands at (0,470)"""
    g['tex'].build_mipmaps(); c,s_=math.cos(th),math.sin(th); W=.62*H; yy=0.; z=0.; X0,X1=x-W,x+W; sl=.035*H*(1 if sd%2 else -1); uv=lambda a,b:np.array([((a-x)*K+960)/1920,1-((b-y)*K+470+540)/1080]); pr=lambda a,b,z_:np.array([x+(a-x)*(1+z_*.30/H)+z_*.62,y+(b)*(1+z_*.10/H)+z_*.16]); Q=[]; cr=CR if th>0 else (0.,1.30)
    for i in range(len(cr)-1):
        l=(cr[i+1]-cr[i])*H; sg=1 if i%2==0 else -1; z1=z+sg*l*s_; y1=yy-l*c; e0=sl*(0 if i==0 else 1); e1=sl*(0 if i==len(cr)-2 else 1); t0,t1=y-cr[i]*H,y-cr[i+1]*H; dn=.05*H if i==0 else 0.      # the lowest panel reaches a little below the feet
        Q.append((max(z,z1),np.array([[pr(X0,y1-e1*c,z1),pr(X1,y1+e1*c,z1)],[pr(X0,yy-e0*c+dn*c,z),pr(X1,yy+e0*c+dn*c,z)]]),np.array([[uv(X0,t1-e1),uv(X1,t1+e1)],[uv(X0,t0-e0+dn),uv(X1,t0+e0+dn)]]),sg)); yy,z=y1,z1
    for zz,P_,U,sg in Q:
        k=1.+.14*s_ if sg<0 else 1-.60*s_
        for dy,co,o in ((3,(.03,.02,.02),.30*s_),(0,(k*1.0,k*.98,k*(1.0 if sg<0 else 1.06)),1.)):
            if o>0: S.mesh(g['tex'],P_+[dy*.8,dy],uv=U,tint=co,opacity=o)
def knees(S,x,y,h,a=1.):
    """he kneels: a firm dark line where his knees and shins press the ground, a soft one round it"""
    contact(S,x-.03*h,y+.010*h,h*.20,h*.022,.55*a); contact(S,x-.03*h,y+.004*h,h*.15,h*.008,.8*a)
# ---------------------------------------------------------------- R: left behind
def silR(q):
    X=geo.ap(q['M'],q['V'].reshape(-1,3)); e=geo.pxc(X,q['cam']); return e,[e[t_,:2] for t_ in geo.TR if e[t_,2].min()>.3]
MHEND=(-700.,-330.)
def shotR(S,t):
    p=step(t); f=min(max(int(round((t-TR)*24)),0),geo3.FR-1); q=geo3.state(2700+f); CF=q['cam']; a=pic(S,2700+f); lw=float(geo.ss(t,17.75,17.93))
    if lw>0: a=(a*(1-lw)+pic_('out/frames3d/s15_rk/00431.jpg')*lw).astype(np.uint8)      # LASTP: the ball of the last picture of version 2, with which s36 begins
    put(S,a); S.camera(); S.sprite(S.ft,0,0,w=1920); d=float(geo.ss(q['t'],15.2,18.9)); fade=float(geo.ss(t,17.0,17.4)); e,T_=silR(q); dk=np.array([1.,1.,1.])*(1-.42*min(d,1.))*(1-fade); tint=tuple(dk*[.98,.96,.95])
    c=np.array([(e[:,0].min()+e[:,0].max())/2,(e[:,1].min()+e[:,1].max())/2]); v=e[:,:2]-c; an=np.degrees(np.arctan2(v[:,0],-v[:,1])); ph=80.-12.*float(geo.ss(t,15.2,16.2)); r=float(np.hypot(*v.T)[np.abs(an-ph)<9].max()) if (np.abs(an-ph)<9).any() else 200.
    if p<GO+1.0:      # she looks out of the folds at him, large, on the side of his hand; the folds take her away and then draw her in
        up=pick(p,[(0,1.)]+[(GO+.125*i,v) for i,v in enumerate((.86,.70,.55,.40,.24,.06,-.14,-.4))]); HH_=900.*min(max(r/300.,.92),1.1); hd=224.*HH_/700.; dr=np.array([math.sin(math.radians(ph)),-math.cos(math.radians(ph))]); hp=c+dr*(r-20+(up-.42)*hd*1.15); hp[1]=max(hp[1],-540+1.0*hd); ro=44-12*float(geo.ss(t,15.2,16.2)); HD=HH_*.98
        with S.group(keep=True) as g: o=dollat(HD,ro); doll(S,hp[0]-o[0],hp[1]-o[1],HD,ro,crop=(0,0,1,.50),shadow_off=(1.5,2.5),shadow_blur=2,tint=(tint[0],tint[1],tint[2]*.96))
        n_=np.array([-dr[1],dr[0]]); half=[c+dr*r*.35+n_*900,c+dr*r*.35-n_*900,c-dr*1500-n_*900,c-dr*1500+n_*900]      # nothing of her stick on the far side
        with S.group(keep=True) as m: S.draw2d(poly(T_+[half],1.),key=None)
        S.layer(g,mask=m['tex'],invert=True); S.mh=hp
    if t<17.7:      # he goes out like the light: he turns dark, never transparent
        CF=geo3.camR(min(f,round((17.0-TR)*24))); w=geo3.MANR; b=geo.pxc(w,CF); h=geo.viewc(CF)[4]*geo3.FHB/b[2]; x,y=float(b[0]),float(b[1]); B=beats(t,BR,seed=3); pose=scaled(B['pose'],h); P=S.fool; P.parts['palmL']['scale']=.42*1.35; A=dict(x=x,y=y,h=h,world=w,up=np.array([0,0,1.]),sh=.60*(1-d))
        aim=S.mh if p<GO+.75 else MHEND; SO=lambda e:P.solve(x,y,h,{**pose,**e},jitter=0,seed=3,t=t); m=np.array(P.point(SO({}),'armL',*P.parts['armL']['pivot'])); u=min(int(round((p-TR)*8))+1,3)/3. if p<T_REACH else 1.; T_=m+(np.asarray(aim)-m)/np.hypot(*(np.asarray(aim)-m))*h*(.24+.07*u if p<T_REACH else .335); pose.update(ik(P,SO,T_,'L',-1))      # his hand goes after her, along the line from his shoulder to her face
        with S.group(keep=True) as g: P.draw(x,y,h,t=t,pose=pose,face=B['face'],swap=B['swap'],show=('crown','openL','openR'),seed=3,jitter=.5*(fade<.5),sat=.92,contrast=1.02,tint=tint,shadow=.3*(1-fade),shadow_off=(3,5),shadow_blur=6)
        with S.group(keep=True) as gz:
            e_=geo.pxc(w+np.array([.811,.507,0.])*5.5,CF)[:2]; S.draw2d(lambda c:c.drawPath(wedge(x-.05*h,y,e_,h*.10),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(0,0,0,float(A['sh'])),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,3.))),key=None); knees(S,x,y,h,1-fade)      # low sun from the left: a long shadow away to the right, like that of the ball
            if fade<.99: flatcomp(S,CF,geo3.MANR+[-1.75,.35,0.],math.radians(110),1.75,tint=tint)
            form(S,g,x,h,.5*(1-fade)); P.parts['palmL']['scale']=.42
        S.layer(gz,opacity=1-float(geo.ss(t,17.5,17.7)))
    finish(S,1.,d)

def draw(S,t):
    shotP(S,t) if t<TH else shotH(S,t) if t<T1 else shotN1(S,t) if t<T2 else shotB(S,t) if t<TF else shotF(S,t) if t<TR else shotR(S,t)
