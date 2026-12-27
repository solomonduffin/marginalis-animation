"""five-sided panels of stained glass, put together from REAL pieces: vine leaves, trefoils and scroll-work cut from photographs of panels of 1200 to 1440 (Cleveland, CC0). No figure and no letter.
python scenes/s40/glass.py   -> assets/plates/s40/glass_<colour><0..2>.png (no alpha: Blender would multiply it in) + goldworn.jpg"""
import numpy as np,cv2,os,shutil; cv2.setNumThreads(4)
R='research/raw/solid3/glass_'; O=os.environ.get('GOUT','assets/plates/s40/'); S=1024; rng=np.random.default_rng(11); T72=2*np.pi/5
def lum(f,b,flip=False):
    a=cv2.imread(R+f+'.jpg')[b[1]:b[3],b[0]:b[2]].astype(np.float32).max(-1); a=a[:,::-1] if flip else a; lo,hi=np.percentile(a,3),np.percentile(a,92); return np.clip((a-lo)/(hi-lo),0,1.12)
# pictures: (array, centre x, y, turn in degrees so that the tip looks up, half height in pixels)
LEAF=[(lum('g',(640,700,1010,1090)),205,170,135,175),(lum('g',(1030,700,1400,1090)),150,185,-135,175),(lum('g',(660,1390,1010,1760)),170,190,45,170),(lum('g',(1030,1390,1400,1760)),170,190,-45,170)]
FOUR=[(lum('g',(860,1070,1190,1400)),163,163,0,150)]; TREF=[(lum('g',(515,685,680,880)),80,85,8,85),(lum('g',(280,1190,450,1390)),88,90,-8,85)]
SCR=[(lum('e',(215,690,480,1290)),130,300,0,230),(lum('e',(1330,720,1560,1250)),115,270,0,210),(lum('e',(1820,820,2060,1250)),120,210,0,190)]
STR=[(lum('d',(2130,1110,2230,1500)),50,190,0,150),(lum('d',(1290,740,1450,1090)),80,170,0,150)]
TINT=dict(ruby=(205,10,20),deep=(150,4,16),blue=(18,42,200),sky=(40,140,215),green=(14,130,66),gold=(240,168,34),white=(206,202,176),plum=(120,26,92),night=(10,20,120),flame=(226,24,20),amber=(214,104,14))
Y,X=np.mgrid[:S,:S].astype(np.float32); c=S/2; x=(X-c)/c; y=(c-Y)/c; r=np.hypot(x,y); th=np.arctan2(x,y); sv=np.floor(np.mod(th/T72+.5,5)).astype(int); se=np.floor(np.mod(th/T72,5)).astype(int)
pent=r*np.cos((np.mod(th/T72,1)-.5)*T72)/np.cos(np.pi/5); V=[k*T72 for k in range(5)]; Eg=[(k+.5)*T72 for k in range(5)]
class Panel:
    def __init__(s): s.A=np.zeros((S,S,3),np.float32); s.L=np.zeros((S,S),np.int32); s.n=0
    def put(s,m,pic,tint,at=0.,rad=0.,size=.2,turn=0.,gam=1.,br=1.,flip=False,floor=.07):
        """fill the mask m with a picture that stands at (angle at, radius rad), its tip away from the middle; size: half height"""
        a,px,py,rot,hh=pic; ca,sa=np.cos(at),np.sin(at); u=(x*ca-y*sa); v=(x*sa+y*ca)-rad; u=-u if flip else u; t=np.radians(rot+turn); k=hh/size; U=(u*np.cos(t)+v*np.sin(t))*k; W=(-u*np.sin(t)+v*np.cos(t))*k
        q=cv2.remap(a,(px+U).astype(np.float32),(py-W).astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT_101)**gam; t=np.array(TINT[tint],np.float32)*rng.uniform(.80,1.12)*br; q=q[...,None]; col=t*(floor+(1-floor)*q)+np.clip(q-.80,0,1)*np.array((255,250,225))*.35
        s.A[m]=col[m]; s.n+=1; s.L[m]=s.n
    def plain(s,m,tint,br=1.): s.put(m,STR[rng.integers(2)],tint,rng.uniform(0,6),0,.5,br=br,gam=.35)
def loc(at,rad): ca,sa=np.cos(at),np.sin(at); return x*ca-y*sa,(x*sa+y*ca)-rad
def border(P,sc,n,pearl=True):
    m=pent>.865; i=np.floor(np.mod(th/(2*np.pi)+.5/n,1)*n).astype(int)
    for k in range(n): P.plain(m&(i==k),sc[k%len(sc)],.95)
    if pearl: m=(pent>.80)&(pent<=.865); P.plain(m,'white',.9); w=np.mod(th/(2*np.pi)*n*3,1)-.5; d=np.hypot(w*2*np.pi*r/(n*3),pent-.8325); P.A[m&(d>.0235)]*=.05
def ground(P,tint,mask,k=5,size=.42):
    for i in range(k): P.put(mask&(sv==i),SCR[(i+rng.integers(3))%3],tint,V[i],.42,size,turn=rng.uniform(-14,14),gam=.55,flip=bool(i%2),floor=.20,br=1.12)
def rose(sc):
    g,pt,ac,bd=sc; P=Panel(); ground(P,g,pent<=1.5)
    for i,a in enumerate(Eg):
        u,v=loc(a,.52); P.put(np.hypot(u/.125,v/.155)<1,TREF[i%2],ac,a,.53,.13)
    for i,a in enumerate(V):
        u,v=loc(a,.475); w=.180*np.clip(1-(np.abs(v)/.30)**2.4,0,1)**.62; w=w*(1-.18*v/.3); P.put(np.abs(u)<w,LEAF[i%4],pt,a,.45,.27,gam=.9)
    m=r<.235; P.plain(m,ac); m=r<.185; P.put(m,FOUR[0],'white' if pt!='white' else ac,0,0,.20,turn=0); border(P,bd,20); return P
def wheels(sc):
    g,pt,ac,bd=sc; P=Panel(); ground(P,g,pent<=1.5,size=.36)
    for i,a in enumerate(V):
        u,v=loc(a,.67); w=.10*np.clip(1-np.abs(v/.17)**1.6,0,1); P.put(np.abs(u)<w,TREF[i%2],ac,a,.66,.15)
    for i,a in enumerate(Eg):
        u,v=loc(a,.485); d=np.hypot(u,v); P.plain(d<.235,'white' if i%2 or ac=='white' else ac); an=np.arctan2(u,v); q=np.hypot((np.mod(an/(2*np.pi)*18,1)-.5)*2*np.pi*.21/18,d-.21); P.A[(d<.235)&(q>.026)]*=.07; P.put(d<.180,LEAF[(i*3)%4],pt,a,.485,.20,turn=0,gam=.9)
    for i in range(5):
        u,v=loc(V[i],.22); w=.105*np.clip(1-np.abs(v/.22)**1.5,0,1); P.put(np.abs(u)<w,TREF[i%2],bd[0],V[i],.24,.18)
    P.put(r<.115,FOUR[0],ac,0,0,.13); border(P,bd,25); return P
def cinq(sc):
    g,pt,ac,bd=sc; P=Panel(); ground(P,bd[0] if bd[0]!=g else ac,pent<=1.5,size=.30); lob=.53+.135*np.abs(np.cos(th*2.5))**.8+0*r
    for i,a in enumerate(V): u,v=loc(a,.735); P.put(np.hypot(u,v)<.075,TREF[i%2],ac,a,.735,.085)
    m=r<lob+.055
    for i in range(5): P.plain(m&(sv==i),'white')
    P.A[m&(np.abs(r-lob-.027)>.010)&(np.abs(r-lob-.027)<.016)]*=.15
    m=r<lob; ground(P,g,m,size=.33)
    for i,a in enumerate(V): u,v=loc(a,.36); w=.15*np.clip(1-(np.abs(v)/.215)**2,0,1)**.6; P.put(np.abs(u)<w,LEAF[(i*2+1)%4],pt,a,.35,.21,gam=.9)
    P.plain(r<.165,'white'); P.A[(r<.165)&(r>.125)&(np.abs(np.mod(th/(2*np.pi)*14,1)-.5)>.33)]*=.05; P.put(r<.125,FOUR[0],ac,0,0,.14); border(P,bd,15,False); return P
SCH=dict(ruby=[('ruby','flame','gold',('ruby','gold','ruby','flame')),('ruby','gold','white',('flame','deep','gold')),('ruby','flame','gold',('deep','ruby','gold'))],
 blue=[('blue','sky','gold',('blue','night','blue')),('blue','sky','gold',('night','blue','blue')),('blue','gold','sky',('night','blue','night'))],
 sky=[('sky','blue','gold',('sky','blue','sky')),('sky','sky','white',('blue','sky')),('sky','blue','white',('sky','blue','sky'))],
 green=[('green','gold','gold',('green','green','blue')),('green','green','gold',('green','night')),('green','gold','green',('green','night','green'))],
 gold=[('gold','amber','blue',('amber','gold','amber')),('amber','gold','gold',('gold','amber')),('gold','amber','white',('amber','amber','gold'))])
# ---- small beasts, drawn as a glass painter does it: brown brush lines on white glass, a lead round the outline, yellow stain in the light places. All are cut-outs that are in the film already
BE=dict(finch='s18/finch',bee='s18/bee_eater',goose='gags/_goose',snail='hell3/snail',owl='s03/raw/owl',stag='s03/raw/stag',wing='s05/bird2',dive='s05/bird3',rise='s05/bird5',jay='s05/bird7',swan='s02/swan1',horse='s02/whitehorse')
def beast(sc,name,tint='white',R0=.66,flip=False):
    g,pt,ac,bd=sc; P=Panel(); ground(P,g,pent<=1.5,size=.34)
    for i,a in enumerate(V): u,v=loc(a,.79); P.put(np.hypot(u/.8,v)<.065,TREF[i%2],ac,a,.79,.08)
    P.plain(r<R0+.05,'gold' if ac!='gold' else 'white'); w=np.mod(th/(2*np.pi)*34,1)-.5; P.A[(r<R0+.05)&(r>R0+.012)&(np.hypot(w*2*np.pi*(R0+.03)/34,r-R0-.031)>.022)]*=.10
    m=r<R0; ground(P,bd[0],m,size=.26)
    a=cv2.imread('assets/cut/'+BE[name]+'.png',-1); ys,xs=np.where(a[...,3]>60); a=a[ys.min():ys.max()+1,xs.min():xs.max()+1]; a=a[:,::-1] if flip else a; k=1.62*R0*c/np.hypot(*a.shape[:2])*1.06; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).astype(np.float32); al=np.zeros((S,S),np.float32); l=np.zeros((S,S),np.float32); y0,x0=S//2-a.shape[0]//2,S//2-a.shape[1]//2
    al[y0:y0+a.shape[0],x0:x0+a.shape[1]]=a[...,3]/255; q=a[...,:3].mean(-1)*(a[...,3]/255); l[y0:y0+a.shape[0],x0:x0+a.shape[1]]=q; o=al>.5; lo,hi=np.percentile(l[o],6),np.percentile(l[o],88); bl=cv2.GaussianBlur(l,(0,0),9)/np.maximum(cv2.GaussianBlur(al,(0,0),9),.05); d=np.clip(.80+(l-bl)/55.+.38*((l-lo)/(hi-lo)-.55),0.10,1.1)
    col=np.array(TINT[tint],np.float32)*(d[...,None]**np.array([.9,1.25,1.9])); st_=np.clip((cv2.GaussianBlur(rng.normal(size=(S,S)).astype(np.float32),(0,0),60)*70),0,1)[...,None]; col=col*(1-.75*st_)+col*np.array([1.05,.74,.18])*.75*st_*1.1
    P.A=np.where(o[...,None],col,P.A).astype(np.float32); P.n+=1; P.L[o]=P.n; border(P,bd,20); return P
def leafy(sc):
    """one great vine leaf"""
    g,pt,ac,bd=sc; P=Panel(); ground(P,g,pent<=1.5,size=.40)
    for i,a in enumerate(Eg): u,v=loc(a,.60); P.put(np.hypot(u,v)<.095,TREF[i%2],ac,a,.60,.105)
    lob=.40+.20*np.abs(np.cos(th*2.5))**1.3
    for i,a in enumerate(V): P.put((r<lob)&(sv==i),LEAF[(i*3)%4],pt,a,.33,.30,gam=.85)
    P.plain(r<.15,ac); P.put(r<.11,FOUR[0],'white',0,0,.12); border(P,bd,20); return P
def finish(P,bold):
    """leads, grime, the brush; bold: the same panel for a small pane, few clear pieces, broad black leads, no fine drawing"""
    L=P.L; A=P.A.copy()
    if bold:
        n=P.n+1; cnt=np.maximum(np.bincount(L.ravel(),minlength=n),1); mean=np.stack([np.bincount(L.ravel(),A[...,k].ravel(),n) for k in range(3)],1)/cnt[:,None]; mean*=1.30; small=cnt<2200; mean[small]*=.25; A=(mean[L]*.8+cv2.GaussianBlur(A,(0,0),9)*.25).astype(np.float32); A[pent>.80]*=.10
    else: A*=(1-.62*np.clip((pent-.80)/.12,0,1))[...,None]      # the rim of every pane is deep, so that the light sits in the middle
    A*=np.clip(1.22-.55*r**2,.4,1.3)[...,None]
    ed=np.zeros((S,S),np.uint8)
    for ax in(0,1): ed|=(np.roll(L,1,ax)!=L).astype(np.uint8)
    d=cv2.distanceTransform(1-ed,cv2.DIST_L2,5); w=11. if bold else 6.8; lead=np.clip((w+1.6*nz-d)/1.6,0,1); grime=np.exp(-d/(20. if bold else 15.))*.66; A=A*(1-grime[...,None])*(1+(.02 if bold else .10)*fine+.16*cloud)[...,None]; hl=np.clip(1-np.abs(d-2.2)/2,0,1)*np.clip(nz,0,1)*14; A=A*(1-lead[...,None])+(np.array([7,6,5.])+hl[...,None])*lead[...,None]
    return A.clip(0,255).astype(np.uint8)[...,::-1]
CELL=768; COLS=4      # an atlas has 4 x 2 panels: three flowers, one leaf, a second set of flowers or beasts
if __name__=='__main__':
    os.makedirs(O,exist_ok=True); f_=lambda s_:cv2.GaussianBlur(rng.normal(size=(S,S)).astype(np.float32),(0,0),s_); nz,fine,cloud=f_(10)*20,f_(1.2)*2.6,f_(45)*110; sh=[]
    B=dict(ruby=[('stag','white'),('jay','white'),('owl','white'),('goose','white')],blue=[('finch','white'),('snail','white'),('wing','white'),('swan','white')],sky=[('dive','white'),('rise','white'),('horse','white'),('owl','white')],green=[('goose','white'),('jay','white'),('stag','white'),('snail','white')],gold=[('owl','white'),('bee','white'),('horse','white'),('stag','white')])
    for col,sc in SCH.items():
        gd=dict(ruby=[('ruby','flame','gold',('deep','ruby'))],blue=[('night','sky','gold',('green','night'))],sky=[('blue','sky','gold',('night','blue'))],green=[('green','gold','gold',('blue','green'))],gold=[('amber','gold','blue',('blue','amber'))])[col][0]
        PS=[rose(sc[0]),wheels(sc[1]),cinq(sc[2]),leafy(sc[1])]+[beast(gd,n_,t_,flip=bool(k%2)) for k,(n_,t_) in enumerate(B[col])]
        for nm,bold in(('atlas',0),('bold',1)):
            T=[cv2.resize(finish(P,bold),(CELL,CELL),interpolation=cv2.INTER_AREA) for P in PS]; at=np.concatenate([np.concatenate(T[k:k+COLS],1) for k in(0,4)],0); cv2.imwrite(f'{O}{nm}_{col}.png',at); sh.append(cv2.resize(at,(1000,500),interpolation=cv2.INTER_AREA))
    cv2.imwrite(os.environ.get('SHEET','logs/s40_glass.jpg'),np.concatenate([np.concatenate(sh[k:k+2],1) for k in range(0,10,2)],0),[1,88])
