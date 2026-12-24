"""round 4: the fox in one piece with a neck that bends, drawn grass over the meadow, fringe before the feet, bark lines on the stump, no cut-off ivy.   python scenes/s03/bake_r4.py [fox grass stump ivy lamp]"""
import sys,cv2,math,numpy as np,skia
from PIL import Image
sys.path.insert(0,'scenes/s03'); Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4)
import bake_fox as BF
from bake_fox import G,ss,poly,put,OUT
SC=sys.argv[-1] if sys.argv[-1].endswith('/') else None
ld=lambda n:np.asarray(Image.open(OUT+n+'.png').convert('RGBA')).astype(np.float32)/255
POSES=[('open',-4),('open',2),('wide',-16),('wide',-14),('wide',-11),('wide',-10),('wide',10),('shut',24),('shut',34)]
WALK=[('open',-4),('open',2),('wide',-11),('wide',10)]
def noise(sh,s,seed): n=G(np.random.default_rng(seed).normal(size=sh).astype(np.float32),s); return n/n.std()
def handmade(e,ex,ey,R,seed=2):
    """an eye drawn by a pen, not by a compass: the line wobbles, the paint is thin and streaky"""
    H,W=e.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); w=np.exp(-(((X-ex)/(R*1.5))**2+((Y-ey)/(R*1.5))**2)**3); dx,dy=noise((H,W),17,seed)*4.2*w,noise((H,W),17,seed+1)*4.2*w; o=cv2.remap(e,X+dx,Y+dy,cv2.INTER_LINEAR)
    g=np.random.default_rng(seed+2).normal(size=(H,W)).astype(np.float32); g=cv2.GaussianBlur(g,(0,0),sigmaX=1.2,sigmaY=5); g/=g.std(); return np.clip(o*(1+.085*g*w)[...,None],0,1)
LEGS=[([(560,600),(702,630),(694,700),(640,764),(630,1000),(470,1000),(470,740)],(640,640),-30),([(700,640),(812,606),(900,742),(970,762),(970,870),(712,870)],(757,640),24),([(890,650),(975,580),(1044,606),(1031,662),(1100,790),(1190,800),(1190,900),(1075,872),(985,777),(925,714),(890,692)],(1000,625),-17),([(1026,680),(1044,622),(1118,598),(1460,715),(1460,815),(1390,815),(1080,712)],(1080,645),34)]
def remap5(S,mx,my):
    mx,my=mx.astype(np.float32),my.astype(np.float32); return np.dstack([cv2.remap(np.ascontiguousarray(S[...,:4]),mx,my,cv2.INTER_CUBIC),cv2.remap(np.ascontiguousarray(S[...,4]),mx,my,cv2.INTER_LINEAR)])
def stride(S):
    '''the other half of the step: every leg bends at the hip, so the fox pads instead of hopping'''
    H,W=S.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); B=S.copy(); L=[]
    for pl,(cx,cy),an in LEGS:
        m=poly((H,W),pl); low=ss(cy-6,cy+14,Y); lay=S*m[...,None]; B=B*(1-(m*low)[...,None]); qx,qy=X-cx,Y-cy; w=ss(22,125,np.hypot(qx,qy))*math.radians(an); c,s=np.cos(w),np.sin(w); px,py=cx+c*qx+s*qy,cy-s*qx+c*qy
        L.append(remap5(lay,px,py))
    o=np.zeros_like(S)
    for l in L+[B]: a=np.clip(l[...,3:4],0,1); o=l+o*(1-a)
    return o
def fox():
    keep={}; BF.put=lambda n,c,a: keep.__setitem__(n,(np.clip(c,0,1).astype(np.float32),np.clip(a,0,1).astype(np.float32)))
    BF.fox(); body,bm=keep['p_fox_body']; bg=keep['p_fox_body_g'][0]; H,W=bm.shape; PW,PT=1900,70
    # the bite the ribbon left in the neck
    nt=poly((H,W),[(1222,509),(1240,513),(1262,515),(1284,512),(1304,508),(1304,524),(1284,540),(1236,536)]); inp=cv2.inpaint((body*255).astype(np.uint8),((nt>.02)&(bm<1)|(nt>.02)&(body.sum(2)<.75)).astype(np.uint8),7,cv2.INPAINT_TELEA).astype(np.float32)/255; body=body*(1-nt[...,None])+inp*nt[...,None]; e=G(poly((H,W),[(1226,508),(1240,512),(1262,514),(1284,511),(1302,506),(1302,511),(1284,516),(1262,520),(1240,518),(1226,514)]),.8)[...,None]; body=body*(1-.8*e)+np.array([.10,.045,.04],np.float32)*.8*e; bm=np.maximum(bm,nt)*(1-G(poly((H,W),[(1454,415),(1490,415),(1490,452),(1462,450)]),3))
    def canvas(c,a,g=None):
        C,A=np.zeros((H+PT,PW,3),np.float32),np.zeros((H+PT,PW),np.float32); C[PT:,:W]=c*a[...,None]; A[PT:,:W]=a; return C,A
    Bc,Ba=canvas(body,bm); Bg,_=canvas(bg,bm); Y,X=np.mgrid[0:H+PT,0:PW].astype(np.float32); jy=432+PT
    for kind in('open','wide','shut'):
        hc,ha=keep['p_fox_'+kind]; hg=keep['p_fox_head_g'][0]
        if kind!='shut':
            pale=(hc.min(2)>.62)[...,None]; hc=np.where(pale,hc*np.array([.90,.84,.74],np.float32),hc); hc=handmade(hc,1304-1130,268-40,50)
        hc,ha,hg=hc[:,::-1],ha[:,::-1],hg[:,::-1]; ox=2*1440-1500-11; oy=40+PT       # the head turned round about the neck
        Hc,Ha,Hg=np.zeros_like(Bc),np.zeros_like(Ba),np.zeros_like(Bg); Hc[oy:oy+470,ox:ox+370]=hc*ha[...,None]; Ha[oy:oy+470,ox:ox+370]=ha; Hg[oy:oy+470,ox:ox+370]=hg*ha[...,None]
        cut=1-ss(jy+4,jy+26,Y)*(X<1500); Hc,Ha,Hg=Hc*cut[...,None],Ha*cut,Hg*cut[...,None]; U=Hc+Bc*(1-Ha[...,None]); Ua=Ha+Ba*(1-Ha); Ug=Hg+Bg*(1-Ha[...,None]); S=np.dstack([U,Ua,Ug[...,0]]).astype(np.float32); cx,cy=1432.,462.+PT; SW=stride(S)
        for k,an in POSES:
            if k!=kind: continue
            th=math.radians(an); px,py=X.copy(),Y.copy()
            for _ in range(14):
                w=ss(-95,55,(px-cx)*.5-(py-cy)*.87)*th; c,s=np.cos(w),np.sin(w); qx,qy=X-cx,Y-cy; px,py=cx+c*qx+s*qy,cy-s*qx+c*qy
            for suf,SS in((('',S),('_w',SW)) if (kind,an) in WALK else (('',S),)): o=remap5(SS,px,py); a=np.clip(o[...,3],0,1); n=f'p_fox_{kind}_{an}'.replace('-','m')+suf; put(n,o[...,:3]/(a[...,None]+1e-3),a); put(n+'_g',np.repeat((o[...,4]/(a+1e-3))[...,None],3,2),a)
def ribbon(c,x,y,L,an,w,bend,col):
    """one blade: starts wide, ends in a point"""
    a=math.radians(an); nx,ny=math.cos(a),math.sin(a); tx,ty=math.sin(a),-math.cos(a); mx,my=x+tx*L*.55+nx*bend*.35,y+ty*L*.55+ny*bend*.35; ex,ey=x+tx*L+nx*bend,y+ty*L+ny*bend+abs(bend)*.25; P=skia.Path(); P.moveTo(x-nx*w/2,y-ny*w/2); P.quadTo(mx-nx*w*.42,my-ny*w*.42,ex,ey); P.quadTo(mx+nx*w*.42,my+ny*w*.42,x+nx*w/2,y+ny*w/2); P.close(); c.drawPath(P,skia.Paint(Color4f=skia.Color4f(*col),AntiAlias=True))
def surf(W,H): a=np.zeros((H,W,4),np.uint8); s=skia.Surface(a,colorType=skia.kRGBA_8888_ColorType); return a,s,s.getCanvas()
def out(n,a): f=a.astype(np.float32); al=f[...,3:]; f[...,:3]=np.where(al>0,f[...,:3]*255/np.maximum(al,1),0); Image.fromarray(f.clip(0,255).astype(np.uint8)).save(OUT+n+'.png',compress_level=3); print(n,a.shape)
def grass():
    """tufts of drawn grass that lie exactly on g_slope; short and dense on the hill, long near us, hardly any on the path"""
    b=ld('g_slope'); g=ld('g_slope_g')[...,0]; h0,w0=b.shape[:2]; K=1.55; W,H=int(w0*K),int(h0*K*.60); L=(b[...,:3]@np.array([.3,.59,.11],np.float32)); Ls=G(L,10); Cs=G(b[...,:3],5); gs=G(g,6); al=G(b[...,3],3); r=np.random.default_rng(11); f=ss(-.9,1.0,noise((h0,w0),55,4))
    rows=np.linspace(0,1,w0); A,S,c=surf(W,H); A2,S2,c2=surf(W,H); T=[]
    for i in range(26000):
        x,y=r.uniform(0,w0-1),(r.uniform(.02,.60)**.92)*h0; yi,xi=min(h0-1,int(y)),int(x)
        if al[yi,xi]<.98 or r.uniform()>.06+.94*f[yi,xi]**1.5: continue
        path=ss(.27,.34,Ls[yi,xi])
        if r.uniform()<path*.93: continue
        T.append((y,x,yi,xi,path))
    T.sort(); print(len(T),'tufts',np.percentile(Ls,[10,50,90]))
    for y,x,yi,xi,path in T:
        v=y/h0; ln=float(np.interp(v,[.03,.15,.30,.45,.60],[9,14,21,31,42]))*(.6+.7*r.uniform()); n=int(r.integers(3,7)); base=Cs[yi,xi]; lit=float(gs[yi,xi]); lean=r.normal()*8
        for j in range(n):
            u=(j-(n-1)/2)/max(1,n/2); bx,by=x*K+u*ln*.30+r.normal()*1.6,y*K+r.normal()*1.5; dark=r.uniform()<.50; an=lean+u*15+r.normal()*7; l=ln*(1-.25*abs(u))*(.8+.4*r.uniform()); w=float(np.interp(ln,[8,50],[1.15,2.1])); bd=u*l*.2+r.normal()*l*.10
            co=base*(.40+.15*r.uniform()) if dark else base*np.array([1.12,1.08,.92])*(1.05+.55*r.uniform()**1.5); a_=.62 if dark else .66; col=(*[float(q) for q in np.clip(co,0,1)],a_); e=0. if dark else float(np.clip(lit*(.85+.5*r.uniform()),0,1)); ribbon(c,bx,by,l,an,w,bd,col); ribbon(c2,bx,by,l,an,w,bd,(e,e,e,a_))
    del S,S2; out('g_blades',A); out('g_blades_g',A2)
    # a few tufts that stand before his feet, loose, at different depths, thinning out to both sides
    W,H=900,150; A,S,c=surf(W,H); A2,S2,c2=surf(W,H); r=np.random.default_rng(8); xs=np.concatenate([r.normal(330,55,9),r.normal(560,60,11),r.normal(450,95,10)]).clip(150,760); ys=np.sort(r.uniform(0,1,len(xs)))
    for x,v in zip(xs,ys):
        ln=(24+20*r.uniform())*(.85+.35*v); n=int(r.integers(6,11)); lean=r.normal()*7
        for j in range(n):
            u=(j-(n-1)/2)/max(1,n/2); dark=r.uniform()<.5; l=ln*(1-.3*abs(u))*(.75+.5*r.uniform()); bx=x+u*ln*.4+r.normal()*1.5; by=90+54*v+r.normal()*1.5; an=lean+u*24+r.normal()*8; bd=u*l*.35+r.normal()*l*.14; co=np.array([.055,.12,.10]) if dark else np.array([.24,.34,.25])*(.75+.5*r.uniform()); a_=.72; e=.04 if dark else .45+.4*r.uniform()
            ribbon(c,bx,by,l,an,2.6,bd,(*[float(q) for q in co],a_)); ribbon(c2,bx,by,l,an,2.6,bd,(e,e,e,a_))
    del S,S2; out('g_fringe',A); out('g_fringe_g',A2)
def lic(L,seed,n=9,s=7.):
    """fine lines that follow the forms of the picture"""
    gx,gy=cv2.Sobel(G(L,1.5),cv2.CV_32F,1,0),cv2.Sobel(G(L,1.5),cv2.CV_32F,0,1); xx,yy,xy=G(gx*gx,s*2.5),G(gy*gy,s*2.5),G(gx*gy,s*2.5); th=.5*np.arctan2(2*xy,xx-yy)+np.pi/2; c2,s2=np.cos(th),np.sin(th); H,W=L.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32); N=np.random.default_rng(seed).normal(size=(H,W)).astype(np.float32); N=G(N,.7); o=N.copy()
    for sg in(1,-1):
        px,py=X.copy(),Y.copy(); vx,vy=c2*sg,s2*sg
        for i in range(n):
            ux,uy=cv2.remap(c2,px,py,1,borderMode=cv2.BORDER_REPLICATE),cv2.remap(s2,px,py,1,borderMode=cv2.BORDER_REPLICATE); f=np.where(ux*vx+uy*vy<0,-1,1); vx,vy=ux*f,uy*f; q=np.sqrt(vx*vx+vy*vy)+1e-6; px=(px+vx/q).astype(np.float32); py=(py+vy/q).astype(np.float32); o+=cv2.remap(N,px,py,1,borderMode=cv2.BORDER_REPLICATE)
    return o/o.std()
def stump():
    """the stump is a small detail of the Antwerp panel and was soft: drawn over with bark lines at the size of the other brush marks"""
    for n in('p_stump','p_stump_g'):
        a=ld(n); K=1.9; a=cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_LANCZOS4); c,m=np.clip(a[...,:3],0,1),np.clip(a[...,3],0,1); L=c@np.array([.3,.59,.11],np.float32)
        if n=='p_stump': li=lic(L,3); keep=li
        else: li=keep
        d=L-G(L,5); c=np.clip(c+1.1*d[...,None],0,1); ln=np.clip(1+.12*li,.6,1.4); c=c*ln[...,None]
        if n=='p_stump': Lm=c@np.array([.3,.59,.11],np.float32); k=np.interp(Lm,[0,.45,1.],[1,.92,.62]).astype(np.float32); c=c*k[...,None]*np.array([.93,1.,.93],np.float32)
        put('p_stump2'+n[7:],c,m)
def ivy():
    """a clump of ivy on t_left ended in a straight cut at the edge of David's panel: painted out into bark"""
    for n in('t_left','t_left_l','t_left_r'):
        a=ld(n); H,W=a.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(np.float32); w=ss(196,216,X+noise((H,W),6,3)*5)*ss(1040,1075,Y)*(1-ss(1290,1330,Y)); sc=np.roll(a[...,:3],0,0); src=a[760:1060,196:W,:3]; src=np.concatenate([src,src[::-1]],0)[:300]; pat=a[...,:3].copy(); pat[1035:1335,196:W]=src; o=a.copy(); o[...,:3]=a[...,:3]*(1-w[...,None])+pat*w[...,None]; put('t_left2'+n[6:],o[...,:3],a[...,3])
def lamp():
    '''the leaves of the lantern berries, brought to the light and brush of David's leaves: pale edges, dark hearts'''
    a=ld('p_lamp'); g=ld('p_lamp_g'); c,m=a[...,:3],a[...,3]; red=ss(.10,.24,G(c[...,0]-c[...,1],1.2))[...,None]; L=c@np.array([.3,.59,.11],np.float32); n=ss(-1.6,1.8,(L-G(L,26))/.045+lic(L,5)*.55); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); lf=.16+.62*n; lf*=(.35+.65*ss(.5,3.2,d)); leaf=np.stack([lf*.72,lf*.86,lf*.58],-1)*.80; put('p_lamp2',leaf*(1-red)+c*red,m); q=np.repeat((lf*1.05)[...,None],3,2); put('p_lamp2_g',q*(1-red)+g[...,:3]*red,m)
if __name__=='__main__':
    for k in([q for q in sys.argv[1:] if q in('fox','grass','stump','ivy','lamp')] or['fox','grass','stump','ivy','lamp']): globals()[k]()
