"""What the near shots need, cut out of the same art (nothing is redrawn). python scenes/s14/fine.py, after broken.py
-> assets/cut/s14/fine0..2.png: the upper part of the broken tower (rows 0..900) at 2.5 times its size, its woodcut lines sharp again, its broken edges smooth
   assets/cut/s14/rub0..5.png: pieces of broken wall: several courses of stone, ragged all round, dark on the side away from the light
   assets/cut/s14/divider/legA_s.png: the leg of the dividers with a short arc (the long one stuck out behind his elbow)"""
import cv2,numpy as np,math,sys; cv2.setNumThreads(4)
D='assets/cut/s14/'; K=2.5; r=np.random.default_rng(9)
def crisp(im,k,n=9):
    """enlarge, then draw every edge together (a shock filter): ink lines keep their shape and get their sharpness back"""
    a=im[...,3:].astype('f4')/255; w=cv2.GaussianBlur(a[...,0],(0,0),3)[...,None]; c=im[...,:3].astype('f4'); fill=cv2.GaussianBlur(c*a,(0,0),3)/np.maximum(w,1e-3); c=c*a+fill*(1-a)          # no dark fringe at the edge
    h,l=int(im.shape[0]*k),int(im.shape[1]*k); c=cv2.resize(c,(l,h),interpolation=cv2.INTER_CUBIC); al=cv2.GaussianBlur(cv2.resize(a[...,0],(l,h),interpolation=cv2.INTER_LINEAR),(0,0),2.4)
    e=np.ones((3,3),'u1')
    for i in range(n):
        g=cv2.GaussianBlur(cv2.cvtColor(c.clip(0,255).astype('f4'),cv2.COLOR_BGR2GRAY),(0,0),2.0); q=cv2.Laplacian(g,cv2.CV_32F,ksize=3); s=np.tanh(q/1.2)[...,None]*.34; c=c+np.where(s<0,(cv2.dilate(c,e)-c)*-s,(cv2.erode(c,e)-c)*s)
    c+=cv2.GaussianBlur(r.normal(0,1,(h,l)).astype('f4'),(0,0),.8)[...,None]*4.5          # the grain of the paper, as fine as on the figure
    al=np.clip((al-.5)/.30+.5,0,1); return np.dstack([c.clip(0,255),al*255]).astype('u1')
def piece(im,c,w,h,k=2.):
    """a lump of wall: a crooked outline that follows the courses of stone"""
    n=13; a=np.sort((np.arange(n)+r.uniform(-.35,.35,n))/n*2*math.pi); R=r.uniform(.70,1.,n); P=np.c_[c[0]+w/2*R*np.sign(np.cos(a))*np.abs(np.cos(a))**.7,c[1]+h/2*R*np.sign(np.sin(a))*np.abs(np.sin(a))**.7]; q=[]
    for A,B in zip(P,np.roll(P,-1,0)): q+=[A,np.array([B[0]+r.normal()*3,A[1]+r.normal()*3]) if r.random()<.6 else (A+B)/2+r.normal(size=2)*4]
    q=np.array(q); x0,y0=int(q[:,0].min())-4,int(q[:,1].min())-4; x1,y1=int(q[:,0].max())+4,int(q[:,1].max())+4; s=im[y0:y1,x0:x1].copy(); s[...,3]=255; s=crisp(s,k,7).astype('f4'); H,W=s.shape[:2]; m=np.zeros((H*2,W*2),'u1'); Q=((q-(x0,y0))*k*2).astype(int); cv2.fillPoly(m,[Q],255); m=cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype('f4')/255
    up=cv2.warpAffine(m,np.array([[1,0,-15],[0,1,-19]],'f4'),(W,H)); side=np.clip(m-up,0,1)[...,None]; s[...,:3]=s[...,:3]*(1-side)+(s[...,:3]*.30+np.array((16,24,40.)))*side          # the broken side
    ed=(cv2.dilate(m,np.ones((3,3),'u1'))-cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))))[...,None]; s[...,:3]=s[...,:3]*(1-ed)+np.array((22,30,46.))*ed; s[...,3]=m*255; return s.clip(0,255).astype('u1')
if __name__=='__main__':
    for i,n in enumerate(['tower_broken','tower_b1','tower_b2']): cv2.imwrite(D+f'fine{i}.png',crisp(cv2.imread(D+n+'.png',-1)[:900],K))
    t=cv2.imread(D+'tower_dial.png',-1); P=[piece(t,*a) for a in[((870,610),250,170),((290,610),190,250),((590,960),210,120),((230,880),150,110),((850,700),120,90),((370,560),110,130)]]
    for i,q in enumerate(P): cv2.imwrite(D+f'rub{i}.png',q)
    for i in(0,1): cv2.imwrite(D+f'chunkf{i}.png',crisp(cv2.imread(D+f'chunk{i}.png',-1),K))
    a=cv2.imread(D+'divider/legA.png',-1); H,W=a.shape[:2]; yy,xx=np.mgrid[:H,:W].astype('f4'); q=.4415; hx,hy=871*q,52*q; d=np.hypot(xx-hx,yy-hy); leg=math.atan2(2579-52,8-871); an=(leg-np.arctan2(yy-hy,xx-hx)); k=np.clip((math.radians(25)-an)/math.radians(.6),0,1); k=np.where((d>440)&(d<600)&(xx>hx-300),k,1.); a[...,3]=(a[...,3]*k).astype('u1'); cv2.imwrite(D+'divider/legA_s.png',a)
    def on(v,h): v=v.astype('f4'); v=(v[...,:3]*(v[...,3:]/255)+np.array((70,140,210.))*(1-v[...,3:]/255)).astype('u1'); return cv2.resize(v,(int(v.shape[1]*h/v.shape[0]),h),interpolation=cv2.INTER_AREA)
    if len(sys.argv)>1: cv2.imwrite(sys.argv[1],np.hstack([on(q,420) for q in P]+[on(a,420)])); f=on(cv2.imread(D+'fine2.png',-1),2250); cv2.imwrite(sys.argv[1].replace('.jpg','_t.jpg'),f[:1100,900:2835])
