"""parts of the wheel of arms and of the sun behind it.
w_*.png: the painter's own arms, each a different drawing: saw teeth and leftover brown strands at the cut are taken off, broken bows and stems are joined, and the weapons, painted in silver that has gone black, are silver again.
sun0/1.png: long rays in one stroke each, pointed at both ends (no rings, no joints)."""
import cv2,json,math,numpy as np; cv2.setNumThreads(4)
D='assets/cut/s12/form/'; J=json.load(open(D+'form.json')); K=J['K']; R=np.random.default_rng(12)
sm=lambda a,b,x:np.clip((x-a)/(b-a),0,1)**2*(3-2*np.clip((x-a)/(b-a),0,1))
EL=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def spline(P,n=90):
    P=np.array(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; u=np.linspace(0,d[-1],n); Q=np.stack([np.interp(u,d,P[:,i]) for i in(0,1)],1)
    for _ in range(12): Q[1:-1]=.25*Q[:-2]+.5*Q[1:-1]+.25*Q[2:]
    return Q
def stroke(q,P,wd,col,under=True):
    """a painted stick or stem, 4x supersampled, laid behind what is there"""
    h,w=q.shape[:2]; m=np.zeros((h*4,w*4),np.uint8); cv2.polylines(m,[np.round(spline(P)*4).astype(np.int32)],False,255,int(wd*4),cv2.LINE_AA); m=cv2.resize(m,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    n=cv2.GaussianBlur(R.normal(0,1,(h,w)).astype(np.float32),(0,0),1.2); n/=n.std(); c=np.array(col,np.float32)*(1+.10*n[...,None]); a=q[...,3]/255; ao=a+m*(1-a) if under else np.maximum(a,m); k=(m*(1-a) if under else m)[...,None]
    q[...,:3]=np.where(ao[...,None]>0,(q[...,:3]*(ao[...,None]-k)+c*k)/np.maximum(ao[...,None],1e-3),q[...,:3]); q[...,3]=ao*255
HANDS=dict(L0=(1700,2520),L1=(1510,2700),L2=(1370,2830),L3=(1260,3010),L4=(1190,3230),L5=(1190,3460),L6=(1140,3690),L7=(1200,3930),L8=(1330,4110),L9=(1440,4320),L10=(1590,4460),L11=(1940,4560),R0=(4410,2400),R1=(4580,2430),R2=(4680,2680),R3=(4760,2830),R4=(4840,2950),R5=(4910,3150),R6=(4920,3330),R7=(4930,3530),R8=(4940,3700),R9=(4930,3880),R10=(4850,4070),R11=(4800,4230),R12=(4600,4420),R13=(4380,4490))
for a in [f'L{i}' for i in range(12)]+[f'R{i}' for i in range(14)]:
    q=cv2.imread(D+a+'.png',-1).astype(np.float32); h,w=q.shape[:2]
    y,x=np.mgrid[0:h,0:w]
    if a=='L4': q[...,3]*=~((y<356)|((y>452)&(x<112)))
    if a=='R2': q[190:300,215:273,3]=0
    if a=='R0': q[14:140,184:,3]=0
    al=q[...,3]/255; big=cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_OPEN,EL(19)); lum=q[...,:3].mean(2); B,G,Rd=q[...,0],q[...,1],q[...,2]
    # strands of the breast that came along at the edge of the skin
    d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); brown=((Rd-B>30)&(Rd>1.13*G)&(lum<132)&(lum>40)&(d<8)&(Rd<172)).astype(np.uint8); brown=cv2.morphologyEx(brown,cv2.MORPH_OPEN,EL(3)); skin=cv2.dilate(big,EL(7)); hx=np.array(HANDS[a]); far=np.hypot(x/K+J['parts'][a]['box'][0]-hx[0],y/K+J['parts'][a]['box'][1]-hx[1])>330; al=al*(1-cv2.dilate(brown,EL(3))*skin*far)
    # a calm outline for the thick parts (skin), the thin ones (sticks, stems) stay as they are
    big=cv2.morphologyEx((al>.5).astype(np.uint8),cv2.MORPH_OPEN,EL(9)); s=sm(.34,.66,cv2.GaussianBlur(big.astype(np.float32),(0,0),1.9)); far=cv2.GaussianBlur(far.astype(np.float32),(0,0),9); na=np.maximum(s,al*(1-cv2.dilate(big,EL(3))*far)); na=na*far+np.maximum(al,s)*(1-far)
    fill=q[...,:3].copy(); bad=((al<.6)&(na>.05)).astype(np.uint8); fill=cv2.inpaint(np.clip(fill,0,255).astype(np.uint8),bad,4,cv2.INPAINT_TELEA).astype(np.float32); q[...,:3]=np.where(bad[...,None]>0,fill,q[...,:3]); q[...,3]=na*255
    n,l,st,_=cv2.connectedComponentsWithStats((na>.3).astype(np.uint8)); keep=np.isin(l,[i for i in range(1,n) if st[i,4]>70]); q[...,3]*=cv2.dilate(keep.astype(np.uint8),EL(3))
    if a=='L4': stroke(q,[(143,8),(95,32),(55,72),(20,150),(6,215),(7,290),(14,365),(30,420),(58,462),(90,512),(145,586)],7,(58,66,170)); stroke(q,[(143,9),(144,584)],1.8,(150,190,205))
    if a=='R2': stroke(q,[(281,186),(277,215),(264,250),(251,285),(244,312),(246,350)],5,(92,140,132))
    if a=='L3': stroke(q,[(72,39),(184,302)],6.5,(70,74,158))
    if a=='R10': stroke(q,[(340,154),(466,62)],6,(58,66,168))
    # silver
    lum=q[...,:3].mean(2); sat=(q[...,:3].max(2)-q[...,:3].min(2))/np.maximum(q[...,:3].max(2),1); m=((lum<118)&(sat<.34)&(q[...,3]>100)).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,EL(3)); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,EL(5)); n,l,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(l,[i for i in range(1,n) if st[i,4]>110]).astype(np.uint8)
    if a!='R1' and m.any():
        w_=cv2.GaussianBlur(cv2.dilate(m,EL(3)).astype(np.float32),(0,0),.8)*(sat<.42); dd=cv2.distanceTransform(((m>0)).astype(np.uint8),cv2.DIST_L2,5); loc=lum-cv2.GaussianBlur(lum,(0,0),6); ink=1-.62*np.clip(1.9-dd,0,1.4)/1.4; v=np.clip((158+.85*loc+.7*(lum-70))*ink,34,226); c=np.dstack([v*.97,v*1.0,v*1.0]); q[...,:3]=q[...,:3]*(1-w_[...,None])+c*w_[...,None]
    cv2.imwrite(D+'w_'+a+'.png',np.clip(q,0,255).astype(np.uint8))
    # x_: the same arm with a longer forearm, so that every one can be followed to behind the shoulder
    PAD=340; o=J['parts'][a]['box']; hd=(np.array(HANDS[a],float)-o[:2])*K; pv=(np.array(J['parts'][a]['pivot'],float)-o[:2])*K; big=(q[...,3]>140)&(np.hypot(x-hd[0],y-hd[1])>175); big=cv2.morphologyEx(big.astype(np.uint8),cv2.MORPH_OPEN,EL(21)); ys,xs=np.nonzero(big); P=np.stack([xs,ys],1).astype(float); dv=(pv-hd)/np.hypot(*(pv-hd)); P=P[np.abs((P-hd)@np.array([-dv[1],dv[0]]))<110]; c0=P.mean(0); ev=np.linalg.eigh(np.cov((P-c0).T))[1][:,1]; ev=ev*np.sign(ev@dv); vend=((P-c0)@ev).max(); v0=vend-105.; g=(105.+300.)/105.
    Y,X=np.mgrid[0:h+2*PAD,0:w+2*PAD].astype(np.float32); X-=PAD; Y-=PAD; v=(X-c0[0])*ev[0]+(Y-c0[1])*ev[1]; u=-(X-c0[0])*ev[1]+(Y-c0[1])*ev[0]; sh=np.where((v>v0)&(np.abs(u)<85),(v-v0)*(1-1/g),0).astype(np.float32); pm=q.copy(); pm[...,:3]*=pm[...,3:]/255; e=cv2.remap(pm,X-ev[0].astype(np.float32)*sh,Y-ev[1].astype(np.float32)*sh,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0,0)); e[...,:3]/=np.maximum(e[...,3:]/255,1e-3); cv2.imwrite(D+'x_'+a+'.png',np.clip(e,0,255).astype(np.uint8))
# ---------------------------------------------------------------- the sun
import skia
S=3600; ss=1; C=S/2; sc=S/2/1260.                                              # texture pixels per stage unit
def rays(items,seed):
    q=np.random.default_rng(seed); a=np.zeros((S,S,4),np.uint8); sf=skia.Surface(a); c=sf.getCanvas(); c.clear(0)
    for th,r0,r1,wd,wav in items:
        n=60; u=np.linspace(0,1,n); r=(r0+(r1-r0)*u)*sc; an=th+wav*np.sin((u*2.6+.15)*math.pi)*(.35+.65*u); w=wd*sc*np.minimum(1,(u/.22))**.8*np.minimum(1,((1-u)/.62))**.75*(1+.06*np.sin(u*23+th*9)); x=C+r*np.cos(an); y=C+r*np.sin(an); dx,dy=np.gradient(x),np.gradient(y); L=np.hypot(dx,dy); nx,ny=-dy/L,dx/L
        p=skia.Path(); P=np.concatenate([np.stack([x+nx*w,y+ny*w],1),np.stack([x-nx*w,y-ny*w],1)[::-1]]); p.addPoly([skia.Point(float(i),float(j)) for i,j in P],True); l=.80+.20*q.uniform()
        c.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.20*l,.11*l,.05*l,.9),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=1.3*sc,StrokeJoin=skia.Paint.kRound_Join)); c.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.88*l,.63*l,.25*l,1.)))
    del c; sf.flushAndSubmit() if hasattr(sf,'flushAndSubmit') else None
    al=a[...,3:].astype(np.float32)/255; g=a[...,:3].astype(np.float32)/np.maximum(al,1e-3)
    m=cv2.resize(cv2.GaussianBlur(R.normal(0,1,(900,900)).astype(np.float32),(0,0),7),(S,S),interpolation=cv2.INTER_CUBIC); m/=m.std(); f=cv2.GaussianBlur(R.normal(0,1,(S,S)).astype(np.float32),(0,0),1.6); f/=f.std(); g*=(1+.11*m+.09*f)[...,None]
    if skia.kN32_ColorType!=skia.kBGRA_8888_ColorType: g=g[...,::-1]
    return np.dstack([np.clip(g,0,255),al*255]).astype(np.uint8)
N=60; q=np.random.default_rng(4); A=[]; B_=[]
for i in range(N):
    th=2*math.pi*i/N; A.append((th,215,1215+q.normal(0,14),6.6,0.))               # straight, long
    B_.append((th+math.pi/N,250,1010+q.normal(0,12),5.8,.0085))                    # wavy, between them
for i in range(2*N): th=2*math.pi*(i+(.5 if i%2 else .46))/(2*N); (B_ if i%2 else A).append((th,700,1240+q.normal(0,16),3.4,.0085 if i%2 else 0.))
cv2.imwrite('assets/plates/s12/sun0.png',rays(A,1)); cv2.imwrite('assets/plates/s12/sun1.png',rays(B_,2)); print('ok')
