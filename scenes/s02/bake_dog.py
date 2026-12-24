"""The dog of the good valley, redrawn as a set of cut poses from its own fur (Bening, Villagers on their way to church, Getty, CC0).
Spine bends along an arc, legs are solved to paw positions above the ground line, head and ears are separate.
Writes assets/cut/s02/dog/<pose>.png and poses.json {pose:{mouth:[x,y],air:px}} ; canvas 520x330 dog pixels at 2x, ground line y=290, body centre x=250.   python bake_dog.py <scratch>"""
from bakelib import *; from bake_rim import addrim,noise; import json,math
D=src('assets/cut/s02/dog.png'); A0=D[...,3]/255; rim=np.clip(1.5-np.abs(D[...,:3]-np.array([236,224,198])).max(-1)/22,0,1); d0=cv2.distanceTransform((np.pad(A0,1)>.5).astype(np.uint8),cv2.DIST_L2,5)[1:-1,1:-1]; A0=A0*(1-rim*(d0<4)); A0=specks(np.clip(A0*1.3-.15,0,1),40); D=defringe(D,A0,2); D[...,3]=A0*255
SC=2; W,H,GY,CX=520,330,290,250; XM,YM=165,110
def grow(a): return cv2.resize(a,None,fx=SC,fy=SC,interpolation=cv2.INTER_CUBIC)
def part(pts,f=.8): q=D.copy(); q[...,3]*=poly(A0.shape,pts,f); return q
BODY=part([(50,112),(56,96),(64,86),(66,72),(80,72),(110,66),(160,68),(196,76),(222,64),(256,74),(276,90),(286,108),(285,126),(276,144),(258,158),(238,164),(215,156),(180,156),(140,145),(112,133),(92,143),(74,146),(58,136)])
_g=cv2.GaussianBlur(BODY[...,:3],(0,0),1.); _r=np.clip((_g[...,0]-_g[...,2]-26)/14,0,1)*(np.mgrid[0:D.shape[0],0:D.shape[1]][1]>205); _r=np.clip(cv2.GaussianBlur(cv2.dilate(_r,np.ones((5,5))),(0,0),1),0,1)[...,None]; _t=np.tile(np.concatenate([D[76:98,66:206,:3],D[76:98,66:206,:3][::-1]],0),(6,4,1))[:D.shape[0],:D.shape[1]]; BODY[...,:3]=BODY[...,:3]*(1-_r)+_t*_r
HEAD=part([(208,74),(214,52),(222,26),(250,2),(340,20),(340,88),(290,88),(292,110),(264,121),(240,108),(216,88)]); TAIL=part([(8,0),(66,0),(66,70),(74,78),(70,92),(56,94),(10,82)])
FD=grow(D[76:98,66:206,:3]); FP=grow(D[108:122,100:146,:3])      # dark fur, pale fur
def tex(F,h,w,seed): r=np.random.RandomState(seed); reps=(h//F.shape[0]+2,w//F.shape[1]+2); t=np.block([[[F[::(1 if (i+j)%2 else -1),::(1 if j%2 else -1)]] for j in range(1)] for i in range(1)]) if False else np.concatenate([np.concatenate([F[::(1,-1)[(i)%2],::(1,-1)[j%2]] for j in range(reps[1])],1) for i in range(reps[0])],0); a,b=r.randint(0,F.shape[0]),r.randint(0,F.shape[1]); return t[a:a+h,b:b+w] if t.shape[0]>=a+h and t.shape[1]>=b+w else t[:h,:w]
TD=tex(FD,H*SC,W*SC,1); TP=tex(FP,H*SC,W*SC,2); YY,XX=np.mgrid[0:H*SC,0:W*SC].astype(np.float32); XX/=SC; YY/=SC
def over(c,rgb,m): a=c[...,3:]/255; m=m[...,None]; o=m+a*(1-m); c[...,:3]=np.where(o>1e-3,(rgb*m+c[...,:3]*a*(1-m))/np.maximum(o,1e-3),0); c[...,3:]=o*255
def limb(c,pts,ws,shade=1.,pale=.62):
    """tapered leg through pts with half-widths ws; dark fur above, pale paw below"""
    L=[0]; 
    for a,b in zip(pts[:-1],pts[1:]): L.append(L[-1]+math.hypot(b[0]-a[0],b[1]-a[1]))
    best=np.full(XX.shape,-99,np.float32); along=np.zeros_like(best)
    for i,(a,b) in enumerate(zip(pts[:-1],pts[1:])):
        dx,dy=b[0]-a[0],b[1]-a[1]; n=max(1e-3,dx*dx+dy*dy); u=np.clip(((XX-a[0])*dx+(YY-a[1])*dy)/n,0,1); r=ws[i]+(ws[i+1]-ws[i])*u; s=r-np.hypot(XX-a[0]-u*dx,YY-a[1]-u*dy); z=s>best; best=np.where(z,s,best); along=np.where(z,L[i]+u*(L[i+1]-L[i]),along)
    m=np.clip(best*SC/1.4+.5,0,1); f=np.clip((along/L[-1]-pale)/.22+.18*noise(XX.shape[0],XX.shape[1],12,3),0,1)[...,None]; rgb=(TD*(1-f)+TP*1.04*f)*shade; edge=np.clip(1-best/2.2,0,1)[...,None]; rgb=rgb*(1-.55*edge*np.clip((along/L[-1]-.12)/.3,.12,1)[...,None]); over(c,rgb,m)
def ik(a,b,l1,l2,side):
    dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy); m=(l1+l2)*.985
    if d>m: b=(a[0]+dx*m/d,a[1]+dy*m/d); dx,dy=b[0]-a[0],b[1]-a[1]; d=m
    d=max(d,abs(l1-l2)+2); c=(l1*l1+d*d-l2*l2)/(2*l1*d); t=math.atan2(dy,dx)+side*math.acos(max(-1,min(1,c))); return (a[0]+l1*math.cos(t),a[1]+l1*math.sin(t)),b
def pose(tilt=0,arch=0,Hc=95,fore=((96,0),(84,0)),hind=((-96,0),(-84,0)),head=0,tail=0,ear=0,look=0,comp=1.,hd=(0,0)):
    k=arch/95 if abs(arch)>.02 else .02/95; T=math.radians(tilt); ct,st=math.cos(T),math.sin(T); cy=GY-Hc
    def fwd(x,y):
        s=(x-XM)*comp; v=y-YM; th=k*s; X=math.sin(th)*(1/k-v) if True else 0; Y=1/k-math.cos(th)*(1/k-v); return CX+X*ct-Y*st,cy+X*st+Y*ct
    # inverse map for the body
    X=(XX-CX)*ct+(YY-cy)*st; Y=-(XX-CX)*st+(YY-cy)*ct; sg=1 if k>0 else -1; th=np.arctan2(X*sg,(1/k-Y)*sg); r=sg*np.hypot(X,1/k-Y); mx=(XM+th/k/comp).astype(np.float32); my=(YM+1/k-r).astype(np.float32)
    def warpimg(im,mx,my): pm=np.dstack([im[...,:3]*(im[...,3:]/255),im[...,3]]); o=cv2.remap(pm,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT); a=np.clip(o[...,3],0,255); return np.where(a[...,None]>1,o[...,:3]*255/np.maximum(a[...,None],1),0),a/255
    def rigid(im,pv,at,rot,flip=1,sc=1.):
        R=math.radians(rot)+T; c,s=math.cos(R),math.sin(R); x=XX-at[0]; y=YY-at[1]; u=(x*c+y*s)/sc*flip; v=(-x*s+y*c)/sc; return warpimg(im,(pv[0]+u).astype(np.float32),(pv[1]+v).astype(np.float32)),lambda px,py:(at[0]+((px-pv[0])*flip*c-(py-pv[1])*s)*sc,at[1]+((px-pv[0])*flip*s+(py-pv[1])*c)*sc)
    c=np.zeros((H*SC,W*SC,4),np.float32); sh,hp=fwd(258,132),fwd(76,122); P=lambda q:(CX+q[0],GY-q[1])
    def fleg(q,sd): a=(sh[0]-(5 if sd<1 else 0),sh[1]); e,b=ik(a,(P(q)[0],P(q)[1]-4),42,42,1); limb(c,[a,e,b,(b[0]+7,b[1]+1)],[13,8,5.6,5],sd,.55)
    def hleg(q,sd,m=None):
        a=(hp[0]+(6 if sd<1 else 0),hp[1]); pw=(P(q)[0],P(q)[1]-4); back=pw[0]-a[0]; ma=math.radians(-62 if q[1]<14 else (-28 if back<-40 else -80)); hk=(pw[0]-24*math.cos(ma)*(1 if back>-60 or q[1]<14 else -1)*.9,pw[1]+24*math.sin(ma)); kn,hk=ik(a,hk,40,38,-1); limb(c,[a,kn,hk,pw,(pw[0]+7,pw[1]+1)],[19,12,6.2,5.4,5],sd,.6)
    fleg(fore[1],.62); hleg(hind[1],.62)
    tr=fwd(60,84); (t,ta),_=rigid(TAIL,(62,84),tr,tail); over(c,t,ta)
    b,ba=warpimg(BODY,mx,my); over(c,b,ba)
    hleg(hind[0],1.); fleg(fore[0],1.)
    nk=fwd(236,92); nk=(nk[0]+hd[0],nk[1]+hd[1]); fl=-1 if look else 1; (h,ha),hf=rigid(HEAD,(236 if not look else 246,94),nk,head,fl)
    if ear:                                         # two pricked ears, drawn behind the skull
        for ex,ey,tx,ty,s in ((262,34,256,2,.8),(246,40,232,8,1.)):
            p0,p1=hf(ex,ey),hf(tx,ty); limb(c,[p0,((p0[0]*.5+p1[0]*.5),(p0[1]*.5+p1[1]*.5)),p1],[9,7,1.4],s,.95)
    over(c,h,ha); m=c[...,3]/255; c[...,3]=specks(m,80)*255; o,p=addrim(c,7,3); return o[p:-p,p:-p],hf(322,64)
G=[dict(tilt=-3,arch=-.16,Hc=122,fore=((185,48),(172,36)),hind=((-186,46),(-170,32)),head=-3,tail=-28,comp=1.03),
   dict(tilt=7,arch=.02,Hc=97,fore=((132,0),(158,16)),hind=((-172,74),(-156,60)),head=-9,tail=-6),
   dict(tilt=4,arch=.60,Hc=101,fore=((48,10),(72,24)),hind=((-62,44),(-84,38)),head=-6,tail=14,comp=.95),
   dict(tilt=-1,arch=.92,Hc=104,fore=((26,34),(48,44)),hind=((4,14),(-16,22)),head=2,tail=22,comp=.92),
   dict(tilt=-11,arch=.42,Hc=99,fore=((92,46),(74,36)),hind=((-44,0),(-28,0)),head=6,tail=4,comp=.96),
   dict(tilt=-15,arch=-.04,Hc=110,fore=((160,78),(146,62)),hind=((-136,0),(-122,0)),head=8,tail=-20)]
SET={f'g{i}':g for i,g in enumerate(G)}|{f'l{i}':dict(g,look=1,head=4) for i,g in enumerate(G)}
SET|=dict(alert=dict(tilt=-4,Hc=99,fore=((98,0),(84,0)),hind=((-92,0),(-78,0)),head=-10,tail=-14,ear=1,hd=(0,-5)),skid=dict(tilt=-9,arch=.25,Hc=88,fore=((142,0),(128,0)),hind=((-40,0),(-24,0)),head=2,tail=-26,ear=1),
  crouch=dict(tilt=5,arch=.12,Hc=68,fore=((138,0),(124,0)),hind=((-66,0),(-50,0)),head=-8,tail=18,ear=1,hd=(4,6)),leap=dict(tilt=-14,arch=.05,Hc=140,fore=((168,112),(152,96)),hind=((-150,26),(-134,16)),head=6,tail=-30,ear=1),
  grab=dict(tilt=16,arch=.16,Hc=86,fore=((128,0),(146,0)),hind=((-74,0),(-58,0)),head=20,tail=-34,hd=(2,6)),tugA=dict(tilt=-6,Hc=93,fore=((104,0),(90,0)),hind=((-86,0),(-70,0)),head=-16,tail=-22,ear=1),tugB=dict(tilt=1,Hc=88,fore=((110,0),(96,0)),hind=((-84,0),(-68,0)),head=15,tail=16,ear=1))
if __name__=='__main__':
    os.makedirs('assets/cut/s02/dog',exist_ok=True); J={}; ims=[]
    for n,kw in SET.items():
        o,m=pose(**kw); save(f'assets/cut/s02/dog/{n}.png',o); J[n]=dict(mouth=[round(float(v)*SC,1) for v in m],air=round(float(min(q[1] for q in kw.get('fore',((0,0),))+kw.get('hind',((0,0),)))),1)); ims.append(Image.fromarray(np.clip(o,0,255).astype(np.uint8)))
    json.dump(dict(ground=GY*SC,cx=CX*SC,size=[W*SC,H*SC],poses=J),open('assets/cut/s02/dog/poses.json','w'),indent=0)
    S=Image.new('RGB',(5*400,4*254),(140,165,110))
    for i,im in enumerate(ims): q=im.resize((400,254),3); S.paste(q,((i%5)*400,(i//5)*254),q)
    S.save(sys.argv[1]+'/dogs.jpg',quality=90)
