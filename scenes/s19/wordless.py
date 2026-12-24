"""No letters in this film: the writing on the turning pages is scraped off (ink replaced by the vellum round it), the creatures and the ornament stay. Reads *_words.jpg, writes *.jpg"""
import cv2,numpy as np,os,json
P='assets/plates/s19/'; K=2400/660.; r=np.random.default_rng(3)
T=dict(ape_rabbit=[(196,0,660,126)],axe=[((306,0),(602,0),(590,40),(537,152),(306,152))],bishop=[(0,0,425,134)],green=[(66,0,436,110)],hare=[(163,0,478,230),(110,226,300,296)],horse=[(120,0,262,64),(110,58,640,130)],nun=[(150,0,520,132)],school=[(20,0,560,112)],wrestlers=[(122,0,475,201)])
TH=dict()
KEEP=dict(hare=[(218,143,470,176)],horse=[(262,8,660,58)],wrestlers=[(207,46,472,74),(283,146,472,170)],green=[(133,0,418,18)])
def fill(a,w):
    """colour of the bare vellum, carried in from the nearest clean places (coarse to fine)"""
    A=[a*w[...,None]]; Wt=[w]
    while min(Wt[-1].shape)>6: A.append(cv2.pyrDown(A[-1])); Wt.append(cv2.pyrDown(Wt[-1]))
    f=A[-1]/(Wt[-1][...,None]+1e-6)
    for q,u in zip(A[-2::-1],Wt[-2::-1]):
        up=cv2.resize(f,(u.shape[1],u.shape[0]),interpolation=cv2.INTER_LINEAR); c=np.clip(u*1.3,0,1)[...,None]; f=q/(u[...,None]+1e-6)*c+up*(1-c)
    return f
for n,bx in T.items():
    if not os.path.exists(P+n+'_words.jpg'): os.rename(P+n+'.jpg',P+n+'_words.jpg')
    a=cv2.imread(P+n+'_words.jpg').astype(np.float32); H,W=a.shape[:2]; m=np.zeros((H,W),np.float32); R=np.zeros((H,W),np.float32)
    for b in bx:
        q=b if isinstance(b[0],tuple) else ((b[0],b[1]),(b[2],b[1]),(b[2],b[3]),(b[0],b[3])); cv2.fillPoly(R,[np.int32(np.array(q)*K)],1.)
    for x0,y0,x1,y1 in KEEP.get(n,[]): R[int(y0*K):int(y1*K),int(x0*K):int(x1*K)]=0
    g=a.min(-1); bg=cv2.morphologyEx(cv2.resize(g,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),cv2.MORPH_CLOSE,np.ones((19,19))); bg=cv2.resize(cv2.GaussianBlur(bg,(0,0),6),(W,H)); lum=a@np.array([.1,.5,.4],np.float32); red=a[...,2]-a[...,1]
    g2=cv2.GaussianBlur(g,(0,0),2.2); rb=cv2.GaussianBlur(red,(0,0),2.2); rm=np.median(rb[::9,::9]); bg=cv2.resize(cv2.GaussianBlur(cv2.morphologyEx(cv2.resize(g2,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),cv2.MORPH_CLOSE,np.ones((15,15))),(0,0),5),(W,H))
    core=((bg-g2>TH.get(n,30))|(rb>rm+16)).astype(np.uint8); ink=cv2.dilate(core,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); M=ink*(R>0); w=(1-cv2.dilate(ink,np.ones((5,5),np.uint8))).astype(np.float32); f=fill(cv2.GaussianBlur(a,(0,0),1.5),w)
    # grain from a clean patch of the same page, mirrored to cover it
    B=170; bad=cv2.boxFilter(core.astype(np.float32),-1,(B,B),normalize=True)+cv2.boxFilter(np.abs(g2-cv2.GaussianBlur(g2,(0,0),30)),-1,(B,B),normalize=True)*.01; bad[:B]=9; bad[-B:]=9; bad[:,:B]=9; bad[:,-B:]=9; cy,cx=np.unravel_index(int(np.argmin(bad)),bad.shape); h=B//2; pt=a[cy-h:cy+h,cx-h:cx+h]; pt=pt-cv2.GaussianBlur(pt,(0,0),12)
    tl=np.concatenate([pt,pt[:,::-1]],1); tl=np.concatenate([tl,tl[::-1]],0); f=cv2.GaussianBlur(f,(0,0),5)+np.tile(tl,(H//tl.shape[0]+1,W//tl.shape[1]+1,1))[:H,:W]; print(n,'ink in the box',round(float(M.sum()/max(1,(R>0).sum())),2),'patch',cx,cy)
    s=cv2.GaussianBlur(M.astype(np.float32),(0,0),4)[...,None]*np.minimum(1,cv2.GaussianBlur(R,(0,0),3))[...,None]; s=np.clip(s*1.7,0,1); o=a*(1-s)+f*s
    if n=='wrestlers':
        src=o[int(112*K):int(156*K),int(76*K):int(124*K)]
        for y in(3,66,160): h_=int((56 if y==3 else 46)*K); d=cv2.resize(src[::-1] if y==66 else src,(src.shape[1],h_)); o[int(y*K):int(y*K)+h_,int(76*K):int(76*K)+src.shape[1]]=d
    cv2.imwrite(P+n+'.jpg',o.clip(0,255).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,94])
L=json.load(open('scenes/s19/leaves.json')); L=[[x and x.replace('psalter','bishop') for x in q] for q in L]; json.dump(L,open('scenes/s19/leaves.json','w'))
