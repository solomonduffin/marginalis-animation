"""s22: P_bg (first patch) -> land.png: the holes closed with clones of the painter's own strokes, the picture widened to the right, up and down.
land.png covers P pixels x 200..3200, y -80..1560 (OX,OY below)."""
import cv2,numpy as np,sys
sys.path.insert(0,'tools'); sys.path.insert(0,'scenes/s22'); from cut import call
from tools_mask import P,H,W,poly,line,PL
OX,OY,LW,LH=200,-80,3000,1640
def blob(m,r,seed):   # soft, uneven edge
    d=cv2.distanceTransform((m>0).astype(np.uint8),cv2.DIST_L2,5); n=cv2.resize(np.random.RandomState(seed).normal(0,1,(m.shape[0]//14+2,m.shape[1]//14+2)).astype(np.float32),(m.shape[1],m.shape[0]),interpolation=cv2.INTER_CUBIC); return np.clip((d-2+n*2.5)/r,0,1)*(m>0)
def main():
    bg=cv2.imread(PL+'P_bg.png').astype(np.float32); src=cv2.imread(PL+'P_ns2.png').astype(np.float32); A=cv2.imread(PL+'_ma.png',0); full=np.zeros((LH,LW,3),np.float32); known=np.zeros((LH,LW),np.float32)
    # clean specks: ruling lines, a hair, a smudge
    u=np.clip(src,0,255).astype(np.uint8); m=np.maximum.reduce([line([(2700,176),(2712,430)],20),line([(236,190),(240,330)],20),line([(552,300),(570,316),(584,316)],16),line([(876,335),(858,362),(840,380)],24),line([(626,196),(632,212)],18),line([(1575,300),(1582,335)],16),poly([(2850,420),(2976,420),(2976,512),(2850,512)])]); cv2.imwrite(PL+'_u.png',u); cv2.imwrite(PL+'_um.png',m); print(call('patch',dict(src=PL+'_u.png',mask=PL+'_um.png',out=PL+'_u.png',maxs=3200))); src=cv2.imread(PL+'_u.png').astype(np.float32); bg=np.where(((m>0)&(A==0))[...,None],src,bg)
    def clone(img,box,dx,dy=0,flip=False,m=None,seed=1,r=9,lf=0):
        x0,y0,x1,y1=box; m0=np.zeros((H,W),np.uint8); m0[y0:y1,x0:x1]=1; mm=m0*((A>0) if m is None else m); mm=cv2.dilate(mm.astype(np.uint8),np.ones((13,13),np.uint8)); k=blob(np.pad(mm,1)[1:-1,1:-1],r,seed)
        xx=np.arange(W); sx=(x0+x1-xx+dx) if flip else xx+dx; yy=np.clip(np.arange(H)+dy,0,H-1); s=src[yy][:,np.clip(sx,0,W-1)]; bad=A[yy][:,np.clip(sx,0,W-1)]>0; k=k*(1-cv2.dilate(bad.astype(np.uint8),np.ones((5,5),np.uint8)))
        if lf:   # keep the light of the place, bring only the strokes
            s=s-cv2.GaussianBlur(s,(0,0),lf)+cv2.GaussianBlur(img,(0,0),lf)
        return img*(1-k[...,None])+s*k[...,None]
    # meadow behind the two mowers, the raker's place, the boy, the woman
    bg=clone(bg,(1190,590,1720,1420),497,0,seed=1); bg=clone(bg,(2190,610,2680,1460),-460,0,seed=2)
    bg=clone(bg,(1020,560,1275,750),-238,0,seed=3); bg=clone(bg,(1020,415,1275,575),255,18,seed=4,lf=40)
    bg=clone(bg,(690,600,915,720),172,0,seed=5); bg=clone(bg,(590,695,915,1000),300,0,seed=6); bg=clone(bg,(690,840,915,1240),216,0,seed=7); bg=clone(bg,(560,540,700,720),310,0,seed=12)
    bg=clone(bg,(176,1130,920,1520),470,40,seed=8,flip=False); bg=clone(bg,(176,1180,920,1520),0,0,flip=True,seed=9)
    bg=clone(bg,(2680,540,2975,930),-1010,0,seed=10); bg=clone(bg,(2680,392,2975,556),-1000,6,seed=11,r=14)
    bg=clone(bg,(376,316,668,566),272,0,flip=True,seed=13)
    fx=lambda q: poly(q).astype(np.uint8)
    bg=clone(bg,(556,570,660,725),310,0,m=fx([(566,580),(650,580),(656,716),(560,716)]),seed=14); bg=clone(bg,(585,790,745,850),345,0,m=fx([(590,795),(735,795),(735,845),(590,845)]),seed=15)
    # under and between the horses' legs lies the ground as it was painted
    lg=np.zeros((H,W),np.uint8); lg[1220:1512,176:945]=1; k=blob(lg,16,31); bg=bg*(1-k[...,None])+src*k[...,None]
    # ---- widen: right
    y0s,y1s=190,1512; X1=2938; full[y0s-OY:y1s-OY,:X1-OX]=bg[y0s:y1s,OX:X1]
    def rput(yy0,yy1,fn,r=16,seed=1):
        xs=np.arange(X1-26,OX+LW); s=fn(xs,yy0,yy1); n=cv2.resize(np.random.RandomState(seed).normal(0,1,((yy1-yy0)//18+2,1)).astype(np.float32),(1,yy1-yy0),interpolation=cv2.INTER_CUBIC); k=np.clip((xs[None]-(X1-20)+n*5)/r,0,1); k=np.where(xs[None]>=X1-1,1,k)[...,None]; t=full[yy0-OY:yy1-OY,xs[0]-OX:]; full[yy0-OY:yy1-OY,xs[0]-OX:]=t*(1-k)+s*k
    rput(190,560,lambda xs,a,b: bg[a:b][:,2*X1-xs-2])                                   # hills and sky turned over
    rput(400,560,lambda xs,a,b: bg[a:b][:,xs-1240],seed=3); a=full[384-OY:420-OY,X1-OX:]; k=np.linspace(0,1,36)[:,None,None]; xs=np.arange(X1,OX+LW); full[384-OY:420-OY,X1-OX:]=bg[384:420][:,2*X1-xs-2]*(1-k)+bg[384:420][:,xs-1240]*k
    fy=lambda xs,a,b: bg[a:b][:,xs-1262]
    rput(548,1512,fy,seed=2)
    # soften the step hill / fence on the new side
    x=X1-OX; a=full[530-OY:566-OY,x:].copy(); k=np.linspace(0,1,36)[:,None,None]; top=bg[530:566][:,np.arange(X1,OX+LW)-1240]; bot=bg[530:566][:,np.arange(X1,OX+LW)-1262]; full[530-OY:566-OY,x:]=top*(1-k)+bot*k
    # ---- bottom
    n=LH-(1512-OY); f0=1512-OY; stripf=full[f0-n-14:f0].copy(); s=np.roll(stripf[::1],347,1); q=stripf[::-1][:,360-200:640-200]; q=np.hstack([q,q[:,::-1]]*3)[:,:945-200]; kk=np.clip((745-np.arange(745))/60,0,1)[None,:,None]; s[:,:745]=s[:,:745]*(1-kk)+q*kk; k=np.clip(np.arange(n+14)/14,0,1)[:,None,None]; full[f0-14:f0+n]=full[f0-14:f0+n]*(1-k)*(np.arange(n+14)<14)[:,None,None]+s*k
    # ---- sky upward: the painted sky's own streaks over its own colour, a little deeper towards the top
    sk=190-OY; pats=[bg[196:330,480:1040],bg[196:300,1560:2380],bg[196:300,2760:2944],bg[196:262,1270:2300]]; N=sk+30; hf=np.zeros((N,LW,3),np.float32); wt=np.zeros((N,LW,1),np.float32)+1e-4; R=np.random.RandomState(5)
    for q in range(90):
        p=pats[[0,1,1,0,3][q%5]]; p=p[:,::-1] if R.rand()<.5 else p; p=p[::-1] if R.rand()<.3 else p; lo=cv2.GaussianBlur(p,(0,0),45,borderType=cv2.BORDER_REFLECT); d=p-lo; h,w=p.shape[:2]; yy=int(R.randint(-h//2,N-h//3)); xx=int(R.randint(-w//2,LW-w//3))
        ky=np.clip(np.minimum(np.arange(h),np.arange(h)[::-1])/22,0,1); kx=np.clip(np.minimum(np.arange(w),np.arange(w)[::-1])/50,0,1); k=(ky[:,None]*kx[None])[...,None]
        a,b,c,e=max(0,yy),min(N,yy+h),max(0,xx),min(LW,xx+w); kk=k[a-yy:b-yy,c-xx:e-xx]; hf[a:b,c:e]=hf[a:b,c:e]*(1-kk)+d[a-yy:b-yy,c-xx:e-xx]*kk
    base=cv2.GaussianBlur(np.repeat(cv2.GaussianBlur(full[sk+4:sk+60],(0,0),30,borderType=cv2.BORDER_REFLECT).mean(0,keepdims=True),3,0),(0,0),120,borderType=cv2.BORDER_REFLECT)[1:2]; t=np.linspace(1,0,N)[:,None,None]; deep=1-t*np.array([.045,.115,.20],np.float32); sky=base*deep+hf*1.05; k=np.clip((np.arange(N)-(sk+2))/26,0,1)[:,None,None]; full[:N]=np.where((np.arange(N)<sk)[:,None,None],sky,sky*(1-k)+full[:N]*k)
    cv2.imwrite(PL+'land.png',np.clip(full,0,255).astype(np.uint8)); print('land',full.shape)
if __name__=='__main__': main()
