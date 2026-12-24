"""s15, the cap he cuts off: the very pieces of the frame before the tear (castle, folds, the two men), cut along a plane through the folded paper, and the hole they leave. No GPU.
python scenes/s15/lid.py make   -> assets/cut/s15/lid.png, scenes/s15/lid.npz (the cut, in paper coordinates)"""
import sys,os; sys.path[:0]=['scenes/s15','.']
import numpy as np,cv2,skia,geo
from PIL import Image
N0=359; BOX=(860,60,480,480); W,H=1920,1080; ON=('vil_yellow','vil_green'); HID=('poet_rig','vil_redhood','vil_astronomer','vil_pointer')      # who is on the cap; who was hidden behind the castle and stays unseen
FILE='scenes/s15/lid.npz'
def world(t): return geo.ap(geo.body(geo.told(t)),geo.paper(t)).reshape(-1,3)
def raster(t,box,ss=2,s=None,lim=None):
    """nearest facet at every pixel: depth, facet number, weights. With s and lim the paper whose value s is above lim is left out"""
    CF=geo.camF(t); q=geo.pxc(world(t),CF); x0,y0,w,h=box; w*=ss; h*=ss; Z=np.full((h,w),1e9); I=np.full((h,w),-1,np.int32); B=np.zeros((h,w,3),np.float32); P=np.stack([(q[:,0]+960-x0)*ss-.5,(q[:,1]+540-y0)*ss-.5],-1)
    for k,tr in enumerate(geo.TR):
        a,b,c=P[tr]; z=q[tr,2]
        if z.min()<.3: continue
        u0,v0=np.floor(np.minimum(np.minimum(a,b),c)).astype(int); u1,v1=np.ceil(np.maximum(np.maximum(a,b),c)).astype(int); u0,v0=max(u0,0),max(v0,0); u1,v1=min(u1,w-1),min(v1,h-1)
        if u1<u0 or v1<v0: continue
        D=(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
        if abs(D)<1e-6: continue
        X,Y=np.meshgrid(np.arange(u0,u1+1),np.arange(v0,v1+1)); wb=((X-a[0])*(c[1]-a[1])-(Y-a[1])*(c[0]-a[0]))/D; wc=((b[0]-a[0])*(Y-a[1])-(b[1]-a[1])*(X-a[0]))/D; wa=1-wb-wc; e=-1e-3; m=(wa>=e)&(wb>=e)&(wc>=e)
        if not m.any(): continue
        iz=wa/z[0]+wb/z[1]+wc/z[2]; zz=1/np.maximum(iz,1e-9); w3=np.stack([wa/z[0],wb/z[1],wc/z[2]],-1)*zz[...,None]
        if s is not None: m&=(w3@s[tr])<=lim
        S=(slice(v0,v1+1),slice(u0,u1+1)); m&=zz<Z[S]; Z[S]=np.where(m,zz,Z[S]); I[S]=np.where(m,k,I[S]); B[S]=np.where(m[...,None],w3,B[S])
    return Z,I,B
def things(t,box,ss=2):
    """the cut-outs that stand on the land: name, depth, their mask in the box"""
    import ink; CF=geo.camF(t); x0,y0,w,h=box; out=[]
    for q,M,K in geo.place(geo.told(t),geo.tpeople(t),geo.paper(t),CF[0]):
        if M is None: continue
        p=q['tex']%K if 'path' in q else q['tex']; k=ink.tex(p,'path' in q); m,d=ink.quadm(M,q['w'],q['h'],q.get('crop',(0,0,1,1)),CF,(k[0].width(),k[0].height()))
        if m is None: continue
        o=geo.pxc(M[:3,3],CF); 
        if not(x0-90<o[0]+960<x0+w+90 and y0-90<o[1]+540<y0+h+200): continue
        s=skia.Surface(w*ss,h*ss); c=s.getCanvas(); c.clear(0); c.scale(ss,ss); c.translate(-x0,-y0); c.concat(m[0]); c.clipRect(skia.Rect(*m[1]),True); c.drawImage(k[0],0,0,ink.SO); out.append((q.get('name','castle' if 'castle' in q['tex'] else 'tree'),d-(.25 if 'path' in q else .1),s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3],q.get('side',1)))
    return out
def seen(t,box,ss=2):
    """who is in front at every pixel: facet number, or -10-k for thing k"""
    Z,I,B=raster(t,box,ss); T=things(t,box,ss); Z=Z.copy(); I=I.copy()
    for k,(n,d,a,sd) in enumerate(T): m=(a>127)&(d<Z); Z[m]=d; I[m]=-10-k
    return Z,I,B,T
L_,R_,F_=(238.,1018.),(1062.,1072.),(660.,1178.)      # three points of the cut on the look-sheet (3.2 px a pixel from 880,60): left end, right end, the front
def make():
    t=N0/24; box=BOX; ss=2; X=world(t); Z,I,B,T=seen(t,box,ss); Zr,Ir,Br=raster(t,box,ss); P=[]
    for gx,gy in (L_,R_,F_):
        u,v=gx/3.2+880-box[0],gy/3.2+60-box[1]; u,v=int(u*ss),int(v*ss)
        for dv in range(0,60):
            if Ir[v+dv,u]>=0: v+=dv; break
        P.append((Br[v,u][:,None]*X[geo.TR[Ir[v,u]]]).sum(0))
    n=np.cross(P[1]-P[0],P[2]-P[0]); n/=np.linalg.norm(n); n=n if n[2]>0 else -n; s=(X-P[0])@n; print('plane',P,n)
    land=np.where(Ir>=0,(Br*s[geo.TR[np.maximum(Ir,0)]]).sum(-1),-9.); vis=I>=0; lid=vis&(cv2.morphologyEx((land>0).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))>0)
    for k,q in enumerate(T):
        if q[0] in ON+('castle',) and q[3]>0: lid|=I==-10-k
    print([(q[0],round(q[1],1),int((I==-10-k).sum())) for k,q in enumerate(T)])
    c,l,st,_=cv2.connectedComponentsWithStats(lid.astype(np.uint8)); g=1+int(np.argmax(st[1:,4])); m=(l==g); m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5),np.uint8)); fl=np.zeros((m.shape[0]+2,m.shape[1]+2),np.uint8); inv=(1-m).copy(); cv2.floodFill(inv,fl,(0,0),2); m=((m>0)|((inv==1)&(land>-.4))).astype(np.uint8)
    a=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.); a=np.clip((a-.32)/.5,0,1); a=cv2.resize(a,(box[2],box[3]),interpolation=cv2.INTER_AREA); im=np.asarray(Image.open(f'out/frames3d/s15_ink/{N0:05d}.jpg').convert('RGB'))[box[1]:box[1]+box[3],box[0]:box[0]+box[2]]
    Image.fromarray(np.dstack([im,(a*255+.5).astype(np.uint8)])).save('assets/cut/s15/lid.png')
    # the visible cut: the lower border of the land on the cap (the men stand in front of it), in paper coordinates
    g_=(Ir>=0)&(cv2.morphologyEx((land>0).astype(np.uint8),cv2.MORPH_OPEN,np.ones((9,9),np.uint8))>0); c,l,st,_=cv2.connectedComponentsWithStats(g_.astype(np.uint8)); g_=l==1+int(np.argmax(st[1:,4])); pts=[]
    for u in range(g_.shape[1]):
        v=np.where(g_[:,u])[0]
        if len(v): pts.append((u,v.max()))
    pts=np.array(pts); tri=np.array([Ir[v,u] for u,v in pts]); ba=np.array([Br[v,u] for u,v in pts]); np.savez(FILE,free=np.array([I[v,u]>=0 for u,v in pts]),s=s,pts=pts/ss+np.array(box[:2])-[960,540],tri=tri,ba=ba,box=np.array(box)); print('cut',pts[0]/ss+box[:2],pts[-1]/ss+box[:2],len(pts),'s max',s.max(),'points above',(s>0).sum())
_D={}
def data():
    if not _D: _D.update({k:v for k,v in np.load(FILE).items()})
    return _D
def lim(t): D=data(); return float(geo.ss(t,16.3,17.1))*(D['s'].max()+.01)      # the folds close over the hole
N1,N2=360,412
def gone_tris(t): s=data()['s']; return (s[geo.TR]>lim(t)).all(1)
def base(im,n):
    """the 3D frame without the cap: the hole in the paper with its true inside, the sky and the stone behind it"""
    import ink,act; t=n/24; D=data(); s=D['s']; lm=lim(t); cx,cy=act.cut(t)[:2]; x0=int(min(max(cx+960-330,0),W-660)); y0=int(max(cy+540-330,0)); box=(x0,y0,660,470); ro=np.random.default_rng(n); CF=geo.camF(t); X=world(t); cam=geo.viewc(CF)[0]
    S=(slice(y0,y0+470),slice(x0,x0+660)); a=cv2.resize(im[S],(1320,940),interpolation=cv2.INTER_CUBIC); Zr,Ir,Br=raster(t,box,2); Z2,I2,B2=raster(t,box,2,s,lm); val=np.where(Ir>=0,(Br*s[geo.TR[np.maximum(Ir,0)]]).sum(-1),-9.); hole=(Ir>=0)&(val>lm); T=things(t,box,2); Q=hole.copy(); allm=np.zeros_like(hole)
    for nm,d,m,sd in T:
        v=(m>60)&(d<Zr+.6)
        if sd>0 and nm in ON+HID+("castle",): Q|=cv2.dilate(v.astype(np.uint8),np.ones((17,17),np.uint8))>0
        allm|=cv2.dilate(v.astype(np.uint8),np.ones((17,17),np.uint8))>0
    front=(Ir>=0)&~hole; keep=np.zeros_like(hole)
    for nm,d,m,sd in T:      # who stands in front of the hole stays
        if not(sd>0 and nm in ON+HID+('castle',)): keep|=(m>127)&(d<Zr)&(d<Z2)
    Q&=~keep; hd=cv2.dilate(hole.astype(np.uint8),np.ones((5,5),np.uint8))>0; Q|=hd&~keep; land=I2>=0
    ship=np.zeros_like(hole); faces=[]
    for k in range(len(geo.FLEET)):
        P=ink.ship(k,t); q=geo.pxc(P,CF)
        if q[:,2].min()<1: continue
        for tri in geo.SHIPF:
            A,B,C_=(P[v] for v in tri); nn=np.cross(B-A,C_-A); nn=nn if nn@(A-P.mean(0))>0 else -nn
            if nn@(A-cam)>=0: continue
            m=np.zeros(hole.shape,np.uint8); cv2.fillConvexPoly(m,np.round((q[list(tri),:2]+[960-x0,540-y0])*2).astype(np.int32),1)
            if m.any(): ship|=m>0; (m>0)[Q].any() and faces.append(m>0)
    def spread(src,sg):
        w=src.astype(np.float32)
        if w.sum()<30: return None
        num=cv2.GaussianBlur(a*w[...,None],(0,0),sg); den=cv2.GaussianBlur(w,(0,0),sg)[...,None]; mu=(a*w[...,None]).sum((0,1))/w.sum(); return np.where(den>1e-4,(num+1e-4*mu)/(den+1e-4),mu)
    no=cv2.GaussianBlur(ro.normal(0,1,hole.shape).astype(np.float32),(0,0),1.6); no/=no.std(); er=lambda m,k:cv2.erode(m.astype(np.uint8),np.ones((k,k),np.uint8))>0
    out=spread(~cv2.dilate(((Ir>=0)|allm|ship).astype(np.uint8),np.ones((13,13),np.uint8)).astype(bool),50); out=a.copy() if out is None else out+no[...,None]*.012*float(np.clip(a.mean(),.05,.5))
    for m in faces:
        f=spread(er(m,13)&~(Ir>=0)&~allm,36); f=f if f is not None else np.float32([.42,.43,.43]); out=np.where(m[...,None],f+no[...,None]*.02,out)
    tele=cv2.inpaint((a*255).clip(0,255).astype(np.uint8),(Q&land).astype(np.uint8),6,cv2.INPAINT_TELEA)/255.
    tr=geo.TR; N=np.cross(X[tr[:,1]]-X[tr[:,0]],X[tr[:,2]]-X[tr[:,0]]); N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; F0=geo.FV[0].reshape(-1,3); s0=np.sign(np.cross(F0[tr[:,1]]-F0[tr[:,0]],F0[tr[:,2]]-F0[tr[:,0]])[:,2]); face=((cam-X[tr[:,0]])*N).sum(1)*s0>0
    ii=np.maximum(I2,0); W3=(B2[...,None]*X[tr[ii]]).sum(2); C=(D['ba'][...,None]*X[tr[D['tri']]]).sum(1).mean(0); dd=np.linalg.norm(W3-C,axis=-1); lam=np.abs(N@np.array([.35,-.55,.75]))[ii]; br=np.float32([.42,.295,.185])*((.30+.85*lam**1.5)*np.exp(-np.maximum(dd-2.,0)/6.))[...,None]*(1+no[...,None]*.05)
    v2=np.where(land,(B2*s[tr[ii]]).sum(-1),-9.); inside=land&~face[ii]; fil=np.where(inside[...,None],br,np.where(land[...,None],tele*.33*np.float32([1.06,1.,.90]),out)).astype(np.float32)
    # painted folds that were hidden behind the cap: dark, they lie in its shadow
    al=cv2.GaussianBlur(Q.astype(np.float32),(0,0),1.2)[...,None]; al=np.where(hd[...,None]&~keep[...,None],1.,al); r=a*(1-al)+fil*al
    k=float(1-geo.ss(t,16.9,17.1)); near_=land&(np.abs(v2-lm)<.6)&~keep&cv2.dilate(hole.astype(np.uint8),np.ones((25,25),np.uint8)).astype(bool)
    e=np.clip(1-np.abs(lm-.03-v2)/.05,0,1)*near_; g=np.clip(1-np.abs(lm-.13-v2)/.06,0,1)*near_*face[ii]*(cv2.erode((~Q).astype(np.uint8),np.ones((3,3),np.uint8))>0); g=cv2.GaussianBlur(g.astype(np.float32),(0,0),.8); gl=np.float32([.80,.57,.20])*(.75+.35*np.clip(cv2.GaussianBlur(no,(0,0),3)*2.2,-1,1.3))[...,None]
    r=r*(1-(g*k)[...,None])+gl*(g*k)[...,None]; r=r*(1-(e*k*.9)[...,None])+np.float32([.74,.62,.43])*(np.where(Q,.60,1.)*e*k*.9)[...,None]+0.; ch=np.maximum(Q|hd,(e*k>.02)|(g*k>.02)); ch=cv2.dilate(ch.astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32); A=cv2.resize(cv2.GaussianBlur(ch,(0,0),.8),(660,470),interpolation=cv2.INTER_AREA)[...,None]; r=cv2.resize(r.clip(0,1).astype(np.float32),(660,470),interpolation=cv2.INTER_AREA); im=im.copy(); im[S]=im[S]*(1-A)+r*A; return im
if __name__=='__main__':
    make(); _D.clear(); a=Image.open('assets/cut/s15/lid.png'); Z=Image.new('RGB',(a.width*2,a.height*4),'#b06090'); b=a.resize((a.width*2,a.height*2),3); Z.paste(b,(0,0),b)
    from PIL import ImageDraw
    f=Image.open(f'out/frames3d/s15_ink/{N0:05d}.jpg').convert('RGB').crop((BOX[0],BOX[1],BOX[0]+BOX[2],BOX[1]+BOX[3])).resize(b.size,3); D=np.load(FILE); d=ImageDraw.Draw(f); d.line([tuple(((p+[960,540]-D['box'][:2])*2).tolist()) for p in D['pts']],fill=(255,220,0),width=3); Z.paste(f,(0,b.height)); Z.save(sys.argv[1])
