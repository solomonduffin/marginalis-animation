"""s22, repairs of version 3: the empty meadow behind the grey's head and before the gate (assets/plates/s22/land3.png), the grey without a patch of grass round his neck, red's rear leg that
goes down INTO the grass and the grass that stands before it, softer ends for the uncut grass between the men, red's face a little clearer. After bake_v3.py, processor only, 5 s.
-> assets/cut/s22/{hay/horses4, red/legs4, red/head4, grass/leg, grass/n0..3}, corners in parts4.json"""
import cv2,numpy as np,json
cv2.setNumThreads(4); f32=np.float32; D='assets/cut/s22/'; O={}
G=lambda a,s: cv2.GaussianBlur(np.asarray(a,f32),(0,0),s)
o={**json.load(open(D+'parts.json')),**json.load(open(D+'parts3v.json'))}
def poly(p,shape,ox=0,oy=0): m=np.zeros(shape,np.uint8); cv2.fillPoly(m,[(np.array(p)-(ox,oy)).astype(np.int32)],1); return m.astype(f32)
def noise(sh,s,seed): n=G(np.random.RandomState(seed).normal(0,1,sh),s); return n/n.std()
def soft(m,s,seed):     # a feathered edge that is frayed like brush strokes
    g=G(m,s); return np.clip((g-.5)*1.6+.5+noise(m.shape,2.2,seed)*.22*(g>.03)*(g<.97),0,1)
def save(n,a,o0): a=np.clip(a,0,255).astype(np.uint8); cv2.imwrite(D+n+'.png',a); O[n]=[int(o0[0]),int(o0[1])]
# ------------------------------------------------------------------ the empty meadow. P = land pixel + (200,-80)
L=cv2.imread('assets/plates/s22/land2.png').astype(f32); H,W=L.shape[:2]; Y,X=np.mgrid[0:H,0:W].astype(f32)
def clone(p,dx,dy,s,seed,gain=1.):
    global L; m=soft(poly(p,(H,W),200,-80),s,seed)[...,None]; L=L*(1-m)+cv2.remap(L,X+dx,Y+dy,1,borderMode=cv2.BORDER_REFLECT)*gain*m
clone([(740,1140),(925,1140),(940,1240),(925,1330),(915,1440),(745,1450)],165,6,9,1)          # the grey's painted head and the seam beside it
clone([(2125,684),(2305,684),(2310,770),(2270,880),(2200,905),(2150,860),(2120,770)],196,2,9,2)     # the pale scratches before the gate
cv2.imwrite('assets/plates/s22/land3.png',np.clip(L,0,255).astype(np.uint8))
# ------------------------------------------------------------------ the grey: no grass where his neck was
h=cv2.imread(D+'hay/horses3.png',-1).astype(f32); ho=o['hay/horses3']; ng=poly([(772,1118),(800,1104),(836,1096),(866,1100),(900,1180),(960,1300),(960,1530),(786,1530),(776,1330),(766,1230),(764,1160)],h.shape[:2],*ho); h[...,3]*=1-np.clip(G(ng,2.)*1.3-.15,0,1); save('hay/horses4',h,ho)
# ------------------------------------------------------------------ red's rear leg: the shin goes on down behind the grass
l=cv2.imread(D+'red/legs.png',-1).astype(f32); lo=o['red/legs']; y0=1160-lo[1]; x0=1500-lo[0]; al=l[...,3]/255; c=[np.average(np.arange(l.shape[1]-x0),weights=al[y,x0:]+1e-6) for y in(y0-55,y0-5)]; s=(c[1]-c[0])/50; q=l[:,x0:].copy()
for y in range(y0,min(l.shape[0],y0+100)):
    d=y-y0; r=l[y0-1-(d if d<55 else 109-d),x0:]; m=np.array([[1,0,s*2*d if d<55 else s*(2*d-0)],[0,1,0]],f32); m[0,2]=s*(d+(d if d<55 else 109-d)); q[y]=cv2.warpAffine(r[None],np.array([[k_:=1-.30*min(1,d/70),0,m[0,2]+(1-k_)*(c[1]+10)],[0,1,0]],f32),(r.shape[0],1),flags=1)[0]
q[y0+100:]=0; yy=np.arange(l.shape[0],dtype=f32)[:,None,None]; q[...,:3]*=1-.38*np.clip((yy-(y0-10))/85,0,1); l[:,x0:]=q; save('red/legs4',l,lo)
# ... and his own painted grass before it: the same pixels of the meadow, laid over the leg
def own(n,xa,xb,top,bot,seed):
    import skia; a=L[top-70+80:bot+80,xa-200:xb-200].copy(); hh,w=a.shape[:2]; R=np.random.RandomState(seed); m=np.zeros((hh,w,4),np.uint8); c=skia.Surface(m).getCanvas(); pt=skia.Paint(AntiAlias=True,Color=0xFFFFFFFF); c.drawRect(skia.Rect.MakeXYWH(26,112,w-52,hh-124),pt)
    for i in range(150):      # tongues of grass; what is inside is his paint
        x=R.uniform(26,w-26); y=R.uniform(108,150); l=R.uniform(26,104); t=R.normal(0,.28); cu=R.uniform(-.5,.5); wd=R.uniform(5,11); ex=x+l*(t+cu); ey=y-l; q=skia.Path(); q.moveTo(x-wd/2,y); q.quadTo(x-wd/2+l*.5*t,y-l*.6,ex,ey); q.quadTo(x+wd/2+l*.5*t,y-l*.6,x+wd/2,y); c.drawPath(q,pt)
    g=G(m[...,3]/255.,1.1); sh=G(np.random.RandomState(9).normal(0,1,(hh,w)),1.2)*1.5; a*=(1+.10*sh)[...,None]; save(n,np.dstack([a,g*255]),(xa,top-70))
own('grass/leg',1480,1770,1204,1340,5)
# ------------------------------------------------------------------ the uncut grass between the men gets lower and thinner towards its ends
for i in range(4):
    a=cv2.imread(D+f'grass/m{i}.png',-1).astype(f32); oo=o[f'grass/m{i}']; hh,w=a.shape[:2]; xx=np.arange(w,dtype=f32); R=np.random.RandomState(60+i); st=(0,18,48,86)[i]; far=np.minimum((xx-st)/(150+14*i),(w-xx-10*i)/170); k=np.clip(far,0,1); k=k*k*(3-2*k); n1=G(R.normal(0,1,(1,w)),1.3)[0]; n1/=n1.std(); n2=G(R.normal(0,1,(1,w)),14)[0]; n2/=n2.std(); topcut=(1-k)*(hh*.86)+(k<.98)*(n1*13+n2*9)
    lean=noise((hh,w),2.4,70+i)*4; yy=np.arange(hh,dtype=f32)[:,None]; a[...,3]*=np.clip((yy-topcut[None]+lean)/7,0,1)*np.clip((xx[None]-st+noise((hh,w),2.4,75+i)*11-14+26*np.sin(yy/23+i))/16,0,1); save(f'grass/n{i}',a,oo)
# ------------------------------------------------------------------ the face under the hat
a=cv2.imread(D+'red/head2.png',-1).astype(f32); b=a[...,:3]; d=b-G(b,5); d2=b-G(b,1.6); m=G(b,14); a[...,:3]=np.clip(m+(b-m)*1.14+d*.28+d2*.3,0,255); save('red/head4',a,o['red/head2'])
json.dump(O,open(D+'parts4.json','w')); print(O)
