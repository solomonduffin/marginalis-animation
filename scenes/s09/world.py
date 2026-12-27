"""the picture inside the frame: Apian's wheels as a sky, the tower top, the Fool and the compass. Picture units: the frame is 1920x1080, centre (0,0)."""
from kit import *
import numpy as np, skia, math
A='assets/cut/s09/'; FD='assets/cut/fool/motley'; CP=(0.,80.)      # CP = where the compass point stands
RB=1000.                                                           # radius of the great circle
def load(S):
    for n in ('d_black','d_face','d_band','d_sun','d_hours','d_stars','d_wheel','d_floor','p_sun','p_moon','p_half','p_half2','p_gear','p_red','dragon','crown','shaft',): setattr(S,'w_'+n,S.tex(A+n+'.png'))
    S.w_d_floor=S.tex(A+'d_floor_in.png')          # the inner wheel only: its sun is as large as in scene 10
    S.w_city_l=S.tex(A+'city_l_s.png'); S.w_city_r=S.tex(A+'city_r_s.png')
    S.fool=Puppet(S,FD); S.c_A=S.tex('assets/cut/fool/compass/legA.png'); S.c_B=S.tex('assets/cut/fool/compass/legB.png'); S.c_J=S.tex('assets/cut/fool/compass/joint.png'); S.cape=S.tex('assets/cut/s09/cape.png'); S.robe=S.tex(FD+'/robe.png')
def ell(img,S,cx,cy,a,b,rot=0,n=40,shade=None,persp=.10,**k):
    """a paper disc lying on the ground"""
    g=np.linspace(-1,1,n); X,Y=np.meshgrid(g,g); r=math.radians(rot); c,s=math.cos(r),math.sin(r); U,V=X*c+Y*s,-X*s+Y*c; P=np.stack([cx+X*a*(1+persp*Y),cy+Y*b*(1+persp*Y*.5)],-1); uv=np.stack([U*.5+.5,V*.5+.5],-1); m=1.42 if rot%90 else 1.; 
    if m>1: P=np.stack([cx+X*m*a*(1+persp*Y),cy+Y*m*b],-1); uv=np.stack([U*m*.5+.5,V*m*.5+.5],-1)
    S.mesh(img,P,uv=uv,shade=shade,**k)
# ------------------------------------------------ the sky
PLAN=[('p_half',-398,58,0),('p_sun',-598,78,1),('d_wheel',-816,92,2),('p_half2',398,56,3),('p_moon',598,78,4),('p_red',816,90,5)]
def sky(S,t,q,ang,lit=1.,reveal=9e3,k=1.,dim=1.,dragon=1.,ecl=0.):
    """q = centre; ang = dict of wheel angles; reveal = radius that is already lit (picture units)"""
    x,y=q; tn=(.98*dim,.86*dim,.68*dim)
    def d(img,r,px,rot,sh=.6,off=(10,16),bl=22,tint=tn,**f): S.sprite(img,x,y,w=2*r*(px+12)/px,rot=rot,shadow=sh,shadow_off=off,shadow_blur=bl,tint=tint,rim=.35,**f)
    dk=lambda v:tuple(c*v for c in tn)
    d(S.w_d_stars,1290*k,2130,ang['stars'],0,tint=dk(.62),contrast=1.05,sat=.95)
    d(S.w_d_hours,945*k,1980,ang['hours'],.7,tint=dk(.74),sat=.95)
    d(S.w_d_sun,735*k,1522,ang['sun'],.75,tint=dk(.86),contrast=1.08,glint=.07)
    d(S.w_d_band,506*k,2040,ang['band'],.75,tint=dk(.90))
    if dragon>0: S.sprite(S.w_dragon,x,y,h=880*k,rot=ang['dragon'],anchor=(.539,.497),shadow=.55,shadow_off=(9,14),shadow_blur=14,tint=dk(.92),rim=.3,opacity=dragon)
    d(S.w_d_black,303*k,1246,ang['black'],.8,tint=(1.02*dim,.94*dim,.80*dim),contrast=1.16,glint=.5)
    d(S.w_d_face,97*k,400,ang['face'],.7,off=(4,7),bl=10,tint=(1.08*dim*(1-.70*ecl),.98*dim*(1-.76*ecl),.82*dim*(1-.74*ecl)),glint=.35*(1-ecl),sat=1-.35*ecl)
def planets(S,t,q,pang,dim=1.,k=1.):
    x,y=q
    for n,rr,r,i in PLAN:
        a=math.radians(pang[i]); s=1 if rr>0 else -1; px=x+rr*k*math.cos(a); py=y+rr*k*math.sin(a); rot=rnds(-4,4,'pl',i,step(t)) if n!='d_wheel' and n!='p_red' else -pang[i]*2.2
        S.sprite(getattr(S,'w_'+n),px,py,w=2*r*k,rot=rot,shadow=.7,shadow_off=(7,12),shadow_blur=11,rim=.4,tint=(1.0*dim,.90*dim,.72*dim),glint=.3)
# ------------------------------------------------ tower and city
def city(S,t,dy=0,dim=1.):
    f=dict(tint=(.62*dim,.50*dim,.36*dim),sat=.55,contrast=1.15,flat=.30,flatcol=(.06,.035,.04))
    S.sprite(S.w_city_l,-600,705+dy*.55,w=900,anchor=(.5,1),z=0,shadow=.5,shadow_off=(0,-8),shadow_blur=26,**f)
    S.sprite(S.w_city_r,545,760+dy*.55,w=900,anchor=(.5,1),z=0,shadow=.5,shadow_off=(0,-8),shadow_blur=26,**f)
def wall(S,cx,cy,Aw,Bw,h,v0,v1,front=True,dim=1.,tint=(1,1,1),n=48,**k):
    u=np.linspace(0,1,n); q=2*u-1; x=.42*q+.58*np.sin(q*math.pi/2); yb=Bw*np.sqrt(np.clip(1-(x*.97)**2,0,1))*(1 if front else -1); top=cy+yb-h; P=np.stack([np.stack([cx+x*Aw,top+h*j/3.*1.],-1) for j in range(4)],0); uv=np.stack([np.stack([u,np.full(n,v0+(v1-v0)*j/3.)],-1) for j in range(4)],0); sh=(.56+.44*np.sqrt(np.clip(1-(q+.25)**2/1.7,0,1)))*dim; S.mesh(S.w_crown,P,uv=uv,shade=np.repeat(sh[None],4,0),tint=tint,**k)
def tower(S,t,dy=0,dim=1.,part='back',frot=0.,shaft=True,inner=0.):
    """inner 0..1: the inner walls look into the light of the hole"""
    x,y=CP; y+=dy; T=(1.0,.86,.66); I=tuple(a*(1-inner)+b*inner for a,b in zip(T,(1.12,.74,1.10)))
    if part=='back':
        if shaft: S.sprite(S.w_shaft,x+4,y+128,w=430,anchor=(.5,.0),crop=(0,.0,.80,1),tint=(.84*dim,.70*dim,.52*dim),contrast=1.1,shadow=.7,shadow_off=(14,6),shadow_blur=30)
        wall(S,x,y+15,266,80,58,.45,.95,False,(.34+.52*inner)*dim,I); wall(S,x,y-6,268,78,62,0.,.30,False,(.52+.62*inner)*dim,I)          # dark masonry closes the gaps between the battlements
        ell(S.w_dark,S,x,y+6,277,94,0,n=12); wall(S,x,y+66,252,74,62,.45,.95,True,.42*dim,T)
        ell(S.w_d_floor,S,x,y,252,74,frot,tint=(.98*dim,.86*dim,.72*dim))
    else:
        corbel(S,x,y,dim,T); wall(S,x,y+172,284,86,212,0.,1.,True,.92*dim,T)
def corbel(S,cx,cy,dim,T,n=58):
    """the stone collar that carries the drum, and the shadow the drum throws on the shaft"""
    q=np.linspace(-1,1,n); x=.42*q+.58*np.sin(q*math.pi/2); e=np.sqrt(np.clip(1-(x*.97)**2,0,1)); u=np.linspace(0,1,n)
    for i,o in enumerate((.50,.34,.22,.14)): S.mesh(S.w_dark,np.stack([np.stack([cx+x*212,cy+150+e*60],-1),np.stack([cx+x*212,cy+226+i*26+e*62],-1)],0),uv=np.full((2,n,2),.5),opacity=o*.62)
    P=np.stack([np.stack([cx+x*a,cy+yy+e*b],-1) for a,b,yy in((270,80,166),(262,78,196),(238,70,214),(219,64,240))],0); uv=np.stack([np.stack([(u*3.)%1.*0+u,np.full(n,v)],-1) for v in(.56,.68,.80,.93)],0); teeth=.72+.28*np.sign(np.sin(q*math.pi*11)); sh=(.50+.40*np.sqrt(np.clip(1-(q+.25)**2/1.7,0,1)))*dim; S.mesh(S.w_crown,P,uv=uv,shade=np.stack([sh*.34,sh*.50*teeth,sh*.66*teeth,sh*.74],0),tint=T)
def contact(S,x,y,w,h,a): S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-w/2,-h/2,w,h),skia.Paint(Color4f=skia.Color4f(.05,.02,.03,1),AntiAlias=True,ImageFilter=skia.ImageFilters.Blur(h*.35,h*.35))),key=('ct',w,h),w=int(w*2),h=int(h*4),x=x,y=y,opacity=a)
# ------------------------------------------------ the Fool
def fool(S,t,x,y,h=340,pose=None,face='power',flip=True,wind=1.,dim=(1,1,1),seed=2,swap=None,rot=0,squash=1.,eyes=.9,show=('robe','crown'),cape=True,wdir=-1,**k):
    p=step(t); s=h/3130.; w=wind
    if cape:                                              # a second robe streams away from the shoulders in the wind
        for i,(a,o,l) in enumerate(((50,.90,.84),(76,.70,.72))):
            an=(a+7*w*math.sin(p*5.2+i*1.7))*(-wdir)*w; S.sprite(S.cape,x+wdir*4*s*30,y-h*.675,h=2568*1.03*s*l,rot=an,flip=i==1,anchor=(.47 if i==0 else .53,.03),tint=(.72*o*dim[0],.60*o*dim[1],.62*o*dim[2]),shadow=.4,shadow_off=(4,7),shadow_blur=9,wave=(46*w,900,-p*13+i*2,1),wave_pin='top',contrast=1.1)
    return S.fool.draw(x,y,h,t=t,pose=add(dangle(t,1.+1.2*wind,1.5),pose or {}),face=face,flip=flip,show=show,seed=seed,swap=swap,rot=rot,squash=squash,shadow=.5,shadow_off=(5,8),shadow_blur=9,rim=.35,tint=dim,parts_fx=dict(robe=dict(wave=(26*w,760,-p*12,1),wave_pin='top'),eyes=dict(emit=eyes),crown=dict(glint=.5)),**k)
# ------------------------------------------------ the compass
CS=.112; HA=math.atan2(-2523,855)                                   # leg A: from its point up to the hinge
def legA(S,open_):
    """leg A with its arc cut where it has passed through leg B: open_ = angle between the legs. Half size (draw with twice the scale)"""
    import cv2
    k=int(round(open_/2.)*2) if 6<=open_<=66 else 0 if open_<200 else 0; key=f'legA{k}'
    if not hasattr(S,'legs_'): S.legs_={}
    if key not in S.legs_:
        a=cv2.imread('assets/cut/fool/compass/legA.png',-1); a=cv2.cvtColor(a,cv2.COLOR_BGRA2RGBA); H,W_=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W_].astype(np.float32); dx,dy=xx-871.,yy-52.; r=np.hypot(dx,dy); an=np.degrees(np.arctan2(dx*2523+dy*855,-dx*855+dy*2523)); cut=np.clip((k+2.2-an)*np.maximum(r,1)*.0175+.5,0,1) if k else np.clip((4.2-an)*np.maximum(r,1)*.0175+.5,0,1); al=np.where(r>420,cut,1.); a[...,3]=(a[...,3]*al).astype(np.uint8); f=a.astype(np.float32); f[...,:3]*=f[...,3:]/255; f=cv2.resize(f,(W_//2,H//2),interpolation=cv2.INTER_AREA); f[...,:3]/=np.maximum(f[...,3:]/255,1e-3); S.legs_[key]=S.tex(np.ascontiguousarray(f.clip(0,255).astype(np.uint8)),key=key)
    return S.legs_[key]
HN=.958                                                            # the hinge sits a little lower and is a little larger than in the photograph, so that it covers the tops of both legs
def compass(S,t,point,lean=0.,pen=None,gl=.6,sc=1.,z=0,ext=None,open_=None,lift=0.,shadow=.45,part='AB'):
    """point: where leg A stands. pen: (x,y) that leg B reaches for (a rod slides out as far as needed). open_: angle between the legs if there is no pen."""
    s=CS*sc; r=math.radians(lean); L=math.hypot(855,2523)*s*HN; hx,hy=point[0]+L*math.cos(HA+r),point[1]-lift+L*math.sin(HA+r); f=dict(gild=.35,glint=gl,shadow=shadow,shadow_off=(5+lift*.3,8+lift*.6),shadow_blur=7+lift*.1,z=z)
    aB=math.atan2(2502,862)                                         # rest direction of leg B
    if pen is not None: ab=math.atan2(pen[1]-hy,pen[0]-hx); D=math.hypot(pen[0]-hx,pen[1]-hy)
    else: ab=HA+r+math.pi-math.radians(open_ if open_ is not None else 37); D=0
    LB=math.hypot(2502,862)*s*.965
    if D>LB*1.02 and 'B' in part:
        c,q=math.cos(ab),math.sin(ab); w=5.2*max(sc,1.)*min(1.9,max(1.,.80/max(S.cam[3],.1))); rod(S,(hx+c*LB*.80,hy+q*LB*.80),(hx+c*(D-LB*.1),hy+q*(D-LB*.1)),w,shadow)
        S.sprite(S.c_B,pen[0],pen[1],scale=s,rot=math.degrees(ab-aB),anchor=(940/955,2448/2460),crop=(0,.78,1,1),**f)
    if 'B' in part: S.sprite(S.c_B,hx,hy,scale=s*(1. if D==0 or D>LB else D/LB),rot=math.degrees(ab-aB),anchor=(78/955,-52/2460),**f)
    if 'A' not in part: return hx,hy
    S.sprite(legA(S,(math.degrees(HA+r+math.pi-ab)+180)%360-180),point[0],point[1]-lift,scale=s*2,rot=lean,anchor=(16/2058,2575/2583),**f)
    S.sprite(S.c_J,hx,hy,scale=s*1.22,rot=lean+math.degrees(ab)*.3,anchor=(.512,.471),**f); return hx,hy
def rod(S,a,b,w,shadow=.4):
    a,b=np.array(a),np.array(b); L=np.hypot(*(b-a)); 
    if L<2: return
    d=(b-a)/L; n=np.array([-d[1],d[0]]); m=max(2,int(L/110)); 
    def paint(c):
        g=skia.GradientShader.MakeLinear([(0,-w/2),(0,w/2)],[0xFF6B3F0C,0xFFFFE9A8,0xFFD9A02B,0xFF5A3208],[0,.32,.6,1]); 
        c.translate(a[0],a[1]); c.rotate(math.degrees(math.atan2(d[1],d[0]))); c.drawRect(skia.Rect.MakeLTRB(0,-w/2,L,w/2),skia.Paint(Shader=g,AntiAlias=True))
        for i in range(m+1): x=L*i/m; c.drawRoundRect(skia.Rect.MakeLTRB(x-4,-w*.95,x+4,w*.95),2,2,skia.Paint(Shader=skia.GradientShader.MakeLinear([(0,-w),(0,w)],[0xFF6B3F0C,0xFFFFE9A8,0xFFC98F22,0xFF4A2806],[0,.35,.6,1]),AntiAlias=True))
    # soft shadow then the rod itself, as meshes so that it can be longer than the screen
    P=np.stack([np.stack([a-n*w*1.9,b-n*w*1.9]),np.stack([a+n*w*1.9,b+n*w*1.9])])+np.array([5,9.])
    S.mesh(S.rodsh,P,opacity=shadow); 
    wi=[w*1.05*(1.9-.95*min(1.,i/m*1.5)) for i in range(m+1)]; P=np.stack([np.stack([a+(b-a)*i/m-n*wi[i] for i in range(m+1)]),np.stack([a+(b-a)*i/m+n*wi[i] for i in range(m+1)])]); uv=np.stack([np.stack([[float(i%2),0.] for i in range(m+1)]),np.stack([[float(i%2),1.] for i in range(m+1)])]); S.mesh(S.rodt,P,uv=uv)
def rodtex(S):
    y_,x_=np.mgrid[-1:1:128j,-1:1:128j]; k_=np.zeros((128,128,4),np.uint8); k_[...,:3]=(16,10,10); k_[...,3]=np.clip((1-np.hypot(x_,y_))*30,0,1)*255; S.w_dark=S.tex(k_,key='w_dark')
    im=np.zeros((32,512,4),np.uint8); y=np.linspace(-1,1,32); g=np.interp(y,[-1,-.55,-.2,.1,.5,1],[.25,.55,1.25,.95,.6,.2]); body=np.abs(y)<.5; col=np.array([222,165,58.])
    for x in range(512):
        k=abs(x-256)>232; m=(np.abs(y)<.98) if k else body; gg=np.interp(y/(1 if k else .5),[-1,-.55,-.2,.1,.5,1],[.25,.55,1.3,.95,.6,.2]); im[:,x,:3]=np.clip(col[None]*gg[:,None]+np.array([40,38,20])*(gg[:,None]>1),0,255); im[:,x,3]=m*255
    S.rodt=S.tex(im,key='rodt'); b=np.zeros((32,8,4),np.uint8); b[...,3]=(np.exp(-(y*2.2)**2)*200)[:,None]; S.rodsh=S.tex(b,key='rodsh')
def ring(S,c,r,a0,a1,w=5.,gl=1.6,op=1.,z=0,head=True,col=(1.35,.95,.40)):
    """the thin perfect ring of light, from angle a0 to a1 (degrees)"""
    if a1-a0<.05: return
    n=max(8,int(abs(a1-a0)*1.2)); a=np.radians(np.linspace(a0,a1,n)); d=np.stack([np.cos(a),np.sin(a)],1)
    for ww,tx,t_,o_,bl in ((w*2.6,S.rodsh,(1,1,1),.35,'over'),(w*9,S.glowt,(1.0*gl*.35,.62*gl*.35*col[1]/.95,.16*gl*.35*col[2]/.40),1.,'add'),(w,S.white,tuple(v*gl for v in col),1.,'over')):
        off=np.array([4,7.]) if tx is S.rodsh else 0; P=np.stack([c+d*(r-ww/2),c+d*(r+ww/2)])+off; uv=np.stack([np.stack([np.linspace(0,1,n),np.zeros(n)],1),np.stack([np.linspace(0,1,n),np.ones(n)],1)]); S.mesh(tx,P,uv=uv,tint=t_,opacity=o_*op,blend=bl,z=z)
def glowtex(S):
    y=np.linspace(-1,1,64); a=np.exp(-(np.abs(y)*2.6)**1.3)-math.exp(-2.6**1.3); im=np.zeros((64,8,4),np.uint8); im[...,:3]=255; im[...,3]=(a.clip(0,1)*255)[:,None]; S.glowt=S.tex(im,key='glowt'); w=np.full((16,8,4),255,np.uint8); w[0,:,3]=w[-1,:,3]=0; w[1,:,3]=w[-2,:,3]=130; S.white=S.tex(w,key='wht')
