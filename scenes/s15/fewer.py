"""(frames 236 to 405: every facet painted in its own light, which stays quiet from frame to frame; before that see fewer1.py)
s15: takes the two villagers nearest to him out of the folding shot (the astronomer in red on ridge 15, the lady in orange on ridge 17) so that he stands alone there. No new 3D: behind each of them every facet of the paper is known (geo.py), so it is painted again from the painting of the land in the light of that facet; the cut-outs in front stay.
python scenes/s15/fewer.py f0 f1 step offset   -> out/frames3d/s15_few (scene.py looks there first)"""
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
    card=todo.copy(); vis=np.full((H,W),-1,np.int32)      # their shadows stay: small, and in the shade behind him
    if not todo.any(): return None,0
    for i in order: cv2.fillConvexPoly(vis,np.round(P[T[i]]*16).astype(np.int32),int(i),cv2.LINE_8,4)
    s=skia.Surface(W,H); cv=s.getCanvas(); cv.clear(0); [pic(cv,k[0],m) for d,m,k,w,M in oth]; ot=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]>6; [pic(cv,k[0],m) for d,m,k,w,M in c_]; solid=cv2.dilate((s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,3]>6).astype(np.uint8),np.ones((7,7),np.uint8))>0; solid|=todo>0
    ot_=cv2.dilate(ot.astype(np.uint8),np.ones((7,7),np.uint8))>0; todo[(card==0)&ot_]=0
    if not todo.any(): return None,0
    L=lin(im); td=todo>0; fill=np.zeros_like(im); NJ=geo.NJ; ii,jj=T//NJ,T%NJ; got=np.zeros((H,W),bool); LU={}
    WT=np.array([.3,.5,.2],np.float32)
    def light(i):
        """how bright a facet is: what one sees of it against the painting of the land there; None if one sees too little"""
        if i in LU: return LU[i]
        p_=P[T[i]]; x0,y0=np.maximum(np.floor(p_.min(0)).astype(int),0); x1,y1=np.minimum(np.ceil(p_.max(0)).astype(int)+1,[W,H]); LU[i]=None
        if x1-x0<2 or y1-y0<2: return None
        z=(vis[y0:y1,x0:x1]==i)&~solid[y0:y1,x0:x1]; A=np.column_stack([p_,np.ones(3)])
        if z.sum()<30 or abs(np.linalg.det(A))<1e-3: return None
        yy,xx=np.where(z); uv=np.linalg.solve(A.T,np.column_stack([xx+x0,yy+y0,np.ones(len(xx))]).T).T@geo.UV[T[i]]; t_=smp(uv); LU[i]=(np.median((L[y0:y1,x0:x1][z]@WT))/max(float(np.median(t_@WT)),.004),int(z.sum()),np.median(L[y0:y1,x0:x1][z],0)/np.maximum(np.median(t_,0),.004),(lambda v:v/max(float(v@WT),1e-4))(np.median(L[y0:y1,x0:x1][z],0))); return LU[i]
    smp=lambda q_:cv2.remap(LDL,(q_[:,0]*2048-.5).astype(np.float32)[None],((1-q_[:,1])*2048-.5).astype(np.float32)[None],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)[0]
    key={tuple(sorted(t_)):i for i,t_ in enumerate(T.tolist())}
    # one colour of the light for all: what the sunlit paper shows against its painting
    al_=[light(int(i)) for i in np.argsort(-np.bincount(vis[vis>=0],minlength=len(T)))[:140]]; al_=[x for x in al_ if x and x[1]>300]; top=float(np.percentile([x[0] for x in al_],80)); su=[x for x in al_ if x[0]>.45*top]; cl=np.median([x[2]/max(float(x[2]@WT),1e-4) for x in su],0)
    for i in np.unique(vis[td]):
        if i<0: continue
        yy,xx=np.where((vis==i)&td); A=np.column_stack([P[T[i]],np.ones(3)])
        if abs(np.linalg.det(A))<1e-3: continue
        q_=light(i); src_=[(q_,3.)] if q_ else []
        if not q_ or q_[1]<400:      # its neighbours along the fold that lie the same way
            for di,w_ in ((2,1.),(-2,1.),(4,.4),(-4,.4)):
                a_=ii[i]+di
                if a_.min()<0 or a_.max()>=geo.NI: continue
                n2=key.get(tuple(sorted((a_*NJ+jj[i]).tolist()))); r=light(n2) if n2 is not None and ok[n2] else None
                if r: src_.append((r,w_*min(r[1]/400,1)))
        if not src_: continue
        w_=np.array([x[1]*min(x[0][1]/400,1)+1e-3 for x in src_]); lu=float(np.exp((np.log([max(x[0][0],1e-4) for x in src_])*w_).sum()/w_.sum())); lu=min(lu,top)
        uv=np.linalg.solve(A.T,np.column_stack([xx,yy,np.ones(len(xx))]).T).T@geo.UV[T[i]]; k_=smp(uv)*lu*cl
        if q_ and q_[1]>150: g_=k_@WT; o_=q_[3]; k_=k_*.4+.6*g_[:,None]*o_      # its own colour, where one sees enough of it
        fill[yy,xx]=srgb(k_); got[yy,xx]=True
    # a tree or the castle behind them: its own cut-out again, in the light it has just beside the gap
    dm=min(d for d,*_ in c_); ring=cv2.dilate(td.astype(np.uint8),np.ones((61,61),np.uint8))>0; dz=np.full((H,W),1e9,np.float32)
    for i in np.unique(vis[td]):
        if i>=0: dz[vis==i]=zt[i]
    for d2,m2,k2,w2,M2 in sorted(oth,key=lambda a:-a[0]):
        if d2<dm: continue
        cv.clear(0); pic(cv,k2[0],m2); o_=s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType); al=o_[...,3]>200; hit=al&td&(card>0)&(dz>d2)
        if not hit.any(): continue
        fr=al&ring&~td&(cv2.erode((~td).astype(np.uint8),np.ones((5,5),np.uint8))>0); tl=lin(cv2.GaussianBlur(o_[...,:3],(0,0),1.1).astype(np.float32)/255)
        if fr.sum()<8: continue
        r=np.median(L[fr],0)/np.maximum(np.median(tl[fr],0),.01); fill[hit]=srgb(tl[hit]*np.clip(r,0,1.6)); got|=hit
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
