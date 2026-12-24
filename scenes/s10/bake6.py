"""clean limbs for the big two-shot of the tug of war: the pale paper rim and loose slivers between the legs of the two devils are cut away. Writes assets/cut/s10/clean_*.png"""
import cv2,numpy as np
def clean(src,dst,rim=16):
    a=cv2.imread(src,cv2.IMREAD_UNCHANGED); al=a[...,3]; b=a[...,:3].astype(np.float32); mx,mn=b.max(-1),b.min(-1); pale=((mn>118)&((mx-mn)<95)).astype(np.uint8)
    pad=cv2.copyMakeBorder((al>100).astype(np.uint8),1,1,1,1,cv2.BORDER_REPLICATE); d=cv2.distanceTransform(pad,cv2.DIST_L2,5)[1:-1,1:-1]; keep=((al>100)&~((pale>0)&(d<rim))).astype(np.uint8)
    keep=cv2.morphologyEx(keep,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); n,l,s,_=cv2.connectedComponentsWithStats(keep); k=1+int(np.argmax(s[1:,4])); m=(l==k).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15)))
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
    a=cv2.imread('assets/cut/s10/scroll.png',-1); g=a[...,:3].max(-1); m=((g<128)&(a[...,3]>200)); m[:24]=0; m[-24:]=0; m=cv2.dilate(m.astype(np.uint8),np.ones((7,7),np.uint8))>0; X=np.arange(a.shape[1]); rs=np.random.RandomState(3); no=cv2.GaussianBlur(rs.normal(0,1,a.shape[:2]).astype(np.float32),(0,0),1.6)*9
    for y in range(24,a.shape[0]-24):
        k=m[y]
        if k.any() and not k.all():
            for c in range(3): a[y,k,c]=np.clip(np.interp(X[k],X[~k],a[y,~k,c])+no[y,k],0,255)
    cv2.imwrite('assets/cut/s10/scroll_bare.png',a)
    # the elephant: a stray sliver under the body goes, the staff ends in an iron point instead of a straight cut
    a=cv2.imread('assets/cut/cast/elephant/body.png',-1); k=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(k,[np.array([(70,782),(127,782),(136,870),(190,1030),(60,1030)])],255); a[...,3][k>0]=0; cv2.imwrite('assets/cut/s10/eleph_body.png',a)
    a=cv2.imread('assets/cut/cast/elephant/staff.png',-1); h,w=a.shape[:2]; xs=np.where(a[h-8,:,3]>128)[0]; c=(xs.min()+xs.max())/2; hw=(xs.max()-xs.min())/2; n=92
    for y in range(h-n,h): q=(h-y)/n; d=np.abs(np.arange(w)-c)-hw*min(1.,q*1.5)*(1 if q<.98 else 1.15); a[y,:,3]=np.minimum(a[y,:,3],np.clip(-d*255,0,255)); a[y,:,:3]=(a[y,:,:3]*.35+np.array([52,48,46])*(1.15-.5*(np.arange(w)>c))[:,None]*.65).astype(np.uint8)
    cv2.imwrite('assets/cut/s10/eleph_staff.png',a)
