"""s10, 16.125 to 23.75: the devils come. A closed snout pushes in through the tear, opens: fire. One after the other, each out of its throat: the black devil with his hook comes out at us; the green one tears a strip off the border of the page and leaps away with it; the great one comes up to the lens, looks at us, at him, grins, and goes off over us. Then the jaws shut and draw back behind the edge: they are out now. He on his tower at the left: he ducks when the fire comes, he shrinks when the great one looks at him."""
from world import *
import skia
from act1 import ktear,TR,shake,mix_,foot_shadow,END
from far import tower_far
D0,D1=END,END+7.625
HX,HY,HS=478.,18.,.90; HC=(505.,30.); HR=345.          # hinge of the jaws on the stage, scale; the tear
OPEN=1.0; W1,W2,STRIP,LEAP,FACE,UP_,PAST,GRIN,LUNGE,CLOSE=1.5,2.375,3.125,4.0,4.375,4.75,5.5,6.125,6.875,7.125          # the great face: comes out of the throat | stands and looks at us | looks past us, at him | looks at us again and grins | off over us | the jaws shut and draw back
X0,X1=-330.,300.
RED='''uniform sampler2D g; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); float l=clamp(dot(c.rgb,vec3(.42,.42,.16))*1.15,0.,1.3); float h=smoothstep(.0,.5,c.b-c.r); vec3 k=mix(vec3(.09,.012,.02),vec3(.66,.055,.025),smoothstep(.02,.34,l)); k=mix(k,vec3(1.0,.30,.05),smoothstep(.30,.66,l)*(1.-.45*h)); k=mix(k,vec3(1.08,.72,.26),smoothstep(.68,1.0,l)); return vec4(k,c.a); }'''
def paths(S):
    if not hasattr(S,'hellp'): S.hellp=np.load(C+'hell_paths.npy',allow_pickle=True).item()
    return S.hellp
def rotp(q,a,o): r=math.radians(a); c,s=math.cos(r),math.sin(r); q=np.asarray(q,float)-np.array(HI); return np.stack([q[:,0]*c-q[:,1]*s,q[:,0]*s+q[:,1]*c],1)*HS+np.array(o)
HI=(1100.,640.)
def jaws(u):
    """offset of the head to the right (behind the torn edge), turn of the upper and of the lower jaw. It comes in with its mouth shut: one animal"""
    if u>=CLOSE: u=pick(u,[(CLOSE,1.25),(CLOSE+.125,.95),(CLOSE+.25,.55),(CLOSE+.375,.2),(CLOSE+.5,-1.)])
    if u<0: return 900,20,-45,21
    dx,dy=pick(u,[(0,(560,20)),(.125,(420,10)),(.25,(380,6)),(.5,(360,4)),(.625,(200,0)),(.75,(130,0)),(.875,(140,0)),(OPEN,(110,0)),(1.125,(60,0)),(1.25,(20,0)),(1.375,(-6,0)),(1.5,(0,0))]); a,b=pick(u,[(0,(-45,21)),(.5,(-43,19)),(.625,(-45,21)),(.875,(-46,22)),(OPEN,(-37,17)),(1.125,(-26,12)),(1.25,(-12,5)),(1.375,(3,-2)),(1.5,(0,0))])
    if u>1.55: a+=1.6*math.sin(u*5.2); b-=.8*math.sin(u*5.2+.4)
    return dx,dy,a,b
def burn(u): return pick(u,[(CLOSE,.6),(CLOSE+.125,.22),(CLOSE+.25,0.)]) if u>=CLOSE else pick(u,[(0,0.),(OPEN,.22),(1.125,.42),(1.25,.66),(1.375,.88),(1.5,1.)])
def throat(S,t,u,p):
    """the mouth: black, then the fire comes up in it. Tongues of flame with curved edges over the lower lip"""
    dx,dy,a,b=jaws(u); o=(HX+dx,HY+dy); P=paths(S); U_,L_=rotp(P['up'],a,o),rotp(P['lo'],b,o); k=burn(u)
    e0,e1=L_[-1]+np.array([60,-6]),U_[0]+np.array([40,10]); d=e1-e0; n=np.array([d[1],-d[0]])/np.hypot(*d); n=n if n[0]<0 else -n; N=7
    if getattr(S,'cpu',0):
        A,c=TR._aff(S); q=np.vstack([U_,L_]); S.layer(S.polymask(q@A.T+c),tint=(.2+.8*k,.1+.25*k,.05)); return
    def shape(tong):
        w=skia.Path(); w.moveTo(*U_[0]); [w.lineTo(*v) for v in U_[1:]]; [w.lineTo(*v) for v in L_[1:]]; w.lineTo(*e0)
        if not tong: w.lineTo(*e1); w.close(); return w
        for i in range(N):
            m=math.sin(math.pi*(i+.5)/N)**.7; ln=(90+130*rnd('fl',i))*(.75+.25*math.sin(p*7+i*2.3))*k*(.35+.65*m); b0,b1=e0+d*i/N,e0+d*(i+1)/N; tip=e0+d*(i+.62)/N+n*ln+np.array([-10.,-.55*ln]); c0=b0+n*ln*.55+d*(-.02); c1=e0+d*(i+.72)/N+n*ln*.42; w.quadTo(*c0,*tip); w.quadTo(*c1,*b1)
        w.close(); return w
    def white(c): c.drawPath(shape(k>.3),skia.Paint(AntiAlias=True,Color=skia.ColorWHITE))
    with S.group(keep=True) as M: S.draw2d(white,w=2400,h=1500)
    with S.group(mask=M['tex']):
        S.shader('vec4 image(vec2 p){ return vec4(.035,.012,.022,1.); }',{})
        if k>0:
            with S.group(keep=True) as F: TR.flames(S,HX+dx-190,HY+40,430,t*1.25,1.,0.,1.,26)
            with S.group(opacity=min(1.,k*1.05)): S.shader(RED,dict(g=F['tex']))
    if k>.3: S.draw2d(lambda c:c.drawPath(shape(True),skia.Paint(AntiAlias=True,Color=skia.Color(58,10,14),Style=skia.Paint.kStroke_Style,StrokeWidth=5,StrokeJoin=skia.Paint.kRound_Join)),w=2400,h=1500)
def jaw(S,n,a,o,**k): S.sprite(C+f'hell_{n}.png',o[0],o[1],scale=HS,rot=a,anchor=(HI[0]/1340,HI[1]/1240),edge=0,**k)
def head(S,u,L):
    dx,dy,a,b=jaws(u); o=(HX+dx,HY+dy)
    for n,r in(('low',b),('up',a)):
        with S.group(keep=True) as g: jaw(S,n,r,o)
        if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
        lit(S,g,L if u>=OPEN else (0,-100),rw=6,rim=.35 if u<OPEN else .0,dark=.10,hem=0,inhole=True,amb=(.86,.80,.96) if u<OPEN else (1.12,.86,.76))
        if u>=OPEN and not getattr(S,'cpu',0): firelit(S,g,L,.8)
FIRE='''uniform sampler2D g; uniform vec2 L; uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; float a=texture(g,v).a; if(a<.01) return vec4(0.); vec2 d=L-q; float D=length(d); d/=D+1e-3; vec2 n=vec2(d.x,-d.y)/vec2(1920.,1080.); float s=0.; for(int i=1;i<=6;i++) s+=1.-texture(g,v+n*float(i)*2.4).a; s/=6.; float e=smoothstep(.1,.8,s)*exp(-D/900.); return vec4(vec3(1.25,.42,.10),a*e*k); }'''
def firelit(S,g,L,k):
    """a red edge on the side of the fire"""
    if not getattr(S,'cpu',0): S.shader(FIRE,dict(g=g['tex'],L=(float(L[0]),float(L[1])),k=float(k)))
# ---------------------------------------------------------------- the devils
def blackdevil(S,x,y,h,p,st=0.,lean=0.):
    """he is one drawing with a hook in his fist; the leg is used twice. (x,y): under his hip, on the ground. st -1..1: stride"""
    k=h/730.; hip=(492.,440.); r=math.radians(lean); X,Y=x,y-300*k; f=lambda n,a,dx=0,dy=0,**q: S.sprite(C+f'hell_devil_{n}.png',X+dx*k,Y+dy*k,scale=k,rot=a,anchor=(hip[0]/660,hip[1]/770),edge=0,**q)
    f('leg',-54-24*st+lean*.3,22,6,bright=.72); f('leg',-18+24*st+lean*.3); f('body',lean+3*st)
def group_dev(S,L,fn,amb,off=(22,36),drop=.4,mask=None,fk=.9):
    with S.group(keep=True) as g: fn()
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
    if drop>0: dropsh(S,g,off,drop,mask,3.2)
    lit(S,g,L,amb=amb,rw=6,rim=.0,dark=.22,hem=.3,inhole=True); firelit(S,g,L,fk)
def tool(S,P,M,n,part,pt,h,rot,ax=.5,ay=.55): x,y=P.point(M,part,*pt); S.sprite(C+f'hell_{n}.png',x,y,h=h,rot=rot,anchor=(ax,ay),edge=.6)
def walkto(u,keys_):
    """steps: each key is held until the next one"""
    return pick(u,keys_)
#              u     x    y    h   stride lean
BD=[(W1,(330,352,330,.45,-6)),(1.625,(300,366,380,-.30,-4)),(1.75,(262,392,460,.65,-6)),(1.875,(222,425,560,-.30,-2)),(2.0,(190,462,680,.7,-6)),(2.125,(166,505,790,-.2,-2)),(2.25,(150,540,870,.35,0)),(2.375,(146,545,880,.35,3)),(2.625,(120,640,1080,-.2,-4)),(2.75,(70,800,1420,.6,-8)),(2.875,(-60,1080,1980,.2,-10))]; BDOUT=3.0
ST=[(W2,(300,372,350,14)),(2.5,(270,384,410,-12)),(2.625,(235,398,480,14)),(2.75,(205,412,560,-12)),(2.875,(190,424,620,0)),(LEAP,(330,330,700,20)),(LEAP+.125,(640,190,860,-16)),(LEAP+.25,(1100,60,1000,14))]; STOUT=4.375
BAR=446.
def strip_state(u):
    """how far (0..1) the border has come off"""
    return pick(u,[(0,0.),(STRIP,.0),(3.25,.16),(3.375,.42),(3.5,.72),(3.625,1.0)])
def green(S,u,p):
    x,y,h,st=pick(u,ST); h*=1.10; q=strip_state(u); fc='happy'
    if u<2.875: ps=dict(legL=st,legR=-st,tail=14*math.sin(p*9),arms=-8,head=4); ro=0
    elif u<LEAP:
        ro=pick(u,[(2.875,-26),(STRIP,-30),(3.25,-14),(3.375,4),(3.5,18),(3.625,22)]); x+=pick(u,[(2.875,0),(3.25,10),(3.375,36),(3.5,70),(3.625,84)]); ps=dict(legL=16,legR=-14,tail=20*math.sin(p*9),arms=(16 if u<3.25 else -10 if u<3.5 else -34),head=-ro*.5)
    else: ro=pick(u,[(LEAP,14),(LEAP+.125,24),(LEAP+.25,30)]); ps=dict(legL=30+st,legR=-30-st,tail=30,arms=-40,head=-8)
    return x,y,h,ro,ps,fc
def hands_of(S,u,p): x,y,h,ro,ps,fc=green(S,u,p); M=S.stocking.solve(x,y,h,ps,False,ro,1.,1.,31,p); return S.stocking.point(M,'arms',50,67),M
def strip(S,u,p):
    """a strip of the flowered border in his fists: it comes off from the left, the bare skin shows where it was; then it flies after him"""
    q=strip_state(u); 
    if q<=0 or u>=STOUT: return
    (hx,hy),_=hands_of(S,u,p); x0,x1=X0,X1; xf=lerp(x0,x1,q); n=26; bw=42.; e=np.array([hx-10,hy+4]); a=np.array([xf,BAR]); L_=(xf-x0); U=np.linspace(0,1,n)[:,None]
    if u>=LEAP: a=e+np.array([-560.,190.+160*math.sin(p*11)]); mid=(a+e)/2+np.array([30,130.])
    else: mid=(a+e)/2+np.array([-.45*L_*(.4+.6*q)-30,60*(1-q)+30])
    c=a*(1-U)**2+2*mid*U*(1-U)+e*U*U; c[:,1]+=8*np.sin(U[:,0]*9+p*8)*U[:,0]
    T=np.gradient(c,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); w=bw*(1-.55*U**6)*np.minimum(1.,.5+U*7); g=np.stack([c+N*w,c,c-N*w],1); sh=np.clip(.86+.25*N[:,1:2],.6,1.1)*np.ones((1,3)); ln=max(1.,float(np.hypot(*np.diff(c,axis=0).T).sum()))
    uv=np.stack([np.repeat(((xf-U[:,0]*ln)/2350+.5)[:,None],3,1),np.repeat(np.array([[.95,.5,.05]]),n,0)],-1); return g,sh,uv
def border(S,u,p):
    """the page's own border at the bottom of the picture, and the bare place"""
    S.sprite(P+'margin.jpg',0,BAR,w=3000,anchor=(.5,0)); S.viv.draw(1.,0,BAR-20,1.,glint=.6); S.sprite(C+'bar2.png',0,BAR,h=92,anchor=(.5,.5),shadow=.45,shadow_off=(4,12))
    q=strip_state(u)
    if q>0:
        x0,x1=X0,X1; xf=lerp(x0,x1,q); n=40; xs=np.linspace(x0-26,xf,n); j=lambda s:np.array([7*(rnd('sb',s,i//1)-.5)+5*math.sin(i*1.3+s) for i in range(n)]); ends=np.minimum(1,.12+np.arange(n)/3.); e2=np.minimum(1,.10+np.arange(n)[::-1]/4.*(1+.35*np.sin(np.arange(n)*2.1))) if q>=1 else 1.; top=BAR-45*ends*e2+j(1)+(9*(1-e2) if q>=1 else 0); bot=BAR+45*ends*np.sqrt(e2)+j(2); g=np.stack([np.stack([xs,top],1),np.stack([xs,(top+bot)/2],1),np.stack([xs,bot],1)],1); uv=np.stack([np.repeat((xs/2600+.5)[:,None],3,1),np.repeat(np.array([[.42,.46,.50]]),n,0)],-1)
        with S.group(keep=True) as gs: S.mesh('assets/cut/page/vellum.png',g,uv=uv,shade=np.full((n,3),.96))
        if not getattr(S,'cpu',0): gs['tex'].build_mipmaps(); dropsh(S,gs,(-3,-5),.5,None,1.)
        S.layer(gs)
def smoke(S,u,t):
    """three closed puffs out of the corner of the mouth, straight up and away; they move without steps (they are not paper)"""
    for i in range(4):
        v=(u-OPEN-.15-i*.75)/2.6
        if not 0<v<1: continue
        x=lerp(HX-250,HX-560-60*(i%2),v**.8); y=lerp(-190,-640,v); S.sprite(C+f'smoke{(1,4,3,1)[i]}.png',x,y,scale=lerp(.25,1.0,v**.7)*(1.,.75,1.,.95)[i],rot=-16*v+(i*47)%40-20,anchor=(.5,.5),opacity=min(1.,v*9),edge=0,tint=(1.,.92,.95),flip=bool(i%2))
def hell(S,t):
    p=step(t); u=p-D0; tu=t-D0; S.hm=None; zz=keys(tu,[(0,1.),(OPEN,1.),(1.5,1.03),(FACE,1.03),(UP_,1.06),(LUNGE,1.07),(7.6,1.04)]); S.camera(keys(tu,[(0,0),(7.6,-16)]),keys(tu,[(0,0),(7.6,-6)]),0,zz); [shake(S,t,D0+a,b) for a,b in((.125,6),(.625,8),(1.125,13),(2.0,4),(2.25,6),(2.75,9),(3.375,5),(3.625,7),(LEAP,8),(LUNGE+.125,12),(CLOSE+.125,9))]
    S.sprite(S.sky3,40,0,w=2500,bright=.72,glint=.5); k=smooth(prog(tu,OPEN,OPEN+.6))*(1-smooth(prog(tu,CLOSE,CLOSE+.35))); amb=(lerp(1.,1.05,k),lerp(.94,.74,k),lerp(.92,.68,k)); L=S.project(HX-300,HY+60)
    bd=lambda:blackdevil(S,*pick(u,BD)[:3],p,*pick(u,BD)[3:]); red=lambda t0:tuple(lerp(a,b,min(1.,max(0.,(u-t0)/.5))) for a,b in((.62,.96),(.34,.72),(.32,.68)))        # they come out of the fire dark red and get their own colours step by step
    def inside():
        if u>=OPEN: smoke(S,tu,t)
        throat(S,t,u,p)
        if W1<=u<1.875: group_dev(S,L,bd,red(W1),drop=0)
        if W2<=u<2.75: group_dev(S,L,lambda:devil2(S,u,p),red(W2),drop=0)
        if FACE<=u<FACE+.25: lens(S,u,p,L)
        head(S,u,L)
    T=ktear(S,HC[0]-505,HC[1],HR,t,grow=1.,ring=1.,snap=1.,between=inside,amb=amb,spill=1.); S.hm=T.group
    if not getattr(S,'cpu',0) and k>0: S.points([(HX-330,HY+60)],[(1500*k,1300*k)],(1.0,.16,.03,.30*k),blend='add')
    tower_far(S,p,-585,214,.66,L,act=pick(u,[(0,'hands'),(OPEN+.125,'flinch'),(OPEN+.375,'duck'),(3.75,'rise'),(4.0,'hands'),(PAST+.125,'shrink')]),amb=(1.0,.86,.82))
    border(S,u,p)
    if 2.75<=u<STOUT: group_dev(S,L,lambda:devil2(S,u,p),red(W2),mask=None)
    g=strip(S,u,p)
    if g:
        with S.group(keep=True) as gs: S.mesh(C+'bar2.png',g[0],shade=g[1],uv=g[2])
        if not getattr(S,'cpu',0): gs['tex'].build_mipmaps(); dropsh(S,gs,(10,24),.42,None,2.6)
        S.layer(gs)
    if 1.875<=u<BDOUT: q=pick(u,BD); foot_shadow(S,q[0]-40,q[1]-6,q[2]*.24); group_dev(S,L,bd,red(W1),off=(34,48))
    if FACE+.25<=u<LUNGE+.5: lens(S,u,p,L)
    S.post.update(vig=.30,vcol=(.26,.12,.16),bloom=.36,paper=.26,sat=1.06)
def devil2(S,u,p):
    x,y,h,ro,ps,fc=green(S,u,p)
    if u<LEAP: foot_shadow(S,x,y-4,h*.26)
    S.stocking.draw(x,y,h,t=p,pose=ps,face=fc,rot=ro,seed=31)
def lens(S,u,p,L):
    """one of them puts his face to the glass and grins"""
    x,y,h,ro=pick(u,[(FACE,(300,150,330,-8)),(FACE+.125,(270,140,520,5)),(FACE+.25,(236,112,860,-3)),(UP_,(214,86,1100,1)),(UP_+.125,(215,84,1080,0)),(PAST,(205,76,1080,-4)),(PAST+.125,(199,84,1080,-7)),(GRIN,(215,100,1080,-2)),(GRIN+.125,(215,90,1080,4)),(GRIN+.25,(215,84,1080,3)),(LUNGE,(190,30,1420,-3)),(LUNGE+.125,(120,0,2300,-8)),(LUNGE+.25,(-60,60,3900,-14)),(LUNGE+.375,(-900,-700,5200,-24))]); n='lens_us' if u<PAST else 'lens_past' if u<GRIN else 'lens_us_grin'
    def fn():
        S.sprite('assets/cut/cast/sitter/torso.png',x-10,y+h*.18,w=h*1.0,anchor=(.5,.06),edge=0,bright=.8)
        S.sprite(C+n+'.png',x,y,h=h,rot=ro,anchor=(.5,.62),edge=.6)
    group_dev(S,L,fn,tuple(lerp(a,b,min(1.,max(0.,(u-FACE)*2.6))) for a,b in((.62,.98),(.30,.80),(.26,.76))),off=(40,50),drop=.5 if u>=FACE+.25 else 0)
