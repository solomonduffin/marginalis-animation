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
