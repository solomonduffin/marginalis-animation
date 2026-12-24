"""s15, the inker: goes over the finished 3D frames with the pen, no GPU, no new 3D. python scenes/s15/ink.py OUTDIR f0 f1 [step [offset]]
The place of everything is known exactly (geo.py), so: engraved lines on the plain in true perspective, ink contour and hatching on the hanging stones and the far rocks, the people in their own colours with half the pale rim, no black slots in the castle."""
import sys,os,math; sys.path[:0]=['scenes/s15','.']
import numpy as np,cv2,skia,geo,lid
from PIL import Image
cv2.setNumThreads(3); TAKE=15.; W,H=1920,1080; SRC='out/frames3d/s15_r1/%05d.png'; CL=skia.BlendMode.kDstOut; ro=np.random.default_rng(7)
SO=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear); INK=np.array([.13,.12,.13],np.float32); SUN=np.array([.811,.507,-.292])
sk=lambda a:skia.Image.fromarray(np.ascontiguousarray(a),skia.kRGBA_8888_ColorType,skia.kUnpremul_AlphaType).withDefaultMipmaps()
TX={}
def tex(p,walk):
    """three pictures of a cut-out: itself, its mask (green: a person, blue: the pale rim), its ink (rocks)"""
    if p in TX: return TX[p]
    a=np.asarray(Image.open(p).convert('RGBA')).copy(); al=a[...,3]; h=a.shape[0]; rgb=a[...,:3].astype(np.float32)/255; lu=rgb.mean(-1); st=rgb.max(-1)-rgb.min(-1)
    d=cv2.distanceTransform((al>127).astype(np.uint8),cv2.DIST_L2,5); r=11 if walk else max(5,h*.011); rim=np.clip((r-d)/3,0,1)*np.clip((lu-.48)/.12,0,1)*np.clip((.42-st)/.1,0,1)*(1. if walk else .6); m=np.zeros_like(a); m[...,1]=255 if walk else 0; m[...,2]=(rim*255).astype(np.uint8); m[...,3]=al; k=np.zeros_like(a)
    if 'rock' in p:      # contour, and hatching that grows with the dark of the painting
        g=cv2.GaussianBlur(lu,(0,0),9); g=(g-g[al>127].min())/(np.ptp(g[al>127])+1e-6); y,x=np.mgrid[:h,:a.shape[1]].astype(np.float32); wv=7*np.sin(x*.021+y*.013)+4*np.sin(y*.05); f=np.abs(((x*.35+y+wv)/15)%1-.5)*2; dk=np.clip((.62-g)/.5,0,1); ln=np.clip((f-(1-dk*.62))/.18,0,1)*(dk>.02); f2=np.abs(((x*.9-y*.5+wv)/17)%1-.5)*2; d2=np.clip((.36-g)/.3,0,1); ln=np.maximum(ln,np.clip((f2-(1-d2*.55))/.18,0,1)*(d2>.02))
        e=np.clip((9-d)/3,0,1)*(y<h*.94); fo=cv2.Canny((cv2.GaussianBlur(lu,(0,0),4)*255).astype(np.uint8),14,34); fo=cv2.GaussianBlur(cv2.dilate(fo,np.ones((3,3),np.uint8)).astype(np.float32)/255,(0,0),1.2); v=np.maximum(np.maximum(e*.95,ln*.62),fo*.6)*(al/255.); k[...,:3]=(INK*255).astype(np.uint8); k[...,3]=(v*255).astype(np.uint8)
    TX[p]=(sk(a),sk(m),sk(k)); return TX[p]
def noise(x,y):
    """value noise, 0 to 1, fixed to the world"""
    i,j=np.floor(x),np.floor(y); u,v=x-i,y-j; u=u*u*(3-2*u); v=v*v*(3-2*v); i=i.astype(np.int64)&1023; j=j.astype(np.int64)&1023; g=lambda a,b:TAB[(PM[a&1023]+b)&1023]
    return ((g(i,j)*(1-u)+g(i+1,j)*u)*(1-v)+(g(i,j+1)*(1-u)+g(i+1,j+1)*u)*v)
TAB=ro.random(1024).astype(np.float32); PM=ro.permutation(1024)
PEB=np.stack([ro.uniform(-60,70,520),ro.uniform(-46,60,520)],-1); PES=.05+.20*ro.random(520)**3
def quadm(M,w,h,crop,CF,size):
    """matrix that lays a picture on its card"""
    P=np.array([(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)])@M[:3,:3].T+M[:3,3]; q=geo.pxc(P,CF)
    if q[:,2].min()<.3: return None,None
    u0,v0,u1,v1=crop; a,b=size; s=[(u0*a,(1-v0)*b),(u1*a,(1-v0)*b),(u1*a,(1-v1)*b),(u0*a,(1-v1)*b)]; m=skia.Matrix()
    if not m.setPolyToPoly([skia.Point(*map(float,x)) for x in s],[skia.Point(float(x+960),float(y+540)) for x,y in q[:,:2]]): return None,None
    X_=[x[0] for x in s]; Y_=[x[1] for x in s]; return (m,(min(X_),min(Y_),max(X_),max(Y_))),float(q[:,2].mean())      # only its own strip of the picture
yl_=lambda tb:geo.line_y(tb) if tb<geo.LN[1] else -1e5
def clip(T,yl,ax=1):
    """the part of the flat sheet which the light has already passed"""
    for t in T:
        o=[]
        for a,b in zip(t,np.roll(t,-1,0)):
            if a[ax]>=yl: o.append(a)
            if (a[ax]>=yl)!=(b[ax]>=yl): o.append(a+(b-a)*(yl-a[ax])/(b[ax]-a[ax]))
        if len(o)>2: yield np.array(o)
def ship(k,t):
    t=min(t,8.) if t>=100 else t
    (x,y,z),s,(rx,_,rz)=geo.ship(k,t); c,s_=math.cos(rx),math.sin(rx); Rx=np.array([[1,0,0],[0,c,-s_],[0,s_,c]]); c,s_=math.cos(rz),math.sin(rz); Rz=np.array([[c,-s_,0],[s_,c,0],[0,0,1]]); return geo.SHIPV*s@(Rz@Rx).T+np.array([x,y,z])
def frame(n):
    t=n/24; CF=geo.camF(t); tb=geo.told(t); sh=geo.shot(t); V=geo.paper(t); im=cv2.imread(SRC%n)[...,2::-1]
    if im.shape[:2]!=(H,W): im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    im=im.astype(np.float32)/255; cutoff=lid.N1<=n<=lid.N2; im=lid.base(im,n) if cutoff else im; night=float(geo.ss(tb,15.8,18.9)); dusk=float(geo.ss(tb,15.2,18.9))
    if night>.97: return im
    c,r,u,f,F=geo.viewc(CF); hy=540+float(F*f[2]/math.hypot(f[0],f[1])); L=[]      # (depth, kind, data)
    for x,y,h,hz_,fl,p in ((-62,150,31,620,0,'p_rock_pale'),(-24,900,74,900,0,'p_rock_blue'),(150,330,19,520,1,'p_rock_pale')):
        p='assets/cut/s15/'+p+'.png'; a=-math.atan2(x-geo.CAM0[0],y-geo.CAM0[1]); M=np.eye(4); M[:3,0]=(math.cos(a),math.sin(a),0); M[:3,1]=(-math.sin(a),math.cos(a),0); M[:3,3]=(x,y,-.3); k=tex(p,0); m,d=quadm(M,h*geo.asp(p),h,(1,0,0,1) if fl else (0,0,1,1),CF,(k[0].width(),k[0].height()))
        if m is not None: L.append((d,'rock',(m,k,.80*math.exp(-d/1500))))
    for k in range(len(geo.FLEET)):
        if sh in 'BN' and k in (2,5,7,8,9): continue
        P=ship(k,t); q=geo.pxc(P,CF)
        if q[:,2].min()>1: L.append((float(q[:,2].mean()),'ship',(k,P,q)))
    slots=[]; gone=[]
    if tb>=geo.LN[0]:
        X=geo.ap(geo.body(tb),V.reshape(-1,3)); lo=X[geo.TR][...,2].min(1)<-.012; q=geo.pxc(X,CF)[geo.TR]; q=q[~(lo|lid.gone_tris(t)) if cutoff else ~lo] if yl_(tb)<-1e4 else q; q=q[q[...,2].min(1)>.3]; yl=geo.line_y(tb) if tb<geo.LN[1] else -1e5; L+=[(float(z),'tri',p) for z,p in zip(q[...,2].mean(1),q[...,:2])] if yl<-1e4 else [(float(p[:,2].mean()),'tri',p[:,:2]) for p in (geo.pxc(k,CF) for k in clip(X[geo.TR],yl))]; old=None
        if yl<-1e4 and lo.any(): L+=[(float(p[:,2].mean()),'tri',p[:,:2]) for p in (geo.pxc(k,CF) for k in clip(X[geo.TR][lo],-.012,2)) if p[:,2].min()>.3]      # what is under the ground is not seen
        k_=geo.kN(t)
        if geo.KE<=k_<=geo.KR1:      # version 4: the land has run out from his arc as far as this; beyond it still the engraved plain
            L=[e for e in L if e[1]!='tri']; r_=geo.ringN(k_); g_=.24; xs=np.arange(geo.X0.min(),geo.X0.max(),g_); ys=np.arange(geo.Y0.min(),geo.Y0.max(),g_); xs,ys=[a_.ravel() for a_ in np.meshgrid(xs,ys)]; ok=np.hypot(xs+g_/2-geo.ARC[0],ys+g_/2-geo.ARC[1])<r_; xs,ys=xs[ok],ys[ok]
            if len(xs): Q=np.stack([np.stack([xs+dx*g_*1.04,ys+dy*g_*1.04,0*xs],-1) for dx,dy in ((0,0),(1,0),(1,1),(0,1))],1); Q=geo.pxc(Q,CF); Q=Q[Q[...,2].min(1)>.3]; L+=[(float(z),'tri',q_) for z,q_ in zip(Q[...,2].mean(1),Q[...,:2])]
        if yl<-1e4 and not geo.KE<=k_<=geo.KR1:      # the cut edge of the sheet has a thickness
            Mb=geo.body(tb); th=.003+.047*float(geo.ss(tb,7.,8.)); Lo=geo.ap(Mb,V-geo.frames_(V)[2]*th*1.35); Up=X.reshape(V.shape)
            for sl in ((0,slice(None)),(-1,slice(None)),(slice(None),0),(slice(None),-1)):
                a_,b_=geo.pxc(Up[sl],CF),geo.pxc(Lo[sl],CF)
                for i in range(len(a_)-1):
                    k=np.array([a_[i],a_[i+1],b_[i+1],b_[i]])
                    if k[:,2].min()>.3 and min(Up[sl][i][2],Up[sl][i+1][2],Lo[sl][i][2],Lo[sl][i+1][2])>-.03: L.append((float(k[:,2].mean()),'tri',k[:,:2]))
        for w,M,K in geo.place(tb,geo.tpeople(t),V,CF[0]):
            if M is None: old=None; continue
            walk='path' in w; mar=w.get('name')=='marotte'
            if mar and sh!='C': continue
            p=w['tex']%K if walk else w['tex']; k=tex(p,walk); m,d=quadm(M,w['w'],w['h'],w.get('crop',(0,0,1,1)),CF,(k[0].width(),k[0].height()))
            if m is None: old=None; continue
            if cutoff and ('castle' in p or w.get('name') in lid.ON+lid.HID and w.get('side',1)>0): continue      # they are on the cap (lid.py)
            if 100>t>=(15.37 if cutoff else TAKE) and (mar or 'castle' in p): gone.append((m,k,9 if mar else 19)); continue
            L.append((d-(.25 if walk else .1),'walk' if walk else 'pop',(m,k)))
            if 'castle' in p:
                e=geo.pxc(np.array([(-w['w']/2,0,0),(-w['w']/2,0,w['h']),(w['w']/2,0,0),(w['w']/2,0,w['h'])])@M[:3,:3].T+M[:3,3],CF)[:,:2]+[960,540]
                if old is not None: slots.append(np.array([old[2],old[3],e[1],e[0]]))
                old=e
    L.sort(key=lambda a:-a[0]); mk,ik,pk=(skia.Surface(W,H) for _ in range(3)); cs=[s.getCanvas() for s in (mk,ik,pk)]
    for q in cs: q.clear(0)
    cs[0].clear(0xff000000); cs[0].drawRect(skia.Rect(0,hy+1.5,W,H),skia.Paint(AntiAlias=True,Color=0xffff0000)); run=[]
    blk=skia.Paint(AntiAlias=True,Color=0xff000000,Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=1.); clr=skia.Paint(blk); clr.setBlendMode(CL); clp=skia.Paint(AntiAlias=True,BlendMode=CL)
    def flush():
        if not run: return
        p=skia.Path(); p.setFillType(skia.PathFillType.kWinding)
        for k in run:
            if (k[1,0]-k[0,0])*(k[2,1]-k[0,1])-(k[1,1]-k[0,1])*(k[2,0]-k[0,0])<0: k=k[::-1]
            p.addPoly([skia.Point(float(x)+960,float(y)+540) for x,y in k],True)
        cs[0].drawPath(p,blk); cs[1].drawPath(p,clr); cs[2].drawPath(p,clr); run.clear()
    def pic(c_,im_,m,pa=None): c_.save(); c_.concat(m[0]); c_.clipRect(skia.Rect(*m[1]),True); c_.drawImage(im_,0,0,SO,pa or skia.Paint(AntiAlias=True)); c_.restore()
    for d,kind,a in L:
        if kind=='tri': run.append(a); continue
        flush()
        if kind in ('pop','walk','rock'):
            m,k=a[:2]; pic(cs[0],k[1],m); pic(cs[1],k[0],m,clp); pic(cs[2],k[0],m) if kind=='walk' else pic(cs[2],k[0],m,clp)
            if kind=='rock': pic(cs[1],k[2],m,skia.Paint(AntiAlias=True,Alphaf=a[2]*(1-night)))
        else:
            k,P,q=a; Q=q[:,:2]+[960,540]; al=(1-night)*math.exp(-d/1500); T0=2.45 if sh=='A' else 5.05 if sh=='B' else 9.; q0=geo.pxc(ship(k,T0),geo.camF(T0))[:,:2]; big=float(np.linalg.norm(q0[1]-q0[0])); wd=max(1.3,min(3.4,big*.011))
            for fi,tri in enumerate(geo.SHIPF):
                A,B,C_=(P[v] for v in tri); nn=np.cross(B-A,C_-A); nn/=np.linalg.norm(nn); nn=nn if nn@(A-P.mean(0))>0 else -nn
                if nn@(A-c)>=0: continue
                pa=skia.Path(); pa.addPoly([skia.Point(*map(float,Q[v])) for v in tri],True); cs[0].drawPath(pa,blk); cs[1].drawPath(pa,clr); cs[2].drawPath(pa,clr); lit=float(-(nn@SUN))
                if fi<3:      # hatching from edge to edge, closer and heavier on the side away from the light
                    N=int(max(10,min(90,big/(6.4 if lit<.25 else 8.5)))); a0,b0,b1=Q[tri[0]],Q[tri[1]],Q[tri[2]]; rr=np.random.default_rng(100*k+fi)
                    if a0[0]*0+ (b0[0]>b1[0]): b0,b1=b1,b0
                    for j in range(2,N):
                        g=(j+rr.uniform(-.18,.18))/N; p0=a0+(b0-a0)*g; p1=a0+(b1-a0)*min(1.,g*1.0+.02); s0,s1=(rr.uniform(0,.10),1-rr.uniform(0,.05)) if lit<.25 else (rr.uniform(.62,.80),1.); x0=p0+(p1-p0)*s0; x1=p0+(p1-p0)*s1; cs[1].drawLine(*map(float,(*x0,*x1)),skia.Paint(AntiAlias=True,StrokeWidth=wd*(.62 if lit<.25 else .42),StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(*map(float,INK),float(al*(.72 if lit<.25 else .5)))))
                for e0,e1 in ((0,1),(1,2),(2,0)):
                    x0,x1=Q[tri[e0]],Q[tri[e1]]; no=np.array([-(x1-x0)[1],(x1-x0)[0]]); no=no/(np.linalg.norm(no)+1e-6)
                    pth=skia.Path(); mid=(x0+x1)/2+no*wd*.35; pth.moveTo(*map(float,x0)); pth.quadTo(*map(float,mid),*map(float,x1)); cs[1].drawPath(pth,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=wd,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(*map(float,INK),float(al*.95))))
    flush(); A_=[s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType) for s in (mk,ik,pk)]; M_=A_[0].astype(np.float32)/255; ink=A_[1].astype(np.float32)/255; src=A_[2]
    # the castle is one castle: no slots between its strips
    if slots and tb<9.3:
        sl=np.zeros((H,W),np.uint8)
        for s in slots:
            wdt=float(np.mean(s[2:,0])-np.mean(s[:2,0]))
            if -14<wdt<26: s=s.copy(); m_=s[:,0].mean(); h_=max(abs(wdt)/2,1)+5; s[:2,0]=m_-h_; s[2:,0]=m_+h_; cv2.fillPoly(sl,[np.round(s).astype(np.int32)],255)
        if sl.any():
            ys,xs=np.where(sl); y0,y1,x0,x1=max(ys.min()-6,0),min(ys.max()+7,H),max(xs.min()-14,0),min(xs.max()+15,W)
            if y1-y0>8 and x1-x0>8:
                b=(im[y0:y1,x0:x1]*255).clip(0,255).astype(np.uint8); g=b.mean(-1); nb=np.minimum(cv2.erode(np.roll(g,12,1),np.ones((1,1))),np.roll(g,-12,1)); s=((sl[y0:y1,x0:x1]>0)&(g<nb*.86)).astype(np.uint8)*255; s=cv2.dilate(s,np.ones((3,5),np.uint8))&sl[y0:y1,x0:x1]; b=cv2.inpaint(np.ascontiguousarray(b),s,4,cv2.INPAINT_TELEA); q=(s>0)[...,None]; im[y0:y1,x0:x1]=np.where(q,b/255.+ro.normal(0,.02,b.shape[:2]+(1,)),im[y0:y1,x0:x1])
    for dl in (19,9):      # the four strips of the castle at once, then the Marotte
        sf=skia.Surface(W,H); cv=sf.getCanvas(); cv.clear(0); [pic(cv,k[0],m) for m,k,d_ in gone if d_==dl]; q=sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]; q=cv2.dilate((q>8).astype(np.uint8)*255,np.ones((dl,dl),np.uint8))
        if q.any():
            ys,xs=np.where(q); y0,y1,x0,x1=max(ys.min()-12,0),min(ys.max()+13,H),max(xs.min()-12,0),min(xs.max()+13,W); b=(im[y0:y1,x0:x1]*255).clip(0,255).astype(np.uint8); im[y0:y1,x0:x1]=cv2.inpaint(np.ascontiguousarray(b),q[y0:y1,x0:x1],5,cv2.INPAINT_TELEA)/255.
    # the people: their own colours again (the 3D paint was a third grey), half the rim
    G=M_[...,1]>.02
    if G.any():
        lin=lambda x:np.where(x>.04045,((x+.055)/1.055)**2.4,x/12.92); gr=lin(np.array([.60,.56,.48],np.float32)); a=im[G]; s=lin(src[G][:,:3].astype(np.float32)/255); x=lin(a)*s/(.66*s+.34*gr)*.99; x=np.clip(x,0,1); x=np.where(x>.0031308,1.055*x**(1/2.4)-.055,x*12.92); l=x.mean(-1,keepdims=True); x=l+(x-l)*1.04; g=M_[G][:,1:2]*.80*(1-dusk*.4); im[G]=a*(1-g)+x*g
    im*=1-M_[...,2:3]*np.array([.46,.52,.62],np.float32)
    # the plain
    y0=max(int(hy),0)
    if y0<H-2:
        R=M_[y0:,:,0]; sub=im[y0:]; sm=cv2.resize(sub,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA)
        for _ in range(2): sm=cv2.bilateralFilter(sm,11,.11,7)
        bg=cv2.blur(sm,(121,41)); dv=sm-bg; q=np.clip((np.abs(dv).max(-1,keepdims=True)-.09)/.12,0,1); sm=bg+dv*(.30+.70*q)      # clouds in the ground go, shadows stay
        sm=cv2.resize(sm,(W,H-y0),interpolation=cv2.INTER_CUBIC); ed=np.abs(sm-sub).max(-1); gm=cv2.morphologyEx(sm.mean(-1),cv2.MORPH_GRADIENT,np.ones((9,9),np.uint8)); ed=cv2.GaussianBlur(cv2.dilate(np.maximum((ed>.20),(gm>.13)).astype(np.float32),np.ones((9,9),np.uint8)),(0,0),4); cal=np.clip(1-ed*1.15,0,1)[...,None]*.86; base=sub*(1-cal)+sm*cal      # the stretched brushwork goes, the shadows stay
        X,Y=np.meshgrid(np.arange(W,dtype=np.float32)-959.5,np.arange(y0,H,dtype=np.float32)-539.5); D=(f[None,None]+X[...,None]/F*r-Y[...,None]/F*u).astype(np.float32); dz=np.minimum(D[...,2],-1e-4); k=-c[2]/dz; gx=c[0]+D[...,0]*k; gy=c[1]+D[...,1]*k; dist=k
        if tb<geo.LN[1]: R=R*np.clip(np.abs(gy-geo.line_y(tb))/(np.abs(np.gradient(gy,axis=0))+1e-6)-4,0,1)      # not over the line of light
        wob=lambda a:1.5*noise(gx/a,gy/a*1.6)+.6*noise(gx/a*2.7+9,gy/a*4.1)
        v=gy+gx*.10+wob(9.); g=np.hypot(np.gradient(v,axis=1),np.gradient(v,axis=0))+1e-6; lv=np.log2(6.2*g); b=np.floor(cv2.blur(lv,(1,1))); fr=lv-b; tone=noise(gx/14.,gy/9.)*.6+noise(gx/47.+3,gy/31.)*.4; ln=0
        for o,wt in ((0,1-fr),(1,fr)):
            s=2.**(b+o); i=np.round(v/s); dp=np.abs(v/s-i)*s/g; q=noise(gx/(s*13.),i*7.31+o*0)*.65+noise(gx/(s*3.7)+5,i*3.17)*.35; w_=np.clip((q+tone*.62-.50)*2.6,0,1.35); ln=np.maximum(ln,np.clip(w_+.35-dp,0,1)*np.clip(w_*2,0,1)*wt)
        ha=np.exp(-dist/420.)*.62; m=(ln*ha)[...,None]; out=base*(1-m*np.array([.60,.62,.62],np.float32)); lightl=np.clip(noise(gx/60.,gy/38.)-.5,-.5,.5)[...,None]; out=out*(1+lightl*.10*np.exp(-dist/500.)[...,None])
        im[y0:]=sub*(1-R[...,None])+out*R[...,None]
        # stones: a few small ones lie about, inked, each with its shadow
        s=skia.Surface(W,H); cv=s.getCanvas(); cv.clear(0); e=float(1-night); P3=np.concatenate([PEB,np.zeros((len(PEB),1))],1); p3=geo.pxc(P3,CF)
        for (x,y,d),z,w0 in sorted(zip(p3,PES,P3),key=lambda a:-a[0][2]):
            if not 2<d<130: continue
            q=F*z/d
            if q<1.6 or abs(x)>1000: continue
            tp=geo.pxc(w0+np.array([.811,.507,0])*z*3.2,CF)[:2]+[960,540]; x+=960; y+=540; cv.drawLine(float(x),float(y),float(tp[0]),float(tp[1]),skia.Paint(AntiAlias=True,StrokeWidth=q*.62,StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(.12,.11,.13,.50*e))); rc=skia.Rect(float(x-q*.62),float(y-q*.72),float(x+q*.62),float(y+q*.12)); cv.drawOval(rc,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.66*(1-dusk*.8),.62*(1-dusk*.8),.54*(1-dusk*.8),e))); cv.drawArc(rc,-60,170,False,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=max(1.,q*.16),Color4f=skia.Color4f(.16,.14,.14,.9*e))); cv.drawArc(rc,110,190,False,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=max(.8,q*.07),Color4f=skia.Color4f(.16,.14,.14,.8*e)))
        st=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[y0:].astype(np.float32)/255; a=st[...,3:]*R[...,None]; lt=np.clip(cv2.GaussianBlur(base.mean(-1),(0,0),3)/.60,.12,1)[...,None]; im[y0:]=im[y0:]*(1-a)+st[...,:3]*a*lt
    a=ink[...,3:]; im=im*(1-a)+ink[...,:3]*(1-.55*dusk)*a
    return im
if __name__=='__main__':
    import time; o=sys.argv[1]; f0,f1=int(sys.argv[2]),int(sys.argv[3]); st=int(sys.argv[4]) if len(sys.argv)>4 else 1; of=int(sys.argv[5]) if len(sys.argv)>5 else 0; os.makedirs(o,exist_ok=True); q=time.time(); k=0
    for n in range(f0+of,f1,st):
        x=(frame(n)*255+.5).clip(0,255).astype(np.uint8); cv2.imwrite(f'{o}/{n:05d}.jpg.tmp.jpg',x[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); os.replace(f'{o}/{n:05d}.jpg.tmp.jpg',f'{o}/{n:05d}.jpg'); k+=1
    print(k,'frames',round((time.time()-q)/max(k,1),2),'s each')
