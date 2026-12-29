"""The six who carry his golden statue: the devils of the old vignettes (assets/cut/s25/d*.png, European; horns, tails, beaks), their own arms taken away, both arms put up to the beam.
The raised arm is the hanging arm of d4, turned over and dyed in each one's colour. -> assets/cut/s30/bear/0..5.png   python scenes/s30/bake_bear.py"""
import os,cv2,numpy as np
O='assets/cut/s30/bear/'; os.makedirs(O,exist_ok=True); PAD=140; TOP=70
def load(d): a=cv2.imread(f'assets/cut/s25/{d}.png',-1); s=900/a.shape[0]; return cv2.resize(a,None,fx=s,fy=s,interpolation=cv2.INTER_AREA)
def poly(sh,p): m=np.zeros(sh[:2],np.uint8); cv2.fillPoly(m,[np.array(p,np.int32)],255); return m
src=load('d4'); m=poly(src.shape,[(296,428),(318,440),(364,425),(362,560),(300,690),(262,735),(230,700),(236,640),(280,600),(318,520)]); arm=src.copy(); arm[...,3]=np.minimum(arm[...,3],m); arm[...,3][arm[...,3]<110]=0; arm=arm[410:740,225:366]      # shoulder on top (105,20), hand below (30,300)
def dye(a,c):
    """c: colour (r,g,b) that the middle grey becomes, or None"""
    if c is None: return a
    o=a.copy(); L=cv2.cvtColor(a[...,:3],cv2.COLOR_BGR2GRAY).astype(np.float32)/255; L=np.clip((L-.12)*1.45,0,1)[...,None]; o[...,:3]=np.clip((L*1.9*np.array(c[::-1],np.float32)*.82+.18*a[...,:3]/255.)*255,0,255); return o
def over(b,a):
    k=a[...,3:].astype(np.float32)/255; kb=b[...,3:].astype(np.float32)/255; o=b.astype(np.float32); al=k+kb*(1-k); o[...,:3]=(a[...,:3]*k+o[...,:3]*kb*(1-k))/np.maximum(al,1e-3); o[...,3:]=al*255; return o.astype(np.uint8)
def up(size,sh,hand,c,mir):
    """the arm from the shoulder up to the hand"""
    a=dye(arm,c); a=a[:,::-1] if mir else a; w=a.shape[1]; s0=np.array([w-1-105 if mir else 105,20.]); h0=np.array([w-1-32 if mir else 32,300.]); u,v=h0-s0,np.array(hand,float)-np.array(sh,float); k=np.hypot(*v)/np.hypot(*u); g=np.arctan2(v[1],v[0])-np.arctan2(u[1],u[0]); R=k*np.array([[np.cos(g),-np.sin(g)],[np.sin(g),np.cos(g)]]); t=np.array(sh)-R@s0+np.array([PAD,TOP]); p=a.astype(np.float32); p[...,:3]*=p[...,3:]/255
    q=cv2.warpAffine(p,np.column_stack([R,t]).astype(np.float32),size,flags=cv2.INTER_LINEAR); q[...,:3]/=np.maximum(q[...,3:]/255,1e-3); q=np.clip(q,0,255).astype(np.uint8); e=cv2.dilate(q[...,3],np.ones((7,7),np.uint8)); o=np.zeros_like(q); o[...,:3]=(18,16,24); o[...,3]=e; return over(o,q)
# who: cut away, painted over (his own arms), arm behind (shoulder, hand), arm in front, colour of the body, of the arms
W=[('d1',[[(204,250),(262,262),(292,165),(380,165),(350,365),(204,305)]],[],((110,262),(40,-38)),((178,262),(322,-34)),None,(.62,.42,.25)),
   ('d3',[[(-5,300),(66,310),(92,300),(96,380),(60,470),(-5,470)],[(238,305),(330,290),(330,400),(240,420)]],[[(60,240),(140,300),(192,370),(190,392),(120,365),(84,352),(66,300)],[(120,470),(120,425),(205,385),(250,330),(250,420),(205,445)]],((275,275),(330,-40)),((62,300),(2,-36)),(.22,.40,.38),(.20,.37,.40)),
   ('d4',[[(-5,340),(80,345),(134,440),(146,512),(100,500),(-5,420)],[(296,428),(318,440),(370,425),(370,560),(300,740),(225,735),(238,640),(270,600),(300,520)]],[],((165,370),(62,-34)),((330,385),(408,-34)),(.40,.29,.52),(.38,.28,.50)),
   ('d5',[[(236,235),(300,160),(380,160),(380,260),(300,250),(262,290)],[(-5,330),(92,335),(112,400),(134,412),(80,500),(-5,480)],[(238,360),(320,360),(320,420),(236,420)]],[[(92,345),(150,330),(196,360),(196,420),(150,400),(92,430)],[(140,360),(170,365),(290,205),(270,195)]],((248,285),(326,-36)),((72,300),(-20,-36)),(.55,.13,.12),(.52,.13,.13)),
   ('d9',[[(292,285),(370,285),(370,400),(292,410)]],[[(165,290),(200,285),(235,400),(300,340),(300,400),(220,468),(185,450),(150,380)]],((165,285),(20,-36)),((262,255),(330,-38)),None,(.42,.50,.23)),
   ('d10',[[(296,250),(450,250),(440,420),(318,500),(300,440),(282,300)]],[[(215,300),(275,290),(300,430),(318,490),(275,505),(225,400)]],((150,300),(60,-36)),((240,305),(378,-36)),(.36,.17,.12),(.36,.17,.12))]
for i,(d,cut,paint,back,front,cb,ca) in enumerate(W):
    a=load(d)
    for p in paint:
        k=poly(a.shape,p); k[a[...,3]<128]=0; b=a[...,:3].copy(); b[a[...,3]<128]=cv2.mean(a[...,:3],a[...,3])[:3]; a[...,:3]=cv2.inpaint(b,k,9,cv2.INPAINT_TELEA)
    for p in cut: a[...,3][poly(a.shape,p)>0]=0
    n,l,st,_=cv2.connectedComponentsWithStats((a[...,3]>100).astype(np.uint8)); big=1+np.argmax(st[1:,4]); a[...,3][(l!=big)&(l>0)]=0
    a=dye(a,cb); h,w=a.shape[:2]; size=(w+2*PAD,h+TOP); c=np.zeros((h+TOP,w+2*PAD,4),np.uint8); c[TOP:,PAD:PAD+w]=a; rim=np.zeros_like(c); rim[...,:3]=(18,16,24); rim[...,3]=cv2.dilate(c[...,3],np.ones((7,7),np.uint8)); c=over(rim,c)
    mid=lambda q:q[1][0]>q[0][0]; o=over(up(size,*back,ca,mid(back)),c); o=over(o,up(size,*front,ca,mid(front))); y,x=np.nonzero(o[...,3]>8); cv2.imwrite(O+f'{i}.png',o[y.min():y.max()+1,x.min():x.max()+1]); print(i,d,o[y.min():y.max()+1,x.min():x.max()+1].shape)
