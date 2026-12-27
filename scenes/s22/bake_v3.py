"""s22, version 3: what the living meadow needs. Everything is taken from paint, not drawn: the standing grass is his own painted edge, set down again nearer to us; the hare is the hare of the Florilegium of 1608 (CC0). Processor only, about 20 s.
-> assets/cut/s22/grass/*, hay/horses3, hay/bhead, hare/*, and their corners in parts3v.json"""
import cv2,numpy as np,json,os
cv2.setNumThreads(4); f32=np.float32; D='assets/cut/s22/'; O={}
for d in('grass','hare'): os.makedirs(D+d,exist_ok=True)
G=lambda a,s: cv2.GaussianBlur(np.asarray(a,f32),(0,0),s)
def save(n,rgb,al,o,un=1.):
    """crop to what is there and keep the P corner"""
    al=np.clip(al,0,1); ys,xs=np.where(al>.01); y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1; a=np.dstack([rgb,al*255])[y0:y1,x0:x1]; cv2.imwrite(D+n+'.png',np.clip(a,0,255).astype(np.uint8)); O[n]=[int(o[0]+x0*un),int(o[1]+y0*un)]
def poly(p,shape,o=(0,0),aa=4):
    m=np.zeros((shape[0]*aa,shape[1]*aa),np.uint8); cv2.fillPoly(m,[((np.array(p,float)-o)*aa).round().astype(np.int32)],255); return cv2.resize(m,(shape[1],shape[0]),interpolation=cv2.INTER_AREA).astype(f32)/255
L=cv2.imread('assets/plates/s22/land2.png').astype(f32)        # P = land pixel + (200,-80)
# ------------------------------------------------------------------ standing grass: one painted strip, set down nearer
TOP,BASE=1158,1306; H=BASE-TOP+26
def strip(x0,x1,base,srcs,seed):
    """rgb and height field of a strip of painted grass between P x0 and x1 whose feet stand at y=base. srcs: P x where the paint is taken from, one after another"""
    R=np.random.RandomState(seed); w=x1-x0; rgb=np.zeros((H,w,3),f32); W=np.zeros((H,w),f32); x=-40; i=0
    while x<w:
        sx,flip=srcs[i%len(srcs)]; i+=1; cw=420; s=L[TOP+80:TOP+80+H,sx-200:sx-200+cw]; s=s[:,::-1] if flip else s
        m=(np.clip((np.arange(cw)+1)/60.,0,1) if x>0 else np.ones(cw))[None].repeat(H,0).astype(f32); m=np.clip(m+(G(R.normal(0,1,(H,cw)),2.)*2.2)*(m<1)*(m>0)*.35,0,1)
        a,b=max(0,x),min(w,x+cw); q=slice(a-x,b-x); rgb[:,a:b]=rgb[:,a:b]*(1-m[:,q,None])+s[:,q]*m[:,q,None]; x+=cw-70
    return rgb
def ragged(w,seed,lo,hi):
    """an edge made of blades: a height for each column"""
    R=np.random.RandomState(seed); e=np.zeros(w,f32); x=0
    while x<w:
        k=R.randint(3,8); h=R.uniform(lo,hi); u=np.linspace(-1,1,k); n=min(k,w-x); e[x:x+n]=h*(1-u[:n]**2*.8); x+=k-1
    return e
def block(n,x0,x1,base,srcs,seed,cuts=None,wl=(0,0)):
    rgb=strip(x0,x1,base,srcs,seed); w=x1-x0; Y=np.arange(H,dtype=f32)[:,None].repeat(w,1); X=np.arange(w,dtype=f32)[None].repeat(H,0)
    top=26-ragged(w,seed+1,0,24); foot=H-22+ragged(w,seed+2,-9,13); al=np.clip((Y-top)/16,0,1)*np.clip((foot-Y)/2.5,0,1)
    up=1-Y/H; rgb=rgb*(1-.16*np.clip(1-up*3.2,0,1)[...,None])*np.array([.93,.97,1.0],f32)      # a little darker at the foot: it stands
    lean=(G(np.random.RandomState(seed+3).normal(0,1,(H,w)),3)*11*6+22*np.sin(Y/19.+seed)+16*np.sin(Y/8.3+seed*2)+G(np.random.RandomState(seed+4).normal(0,1,(H,w)),1.2)*6)
    if wl[0]: al*=np.clip((X-wl[0]*(.35+.65*Y/H)+lean*.6)/7,0,1)
    if wl[1]: al*=np.clip((w-X-wl[1]*(.35+.65*Y/H)+lean*.6)/7,0,1)
    ox=x0+np.arange(w); dy=9*np.sin(ox/173.)+6*np.sin(ox/61.+1); mp=(X,Y-dy[None].astype(f32)-0)     # the foot of the grass is no ruled line
    pad=18; rgb=np.pad(rgb,((pad,pad),(0,0),(0,0)),mode='edge'); al=np.pad(al,((pad,pad),(0,0))); X=np.arange(w,dtype=f32)[None].repeat(H+2*pad,0); Y=np.arange(H+2*pad,dtype=f32)[:,None].repeat(w,1); lean=np.pad(lean,((pad,pad),(0,0)),mode='edge'); my=(Y-dy[None]).astype(f32); rgb=cv2.remap(rgb.astype(f32),X,my,1); al=cv2.remap(al.astype(f32),X,my,1); base-=pad
    if cuts is None: save(n,rgb,al,(x0,base-(H-22))); return
    e=[-1e4]+[c-x0 for c in cuts]+[1e4]
    for k in range(len(e)-1): m=np.clip((X-e[k]+lean)/6,0,1)*(1-np.clip((X-e[k+1]+lean)/6,0,1)); save(f'{n}_{k}',rgb,al*m,(x0,base-(H-22)))
SR=[(1330,0),(1760,0),(1950,0),(2560,0),(1500,1),(2300,1),(1640,0)]
RB=[1462,1426,1390,1354]; BB=[1466,1444,1421,1399,1376,1354]
for i,b in enumerate(RB): block(f'grass/r{i}',1384,1900,b,SR[i*2%7:]+SR[:i*2%7],30+i*7,(1562,1716),(30,0))
for i,b in enumerate(BB): block(f'grass/b{i}',2650,3190,b,SR[(i*3+1)%7:]+SR[:(i*3+1)%7],80+i*7,(2770,2880),(0,0))
for i,b in enumerate((1354,1390,1428,1466)): block(f'grass/m{i}',1838+i*16,2700,b,SR[(i*2+2)%7:]+SR[:(i*2+2)%7],150+i*7,None,(26,26))
# ------------------------------------------------------------------ the horses without the grey's head and with a head of his own for the bay
o=json.load(open(D+'parts.json')); h=cv2.imread(D+'hay/horses.png',-1).astype(f32); ho=np.array(o['hay/horses']); sh=h.shape[:2]; rgb,al=h[...,:3].copy(),h[...,3]/255
# grass where the grey's head was painted
ng=poly([(772,1118),(800,1104),(836,1096),(866,1100),(882,1180),(888,1300),(886,1430),(856,1440),(786,1440),(776,1330),(766,1230),(764,1160)],sh,ho); ng=G(ng,2.2)
Y,X=np.mgrid[0:sh[0],0:sh[1]]; px,py=X+ho[0],Y+ho[1]; sx=np.where(px<900,px+128,px)-200; g=cv2.remap(L,sx.astype(f32),(py+80).astype(f32),1); shade=1-.16*np.exp(-((px-800)/70.)**2)[...,None]; g=g*shade
gm=G((py>1180).astype(f32),18)[...,None]; g=g*(.93+.07*gm); rgb=rgb*(1-ng[...,None])+g*ng[...,None]; al=np.maximum(al,ng)
# the bay's head and neck
hp=poly([(300,1040),(330,1000),(356,975),(390,958),(450,952),(505,958),(528,974),(546,970),(556,984),(574,986),(588,1008),(592,1060),(600,1140),(601,1196),(584,1222),(556,1220),(540,1196),(470,1166),(462,1140),(440,1190),(400,1204),(340,1200),(312,1150)],sh,ho)
r,gg,b=h[...,2],h[...,1],h[...,0]; red=((r-b)>34)&((r-gg)>16); dark=(h[...,:3].max(2)<104); m=(red|dark).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(9,9)))*(hp>.5); nl,lb,st,_=cv2.connectedComponentsWithStats(m.astype(np.uint8)); m=(lb==1+np.argmax(st[1:,4])).astype(f32); m=np.clip(G(m,1.1)*1.5-.25,0,1)*hp
soft=np.clip((px-318)/14,0,1); save('hay/bhead',h[...,:3],m*soft*(h[...,3]/255),ho)
rm=G(cv2.dilate((m>.05).astype(np.uint8),np.ones((5,5),np.uint8)),1.)*np.clip((px-352)/22,0,1)       # taken out of the picture from the middle of the neck on
grey=cv2.remap(rgb,(X+44).astype(f32),(Y-6).astype(f32),1); ga=cv2.remap(al,(X+44).astype(f32),(Y-6).astype(f32),1)
low=np.clip((py-1112)/20,0,1); gr=cv2.remap(L,(px-200+560).astype(f32),(py+80+70).astype(f32),1); fill=np.where(((px<560)&(py>1112))[...,None],gr*.9,grey); fa=np.where((px<560)&(py>1112),1.,np.where(px>505,ga,0.)); fa=np.where((py<975)&(px<545),0,fa)
rgb=rgb*(1-rm[...,None])+fill*rm[...,None]; al=al*(1-rm)+fa*rm; spot=G(((px>524)&(px<566)&(py>1180)&(py<1226)&(rgb[...,2]-rgb[...,1]>22)).astype(f32),1.6)*1.8; spot=np.clip(spot,0,1)[...,None]; rgb=rgb*(1-spot)+gr*.9*spot; save('hay/horses3',rgb,al,ho)
# ------------------------------------------------------------------ the hare
C=cv2.imread('research/raw/drolleries/florilegium_f7_snail_dog_hare.jpg')[5650:6250,3550:4400]; hs=C.shape[:2]; lab=cv2.cvtColor(C,cv2.COLOR_BGR2LAB).astype(f32); d=172-lab[...,0]
out=poly([(195,250),(235,245),(262,295),(330,285),(420,300),(520,275),(505,255),(540,205),(556,160),(540,45),(575,45),(612,110),(615,160),(640,170),(700,115),(775,80),(772,110),(700,195),(700,300),(668,385),(745,405),(740,445),(700,475),(560,455),(420,435),(330,432),(300,500),(330,535),(320,560),(270,560),(232,480),(170,530),(185,550),(110,550),(125,510),(140,430),(205,360),(240,335),(205,320),(192,275)],hs)
m=np.clip(d/26,0,1)*(out>.5); mk=(m>.45).astype(np.uint8); mk=cv2.morphologyEx(mk,cv2.MORPH_CLOSE,cv2.getStructuringElement(2,(11,11))); nl,lb,st,_=cv2.connectedComponentsWithStats(mk); mk=(lb==1+np.argmax(st[1:,4])).astype(np.uint8); ff=np.zeros((hs[0]+2,hs[1]+2),np.uint8); inv=1-mk; cv2.floodFill(inv,ff,(0,0),2); mk=np.maximum(mk,(inv==1).astype(np.uint8)); a=np.clip(G(mk,1.3)*1.6-.42,0,1)
c=C.astype(f32); w=(a>.9)&(lab[...,0]<140); fl=np.stack([G(c[...,i]*w,5)/np.maximum(G(w,5),1e-3) for i in range(3)],-1); lt=np.clip((lab[...,0]-128)/22,0,1)[...,None]; c=c*(1-lt)+fl*lt      # specks of bare vellum in the fur are filled, no light rim is left
np.savez_compressed(D+'hare/src.npz',c=c.astype(np.uint8),a=(a*255).astype(np.uint8)); s=(c*a[...,None]+np.array([90,140,70])*(1-a[...,None])).astype(np.uint8)
json.dump(O,open(D+'parts3v.json','w')); 
if __name__=='__main__':
    SC=os.environ.get('SC'); 
    if SC:
        cv2.imwrite(SC+'/hs.png',s); t=np.dstack([rgb*al[...,None]+np.array([200,60,200])*(1-al[...,None])]).astype(np.uint8); bh=h[...,:3]*(m0:=cv2.imread(D+'hay/bhead.png',-1)[...,3].astype(f32)/255)[...,None] if 0 else None; q=cv2.imread(D+'hay/bhead.png',-1).astype(f32); q=(q[...,:3]*q[...,3:]/255+np.array([200,60,200])*(1-q[...,3:]/255)).astype(np.uint8); q=np.pad(q,((0,t.shape[0]-q.shape[0]),(0,0),(0,0))); cv2.imwrite(SC+'/hh.png',np.hstack([t,q]))
