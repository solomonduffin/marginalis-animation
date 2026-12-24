"""NOT IN USE (order of the director, 06:00: only the worst point). Writes to assets/cut/s06/opt/; copy a picture over the one in use to try it. The portraits lose the ring and the rays (he is a vain ruler on gold, no saint); the far tiles of the parade melt into one tone; the crowns of the trees end in leaves, not in a green capsule."""
import sys; sys.path[:0]=['scenes/s06','.']
import os,shutil,numpy as np,cv2; from PIL import Image,ImageDraw; cv2.setNumThreads(4); Image.MAX_IMAGE_PIXELS=None
O='assets/cut/s06/'; P6='assets/plates/s06/'; sv=lambda a,n:Image.fromarray(np.clip(a,0,255).round().astype(np.uint8)).save(n)
def keepold(f): b=O+'old/plain_'+os.path.basename(f); (os.path.exists(b) or shutil.copy(f,b)); return b
rd=lambda f:np.asarray(Image.open(keepold(f)).convert('RGBA')).astype(np.float32).copy()
def ports():
    from cpu import CPU
    g=Image.open('research/raw/book/gold_worn_luke.jpg').convert('RGB'); w=np.asarray(g.crop((120,2700,780,3480))).astype(np.float32); w=np.clip((w-w.mean((0,1)))*1.1+np.array([206,156,58]),0,255)
    def bg(halo):
        S=CPU(1.); S.begin(0); S.sprite(Image.fromarray(w.astype(np.uint8)),0,0,w=800); I=Image.fromarray(np.zeros((900,800,4),np.uint8)); d=ImageDraw.Draw(I); c=(364,338)
        if halo:
            for r,col,wd in((236,(120,44,20,255),7),(226,(244,206,112,255),12),(210,(120,44,20,255),4)): d.ellipse((c[0]-r,c[1]-r,c[0]+r,c[1]+r),outline=col,width=wd)
            for i in range(48): a=i/48*2*np.pi; d.line((c[0]+168*np.cos(a),c[1]+168*np.sin(a),c[0]+202*np.cos(a),c[1]+202*np.sin(a)),fill=(150,72,22,160),width=4)
        S.sprite(I,0,0,w=800); f=np.asarray(S.finish()); f=f[115:965,630:1290]; return cv2.resize(f[...,:3],(528,680),interpolation=cv2.INTER_AREA).astype(np.float32)
    A,B=bg(True),bg(False); H,W=A.shape[:2]; yy,xx=np.mgrid[:H,:W]; diff=np.abs(A-B).max(-1)>5; inner=np.minimum(np.minimum(xx,W-1-xx),np.minimum(yy,H-1-yy))>42
    for n in('port0','portl','portr'):
        a=rd(O+n+'.png'); f=a[...,:3]; r=(f+6)/(A+6); m=np.median(r,-1); ok=(np.abs(r-m[...,None]).max(-1)<.13)&(m>.35)&(m<1.14)&inner&diff; ok=cv2.morphologyEx(ok.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); print(n,ok.sum(),diff.sum())
        k=cv2.GaussianBlur(ok.astype(np.float32),(0,0),.7)[...,None]; k=np.maximum(k,ok[...,None]); s=cv2.GaussianBlur(m*ok,(0,0),3)/np.maximum(cv2.GaussianBlur(ok.astype(np.float32),(0,0),3),1e-3); a[...,:3]=f*(1-k)+(B*s[...,None])*k; sv(a,O+'opt/'+n+'.png')
def parade():
    f=P6+'parade.png'; a=rd(f); H,W=a.shape[:2]; k=W/2200; y=-118+np.arange(H)[:,None]/k; x=-1100+np.arange(W)[None]/k; can=(np.abs(x)<(y+120)/700*(330/2+46)+3).astype(np.float32); w=(1-can)[...,None]; c=a[...,:3]; sx=70*k
    q=cv2.GaussianBlur(c*w,(0,0),sigmaX=sx,sigmaY=2.5*k)/np.maximum(cv2.GaussianBlur(np.repeat(w,3,-1),(0,0),sigmaX=sx,sigmaY=2.5*k),1e-3); m=np.clip((-10-y)/80,0,1); m=(m*m*(3-2*m))[...,None]*.92*w; a[...,:3]=c*(1-m)+(q*.93+np.array([150,150,120])*.07)*m; sv(a,O+'opt/parade.png')
def trees():
    for n in 'abcdefgh':
        f=O+f'ph_{n}.png'; a=rd(f); H,W=a.shape[:2]; c=a[...,:3]; hs=cv2.cvtColor(c.astype(np.uint8),cv2.COLOR_RGB2HSV).astype(int); leaf=((hs[...,2]>118)&(a[...,3]>120)).astype(np.uint8); leaf=cv2.morphologyEx(leaf,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); d=cv2.distanceTransform(1-leaf,cv2.DIST_L2,5); nz=cv2.GaussianBlur(np.random.RandomState(3).randn(H,W).astype(np.float32),(0,0),4); nz/=nz.std(); lim=5+2.2*nz; core=cv2.erode((a[...,3]>120).astype(np.uint8),np.ones((41,41),np.uint8)); al=np.clip(lim-d+.5,0,1); al=np.maximum(al,cv2.GaussianBlur(core.astype(np.float32),(0,0),3)); a[...,3]*=al; e=np.clip((d-1.5)/3,0,1)[...,None]*(1-core[...,None])*.35; a[...,:3]=c*(1-e)+np.array([22,40,24])*e; sv(a,O+f'opt/ph_{n}.png')
for g in(sys.argv[1:] or ['ports','parade','trees']): globals()[g](); print(g)
