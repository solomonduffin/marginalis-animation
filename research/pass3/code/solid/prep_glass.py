"""five-sided stained glass panels, put together from real pieces of glass of 1200 to 1440 -> glass_<colour><design>.png (RGB, A = lead)"""
import numpy as np; from PIL import Image,ImageDraw; from scipy import ndimage as nd
R='research/raw/solid3/'; O='out/check/solid/tex/'; S=900; rng=np.random.default_rng(4)
SRC=dict(ruby=[('glass_d',(1965,2120,2085,2960)),('glass_d',(235,1960,365,2860))],blue=[('glass_e',(230,930,480,1440)),('glass_e',(1650,740,1880,1560))],sky=[('glass_d',(1530,1330,1740,2000))],green=[('glass_d',(410,1230,630,1580)),('glass_e',(330,2060,560,2420))],gold=[('glass_d',(450,2430,690,2900))],white=[('glass_f',(700,900,1000,1100)),('glass_e',(740,300,1000,380))],plum=[('glass_e',(1010,2850,1250,3100))])
P={}
for k,L in SRC.items():
    P[k]=[]
    for f,b in L:
        a=np.asarray(Image.open(R+f+'.jpg').convert('RGB').crop(b)).astype(np.float32); t=dict(ruby=(196,20,24),blue=(26,50,196),sky=(40,130,205),green=(28,128,70),gold=(228,168,44),white=(226,222,196),plum=(128,40,92))[k]; l=a.mean(-1); hi=np.percentile(l,85)+1e-3; l=np.clip(l/hi,0,1.35); a=.45*a*(np.array(t).max()/max(np.percentile(a.max(-1),85),1))+.55*l[...,None]*np.array(t); reps=[int(np.ceil(700/x)) for x in a.shape[:2]]; rows=[np.concatenate([a if (i+j)%2==0 else a[:,::-1] for i in range(reps[1])],1) for j in range(reps[0])]; P[k].append(np.concatenate([r if j%2==0 else r[::-1] for j,r in enumerate(rows)],0)[:700,:700].clip(0,255))
c=S/2; Y,X=np.mgrid[:S,:S]; x=(X-c)/c; y=(c-Y)/c; r=np.hypot(x,y); th=np.arctan2(x,y)
a5=(np.mod(th/(2*np.pi/5)+.5,1)-.5)*(2*np.pi/5); pent=r*np.cos((np.mod(th/(2*np.pi/5),1)-.5)*(2*np.pi/5))/np.cos(np.pi/5)     # 1 at the edge of the pentagon
def design(k):
    """label map"""
    if k==0:
        L=np.zeros((S,S),int); sec=np.floor(np.mod(th/(2*np.pi/5)+.5,5)).astype(int); L[:]=10+sec; e=np.floor(np.mod(th/(2*np.pi/5),5)).astype(int); m=pent>.72; L[m]=20+e[m]
        lx=np.sin(a5)*r; ly=np.cos(a5)*r; pet=(lx/.17)**2+((ly-.44)/.24)**2<1; L[pet]=30+sec[pet]; L[r<.19]=1; m=pent>.87; pe=(np.floor(np.mod(th/(2*np.pi),1)*25)).astype(int); L[m]=100+pe[m]; return L
    L=np.zeros((S,S),int); sec=np.floor(np.mod(th/(2*np.pi/5),5)).astype(int); b5=(np.mod(th/(2*np.pi/5),1)-.5)*(2*np.pi/5); lx=np.sin(b5)*r; ly=np.cos(b5)*r; L[:]=10+sec+5*(lx>0); rd=np.hypot(lx,ly-.50)<.205; L[rd]=30+sec[rd]; rd=np.hypot(lx,ly-.50)<.10; L[rd]=50+sec[rd]; L[r<.30]=60+np.floor(np.mod(th/(2*np.pi/10),10)).astype(int)[r<.30]; L[r<.13]=1; m=pent>.86; pe=(np.floor(np.mod(th/(2*np.pi),1)*20)).astype(int); L[m]=100+pe[m]; return L
SCH=dict(ruby=[('ruby','ruby','blue','gold','white'),('ruby','blue','gold','ruby','white')],blue=[('blue','sky','ruby','gold','white'),('blue','ruby','white','blue','gold')],gold=[('gold','ruby','white','blue','blue'),('gold','green','gold','ruby','white')],green=[('green','green','gold','ruby','white'),('green','blue','white','gold','white')],sky=[('sky','blue','white','gold','ruby'),('sky','blue','ruby','white','gold')])
for col,ss in SCH.items():
    for k,sc in enumerate(ss):
        L=design(k); ids=np.unique(L); A=np.zeros((S,S,3),np.float32)
        for i in ids:
            m=L==i; cl=sc[1] if i in range(10,20) and k==0 else sc[0] if i<30 and i>1 else sc[2] if i<40 and i>1 else sc[3] if i<=60 or i==1 else sc[3] if i%2 and i<100 else sc[4] if i%2 or i<100 else 'white'
            if k==0 and 20<=i<30: cl=sc[0]
            q=P[cl][rng.integers(len(P[cl]))]; oy,ox=rng.integers(0,350,2); ys,xs=np.where(m); y0,x0=ys.min(),xs.min(); yy=(ys-y0)*.62+oy; xx=(xs-x0)*.62+ox; A[m]=q[np.clip(yy,0,699).astype(int),np.clip(xx,0,699).astype(int)]*rng.uniform(.72,1.15)
        ed=np.zeros((S,S),bool)
        for ax in(0,1): ed|=np.roll(L,1,ax)!=L
        d=nd.distance_transform_edt(~ed); lead=np.clip((7.5+1.2*nd.gaussian_filter(rng.normal(size=(S,S)),9)*9-d)/1.5,0,1); grime=np.exp(-d/16.)*.45
        # painted lines: a second contour inside each piece and hatching
        tr=np.clip(1-abs(d-21)/2.0,0,1)*.75*(L<100); ha=(np.sin((x*np.cos(L*1.7)+y*np.sin(L*1.7))*170)>.55)*np.clip((24-abs(d-36))/20,0,1)*.33*(L<100)
        A=A*(1-grime[...,None])*(1-np.maximum(tr,ha)[...,None]); A=A*(1-lead[...,None])+np.array([14,12,11.])*lead[...,None]
        Image.fromarray(A.clip(0,255).astype(np.uint8)).save(f'{O}glass_{col}{k}.png')
W=Image.new('RGB',(5*400,800))
for i,col in enumerate(SCH):
    for k in(0,1): W.paste(Image.open(f'{O}glass_{col}{k}.png').convert('RGB').resize((400,400)),(i*400,k*400))
W.save('out/check/solid/look/glass.jpg',quality=92)
