"""Bakes for the flight (s30, shot 5a): python scenes/s30/flight/bake.py [ground|flames|snow|cards]. Writes assets/plates/s30/. Nothing here is drawn by hand: flames = Cloisters Apocalypse (second trumpet), grounds = the paintings of s02, s21, s22, s24 and Bosch."""
import sys,os,json,numpy as np,cv2
from PIL import Image
Image.MAX_IMAGE_PIXELS=None; cv2.setNumThreads(4)
O='assets/plates/s30/'; what=sys.argv[1:] or ['flames','snow','ground','cards']
L=lambda p:np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)
def save(n,a): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n)
def over(a,b):      # b over a, both straight rgba 0..255
    al=b[...,3:]/255; ao=al+a[...,3:]/255*(1-al); rgb=(b[...,:3]*al+a[...,:3]*(a[...,3:]/255)*(1-al))/np.maximum(ao,1e-4); return np.dstack([rgb,ao*255])
def trim(a,m=4):
    ys=np.flatnonzero((a[...,3]>8).any(1)); xs=np.flatnonzero((a[...,3]>8).any(0)); return np.pad(a[ys[0]:ys[-1]+1,xs[0]:xs[-1]+1],((m,m),(m,m),(0,0)))
if 'flames' in what:
    a=L('research/raw/heavenhell/cloisters_second_trumpet.jpg'); a=a[350:890,1180:2080]; hsv=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_RGB2HSV).astype(np.float32); s=hsv[...,1]; h=hsv[...,0]
    k=np.clip((s-88)/50,0,1)*((h<24)|(h>170)); k=cv2.morphologyEx(k.astype(np.float32),cv2.MORPH_CLOSE,np.ones((5,5))); n,lab,st,_=cv2.connectedComponentsWithStats((k>.4).astype(np.uint8)); big=np.isin(lab,[i for i in range(1,n) if st[i,4]>500]); k=k*cv2.dilate(big.astype(np.uint8),np.ones((3,3))); k=cv2.GaussianBlur(k,(0,0),.8)
    f=np.dstack([a[...,:3],k*255]); save('flame_all.png',trim(f)); f=trim(f); H,W=f.shape[:2]; print(W,H)
    # tongues: five pieces with soft sides, the root fading out
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    for i,(x0,x1) in enumerate([(0,.42),(.2,.6),(.42,.82),(.6,1.),(0,1.)]):
        c=(xx/W-(x0+x1)/2)/((x1-x0)/2); q=np.clip((1-np.abs(c)-.0)/.22,0,1) if x1-x0<1 else 1.; base=np.clip((H*.97-yy)/(H*.16),0,1); g=f.copy(); g[...,3]*=q*base; save(f'flame{i}.png',trim(g))
if 'snow' in what:
    P='assets/plates/s24/'
    for n in('oak','ltree'): b=L(P+n+'.png'); s=L(P+f's2_{n}.png'); s[...,3]*=.9; s[...,:3]=np.array([225,232,240]); c=over(b,s); save(f'w_{n}.png',c)
    b=L(P+'house_open.png'); s=L(P+'s2_house.png'); r=L(P+'room.png'); J={n:json.load(open(P+n+'.json')) for n in('house','room','lit')}
    al=s[...,3:]/255; s[...,:3]=np.array([205,214,228])*(.75+.25*s[...,:3].mean(-1,keepdims=True)/255); s[...,3]*=.92; c=over(b,s)
    warm=np.zeros_like(c); l=L(P+'lit2.png'); j=J['lit']; y,x=int(j['y']-J['house']['y']),int(j['x']-J['house']['x']); hh,ww=l.shape[:2]; yy0=max(0,y); print('lit',x,y,l.shape,J)
    if 0<=y<c.shape[0]-hh and 0<=x<c.shape[1]-ww: warm[y:y+hh,x:x+ww]=l
    back=np.zeros_like(c); back[...,:3]=(255,170,60); door=np.zeros(c.shape[:2],np.uint8); inside=(b[...,3]<30); lab=cv2.connectedComponents(inside.astype(np.uint8))[1]; edge=set(np.unique(np.r_[lab[0],lab[-1],lab[:,0],lab[:,-1]])); 
    for i in np.unique(lab):
        if i and i not in edge and (lab==i).sum()>2000: door|=(lab==i).astype(np.uint8)
    back[...,3]=cv2.dilate(door,np.ones((7,7)))*255; c=over(back,c); c=over(c,warm); save('w_house.png',c)
    bg=L(P+'bg2.png'); s=L(P+'s2_bg.png'); print('s2_bg',s[1800:2000,2000:2200].mean((0,1)),bg[1800:2000,2000:2200].mean((0,1)))
if 'ground' in what:
    def tile(a,n=2048,rot=False,flat=1.):
        a=a[...,:3]; 
        if rot: a=np.rot90(a)
        a=cv2.resize(a,(n,n),interpolation=cv2.INTER_AREA if a.shape[0]>n else cv2.INTER_CUBIC); lo=cv2.GaussianBlur(a,(0,0),n/9.); return np.clip(a-flat*(lo-lo.mean((0,1))),0,255)
    G=[]
    w=L('assets/plates/s21/water8.png')[840:1460,900:2700]; G.append(('water',tile(w)))
    m=L('assets/plates/s22/land2.png'); G.append(('hay',tile(m[860:1560,1000:2950])))
    P='assets/plates/s24/'; b=L(P+'bg2.png')[1560:2340,500:2500]; s=L(P+'s2_bg.png')[1560:2340,500:2500]; lum=b[...,:3].mean(-1,keepdims=True)/255; al=s[...,3:]/255; snow=np.array([214,222,236])*(.62+.38*np.clip(lum*1.5,0,1)); k=np.clip(al*1.25,0,1)*np.clip(1.25-np.clip(.42-lum,0,1)*2.4,0,1); G.append(('snow',tile(b[...,:3]*(1-k)+snow*k)))
    G.append(('field',tile(L('assets/plates/s02/field3.png')[90:540,60:1900],rot=True)))
    G.append(('meadow',tile(L('assets/plates/s02/meadow2.png')[430:800,900:4200])))
    G.append(('hell',tile(L('assets/plates/hell3/near_left.png')[640:1240,40:1250])))
    np.save(O+'ground.npy',np.stack([np.dstack([g,np.full(g.shape[:2],255.)]).astype(np.uint8) for _,g in G])); json.dump([n for n,_ in G],open(O+'ground.json','w'))
    save('_ground_check.jpg',np.hstack([cv2.resize(g,(512,512)) for _,g in G]))
