"""clean limbs for the big two-shot of the tug of war: the pale paper rim and loose slivers between the legs of the two devils are cut away. Writes assets/cut/s10/clean_*.png"""
import cv2,numpy as np
def clean(src,dst,rim=16,thr=118,k0=9):
    a=cv2.imread(src,cv2.IMREAD_UNCHANGED); al=a[...,3]; b=a[...,:3].astype(np.float32); mx,mn=b.max(-1),b.min(-1); pale=((mn>thr)&((mx-mn)<95)).astype(np.uint8)
    pad=cv2.copyMakeBorder((al>100).astype(np.uint8),1,1,1,1,cv2.BORDER_REPLICATE); d=cv2.distanceTransform(pad,cv2.DIST_L2,5)[1:-1,1:-1]; keep=((al>100)&~((pale>0)&(d<rim))).astype(np.uint8)
    keep=cv2.morphologyEx(keep,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k0,k0))); n,l,s,_=cv2.connectedComponentsWithStats(keep); k=1+int(np.argmax(s[1:,4])); m=(l==k).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
    m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6); m=np.clip((m-.42)/.3,0,1); a[...,3]=(al*m).astype(np.uint8); cv2.imwrite(dst,a); return a
if __name__=='__main__':
    C='assets/cut/s10/clean_'; o=[]
    for r,p in (('stocking','legL'),('stocking','legR'),('stocking','torso'),('stocking','tail'),('sulker','legs')):
        a=clean(f'assets/cut/cast/{r}/{p}.png',f'{C}{r}_{p}.png'); o.append(a)
    import sys
    if len(sys.argv)>1:
        s=np.full((1000,2100,3),(200,60,200),np.uint8); x=0
        for a in o: h,w=a.shape[:2]; m=a[...,3:]/255.; q=s[:min(h,1000),x:x+w]; q[:]=(a[:q.shape[0],:,:3]*m[:q.shape[0]]+q*(1-m[:q.shape[0]])).astype(np.uint8); x+=w+10
        cv2.imwrite(sys.argv[1],s)
    # the second leg of the green devil ends in a stump: it gets the foot of the first
    L=cv2.imread(C+'stocking_legL.png',-1); R=cv2.imread(C+'stocking_legR.png',-1); y0=650; f=L[y0:].astype(np.float32); f=f[:,:]; ramp=np.clip(np.arange(len(f))/50.,0,1)[:,None]; out=np.zeros((R.shape[0]+20,R.shape[1]+60,4),np.uint8); out[:R.shape[0],60:]=R
    yy=R.shape[0]-150; xx=60+R.shape[1]-60-L.shape[1]+38; q=out[yy:yy+len(f),xx:xx+L.shape[1]]; f=f[:q.shape[0],:q.shape[1]]; out[yy+110:,60:,3]=0; m=(f[...,3]/255.*ramp[:len(f)])[...,None]; al=np.maximum(q[...,3],f[...,3]*ramp[:len(f)]); q[...,:3]=(q[...,:3]*(1-m)+f[...,:3]*m).astype(np.uint8); q[...,3]=np.where(al<150,0,al).astype(np.uint8); cv2.imwrite(C+'stocking_legR.png',out)
    # the friend: a pale strip beside the thigh and a white scrap between the knees
    a=cv2.imread(C+'sulker_legs.png',-1); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([(404,312),(449,312),(449,470),(400,462),(394,400)])],255); cv2.fillPoly(m,[np.array([(270,372),(300,366),(318,392),(316,436),(282,430)])],255); m=cv2.GaussianBlur(m,(0,0),1.5); a[...,3]=(a[...,3]*(1-m/255.)).astype(np.uint8); cv2.imwrite(C+'sulker_legs.png',a)
    if len(sys.argv)>1:
        s=np.full((1000,800,3),(200,60,200),np.uint8); x=0
        for a in (out,a): h,w=a.shape[:2]; k=a[...,3:]/255.; s[:h,x:x+w]=(a[...,:3]*k+s[:h,x:x+w]*(1-k)).astype(np.uint8); x+=w+10
        cv2.imwrite(sys.argv[1],s)
    # the flowered bar without the mirror seam in its middle: the left half goes on, cut in the plain blue between two flowers
    b=cv2.imread('assets/cut/s10/bar.png',-1).astype(np.float32); o=b.copy(); x0,s0,w=2385,212,40; n=2425-s0; src=b[:,s0:s0+n]; r=np.clip(np.arange(n)/w,0,1)[None,:,None]; o[:,x0:x0+n]=o[:,x0:x0+n]*(1-r)+src*r; e=x0+n-60; r=np.clip(np.arange(b.shape[1]-e)/60.,0,1)[None,:,None]; o[:,e:]=o[:,e:]*(1-r)+b[:,e:]*r; cv2.imwrite('assets/cut/s10/bar2.png',o.astype(np.uint8))
    # the same scroll with its notes knocked off: only the red lines are left (the end of it after the blow, 10.25). Every row is filled from its own free pixels, so the lines run on
    a=cv2.imread('assets/cut/s10/scroll.png',-1); g=a[...,:3].max(-1); m=((g<128)&(a[...,3]>200)); m[:17]=0; m[-17:]=0; m=cv2.dilate(m.astype(np.uint8),np.ones((7,7),np.uint8))>0; X=np.arange(a.shape[1]); rs=np.random.RandomState(3); no=cv2.GaussianBlur(rs.normal(0,1,a.shape[:2]).astype(np.float32),(0,0),1.6)*9
    for y in range(17,a.shape[0]-17):
        k=m[y]
        if k.any() and not k.all():
            for c in range(3): a[y,k,c]=np.clip(np.interp(X[k],X[~k],a[y,~k,c])+no[y,k],0,255)
    cv2.imwrite('assets/cut/s10/scroll_bare.png',a)
    # the elephant: a stray sliver under the body goes, the staff ends in an iron point instead of a straight cut
    a=cv2.imread('assets/cut/cast/elephant/body.png',-1); k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array([(70,782),(127,782),(136,870),(190,1030),(60,1030)])],255); a[...,3][k>0]=0; cv2.imwrite('assets/cut/s10/eleph_body.png',a)
    a=cv2.imread('assets/cut/cast/elephant/staff.png',-1); h,w=a.shape[:2]; xs=np.where(a[h-8,:,3]>128)[0]; c=(xs.min()+xs.max())/2; hw=(xs.max()-xs.min())/2; n=92
    for y in range(h-n,h): q=(h-y)/n; d=np.abs(np.arange(w)-c)-hw*min(1.,q*1.5)*(1 if q<.98 else 1.15); a[y,:,3]=np.minimum(a[y,:,3],np.clip(-d*255,0,255)); a[y,:,:3]=(a[y,:,:3]*.35+np.array([52,48,46])*(1.15-.5*(np.arange(w)>c))[:,None]*.65).astype(np.uint8)
    cv2.imwrite('assets/cut/s10/eleph_staff.png',a)
    # the open palm for HALT: the shared sleeve and cuff, the shared skin, but the fingers spread, so that it reads as a hand from far away
    a=cv2.imread('assets/cut/fool/motley/foreL_open.png',-1); h,w=a.shape[:2]; K=4; sk=a[412:488,168:218,:3]; tile=np.concatenate([np.concatenate([sk,sk[:,::-1]],1),np.concatenate([sk,sk[:,::-1]],1)[::-1]],0); tex=np.tile(tile,(h//tile.shape[0]+1,w//tile.shape[1]+1,1))[:h,:w].astype(np.float32)
    tex=cv2.GaussianBlur(tex,(0,0),14)*.0+np.array(sk.reshape(-1,3).mean(0))*.55+tex*.45; col=cv2.resize(tex,(w*K,h*K),interpolation=cv2.INTER_CUBIC); al=np.zeros((h*K,w*K),np.uint8); INK=(44,62,98); B=[int(v) for v in sk.reshape(-1,3).mean(0)]
    P=lambda x,y:(int(x*K),int(y*K)); S4=4; img=col.copy()
    def shape(draw,ow=4.6):
        m=np.zeros_like(al); draw(m); d=cv2.distanceTransform(m,cv2.DIST_L2,5)/K; r=m>0; img[r]=col[r]*(1-.10*np.clip(1-d[r]/11,0,1))[:,None]; e=np.clip((ow-d)/1.6,0,1)*r; img[:]=img*(1-e[...,None])+np.array(INK,np.float32)*e[...,None]; np.maximum(al,m,out=al); return m
    def finger(x,y,an,L,wd):
        t=np.radians(an); q=[(x-np.sin(t)*L*u,y+np.cos(t)*L*u,wd*(1-.24*u)/2) for u in np.linspace(0,1,24)]; shape(lambda m:[cv2.circle(m,P(X,Y),int(R*K),255,-1) for X,Y,R in q]); c,s=np.cos(t),np.sin(t)
        for u in (.42,.70): X,Y,R=x-np.sin(t)*L*u,y+np.cos(t)*L*u,wd*(1-.24*u)/2-6; cv2.line(img,P(X-c*R,Y-s*R),P(X+c*R,Y+s*R),tuple(v*.72 for v in B),int(1.8*K),cv2.LINE_AA)
    for f in ((226,466,-48,92,35),(153,526,30,74,29),(172,542,11,98,32),(196,546,-4,106,33),(218,534,-20,96,32)): finger(*f)
    palm=np.array([P(152,384),P(228,384),P(236,430),P(243,470),P(236,520),P(226,552),P(200,564),P(170,560),P(146,542),P(138,500),P(142,440)]); m=np.zeros_like(al); cv2.fillPoly(m,[palm],255); m=((cv2.GaussianBlur(m,(0,0),5*K)>127)*255).astype(np.uint8); d=cv2.distanceTransform(m,cv2.DIST_L2,5)/K; r=m>0; inner=np.zeros_like(al)
    # the palm covers the roots of the fingers; its ink line runs only on the two sides, not across the knuckles
    img[r]=col[r]; al=np.maximum(al,m); yy,xx=np.mgrid[0:h*K,0:w*K]; side=np.clip((500-yy/K)/14,0,1); side[(xx/K>215)&(yy/K>424)]=0; e=np.clip((4.6-d)/1.6,0,1)*r*side; img=img*(1-e[...,None])+np.array(INK,np.float32)*e[...,None]
    for pts in ([(230,498),(212,486),(196,468),(188,430)],[(150,500),(176,512),(204,508),(226,520)],[(152,478),(178,488),(204,484)]): cv2.polylines(img,[np.array([P(*p) for p in pts])],False,tuple(v*.66 for v in B),int(2.2*K),cv2.LINE_AA)
    img=cv2.resize(img,(w,h),interpolation=cv2.INTER_AREA); aa=cv2.resize(al,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32); o=a.copy().astype(np.float32); cut=391; o[cut:]=0; q=aa[...,None]/255.; low=np.arange(h)[:,None]>=cut-1; o[...,:3]=np.where((low&(aa>0))[...,None],img,o[...,:3]); o[...,3]=np.where(low,aa,o[...,3]); cv2.imwrite('assets/cut/s10/foreL_halt.png',np.clip(o,0,255).astype(np.uint8))
    # what lies between the green devil's body and his legs when he digs his heels in
    t=cv2.imread(C+'stocking_legR.png',-1)[60:240,90:250].copy(); hh,ww=t.shape[:2]; m=np.zeros((hh,ww),np.uint8); cv2.ellipse(m,(ww//2,hh//2),(ww//2-6,hh//2-6),0,0,360,255,-1); m=cv2.GaussianBlur(m,(0,0),2); fill=cv2.inpaint(t[...,:3],((t[...,3]<250)*255).astype(np.uint8),5,cv2.INPAINT_TELEA); cv2.imwrite('assets/cut/s10/hip.png',np.dstack([(fill*.80).astype(np.uint8),m]))
    # the horn blower and the cat without the paper rim, which turned bright orange under the warm light
    for r,ps in (('bull',('body','head','horn','armR','legL','legR','tail')),('cat',('body','armR','legL','legR','tail'))):
        for q in ps: clean(f'assets/cut/cast/{r}/{q}.png',f'{C}{r}_{q}.png',24,140,5)
    a=cv2.imread(C+'bull_legR.png',-1); q=a[200:310,:40]; q[...,3][q[...,:3].min(-1)>100]=0; cv2.imwrite(C+'bull_legR.png',a)      # the pale bite between his thighs
