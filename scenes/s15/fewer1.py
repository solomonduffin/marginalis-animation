"""(frames 186 to 235, while the folds are still regular: pieces come from the same facet further along; from 236 on see fewer.py)
s15: takes the two villagers nearest to him out of the folding shot (the astronomer in red on ridge 15, the lady in orange on ridge 17) so that he stands alone there. No new 3D: behind each of them every facet of the paper is known (geo.py), so it is painted again from the painting of the land in the light of that facet; the cut-outs in front stay.
python scenes/s15/fewer1.py f0 f1 step offset   -> out/frames3d/s15_few (scene.py looks there first)"""
import sys,os; sys.path[:0]=['scenes/s15','.']
import numpy as np,cv2,skia,geo
from ink import tex,quadm,SO,SUN,W,H
from PIL import Image
cv2.setNumThreads(2); OUT='out/frames3d/s15_few'; WHO=('vil_astronomer','vil_redlady'); LD=np.asarray(Image.open('scenes/s15/land_small.png').convert('RGB')).astype(np.float32)/255
lin=lambda x:np.where(x>.04045,((x+.055)/1.055)**2.4,x/12.92).astype(np.float32); srgb=lambda x:np.where(x>.0031308,1.055*np.maximum(x,1e-6)**(1/2.4)-.055,x*12.92)
LDL=lin(cv2.GaussianBlur(LD,(0,0),1.2))
def pic(c_,im_,m): c_.save(); c_.concat(m[0]); c_.clipRect(skia.Rect(*m[1]),True); c_.drawImage(im_,0,0,SO,skia.Paint(AntiAlias=True)); c_.restore()
def src(n):
    for d in ('s15_ink2','s15_ink','s15_d2'):
        for e in ('jpg','png'):
            p=f'out/frames3d/{d}/{n:05d}.{e}'
            if os.path.exists(p): return cv2.imread(p)[...,2::-1]
def frame(n):
    t=n/24; CF=geo.camF(t); tb=geo.told(t); V=geo.paper(t); im=src(n).astype(np.float32)/255; X=geo.ap(geo.body(tb),V.reshape(-1,3)); q=geo.pxc(X,CF); P=q[:,:2]+[960,540]; eye=geo.viewc(CF)[0]
    if im.shape[:2]!=(H,W): im=cv2.resize(im,(W,H),interpolation=cv2.INTER_CUBIC)
    c_=[]; oth=[]; K0={}
    for w,M,K in geo.place(tb,geo.tpeople(t),V,CF[0]):
        if M is None or (w.get('name')=='marotte' and geo.shot(t)!='C'): continue
        walk='path' in w; K0[w.get('name')]=K; p=w['tex']%K if walk else w['tex']; k=tex(p,walk); m,d=quadm(M,w['w'],w['h'],w.get('crop',(0,0,1,1)),CF,(k[0].width(),k[0].height()))
        if m is None: continue
        (c_ if w.get('name') in WHO else oth).append((d-(.25 if walk else .1),m,k,w,M))
    # who covers what: ids of the facets, front to back
    T=geo.TR; ok=q[T][...,2].min(1)>.3; order=[i for i in np.argsort(-q[T][...,2].mean(1)) if ok[i]]; todo=np.zeros((H,W),np.uint8)
    zt=q[T][...,2].mean(1)
    for d,m,k,w,M in c_:
        s=skia.Surface(W,H); cv=s.getCanvas(); cv.clear(0); pic(cv,k[0],m)
        a=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]; b=cv2.dilate((a>6).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
        for i in order:      # folds in front of them stay
            if zt[i]<d-1.3: cv2.fillConvexPoly(b,np.round(P[T[i]]*16).astype(np.int32),0,cv2.LINE_8,4)
        for d2,m2,k2,w2,M2 in oth:
            if d2<d:
                cv.clear(0); pic(cv,k2[0],m2); b[s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]>90]=0
        todo|=b
    # and the shadow each of them throws on the folds: every point of the paper looked back at along the sun
    XT=X[T]; sh=np.zeros((H,W),np.uint8); vis=np.full((H,W),-1,np.int32)
    for i in order: cv2.fillConvexPoly(vis,np.round(P[T[i]]*16).astype(np.int32),int(i),cv2.LINE_8,4)
    for d,m,k,w,M in c_:
        n_=M[:3,1]; o=M[:3,3]; e=SUN@n_
        if abs(e)<.05: continue
        s_=((XT-o)@n_)/e; B=XT-SUN*s_[...,None]-o; u=(B@M[:3,0])/(M[:3,0]@M[:3,0])/w['w']+.5; v=1-(B@M[:3,2])/(M[:3,2]@M[:3,2])/w['h']; al=np.asarray(Image.open(w['tex']%K0[w['name']]))[...,3]; hh,ww=al.shape
        for i in np.where((s_.max(1)>.02)&(s_.min(1)<9)&(u.max(1)>-.1)&(u.min(1)<1.1)&(v.max(1)>-.1)&(v.min(1)<1.1)&ok)[0]:
            x0,y0=np.maximum(np.floor(P[T[i]].min(0)).astype(int),0); x1,y1=np.minimum(np.ceil(P[T[i]].max(0)).astype(int)+1,[W,H])
            if x1<=x0 or y1<=y0: continue
            z=vis[y0:y1,x0:x1]==i
            if not z.any(): continue
            A=np.column_stack([P[T[i]],np.ones(3)])
            if abs(np.linalg.det(A))<1e-3: continue
            C=np.linalg.solve(A,np.column_stack([u[i]*ww,v[i]*hh,s_[i]])); yy,xx=np.where(z); g=np.column_stack([xx+x0,yy+y0,np.ones(len(xx))])@C; h=cv2.remap(al,g[:,0].astype(np.float32)[None],g[:,1].astype(np.float32)[None],cv2.INTER_LINEAR,borderValue=0)[0]; k_=(h>60)&(g[:,2]>.0); sh[yy[k_]+y0,xx[k_]+x0]=1
    card=todo.copy(); todo|=cv2.dilate(sh,np.ones((11,11),np.uint8))&(vis>=0).astype(np.uint8)
    s=skia.Surface(W,H); cv=s.getCanvas(); cv.clear(0); [pic(cv,k[0],m) for d,m,k,w,M in oth]; ot=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]>6; [pic(cv,k[0],m) for d,m,k,w,M in c_]; solid=cv2.dilate((s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]>6).astype(np.uint8),np.ones((7,7),np.uint8))>0; solid|=todo>0
    ot_=cv2.dilate(ot.astype(np.uint8),np.ones((7,7),np.uint8))>0; todo[(card==0)&ot_]=0
    if not todo.any(): return None,0
    L=lin(im); td=todo>0; best=np.zeros((H,W),np.float32); fill=np.zeros_like(im); NJ=geo.NJ; ii,jj=T//NJ,T%NJ; got=np.zeros((H,W),bool)
    # each missing piece of a facet comes from the same facet further along or beside its fold: its light from there, its colour from the painting of the land
    for i in np.unique(vis[td]):
        if i<0: continue
        yy,xx=np.where((vis==i)&td); A=np.column_stack([P[T[i]],np.ones(3)])
        if abs(np.linalg.det(A))<1e-3: continue
        g=np.column_stack([xx,yy,np.ones(len(xx))])@np.linalg.inv(A).T if 0 else np.linalg.solve(A.T,np.column_stack([xx,yy,np.ones(len(xx))]).T).T; uv=g@geo.UV[T[i]]; smp=lambda q_:cv2.remap(LDL,(q_[:,0]*2048-.5).astype(np.float32)[None],((1-q_[:,1])*2048-.5).astype(np.float32)[None],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)[0]
        t0=smp(uv); left=np.ones(len(xx),bool); val=np.zeros((len(xx),3),np.float32)
        for di,dj in ((2,0),(-2,0),(0,2),(0,-2),(4,0),(-4,0),(2,2),(-2,-2),(2,-2),(-2,2),(1,0),(-1,0),(6,0),(-6,0),(3,0),(-3,0),(0,4),(0,-4)):
            a_,b_=ii[i]+di,jj[i]+dj
            if a_.min()<0 or a_.max()>=geo.NI or b_.min()<0 or b_.max()>=NJ or not left.any(): continue
            v_=a_*NJ+b_; c=g@P[v_]; cx,cy=c[:,0],c[:,1]; ins=(cx>1)&(cy>1)&(cx<W-2)&(cy<H-2); xi,yi=np.clip(cx,0,W-1).astype(int),np.clip(cy,0,H-1).astype(int); w_=vis[yi,xi]; same=(w_>=0)&(np.abs(ii[w_].min(-1)-a_.min())<=1)&(np.abs(jj[w_].min(-1)-b_.min())<=0); use=left&ins&same&~solid[yi,xi]
            if use.sum()<1: continue
            l=cv2.remap(L,cx.astype(np.float32)[None],cy.astype(np.float32)[None],cv2.INTER_LINEAR)[0]; r=np.clip((t0+.02)/(smp(g@geo.UV[v_])+.02),.4,2.5); r=r.mean(-1,keepdims=True)*.5+r*.5; val[use]=(l*r)[use]; left&=~use
        k=~left; fill[yy[k],xx[k]]=srgb(val[k]); got[yy[k],xx[k]]=True
    # a tree or the castle behind them: its own cut-out again, in the light it has just beside the gap
    dm=min(d for d,*_ in c_); ring=cv2.dilate(td.astype(np.uint8),np.ones((61,61),np.uint8))>0; dz=np.full((H,W),1e9,np.float32)
    for i in np.unique(vis[td]):
        if i>=0: dz[vis==i]=zt[i]
    for d2,m2,k2,w2,M2 in sorted(oth,key=lambda a:-a[0]):
        if d2<dm: continue
        cv.clear(0); pic(cv,k2[0],m2); o_=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); al=o_[...,3]>200; hit=al&td&(card>0)&(dz>d2)
        if not hit.any(): continue
        fr=al&ring&~td&(cv2.erode((~td).astype(np.uint8),np.ones((5,5),np.uint8))>0); tl=lin(o_[...,:3].astype(np.float32)/255)
        if fr.sum()<8: continue
        r=np.median((L[fr]+.004)/(tl[fr]+.012),0); fill[hit]=srgb(tl[hit]*np.clip(r,0,1.6)); got|=hit
    # the sky behind them: a piece of the same sky from beside them
    free=(vis<0)&~solid; hole=td&~got&(vis<0); nc,cc,st,_=cv2.connectedComponentsWithStats(hole.astype(np.uint8))
    for c in range(1,nc):
        if st[c][4]<30: continue
        z=cc==c; yy,xx=np.where(z); rg=cv2.dilate(z.astype(np.uint8),np.ones((25,25),np.uint8))>0; ry,rx=np.where(rg&free); bst=None
        if len(ry)<20: continue
        for dy in (0,-14,14,-34,-60):
            for dx in list(range(40,420,20))+list(range(-420,-39,20)):
                Y,X_=yy+dy,xx+dx
                if Y.min()<0 or X_.min()<0 or Y.max()>=H or X_.max()>=W or not free[Y,X_].all(): continue
                a_,b_=np.clip(ry+dy,0,H-1),np.clip(rx+dx,0,W-1); e=im[ry,rx]-im[a_,b_]; m_=np.median(e,0); q__=float(np.abs(e-m_).mean()+.3*np.abs(m_).mean())
                if bst is None or q__<bst[0]: bst=(q__,dy,dx,m_)
        if bst: fill[yy,xx]=im[yy+bst[1],xx+bst[2]]+bst[3]; got[yy,xx]=True
    rest=td&~got; ys,xs=np.where(td); y0,y1,x0,x1=max(ys.min()-20,0),min(ys.max()+21,H),max(xs.min()-20,0),min(xs.max()+21,W); q_=(slice(y0,y1),slice(x0,x1)); b=(np.where(got[...,None],fill,im)[q_]*255).clip(0,255).astype(np.uint8); b=cv2.inpaint(np.ascontiguousarray(b),rest[q_].astype(np.uint8)*255,4,cv2.INPAINT_TELEA).astype(np.float32)/255
    e=cv2.GaussianBlur(b,(0,0),1.1); ed=cv2.morphologyEx(td[q_].astype(np.uint8),cv2.MORPH_GRADIENT,np.ones((5,5),np.uint8))[...,None]>0; b=np.where(ed,e,b)      # the seam
    g=cv2.GaussianBlur(cv2.dilate(td[q_].astype(np.uint8),np.ones((3,3),np.uint8)).astype(np.float32),(0,0),1.)[...,None]; im[q_]=im[q_]*(1-g)+b*g; return im,int(rest.sum())
if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True); f0,f1,st,of=(int(x) for x in sys.argv[1:5])
    for n in range(f0+of,f1,st):
        im,r=frame(n)
        if im is None: print('untouched',n); continue      # nobody to take away: the frame stays the one it was
        x=(im*255+.5).clip(0,255).astype(np.uint8); cv2.imwrite(f'{OUT}/{n:05d}.jpg.tmp.jpg',x[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,97,cv2.IMWRITE_JPEG_SAMPLING_FACTOR,cv2.IMWRITE_JPEG_SAMPLING_FACTOR_444]); os.replace(f'{OUT}/{n:05d}.jpg.tmp.jpg',f'{OUT}/{n:05d}.jpg')
    print('done',f0+of)
