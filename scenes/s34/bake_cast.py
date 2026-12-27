"""the villagers, houses and beasts of this scene, cut anew: the pale paper rim goes, one ink line goes round every outline (not round the joints). Processor only, about a minute. Copies; the shared cut-outs stay as they are.  -> assets/plates/s34/cast/"""
import os,json,glob,shutil,numpy as np,cv2; from PIL import Image
from scipy import ndimage as nd
O='assets/plates/s34/cast/'; C='assets/cut/'; INK=np.array([44,26,18.])
def clean(src,dst,ink,rim=14,joints=True,fill=False):
    """ink: width of the line in pixels of the scan"""
    a=np.asarray(Image.open(src).convert('RGBA')).astype(np.float32); P=16; a=np.pad(a,((P,P),(P,P),(0,0))); al=a[...,3]/255.; c=a[...,:3]; on=al>.5
    if on.sum()<50: shutil.copy(src,dst); return
    d=cv2.distanceTransform(on.astype(np.uint8),cv2.DIST_L2,5); mx,mn=c.max(-1),c.min(-1); pale=(cv2.GaussianBlur(mn,(0,0),.8)>138)&((mx-mn)<92)&on&(d<rim)          # old paper: light, hardly any colour
    lab,n=nd.label(pale|~on,np.ones((3,3))); out=np.unique(lab[~on]); rimm=np.isin(lab,out[out>0])&on; rimm&=d<rim
    rimm=cv2.morphologyEx(rimm.astype(np.uint8),cv2.MORPH_OPEN,np.ones((2,2)))>0
    keep=on&~rimm&(d>1.6); keep=nd.binary_opening(keep,iterations=2); lab,n=nd.label(keep)
    if n>1: sz=nd.sum(keep,lab,range(1,n+1)); keep=np.isin(lab,1+np.where(sz>max(60,.004*sz.max()))[0])
    if fill: keep=nd.binary_fill_holes(keep)
    s=cv2.GaussianBlur(keep.astype(np.float32),(0,0),2.0); k2=s>.5; d2=cv2.distanceTransform(k2.astype(np.uint8),cv2.DIST_L2,5)-cv2.distanceTransform((~k2).astype(np.uint8),cv2.DIST_L2,5)
    # contour = where a thick pale rim was; a joint = where the painting ran to the cut
    if joints: r_=cv2.dilate(cv2.GaussianBlur((rimm&(d>2.6)).astype(np.float32),(0,0),2.),np.ones((9,9))); w=cv2.GaussianBlur(np.clip(r_*4,0,1),(0,0),5)
    else: w=np.ones_like(d2)
    wv=cv2.GaussianBlur(np.random.default_rng(4).normal(size=d2.shape).astype(np.float32),(0,0),9); wv/=wv.std(); wd=ink*(1+.22*wv)
    # colour under the lost rim comes from the nearest kept pixel
    idx=nd.distance_transform_edt(~(keep&on&~rimm),return_distances=False,return_indices=True); c=c[idx[0],idx[1]]
    al2=np.clip(d2+.5+ink*.35*w,0,1); m=np.clip(wd*.75-d2,0,1)*w*.92; c=c*(1-m[...,None])+INK*m[...,None]; o=np.dstack([c,al2*255])[P:-P,P:-P]; os.makedirs(os.path.dirname(dst),exist_ok=True); Image.fromarray(o.clip(0,255).astype(np.uint8)).save(dst)
def puppet(p,ink):
    d=O+os.path.basename(p)+'/'; os.makedirs(d,exist_ok=True); shutil.copy(p+'/rig.json',d); 
    for f in glob.glob(p+'/*.png'): clean(f,d+os.path.basename(f),ink,9,fill=True)
def ground(dst,w,h,top,seed,low=False):
    """a strip of painted grass (the meadow of s21), w x h units, 360 px a unit x 1.5; top(x in 0..1) = height of its edge 0..1; ink along the edge, a few blades"""
    K=540; W,H=round(w*K),round(h*K); m=np.asarray(Image.open(C+'s21/meadow.png').convert('RGBA')).astype(np.float32); m=m[140:232,700:1380,:3]; m=cv2.resize(m,None,fx=1.5,fy=1.5,interpolation=cv2.INTER_CUBIC); mh,mw=m.shape[:2]; rng=np.random.default_rng(seed); A=np.zeros((H,W,3),np.float32); B=np.zeros((H,W,1),np.float32)
    wx=np.minimum(np.arange(mw),np.arange(mw)[::-1])/90.; wy=np.minimum(np.arange(mh),np.arange(mh)[::-1])/36.; mk=(np.clip(wx,0.004,1)[None]*np.clip(wy,.004,1)[:,None])[...,None]
    for y in range(-40,H,mh-50):
        for x in range(-int(rng.integers(60,400)),W,mw-150):
            q=m[:,::-1] if rng.random()<.5 else m; x0,y0,x1,y1=max(0,x),max(0,y),min(W,x+mw),min(H,y+mh)
            if x1<=x0 or y1<=y0: continue
            A[y0:y1,x0:x1]+=(q*mk)[y0-y:y1-y,x0-x:x1-x]; B[y0:y1,x0:x1]+=mk[y0-y:y1-y,x0-x:x1-x]
    A/=np.maximum(B,1e-4); g=A.mean(-1,keepdims=True); A=(g+(A-g)*.62)*np.array([1.62,1.36,1.10]); X=np.arange(W)/W; n=cv2.GaussianBlur(rng.normal(size=(1,W)).astype(np.float32),(0,0),40)[0]; n=n/n.std()*.012*K; f=cv2.GaussianBlur(rng.normal(size=(1,W)).astype(np.float32),(0,0),4)[0]; e=H*(1-np.array([top(q) for q in X]))+n+f/f.std()*1.2; Y=np.arange(H)[:,None]; d=Y-e[None]
    A*=(.90+.22*np.clip(1-d/70.,0,1))[...,None]; k=np.clip(3.2-d,0,1)[...,None]; A=A*(1-k*.85)+np.array([40,46,22.])*k*.85; al=np.clip(d+.5,0,1); I=np.dstack([A,al*255]).clip(0,255).astype(np.uint8); I=np.ascontiguousarray(I)
    if low: b=(H-7-3*np.abs(np.sin(X*9))+n*.5)[None]-Y; k=np.clip(3.2-b,0,1)[...,None]; I[...,:3]=(I[...,:3]*(1-k*.85)+np.array([40,46,22.])*k*.85); I[...,3]=np.minimum(I[...,3],np.clip(b+.5,0,1)*255)
    for _ in range(int(W/16)):                                            # tufts along the edge
        x=int(rng.integers(8,W-8)); y=int(e[x])+3
        for j in range(3): cv2.line(I,(x*8+int(rng.integers(-16,16)),y*8),((x+int(rng.integers(-6,7)))*8,(y-int(rng.integers(8,20)))*8),(64,84,34,255),2,cv2.LINE_AA,3)
    Image.fromarray(I).save(dst)
def openhand():
    """a flat hand for the man in yellow (his own are fists): the hand of the man in the red hood on his sleeve"""
    y=Image.open(O+'vil_yellow/foreL.png'); r=Image.open(O+'vil_redhood/foreL.png').crop((143,0,303,313)); k=.88; r=r.resize((round(r.width*k),round(r.height*k)),Image.LANCZOS); o=Image.new('RGBA',(520,380)); o.alpha_composite(r,(318,182-round(213*k))); a=np.asarray(y).copy(); a[:,322:,3]=0; Y=Image.new('RGBA',o.size); Y.paste(Image.fromarray(a),(0,0)); o.alpha_composite(Y); o.save(O+'vil_yellow/foreL_open.png')
    f=O+'vil_yellow/rig.json'; q=json.load(open(f,encoding='utf-8')); q['parts']['foreL']['faces']=dict(open='foreL_open.png'); json.dump(q,open(f,'w'))
if __name__=='__main__':
    for n in('green','redlady','yellow','orange','redhood','pilgrim','bluelady'): puppet(C+'cast/vil_'+n,7)
    puppet(C+'cast/cock',5)
    H=dict([('s15/p_castle',.90),('s02/tree_flora',.62),('s02/tree_flora3',.62),('s02/tree_round',.36),('s05/chapel',1.02),('s02/v2/plough',.32),('s02/v2/sheep1',.24),('s02/v2/sheep3',.30),('s02/v2/pig',.24),('s02/v2/lamb1',.17),('s22/woman/jug5',.17),*[('s02/dog4/'+q,.5) for q in('alert','crouch','skid','leap','g0','g1','g2','g3','g4','g5')]])
    for n,h in H.items(): im=Image.open(C+n+'.png'); clean(C+n+'.png',O+n.split('/')[-1]+'.png',max(1.,im.height/h*.0042),rim=min(14,max(3,im.height/h*.007)),joints=False)
    openhand()
    sm=lambda a,b,x: (lambda u:u*u*(3-2*u))(min(1,max(0,(x-a)/(b-a))))
    ground(O+'field.png',5.36,.60,lambda x:.55+.12*np.sin(x*5.2+.5)+.08*sm(.55,1,x),3); ground(O+'hill.png',1.75,.62,lambda x:.03+.72*sm(0,.62,x)-.10*sm(.7,1,x),8,True)
