"""the head: one carved and painted head for every face (they are swapped like the heads of a puppet film, never morphed). build_head.py [face ...]  also builds crown and collar"""
import sys,os; sys.path[:0]=['.','out/check/solid']
import numpy as np; from geo import *; from PIL import Image,ImageDraw,ImageFilter; import cv2
from build_fool import save,O,D,BLU,OCH,SKN,HAIR,GLD,CRM,RED
UH=.0385                       # half width of the face
FACES=dict(calm=('fwd','calm','smile'),shock=('wide','up','o'),delight=('wide','up','laugh'),sad=('down','sad','frown'),wonder=('up','up','o'),happy=('happy','up','smile'),worry=('right','sad','wobble'),curious=('left','one','smirk'),laugh=('happy','up','laugh'),look=('left','up','flat'),blink=('closed','calm','flat'))
X0,X1,Z0,Z1=-1.45,1.45,-1.75,1.75; K=700; TW,TH=int((X1-X0)*K),int((Z1-Z0)*K)
pxy=lambda x,z:((x-X0)*K,(Z1-z)*K)
import json; RIG=json.load(open(D+'rig.json'))['parts']
def sprite(part,name): return Image.open(D+RIG[part]['faces'].get(name,f'{part}_{name}.png')).convert('RGBA')
def crop(im,box): im=im.crop(box); return im.crop(im.getbbox()) if im.getbbox() else im
def eyes(name):
    """both eyes from the larger painted one"""
    im=sprite('eyes',name); a=np.asarray(im)[...,3]; lab,n=nd.label(nd.binary_dilation(a>40,iterations=6)); c=nd.center_of_mass(a,lab,range(1,n+1)); s=nd.sum(a>40,lab,range(1,n+1)); big=[i for i in np.argsort(s)[::-1]]; right=[i for i in big[:4] if c[i][1]>a.shape[1]*.42]; i=right[0]+1; m=lab==i; ys,xs=np.where(m); b=np.asarray(im).copy(); b[~m]=0; return Image.fromarray(b).crop((xs.min(),ys.min(),xs.max()+1,ys.max()+1)),(xs.mean(),ys.mean())
def brow(name):
    im=sprite('brows',name); a=np.asarray(im)[...,3]; b=np.asarray(im).copy(); b[:,:int(a.shape[1]*.47)]=0; r=Image.fromarray(b); r=r.crop(r.getbbox()); b=np.asarray(im).copy(); b[:,int(a.shape[1]*.47):]=0; l=Image.fromarray(b); return r,l.crop(l.getbbox())
def put(T,im,x,z,w,h=None):
    k=w*K/im.width; im=im.resize((max(1,round(im.width*k)),max(1,round(im.height*(k if h is None else h*K/im.height)))),Image.LANCZOS); X,Y=pxy(x,z); T.alpha_composite(im,(round(X-im.width/2),round(Y-im.height/2)))
EX,EZ=.40,.20
def facepaint(face):
    e,b,m=FACES[face]; rng=np.random.default_rng(5); Y,X=np.mgrid[:TH,:TW]; x=X/K+X0; z=Z1-Y/K
    n=nd.zoom(rng.normal(size=(TH//70+3,TW//70+3)),70,order=3)[:TH,:TW]; n2=nd.zoom(rng.normal(size=(TH//12+3,TW//12+3)),12,order=1)[:TH,:TW]
    A=np.tile(np.array([236,188,152.]),(TH,TW,1)); g=lambda cx,cz,rx,rz:np.exp(-((x-cx)/rx)**2-((z-cz)/rz)**2)
    blush=.95*(g(-.62,-.24,.22,.19)+g(.62,-.24,.22,.19))+.85*g(0,-.26,.27,.20)+.30*g(0,-1.12,.3,.2)+.25*g(0,.55,.6,.2); A+=blush[...,None]*np.array([-14,-72,-70.]); A+=n[...,None]*np.array([4,5,5.])+n2[...,None]*np.array([2,2.5,2.5])
    # stubble and shade of the jaw, very light
    A-=(.25*sm(-.75,-1.35,z)*sm(.2,.8,abs(x))+.10*sm(-.8,-1.2,z))[...,None]*np.array([40,40,34.])
    T=Image.fromarray(np.dstack([A.clip(0,255),np.full((TH,TW),255)]).astype(np.uint8),'RGBA')
    # drawn lines, as the painter of the cards drew them
    L=Image.new('L',(TW,TH),0); d=ImageDraw.Draw(L)
    def line(P,w,a=255):
        P=np.array(P,float); t=np.linspace(0,1,len(P)); from scipy.interpolate import CubicSpline as CS; s=np.linspace(0,1,70); q=np.stack([CS(t,P[:,0])(s),CS(t,P[:,1])(s)],1); q+=nd.gaussian_filter1d(rng.normal(size=q.shape),5,axis=0)*.012
        for i in range(69): ww=max(1.,w*K*np.sin(np.pi*(i+.5)/69)**.6); p0,p1=pxy(*q[i]),pxy(*q[i+1]); d.line((*p0,*p1),fill=a,width=round(ww)); d.ellipse((p1[0]-ww/2,p1[1]-ww/2,p1[0]+ww/2,p1[1]+ww/2),fill=a)
    for s in(-1,1): line([(s*.245,-.16),(s*.335,-.30),(s*.24,-.42),(s*.13,-.42)],.022,210); line([(s*.40,-.40),(s*.55,-.62),(s*.52,-.86)],.020,150)
    line([(-.13,-1.02),(0,-1.05),(.13,-1.02)],.016,120)
    if b in('sad',): [line([(s*.07,.62),(s*.09,.74),(s*.07,.86)],.015,130) for s in(-1,1)]
    L=np.asarray(L.filter(ImageFilter.GaussianBlur(1.6))).astype(float)/255; A=np.asarray(T).astype(float); so=nd.gaussian_filter(L,12)[...,None]*.6; A[...,:3]=A[...,:3]*(1-so)+np.array([196,104,72])*so; A[...,:3]=A[...,:3]*(1-L[...,None]*.85)+np.array([98,54,38])*L[...,None]*.85; T=Image.fromarray(A.astype(np.uint8),'RGBA')
    base=sprite('eyes','wide'); full=eyes('wide')[0].width; sc=.60/full; im,c=eyes(e); c0=eyes('wide')[1]; dz=-(c[1]-c0[1])*sc
    for s in(-1,1): put(T,im,s*EX,EZ+dz*.6,im.width*sc)
    r,l=brow(b); wb=.58/brow('up')[0].width
    if b=='one': put(T,r,EX,.62,r.width*wb); put(T,l,-EX,.47,.52)
    else: put(T,r,EX,.545 if b!='sad' else .53,r.width*wb); put(T,r.transpose(Image.FLIP_LEFT_RIGHT),-EX,.545 if b!='sad' else .53,r.width*wb)
    mo=sprite('mouth',m); mo=mo.crop(mo.getbbox()); wm=(.21 if face=='wonder' else 0) or dict(o=.27,laugh=.86,frown=.66,smile=.66,smirk=.62,wobble=.62,flat=.55).get(m,.6); zm=dict(o=-.80,laugh=-.76,frown=-.76).get(m,-.74); M=Image.new('RGBA',T.size,(0,0,0,0)); put(M,mo,0,zm,wm); T.alpha_composite(M)
    a=np.asarray(M).astype(float); lum=a[...,:3].mean(-1); hole=(a[...,3]>128); hole=nd.binary_fill_holes(hole)&(m in('o','laugh')); teeth=hole&(lum>150); depth=np.where(hole,.17,0.); depth[teeth]=.05; depth=nd.gaussian_filter(depth,7); ln=(a[...,3]/255.)*(m not in('o','laugh')); depth=depth+nd.gaussian_filter(ln,6)*.075; rim=nd.gaussian_filter(nd.binary_dilation(hole,iterations=22).astype(float),9)*.035*(1-hole)
    return T.convert('RGB'),(depth-rim).astype(f32)
def head(face):
    T,dep=facepaint(face); step=.0145; g=grid((-1.62,-1.95,-1.80),(1.62,1.62,1.72),step); P=pts(g); x,y,z=P
    ix=np.clip((g[0]-X0)*K,0,TW-1); iz=np.clip((Z1-g[2])*K,0,TH-1); dd=nd.map_coordinates(dep,np.meshgrid(iz,ix,indexing='ij'),order=1).T[:,None,:]; Q=(x,y-dd*(y<0),z)
    S=ell(Q,(0,.10,.18),(1.0,1.10,1.22)); S=smin(S,ell(Q,(0,-.22,-.52),(.74,.72,.80)),.30); S=smin(S,sph(Q,(0,-.78,-1.10),.22),.22)
    for s in(-1,1): S=smin(S,sph(Q,(s*.52,-.62,-.24),.30),.22)
    S=smin(S,cap(Q,(-.46,-.82,.52),(.46,-.82,.52),.12,.12),.16); S=smin(S,ell(Q,(0,-.72,-.72),(.42,.34,.32)),.22)
    for s in(-1,1): S=smax(S,-ell(Q,(s*EX,-1.10,.20),(.30,.22,.25)),.12); S=smin(S,sph(P,(s*EX*.98,-.62,.20),.315),.03)
    S=smin(S,cap(Q,(0,-.90,.40),(0,-1.24,-.10),.095,.165),.09); S=smin(S,ell(Q,(0,-1.25,-.27),(.185,.24,.185)),.10)
    for s in(-1,1): S=smin(S,ell(Q,(s*.19,-1.03,-.30),(.135,.17,.12)),.05)
    for s in(-1,1): S=smax(S,-ell(P,(s*.095,-1.20,-.455),(.05,.07,.05)),.03)
    # fringe
    th=np.arctan2(x,-y+.2); st=np.sin(th*34+np.sin(z*7)*1.2)+.5*np.sin(th*71+1); hz=.84+.05*np.sin(th*17+.6)-.52*np.clip(np.abs(x)-.42,0,1)**1.2*1.7; Hr=ell(P,(0,.10,.20),(1.045,1.165,1.27))-.012*st; Hr=smax(Hr,hz-z,.04); Hr=np.maximum(Hr,y-.05)
    # hood: a shell with a carved edge
    Ho=ell(P,(0,.17,.20),(1.17,1.27,1.42)); Ho=smin(Ho,cap(P,(0,.12,-.7),(0,.18,-1.9),.62,.64),.35); op=np.sqrt((x/.90)**2+((z+.12)/1.20)**2); opn=(op-1)*.9; Ho=smax(Ho,-np.maximum(opn,y-.25),.05); bead=np.abs(opn-.055); Ho=Ho-.05*np.exp(-(bead/.05)**2)*(y<.1)*(ell(P,(0,.17,.20),(1.17,1.27,1.42))>-.2)
    Ho=Ho-.012*np.sin(z*9+np.abs(x)*5+np.sin(x*4))*sm(.95,1.3,np.sqrt(x*x+z*z)+.3*(y>0))
    neck=cap(P,(0,.05,-.6),(0,.12,-1.9),.50,.50); S=smin(S,neck,.12)
    bk=y-.80+.05*(1-1.6*scoops(x,z,.34,.50,21)); Ho=smax(Ho,bk,.06)
    hol=ell(P,(0,1.05,-.05),(.52,.75,.86)); hol=hol+.055*(scoops(x,z,.28,.42,5)-.3); Ho=smax(Ho,-hol,.05); S=smax(S,-hol,.05); S=smax(S,y-.6,.05); Hr=smax(Hr,-hol,.05)
    F=np.minimum(np.minimum(S,Ho),Hr); F=np.maximum(F,-(z+1.66)); V,Tt=march(F,g); no=vnormals(V,Tt)
    it=lambda A:nd.map_coordinates(np.broadcast_to(A,F.shape),[(V[:,i]-g[i][0])/step for i in range(3)],order=1)
    s_,h_,r_=it(S),it(Ho),it(Hr); face_=(s_<=np.minimum(h_,r_)+.004); hair=(r_<=np.minimum(s_,h_)+.004)&~face_; n=len(V); C=np.zeros((n,3)); C[:]=np.where((V[:,0]+.03*lownoise(V,9,2)<0)[:,None],BLU,OCH)
    C[hair]=HAIR*(1+.22*np.sin(np.arctan2(V[hair,0],-V[hair,1]+.2)*34+np.sin(V[hair,2]*7)*1.2))[:,None]; op_=(np.sqrt((V[:,0]/.90)**2+((V[:,2]+.12)/1.20)**2)-1)*.9; edge=(~face_)&(~hair)&(abs(op_-.055)<.05)&(V[:,1]<.1); C[edge]=GLD
    hd_=(~face_)&(~hair)&(~edge); q=np.sin(V[:,2]*16+4*np.abs(V[:,0])+1.3*np.sin(V[:,1]*5)); w_=np.sin(np.arctan2(V[:,0],-V[:,1])*9+1.7*np.floor((V[:,2]*16+4*np.abs(V[:,0])+1.3*np.sin(V[:,1]*5))/6.283)); C[hd_]*=(1-.38*sm(.86,.97,q)*sm(.0,.5,w_))[hd_][:,None]
    nk=face_&(V[:,2]<-1.32); C[face_]=SKN; W=np.where(face_&(V[:,2]>-1.45),sm(.05,.30,-no[:,1]),0.)
    b=sm(-.06,.06,V[:,1]-.52-.14*lownoise(V,5,3)-.07*lownoise(V,17,4)); b=np.maximum(b,sm(.03,.0,it(np.maximum(hol,-hol))))
    uv=np.stack([(V[:,0]-X0)/(X1-X0),(V[:,2]-Z0)/(Z1-Z0)],1); T.save(O+f'head_{face}.png'); save(f'head_{face}',(V-np.array([0,.12,-1.45]))*UH,Tt,uv,W,C,b,GL=edge.astype(f32))
def collar():
    g=grid((-2.7,-1.7,-1.5),(2.7,1.6,.75),.03); P=pts(g); x,y,z=P; t=np.clip((.55-z)/1.75,0,1); rx=.60+1.62*t**.80; ry=.60+.70*t**.9; r=np.sqrt((x/rx)**2+((y-.08)/ry)**2); th=np.arctan2(y,x); hem=-1.12+.10*np.cos(2*th)-.13*np.abs(np.sin(th*7)); F=(r-1)*np.minimum(rx,ry)*.85; F=F-.03*np.sin(th*22)*t; F=smax(F,z-.55,.06); F=smax(F,hem-z,.05); inn=(np.sqrt((x/(rx-.16))**2+((y-.08)/(ry-.16))**2)-1)*np.minimum(rx,ry)*.8; F=smax(F,-inn,.04); F=smax(F,y-.95+.05*(1-1.6*scoops(x,z,.34,.5,8)),.05); F=smax(F,-ell(P,(0,1.2,-.6),(.55,.75,1.2)),.05)
    V,T=march(F,g); n=len(V); th=np.arctan2(V[:,1],V[:,0]); hm=-1.12+.10*np.cos(2*th)-.13*np.abs(np.sin(th*7)); C=np.where((V[:,0]+.04*lownoise(V,6,2)<0)[:,None],BLU,OCH); C[V[:,2]<hm+.13]=GLD*.95; b=sm(-.06,.06,V[:,1]-.55-.12*lownoise(V,5,3)); save('collar',V*UH,T,np.zeros((n,2)),np.zeros(n),C,b,GL=(V[:,2]<hm+.13).astype(f32))
def crown():
    """a real ring: band with stones, eight leaves, blue cap inside"""
    R=1.20; g=grid((-1.75,-1.75,-.42),(1.75,1.75,1.25),.0145); P=pts(g); x,y,z=P; r=np.sqrt(x*x+y*y); th=np.arctan2(x,-y); fl=.13*np.clip(z,0,1.3)**1.4; rr=r-(R+fl)
    N=8; a=(np.mod(th/(2*np.pi/N)+.5,1)-.5)*(2*np.pi/N)*R; big=np.floor(np.mod(th/(2*np.pi/N)+.5,N)).astype(int)%2==0; k=np.where(big,1.,.62)
    def disc(cx,cz,rad): return np.sqrt((np.abs(a)/k-cx)**2+((z-.20)/k-cz)**2)-rad
    leaf=np.minimum(np.maximum(np.abs(a)/k-.055,np.abs((z-.20)/k-.20)-.22),disc(0,.44,.165)); leaf=smin(leaf,disc(.20,.36,.115),.03); leaf=smin(leaf,disc(0,.70,.105),.04); leaf=smin(leaf,disc(.24,.12,.09),.05); leaf=smin(leaf,(z-.20)/k-.06,.06); leaf=np.maximum(leaf,-(z-.05))*k*.8
    sh=np.maximum(np.abs(rr)-.040-.03*np.exp(-(np.minimum(disc(0,.44,0),disc(.2,.36,0))/.07)**2),leaf); band=np.maximum(np.abs(rr)-.052,np.abs(z-.06)-.17); F=smin(sh,band,.02)
    for zz in(-.09,.21): F=smin(F,np.sqrt((rr-.03)**2+(z-zz)**2)-.036,.015)
    M=16; a2=(np.mod(th/(2*np.pi/M)+.5,1)-.5)*(2*np.pi/M)*R; st=np.sqrt((a2/1.25)**2+(z-.06)**2+((rr-.045)*1.4)**2)-.078; st2=np.sqrt(a**2+(z-.20-.44*k)**2+((rr-.05)*1.2)**2)-.062*k; J=np.minimum(st,st2)
    # small dents: hammered by hand
    F=F+.006*(scoops(th*R,z,.16,.16,3)-.3); F=np.minimum(F,J); capb=np.maximum(np.abs(np.sqrt((x/1.13)**2+(y/1.13)**2+((z+.25)/.72)**2)-1)*.7-.05,-(z+.28)); F2=np.minimum(F,capb)
    V,T=march(F2,g); it=lambda A:nd.map_coordinates(np.broadcast_to(A,F2.shape),[(V[:,i]-g[i][0])/.0145 for i in range(3)],order=1); f_,j_,c_=it(F),it(J),it(capb); C=np.tile(GLD,(len(V),1)); idx=np.floor(np.mod(np.arctan2(V[:,0],-V[:,1])/(2*np.pi/M)+.5,M)).astype(int); jw=j_<.004; C[jw]=np.array([(150,24,26),(26,80,128),(224,214,196),(26,80,128)],float)[idx[jw]%4]; cp=c_<f_-.002; C[cp]=BLU; save('crown',V*UH,T,np.zeros((len(V),2)),np.zeros(len(V)),C,np.zeros(len(V)),GL=(~jw&~cp).astype(f32),JW=jw.astype(f32))
if __name__=='__main__':
    a=sys.argv[1:]
    if not a or 'crown' in a: crown()
    if not a or 'collar' in a: collar()
    for f in FACES:
        if not a or f in a: head(f)
