"""s29: the faces of the sun as a cork. From assets/cut/s05/sun2_awake.png (the engraved sun of scene 5): its eyes and mouth are taken off, the cheeks are blown up by bending the engraving itself, new eyes and mouth in the brown ink of s11.
Writes assets/cut/s29/sun_*.png, 1600 px, the disc is 1280 px wide in the middle (unit 400 = the disc). python scenes/s29/bake_sun.py"""
import cv2,math,numpy as np,skia
cv2.setNumThreads(4); O='assets/cut/s29/'; K=3.2; N=1600; C0=N/2; INK=(112.,38.,12.)
a=cv2.cvtColor(cv2.imread('assets/cut/s05/sun2_awake.png',-1),cv2.COLOR_BGRA2RGBA).astype(np.float32); s=1280/a.shape[0]; a=cv2.resize(a,(1280,1280),interpolation=cv2.INTER_CUBIC); a=np.clip(cv2.copyMakeBorder(a,160,160,160,160,cv2.BORDER_CONSTANT,value=(150,90,30,0)),0,255)
G=lambda q,z:cv2.GaussianBlur(q,(0,0),z); u=lambda x:C0+(x-200)*K      # 0..400 of the disc -> px
yy,xx=np.mgrid[0:N,0:N].astype(np.float32); rs=np.random.RandomState(4)
def skin(c,x,y,rx,ry,soft=3.):
    m=np.zeros((N,N),np.float32); cv2.ellipse(m,(int(u(x)),int(u(y))),(int(rx*K),int(ry*K)),0,0,360,1.,-1,cv2.LINE_AA); m=G(m,soft*K)[...,None]; n=G(rs.normal(0,1,(N,N)).astype(np.float32),1.4)[...,None]*11+G(rs.normal(0,1,(N,N)).astype(np.float32),9)[...,None]*60; c[...,:3]=c[...,:3]*(1-m)+(np.array([250.,203.,96.])+n)*m
BASE=a.copy()
for x in(136,247): skin(BASE,x,148,43,34)
skin(BASE,196,274,46,27)
for q in(118,276): skin(BASE,q,262,26,26,8.)
CH=((116.,262.),(281.,262.))      # the cheeks
def blow(c,amp,sig=62.,lift=0.):
    """bends the engraving outwards round both cheeks: src = p - push"""
    if amp<=0: return c
    X,Y=(xx-C0)/K+200,(yy-C0)/K+200; dx,dy=np.zeros_like(X),np.zeros_like(X)
    for i,(cx,cy) in enumerate(CH):
        cx+=(-1,1)[i]*amp*.45; w=np.exp(-((X-cx)**2+(Y-cy)**2)/(2*sig*sig)); dx+=amp*w*(X-cx)/sig*1.0+(-1,1)[i]*amp*w*.55; dy+=amp*w*(Y-cy)/sig*.9
    p=c.copy(); p[...,:3]*=p[...,3:]/255.; m=cv2.remap(p,(xx-dx*K),(yy-dy*K),cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); al=np.clip(m[...,3:],0,255); m[...,:3]=np.clip(m[...,:3]/np.maximum(al/255.,.02),0,255); m[...,3:]=al; return m
def shade(c,amp,red):
    """the light on two round cheeks and the blood in his head, cut like the rest of the face: curved lines that swell in the shadow and thin out to dots towards the light. No soft gradients. The red fire lies on his right and lower side, his left upper rim is in shadow"""
    X,Y=(xx-C0)/K+200,(yy-C0)/K+200; rgb=c[...,:3]; k=min(1.,amp/30.); wob=G(rs.normal(0,1,(N,N)).astype(np.float32),14)*22; dots=G(rs.normal(0,1,(N,N)).astype(np.float32),1.7)*5.2
    aa=lambda v,w=.22:np.clip(v/w+.5,0,1)
    for i,(cx,cy) in enumerate(CH):
        cx+=(-1,1)[i]*amp*.75; R=36+amp*.95; u_,v_=(X-cx)/R,(Y-cy)/R; d=np.hypot(u_,v_); z=np.sqrt(np.clip(1-d*d,0,1)); lam=np.clip(-.50*u_-.58*v_+.64*z,-1,1); D=np.clip(.80-lam,0,1)*(d<1)*k; edge=aa(1-d,.03)
        flush=aa(.62+.10*red-np.hypot(u_-.10,v_-.12)+dots*.10,.05)*(.25+.45*red); rgb=rgb*(1-flush[...,None])+rgb*np.array([1.06,.62,.44])*flush[...,None]          # blood: one flat wash with a dotted border
        lit=aa(lam-.86+dots*.05,.04)*edge*k*.75; rgb=rgb*(1-lit[...,None])+np.array([255.,232.,168.])*lit[...,None]
        q=np.hypot(X-(cx-R*.62),Y-(cy-R*.70))+wob*.10; l1=np.abs((q/5.4)%1-.5)*2; ink=aa(D*1.02-l1-.10)*(D>.10)
        q2=(X-cx)*.86-(Y-cy)*.52+wob*.10+((X-cx)**2+(Y-cy)**2)/(R*3.2); l2=np.abs((q2/5.8)%1-.5)*2; ink=np.maximum(ink,aa((D-.60)*1.9-l2)*(D>.6))
        st=aa(dots*.9-1.10+D*1.3,.3)*(D>.03)*(D<.42); ink=np.maximum(ink,st*.8)*edge; rgb=rgb*(1-ink[...,None])+np.array(INK)*ink[...,None]
        o=np.clip((1.16-d)/.03,0,1)*np.clip((d-1.)/.02,0,1)*((u_+v_*1.2)>.35); l3=np.abs(((X+Y*.6)/4.6)%1-.5)*2; o=o*aa(.62*k-l3); rgb=rgb*(1-.85*o[...,None])+np.array(INK)*.85*o[...,None]          # his shadow on the face beside it
    face=np.exp(-(np.hypot(X-200,Y-200)/190)**6); rgb=rgb*(1-red*face[...,None]*.55)+rgb*np.array([1.08,.66,.44])*red*face[...,None]*.55
    side=((X-200)*.62+(Y-200)*.78)/200; rr=np.hypot(X-200,Y-200)/200; hot=np.clip(side*1.1,0,1)*red; rgb=rgb*(1-hot[...,None]*.55)+rgb*np.array([1.14,.52,.30])*hot[...,None]*.55
    dk=np.clip(-side*1.25-.30,0,1)*red*(rr<1.02); l4=np.abs(((X*.62+Y*.78+wob*.12+rr*rr*14)/5.)%1-.5)*2; q=aa(dk*1.05-l4)*(dk>.08); rgb=rgb*(1-(.75*q)[...,None])+np.array((96.,24.,40.))*(.75*q)[...,None]; rgb=rgb*(1-(dk*.35)[...,None])+rgb*np.array([.74,.50,.62])*(dk*.35)[...,None]
    c[...,:3]=np.clip(rgb,0,255); return c
def pen(c,fn):
    sf=skia.Surface(N,N); cv=sf.getCanvas(); cv.clear(0); cv.translate(C0,C0); cv.scale(K,K); cv.translate(-200,-200); fn(cv); im=np.array(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)).astype(np.float32); A=im[...,3:]/255.; g=1+.05*G(rs.normal(0,1,(N,N)).astype(np.float32),1.2)[...,None]*2; al=c[...,3:]/255.
    c[...,:3]=c[...,:3]*(1-A)+np.clip(im[...,:3]*g,0,255)*A; c[...,3:]=255*np.maximum(al,A); return c
def P(col=INK,w=0.): p=skia.Paint(AntiAlias=True,Color=skia.Color(*[int(v) for v in col])); (p.setStyle(skia.Paint.kStroke_Style),p.setStrokeWidth(w),p.setStrokeCap(skia.Paint.kRound_Cap),p.setStrokeJoin(skia.Paint.kRound_Join)) if w else None; return p
WH=(255,246,222); RED=(176,62,34)
def curve(cv,pts,w0,w1=None):
    """a stroke of the burin: thin, thick, thin"""
    w1=w1 or w0*.25; q=np.array(pts,float); n=40; t=np.linspace(0,1,n); 
    if len(q)==3: L=((1-t)**2)[:,None]*q[0]+(2*t*(1-t))[:,None]*q[1]+(t*t)[:,None]*q[2]
    else: L=((1-t)**3)[:,None]*q[0]+(3*t*(1-t)**2)[:,None]*q[1]+(3*t*t*(1-t))[:,None]*q[2]+(t**3)[:,None]*q[3]
    d=np.gradient(L,axis=0); nn=np.stack([-d[:,1],d[:,0]],1)/np.maximum(np.hypot(*d.T),1e-6)[:,None]; w=(w1+(w0-w1)*np.sin(np.pi*t)**.7)[:,None]/2; e=np.concatenate([L+nn*w,(L-nn*w)[::-1]]); p=skia.Path(); p.moveTo(*e[0]); [p.lineTo(*v) for v in e[1:]]; p.close(); cv.drawPath(p,P())
def eye(cv,x,y,rx,ry,look=(0,0),pr=11.,lid=0.,low=0.,brow=0.,lash=True,tilt=0.):
    """lid 0..1 the upper lid comes down, low the lower one comes up; brow: height above; tilt: inner end up (+) = afraid"""
    o=skia.Rect.MakeLTRB(x-rx,y-ry,x+rx,y+ry); side=1 if x>196 else -1
    cv.drawOval(o,P(WH)); cv.save(); q=skia.Path(); q.addOval(o); cv.clipPath(q,True); cv.drawCircle(x+look[0],y+look[1],pr,P()); cv.drawCircle(x+look[0]-pr*.34,y+look[1]-pr*.36,pr*.30,P(WH))
    if lid>0: cv.drawRect(skia.Rect.MakeLTRB(x-rx-2,y-ry-2,x+rx+2,y-ry+2*ry*lid),P((236,176,74)))
    if low>0: cv.drawRect(skia.Rect.MakeLTRB(x-rx-2,y+ry-2*ry*low,x+rx+2,y+ry+2),P((236,170,70)))
    cv.restore(); cv.drawOval(o,P(INK,3.6))
    if lid>0: curve(cv,[(x-rx-1,y-ry+2*ry*lid),(x,y-ry+2*ry*lid+1.5),(x+rx+1,y-ry+2*ry*lid)],5.,2.5)
    if low>0: curve(cv,[(x-rx-1,y+ry-2*ry*low),(x,y+ry-2*ry*low-2),(x+rx+1,y+ry-2*ry*low)],4.,2.)
    by=y-ry-11-brow; curve(cv,[(x-rx-7,by+12+tilt*side*9*(1)),(x,by-16),(x+rx+7,by+12-tilt*side*9)],7.5,2.)
    if lash:
        for i in range(7): t=math.radians(30+i*20); cv.drawLine(x+(rx+4)*math.cos(t),y+(ry+4)*math.sin(t),x+(rx+10)*math.cos(t),y+(ry+10)*math.sin(t),P(INK,1.7))
def tight(cv,x,y,r):
    """an eye pressed shut: > and <"""
    s=1 if x<196 else -1; curve(cv,[(x-r*1.1*s,y-r*.85),(x+r*.2*s,y-6),(x+r*.95*s,y+2)],10,4); curve(cv,[(x-r*1.1*s,y+r*.75),(x+r*.2*s,y+7),(x+r*.95*s,y+2)],9,4)
    for i in(-1,0,1): curve(cv,[(x-(r+5)*s,y+i*9),(x-(r+10)*s,y+i*12),(x-(r+16)*s,y+i*16)],2.6,1.)
    curve(cv,[(x-r*1.1,y-r*1.15+8*(s<0)),(x,y-r*1.45),(x+r*1.1,y-r*1.15+8*(s>0))],7,2)
def cheeklines(cv,amp):
    """hatching that goes round the balls of the cheeks"""
    for i,(cx,cy) in enumerate(CH):
        d=(-1,1)[i]; cx+=d*amp*.75; R=36+amp*.95
        for j in range(5):
            r=R*(1.02-.085*j); a0,a1=math.radians(20+7*j),math.radians(112-8*j); am=(a0+a1)/2; f=1/math.cos((a1-a0)/2); g=lambda q,k=1.:(cx+r*k*math.cos(q),cy+r*k*math.sin(q)); curve(cv,[g(a0),g(am,f),g(a1)],2.6-.3*j,.7)
        q0,q1=math.radians(150 if d>0 else 330-60),math.radians(230 if d>0 else 330+20); r=R*1.0; am=(q0+q1)/2; f=1/math.cos((q1-q0)/2); curve(cv,[(cx+r*math.cos(q0),cy+r*math.sin(q0)),(cx+r*f*math.cos(am),cy+r*f*math.sin(am)),(cx+r*math.cos(q1),cy+r*math.sin(q1))],4.5,1.)
def purse(cv,k,y=276):
    """the mouth pressed shut: a small knot of lips with folds"""
    w=20-9*k; cv.drawOval(skia.Rect.MakeLTRB(197-w,y-7-2*k,197+w,y+8+2*k),P((196,82,44))); cv.drawOval(skia.Rect.MakeLTRB(197-w,y-7-2*k,197+w,y+8+2*k),P(INK,2.6)); curve(cv,[(197-w-2,y+1),(197,y-3+5*k),(197+w+2,y+1)],4.5,1.5)
    for i in range(9): t=math.radians(i*40+8); r0=w+5; cv.drawLine(197+r0*math.cos(t),y+(r0*.72)*math.sin(t),197+(r0+7+6*k)*math.cos(t),y+(r0*.72+6+5*k)*math.sin(t),P(INK,1.9))
def blast(cv):
    """PUH: the mouth wide open, the tongue flies"""
    p=skia.Path(); p.addOval(skia.Rect.MakeLTRB(143,214,251,338)); cv.drawPath(p,P((74,14,10))); cv.save(); cv.clipPath(p,True); cv.drawOval(skia.Rect.MakeLTRB(158,276,238,372),P((190,66,40))); curve(cv,[(198,284),(200,310),(197,340)],3.4,1.); cv.drawRoundRect(skia.Rect.MakeLTRB(158,206,236,231),8,8,P(WH)); [cv.drawLine(158+13*i,212,158+13*i,230,P(INK,1.6)) for i in range(1,6)]; cv.restore(); cv.drawPath(p,P(INK,5.))
    for i in(-1,1): curve(cv,[(197+i*64,222),(197+i*80,276),(197+i*62,332)],4.4,1.)
def make(name,amp=0.,red=0.,fn=None,sig=62.):
    c=shade(blow(BASE.copy(),amp,sig),amp,red) if amp or red else BASE.copy()
    if amp>6: pen(c,lambda cv:cheeklines(cv,amp))
    pen(c,fn); cv2.imwrite(O+name+'.png',cv2.cvtColor(np.clip(c,0,255).astype(np.uint8),cv2.COLOR_RGBA2BGRA)); return c
E_=(136,166),(246,166)
def two(cv,**k):
    lk=k.pop('look',(0,0)); cr=k.pop('cross',0); [eye(cv,x,y,k.get('rx',29),k.get('ry',27),(lk[0]+(cr if x<196 else -cr),lk[1]),**{q:v for q,v in k.items() if q not in('rx','ry')}) for x,y in E_]
F={}
F['shock']=make('sun_shock',0,0,lambda cv:(two(cv,look=(0,0)),cv.drawOval(skia.Rect.MakeLTRB(179,254,215,298),P()),cv.drawOval(skia.Rect.MakeLTRB(187,270,207,293),P(RED)),curve(cv,[(174,290),(197,316),(220,290)],3)))
F['stuck']=make('sun_stuck',0,0,lambda cv:(two(cv,look=(15,0),lid=.36,low=.10,brow=-6),curve(cv,[(172,278),(190,266),(204,284),(222,272)],6.5,3),curve(cv,[(184,294),(197,299),(210,294)],2.6)))
F['uhoh']=make('sun_uhoh',5,.10,lambda cv:(two(cv,look=(-2,13),brow=6,tilt=-.9,rx=30,ry=29),purse(cv,.2)))
F['c1']=make('sun_c1',22,.25,lambda cv:(two(cv,look=(0,-3),brow=7,tilt=-.6,rx=31,ry=31,pr=10),purse(cv,.5)))
F['c2']=make('sun_c2',40,.50,lambda cv:(two(cv,cross=11,look=(0,5),brow=11,tilt=-.5,rx=32,ry=33,pr=9),purse(cv,.8)),sig=66.)
F['c3']=make('sun_c3',58,.85,lambda cv:([tight(cv,x,y-2,30) for x,y in E_],purse(cv,1.)),sig=72.)
F['pop']=make('sun_pop',14,.55,lambda cv:(two(cv,look=(0,0),brow=16,tilt=-.7,rx=35,ry=37,pr=8),blast(cv)))
W=np.zeros((560*2,560*4,3),np.uint8)+np.array([52,82,92],np.uint8)
for i,(n,c) in enumerate(F.items()): q=cv2.resize(c,(560,560),interpolation=cv2.INTER_AREA); y,x=i//4*560,i%4*560; al=q[...,3:]/255.; W[y:y+560,x:x+560]=W[y:y+560,x:x+560]*(1-al)+q[...,:3]*al
import os; os.makedirs('out/s29w',exist_ok=True); cv2.imwrite('out/s29w/faces.jpg',W[...,::-1])
