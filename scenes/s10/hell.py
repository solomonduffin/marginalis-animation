"""s10, version 2: the devils come. A hellmouth pushes its jaws through the tear and opens them; three waves: the black devil with his hook and a green one with a fork; the strip torn off the border; a face at the lens."""
from world import *
from act1 import ktear,TR,shake,mix_,foot_shadow
D0,D1=14.875,19.625
HX,HY,HS=478.,18.,.90; HC=(505.,30.); HR=345.          # hinge of the jaws on the stage, scale; the tear
OPEN=1.0; W1,W2,STRIP,FACE,GRIN=1.5,2.0,2.625,3.25,3.625
RED='''uniform sampler2D g; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); float l=clamp(dot(c.rgb,vec3(.42,.42,.16))*1.15,0.,1.3); float h=smoothstep(.0,.5,c.b-c.r); vec3 k=mix(vec3(.09,.012,.02),vec3(.66,.055,.025),smoothstep(.02,.34,l)); k=mix(k,vec3(1.0,.30,.05),smoothstep(.30,.66,l)*(1.-.45*h)); k=mix(k,vec3(1.08,.72,.26),smoothstep(.68,1.0,l)); return vec4(k,c.a); }'''
def paths(S):
    if not hasattr(S,'hellp'): S.hellp=np.load(C+'hell_paths.npy',allow_pickle=True).item()
    return S.hellp
def rotp(q,a,o): r=math.radians(a); c,s=math.cos(r),math.sin(r); q=np.asarray(q,float)-np.array(HI); return np.stack([q[:,0]*c-q[:,1]*s,q[:,0]*s+q[:,1]*c],1)*HS+np.array(o)
HI=(1100.,640.)
def jaws(u):
    """offset of the head to the right (behind the torn edge), turn of the upper and of the lower jaw"""
    dx,dy=pick(u,[(0,(560,20)),(.125,(430,10)),(.25,(400,6)),(.5,(330,4)),(.625,(170,0)),(.75,(120,0)),(.875,(130,0)),(OPEN,(60,0)),(1.125,(-6,0)),(1.25,(0,0))]); a,b=pick(u,[(0,(-31,15)),(.5,(-28,13)),(.625,(-31,15)),(OPEN,(-17,8)),(1.125,(3,-2)),(1.25,(0,0))])
    if u>1.3: a+=1.6*math.sin(u*5.2); b-=.8*math.sin(u*5.2+.4)
    return dx,dy,a,b
def throat(S,t,u,p):
    dx,dy,a,b=jaws(u); o=(HX+dx,HY+dy); P=paths(S); U_,L_=rotp(P['up'],a,o),rotp(P['lo'],b,o)
    if u<OPEN: return
    e0,e1=L_[-1],U_[0]+np.array([26,-40]); d=e1-e0; n=np.array([d[1],-d[0]])/np.hypot(*d); n=n if n[0]<0 else -n; w=min(1.,(u-OPEN)/.4); lick=[]        # tongues of fire where the mouth is open
    for i in range(6):
        ln=(70+95*rnd('fl',i)+34*math.sin(p*9+i*2.3))*w; lick+=[e0+d*(i+.04)/6-n*24*w,e0+d*(i+.30)/6+n*ln*.55,e0+d*(i+.62)/6+n*ln+np.array([0,-46*w]),e0+d*(i+.66)/6+n*ln*.45,e0+d*(i+.92)/6-n*4*w]
    q=np.vstack([U_,L_,np.array(lick)])
    with S.group(keep=True) as F: TR.flames(S,HX+dx-190,HY+40,430,t*1.25,1.,0.,1.,26) if not getattr(S,'cpu',0) else S.fill((.8,.2,.05))
    with S.group(keep=True) as M:
        if getattr(S,'cpu',0): A,c=TR._aff(S); S.layer(S.polymask(q@A.T+c))
        else:
            import skia
            def fn(c):
                w=skia.Path(); w.moveTo(*q[0]); [w.lineTo(*v) for v in q[1:]]; w.close(); c.drawPath(w,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE))
            S.draw2d(fn,w=2400,h=1500)
    with S.group(mask=M['tex']):
        if getattr(S,'cpu',0): S.layer(F)
        else: S.shader(RED,dict(g=F['tex']))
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
BD=[(1.375,(330,352,330,.4,-6)),(W1,(290,366,372,-.8,-4)),(1.625,(220,392,450,.7,-6)),(1.75,(130,428,540,-.8,-2)),(1.875,(30,462,630,.8,-6)),(2.0,(-60,500,730,-.7,-2)),(2.125,(-190,536,820,.7,-5)),(2.25,(-300,560,880,-.2,0)),(2.375,(-310,560,884,-.2,3)),(3.25,(-420,600,940,.7,-6)),(3.375,(-640,650,1010,-.7,-4)),(3.5,(-900,700,1080,.7,-6)),(3.625,(-1300,740,1150,-.7,-4))]
ST=[(W2,(330,372,350,14)),(2.125,(290,388,400,-12)),(2.25,(230,402,455,14)),(2.375,(180,414,505,-12)),(2.5,(150,424,540,0))]
BAR=456.
def strip_state(u):
    """how far (0..1) the border has come off, and where the devil's fists are"""
    return pick(u,[(0,0.),(STRIP,.0),(2.75,.10),(2.875,.34),(3.0,.62),(3.125,.86),(3.25,1.0)])
def green(S,u,p):
    x,y,h,st=pick(u,ST); h*=1.16; x-=30; q=strip_state(u); 
    if u<2.5: ps=dict(legL=st,legR=-st,tail=14*math.sin(p*9),arms=-8,head=4); fc='happy'; ro=0
    else:
        ro=pick(u,[(2.5,-16),(STRIP,-20),(2.75,-6),(2.875,8),(3.0,18),(3.125,24),(3.25,22)]); x+=pick(u,[(2.5,0),(2.75,10),(2.875,40),(3.0,80),(3.125,110),(3.25,112)]); fc='effort' if u<3.125 else 'happy'; ps=dict(legL=16,legR=-14,tail=20*math.sin(p*9),arms=(10 if u<2.75 else -10 if u<3. else -34),head=-ro*.5)
    return x,y,h,ro,ps,fc
def hands_of(S,u,p): x,y,h,ro,ps,fc=green(S,u,p); M=S.stocking.solve(x,y,h,ps,False,ro,1.,1.,31,p); return S.stocking.point(M,'arms',50,67),M
def strip(S,u,p):
    """a strip of the flowered border in his fists: it comes off from the left, the bare skin shows where it was"""
    q=strip_state(u); 
    if q<=0: return
    (hx,hy),_=hands_of(S,u,p); x0,x1=-420.,170.; xf=lerp(x0,x1,q)       # xf: where it still sticks
    n=26; bw=37.; e=np.array([hx-10,hy+4]); a=np.array([xf,BAR]); L_=(xf-x0); d=e-a; U=np.linspace(0,1,n)[:,None]; mid=(a+e)/2+np.array([-.45*L_*(.4+.6*q)-30,60*(1-q)+30]); c=a*(1-U)**2+2*mid*U*(1-U)+e*U*U; c[:,1]+=8*np.sin(U[:,0]*9+p*8)*U[:,0]
    T=np.gradient(c,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); w=bw*(1-.55*U**6); g=np.stack([c+N*w,c,c-N*w],1); sh=np.clip(.86+.25*N[:,1:2],.6,1.1)*np.ones((1,3))
    uv=np.stack([np.repeat(((xf-U[:,0]*L_*1.05)/2097+.5)[:,None],3,1),np.repeat(np.array([[.95,.5,.05]]),n,0)],-1); return g,sh,uv
def border(S,u,p):
    """the page's own border at the bottom of the picture, and the bare place"""
    S.sprite(P+'margin.jpg',0,BAR,w=3000,anchor=(.5,0)); S.viv.draw(1.,0,BAR-20,1.,glint=.6); S.sprite(C+'bar2.png',0,BAR,h=82,anchor=(.5,.5),shadow=.45,shadow_off=(4,12))
    q=strip_state(u)
    if q>0:
        x0,x1=-420.,170.; xf=lerp(x0,x1,q); n=40; xs=np.linspace(x0-26,xf,n); j=lambda s:np.array([7*(rnd('sb',s,i//1)-.5)+5*math.sin(i*1.3+s) for i in range(n)]); fade=np.minimum(1,np.minimum(np.arange(n)/3.,1)); top=BAR-40*fade+j(1); bot=BAR+40*fade+j(2); g=np.stack([np.stack([xs,top],1),np.stack([xs,(top+bot)/2],1),np.stack([xs,bot],1)],1); uv=np.stack([np.repeat((xs/2600+.5)[:,None],3,1),np.repeat(np.array([[.42,.46,.50]]),n,0)],-1)
        with S.group(keep=True) as gs: S.mesh('assets/cut/page/vellum.png',g,uv=uv,shade=np.full((n,3),.96))
        if not getattr(S,'cpu',0): gs['tex'].build_mipmaps(); dropsh(S,gs,(-3,-5),.5,None,1.)
        S.layer(gs)
def smoke(S,u,p,back):
    if u<OPEN: return
    for i in range(5):
        if not back: continue
        a=((u-OPEN)*.36+i*.29); 
        if a-i*.29<0: continue
        v=a%1; first=(u-OPEN)*.36<(1-(i*.29)%1)
        if first and i>3: continue
        x=lerp(HX-360-50*(i%3),HX-860-160*(i%4),v)+40*math.sin(i*2.1+v*4); y=lerp(-60,-520,v)+50*(i%3); s=lerp(.35,1.15,v**.8); S.sprite(C+f'smoke{i%5}.png',x,y,scale=s,rot=-24*v+i*37%40-20,anchor=(.5,.5),opacity=min(1,v*7)*min(1,(1-v)*4),edge=0,tint=(1.0,.92,.95),flip=bool(i%3==1))
def hell(S,t):
    p=step(t); u=p-D0; tu=t-D0; S.hm=None; zz=keys(tu,[(0,1.),(OPEN,1.),(1.5,1.03),(FACE,1.03),(4.0,1.09),(4.7,1.12)]); S.camera(keys(tu,[(0,0),(1.0,20),(2.6,-10),(4.7,-20)]),keys(tu,[(0,0),(4.7,-6)]),0,zz); [shake(S,t,D0+a,b) for a,b in((.125,6),(.625,8),(1.125,13),(1.75,4),(2.0,4),(2.25,6),(2.875,5),(3.125,7),(3.375,9))]
    S.sprite(S.sky3,40,0,w=2500,bright=.72,glint=.5); k=smooth(prog(tu,OPEN,OPEN+.4)); amb=(lerp(1.,1.05,k),lerp(.94,.74,k),lerp(.92,.68,k)); L=S.project(HX-300,HY+60)
    def inside():
        smoke(S,u,p,True); throat(S,t,u,p)
        ins=[lambda:blackdevil(S,*pick(u,BD)[:3],p,*pick(u,BD)[3:])] if 1.375<=u<1.75 else []
        if W2<=u<2.25: ins.append(lambda:devil2(S,u,p))
        for f in ins: group_dev(S,L,f,(.62,.36,.34),drop=0)
        head(S,u,L)
    T=ktear(S,HC[0]-505,HC[1],HR,t,grow=1.,ring=1.,snap=1.,between=inside,amb=amb,spill=1.); S.hm=T.group
    if not getattr(S,'cpu',0) and k>0: S.points([(HX-330,HY+60)],[(1500*k,1300*k)],(1.0,.16,.03,.30*k),blend='add')
    smoke(S,u,p,False); border(S,u,p)
    amb=(.98,.72,.66)
    if u>=2.25: group_dev(S,L,lambda:devil2(S,u,p),amb,mask=None)
    g=strip(S,u,p)
    if g:
        with S.group(keep=True) as gs: S.mesh(C+'bar2.png',g[0],shade=g[1],uv=g[2])
        if not getattr(S,'cpu',0): gs['tex'].build_mipmaps(); dropsh(S,gs,(10,24),.42,None,2.6)
        S.layer(gs); (hx,hy),M=hands_of(S,u,p)
    if 1.75<=u<4.: q=pick(u,BD); foot_shadow(S,q[0]-40,q[1]-6,q[2]*.24); group_dev(S,L,lambda:blackdevil(S,*q[:3],p,*q[3:]),(.96,.72,.68),off=(34,48))
    if u>=FACE: lens(S,u,p,L)
    S.post.update(vig=.30,vcol=(.26,.12,.16),bloom=.36,paper=.26,sat=1.06)
def devil2(S,u,p):
    x,y,h,ro,ps,fc=green(S,u,p); M=S.stocking.solve(x,y,h,ps,False,ro,1.,1.,31,p)
    if u<2.5: tool(S,S.stocking,M,'fork','arms',(50,67),h*.98,-8+3*math.sin(p*9))
    foot_shadow(S,x,y-4,h*.26); S.stocking.draw(x,y,h,t=p,pose=ps,face=fc,rot=ro,seed=31)
def lens(S,u,p,L):
    """one of them puts his face to the glass and grins"""
    v=pick(u,[(FACE,.0),(3.375,.45),(3.5,.88),(GRIN,1.02),(3.75,1.)]); h=lerp(760,1080,v); y=lerp(1240,84,v)+4*math.sin(p*3); x=lerp(330,215,v); ro=pick(u,[(FACE,12),(3.375,8),(3.5,2),(GRIN,-5),(4.25,-5),(4.375,-2)]); n='lens_grin' if u>=GRIN+.125 else 'lens_wait'
    def fn():
        S.sprite('assets/cut/cast/sitter/torso.png',x-10,y+h*.18,w=h*1.0,anchor=(.5,.06),edge=0,bright=.8)
        S.sprite(C+n+'.png',x,y,h=h,rot=ro,anchor=(.5,.62),edge=.6)
    group_dev(S,L,fn,(.98,.80,.76),off=(40,50),drop=.5)
    a=pick(u,[(FACE,0.),(GRIN,0.),(4.125,.6),(4.25,1.)])
    if a>0: group_dev(S,L,lambda:S.sprite('assets/cut/cast/sitter/foreL.png',lerp(-900,-560,a),lerp(900,610,a),h=560,rot=196,anchor=(.8,.1),edge=.6),(.62,.50,.50),off=(20,30))       # one claw on the pane
