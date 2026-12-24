"""the painted worlds behind the peoples: gold clouds, pines, hills, waves (two Kano school screens), rocks with blossom (a Shahnama page), the arch with birds (an Ethiopian canon table).
.venv/Scripts/python.exe scenes/s12/bake_world.py [names] [--sheet out.jpg]   -> assets/cut/s12/w/*.png"""
import cv2,sys,os; import numpy as np; cv2.setNumThreads(4)
O='assets/cut/s12/w/'; RAW='research/raw/'; os.makedirs(O,exist_ok=True); SRC=dict(Y='s12/yashima_screen',I='s12/ichinotani_screen',D='asia/white_div_shahnama',E='africa_americas/w838_canon_table_birds'); _c={}
def src(k):
    if k not in _c: _c[k]=cv2.imread(RAW+SRC[k]+'.jpg')
    return _c[k]
ss=lambda x,a,b:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def joins(k,im,x0,js,r=30):
    """the dark hinges of the folding screen are closed: each side is stretched over them with the texture of its neighbour"""
    for j in js:
        c=j-x0
        if c<-r or c>im.shape[1]+r: continue
        a,b=max(0,c-r),min(im.shape[1],c+r); n=b-a
        if n<=0: continue
        L=im[:,max(0,a-n):a][:,::-1] if a>=n else None; R=im[:,b:b+n][:,::-1] if b+n<=im.shape[1] else None; u=ss(np.arange(n),0,n-1)[None,:,None]
        im[:,a:b]=R if L is None else L if R is None else (L*(1-u)+R*u)
    return im
JO=dict(Y=(1862,3672,5486,7306,9122),I=(1657,3472,5290,7116,8938))
def crop(k,b): x0,y0,x1,y1=b; im=src(k)[y0:y1,x0:x1].astype(np.float32).copy(); return joins(k,im,x0,JO.get(k,())) 
def clean(m,o=9,keep=1,hole=4000):
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_OPEN,np.ones((o,o),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(m); i=np.argsort(-s[1:,4])[:keep]+1; m=np.isin(l,i).astype(np.uint8)
    n,l,s,_=cv2.connectedComponentsWithStats(1-m); 
    for j in range(1,n):
        if s[j,4]<hole: m[l==j]=1
    return m
def soft(m,r=1.6,grow=0.): a=cv2.GaussianBlur(m.astype(np.float32),(0,0),r); return np.clip((a-.5+grow)*2.+.5,0,1)
def lab(im): return cv2.cvtColor((im/255).astype(np.float32),cv2.COLOR_BGR2LAB)
def fade(a,t=0,b=0,l=0,r=0,wob=0.,seed=1):
    h,w=a.shape; y,x=np.mgrid[0:h,0:w].astype(np.float32); n=cv2.resize(cv2.GaussianBlur(np.random.default_rng(seed).normal(0,1,(h//16+1,w//16+1)).astype(np.float32),(0,0),6),(w,h)); n/=n.std()+1e-6; y=y+n*wob; x=x+n*wob
    if t: a=a*ss(y,0,t)
    if b: a=a*ss(h-y,0,b)
    if l: a=a*ss(x,0,l)
    if r: a=a*ss(w-x,0,r)
    return a
def save(n,im,a,k=1.,trim=True):
    if trim: ys,xs=np.where(a>.02); s=np.s_[ys.min():ys.max()+1,xs.min():xs.max()+1]; im,a=im[s],a[s]
    p=np.dstack([im*a[...,None],a*255]); 
    if k!=1: p=cv2.resize(p,None,fx=k,fy=k,interpolation=cv2.INTER_AREA)
    al=np.maximum(p[...,3:]/255,1e-3); cv2.imwrite(O+n+'.png',np.dstack([p[...,:3]/al,p[...,3]]).clip(0,255).astype(np.uint8),[16,3]); print(n,p.shape[:2])
def gold(L): return (L[...,0]>58)&(L[...,1]>-5)&(L[...,2]>6)
def poly(shape,P,off=(0,0)): m=np.zeros(shape[:2],np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)-np.array(off)],1); return m
def cloud1():
    b=(150,1130,1800,2120); im=crop('I',b); m=clean(gold(lab(im)),15,1,20000); save('cloud1',im,fade(soft(m),b=330,l=260,r=200,wob=40),1.)
def band():
    b=(60,40,3440,560); im=crop('I',b); m=clean(gold(lab(im))&(np.mgrid[0:520,0:3380][0]<470),15,1,9000); save('band',im,fade(soft(m),l=120,r=120,wob=20),.8)
def cloud3():
    b=(7340,300,10340,1330); im=crop('Y',b); L=lab(im); m=clean(gold(L)|(L[...,0]>40)&(L[...,1]<-4)&(np.mgrid[0:1030,0:3000][1]<2050),15,1,60000); save('cloud3',im,fade(soft(m),b=330,l=420,t=60,wob=40),.8)
def cloud4():
    b=(7180,1740,10560,2560); im=crop('I',b); m=clean(gold(lab(im)),21,1,9000); save('cloud4',im,fade(soft(m),b=300,l=300,r=300,wob=40),.8)
def hills():
    b=(3690,215,7290,1640); im=crop('Y',b); a=np.ones(im.shape[:2],np.float32); save('hills',im,fade(a,t=120,b=520,l=420,r=300,wob=60),.75)
def hillsL():
    b=(1880,215,3660,1330); im=crop('Y',b); a=np.ones(im.shape[:2],np.float32); save('hillsL',im,fade(a,t=160,b=420,l=300,r=380,wob=60),.75)
def green():
    b=(4330,1000,7100,2330); im=crop('I',b); L=lab(im); m=clean((L[...,1]<-6)&(L[...,0]<62)&(poly(im.shape,[(4330,1700),(5000,1060),(5900,980),(6300,1300),(6800,1500),(7100,1800),(7100,2250),(6100,2330),(5000,2000),(4400,1800)],b[:2])>0),9,1,60000); save('green',im,soft(m),.8)
def grove():
    b=(205,1530,1845,2720); im=crop('Y',b); L=lab(im); d=ss(L[...,0],74,60); g=ss(-L[...,1],2,8); a=np.clip(np.maximum(d,g),0,1); m=poly(im.shape,[(200,1530),(1845,1530),(1845,2060),(1500,2130),(1400,2360),(1330,2560),(700,2720),(205,2720)],b[:2]); n,l,s,_=cv2.connectedComponentsWithStats((a>.5).astype(np.uint8)); k=np.isin(l,[i for i in range(1,n) if s[i,4]>500]); k=cv2.dilate(k.astype(np.uint8),np.ones((5,5))); save('grove',im,a*m*k)
def pine2():
    b=(5380,1380,6320,2280); im=crop('Y',b); L=lab(im); d=ss(L[...,0],70,54); g=ss(-L[...,1],3,9); a=np.clip(np.maximum(d,g),0,1); m=poly(im.shape,[(5380,1700),(5560,1380),(6010,1380),(6060,1700),(6320,1800),(6250,2210),(5900,2170),(5700,2280),(5480,2240),(5380,1900)],b[:2]); n,l,s,_=cv2.connectedComponentsWithStats((a*m>.5).astype(np.uint8)); k=np.isin(l,[i for i in range(1,n) if s[i,4]>400]); k=cv2.dilate(k.astype(np.uint8),np.ones((5,5))); save('pine2',im,a*m*k)
def pine3():
    b=(9400,3450,10590,4500); im=crop('I',b); L=lab(im); g=ss(-L[...,1],3,9); d=ss(L[...,0],62,46); a=np.clip(np.maximum(g,d),0,1); m=poly(im.shape,[(9400,3800),(9900,3480),(10560,3500),(10560,4060),(10250,4480),(9800,4440),(9520,4040)],b[:2]); n,l,s,_=cv2.connectedComponentsWithStats((a*m>.5).astype(np.uint8)); k=np.isin(l,[i for i in range(1,n) if s[i,4]>900]); k=cv2.dilate(k.astype(np.uint8),np.ones((5,5))); save('pine3',im,a*m*k)
def waves():
    """open water with crests, from the lower middle of the screen; one long strip: a piece and its mirror"""
    b=(2230,3760,3640,4660); im=crop('Y',b); a=im[60:560]; w2=crop('Y',(220,2960,1100,3200)); t=np.concatenate([a,a[:,::-1]],1); t=np.concatenate([t,t],1); q=np.ones(t.shape[:2],np.float32); cv2.imwrite(O+'waves_raw.png',a); save('waves',t,fade(q,t=0),.55)
def shore():
    """the shoreline: gold sand, a dark hem, foam and waves; everybody of the night parade walks on it"""
    b=(205,2480,1860,3230); im=crop('Y',b); save('shore_raw',im,np.ones(im.shape[:2],np.float32))
def rocks():
    im=crop('D',(860,2180,3500,4860)); L=lab(im); c=L-np.array([88,2,20],np.float32); d=np.sqrt((c**2*np.array([1,1.4,1.])).sum(2)); m=clean(cv2.GaussianBlur((d>22).astype(np.float32),(0,0),3)>.42,7,1,60000)
    save('rocks_all',im,soft(m,1.4))
def arch():
    im=crop('E',(60,120,2800,1640)); save('arch_raw',im,np.ones(im.shape[:2],np.float32),.7)
if __name__=='__main__':
    a=[x for x in sys.argv[1:] if not x.startswith('--') and not x.endswith('.jpg')] or ['cloud1','band','cloud3','cloud4','hills','hillsL','green','grove','pine2','pine3','waves','shore','rocks','arch']
    for n in a: globals()[n]()
    if '--sheet' in sys.argv:
        F=[]
        for f in sorted(os.listdir(O)):
            i=cv2.imread(O+f,-1); i=i if i.ndim==3 and i.shape[2]==4 else np.dstack([i,np.full(i.shape[:2],255,np.uint8)]); h,w=i.shape[:2]; k=min(600/w,330/h); i=cv2.resize(i,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); al=i[...,3:]/255.; c=np.full((350,610,3),(150,110,150),np.uint8); c[18:18+i.shape[0],:i.shape[1]]=(i[...,:3]*al+np.array((150,110,150))*(1-al)).astype(np.uint8); cv2.putText(c,f'{f} {w}x{h}',(4,13),0,.42,(255,255,255),1); F.append(c)
        while len(F)%4: F.append(np.zeros_like(F[0]))
        cv2.imwrite(sys.argv[sys.argv.index('--sheet')+1],np.vstack([np.hstack(F[i:i+4]) for i in range(0,len(F),4)]),[1,88])
