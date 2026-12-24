"""second half of the painted worlds: Persian rocks with flowers, the Ethiopian arch, the Japanese shore, our own margin, the clean breast of the Form, the tower. After bake_world.py."""
import cv2,sys,os,json; import numpy as np; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bake_world import *
R=np.random.default_rng(4)
def cut_(n,P,im,a,k,dark=True):
    m=poly(im.shape,P).astype(np.float32); m=cv2.GaussianBlur(m,(0,0),2.); L=lab(im)
    if dark: b=cv2.morphologyEx((L[...,0]<21).astype(np.uint8),cv2.MORPH_OPEN,np.ones((13,13),np.uint8)); b=cv2.dilate(b,np.ones((7,7),np.uint8)); m=m*(1-cv2.GaussianBlur(b.astype(np.float32),(0,0),1.5))
    x=clean((a*m)>.5,5,1,40000).astype(np.float32); save(n,im,soft(x,1.3)*np.maximum(m,.0),k)
def persia():
    i=cv2.imread(O+'rocks_all.png',-1).astype(np.float32); im,a=i[...,:3],i[...,3]/255
    cut_('rockL',[(60,420),(170,270),(330,300),(420,250),(640,240),(1000,300),(1150,500),(1160,700),(980,760),(1080,900),(960,1080),(980,1130),(790,1230),(830,1350),(900,1560),(880,1700),(1000,1830),(1000,2100),(700,2300),(420,2300),(340,2280),(180,2000),(0,1660),(0,600)],im,a,.8)
    cut_('rockB',[(340,2280),(300,1950),(420,1560),(700,1480),(860,1700),(900,1830),(1060,1800),(1180,1850),(1300,1830),(1460,1735),(1560,1800),(1760,1890),(1830,1790),(1930,1690),(2040,1700),(2230,1660),(2290,1790),(2300,1960),(2250,2140),(2190,2330),(2230,2500),(560,2520)],im,a,.8)
def quilt(ps,W,H,base,n,g=1.,low=.03):
    acc=np.zeros((H,W,3),np.float32)
    for i in range(n):
        p=ps[R.integers(len(ps))]; h,w=p.shape[:2]; x,y=int(R.integers(-w//2,W-w//2)),int(R.integers(-h//2,H-h//2)); yy,xx=np.mgrid[0:h,0:w]; m=np.clip(np.minimum(np.minimum(xx,w-xx)/(w*.3),np.minimum(yy,h-yy)/(h*.3)),0,1).astype(np.float32); m=(m*m*(3-2*m))[...,None]
        X0,Y0,X1,Y1=max(0,x),max(0,y),min(W,x+w),min(H,y+h)
        if X1<=X0 or Y1<=Y0: continue
        a=m[Y0-y:Y1-y,X0-x:X1-x]; acc[Y0:Y1,X0:X1]=acc[Y0:Y1,X0:X1]*np.sqrt(1-a*a*.999)+p[Y0-y:Y1-y,X0-x:X1-x]*a
    lo=cv2.GaussianBlur(R.normal(0,1,(H//4+1,W//4+1)).astype(np.float32),(0,0),20); lo/=lo.std(); lo=cv2.resize(lo,(W,H)); return np.array(base,np.float32)*(1+low*lo[...,None])+acc*g
hp=lambda p,s: p-cv2.GaussianBlur(p,(0,0),s)
def rough(h,w,seed,amp=5.,sides='lrtb',m0=12):
    r=np.random.default_rng(seed); n=lambda s,k:(lambda v:v/v.std())(cv2.GaussianBlur(r.normal(0,1,(1,s)).astype(np.float32),(0,0),k)[0]); y,x=np.mgrid[0:h,0:w].astype(np.float32); a=np.ones((h,w),np.float32)
    if 't' in sides: a*=np.clip(y-m0-amp*(n(w,40)+.4*n(w,6))[None],0,1)
    if 'b' in sides: a*=np.clip(h-y-m0-amp*(n(w,40)+.4*n(w,6))[None],0,1)
    if 'l' in sides: a*=np.clip(x-m0-amp*(n(h,40)+.4*n(h,6))[:,None],0,1)
    if 'r' in sides: a*=np.clip(w-x-m0-amp*(n(h,40)+.4*n(h,6))[:,None],0,1)
    return a
def ethiopia():
    """the arch with its birds and its columns; the tables and the little names are painted out with the page's own parchment"""
    s=src('E').astype(np.float32); im=s[232:3330,70:2790].copy(); H,W=im.shape[:2]; pl=[hp(s[3620:4250,500:1700][y:y+300,x:x+400],40) for y in (0,300) for x in (0,400,800)]; b=np.median(s[3700:4200,600:1600].reshape(-1,3),0); q=quilt([cv2.GaussianBlur(z,(0,0),1.2)*.45+hp(z,3)*.5 for z in pl],W,H,(122,172,186),260,1.,.05)
    k=1/.7; dx,dy=10,112; bx=[(110,395,60,40),(20,690,120,110),(80,370,120,120),(370,170,120,110),(700,40,170,110),(1110,20,130,120),(1370,110,140,100),(1690,260,140,120)] # names beside the birds, in arch_raw pixels
    m=np.zeros((H,W),np.float32)
    for x,y,w,h in bx[1:]: cv2.rectangle(m,(int(x*k)-dx,int(y*k)-dy),(int((x+w)*k)-dx,int((y+h)*k)-dy),1,-1)
    L=lab(im); ink=cv2.dilate(((L[...,0]<45)&(np.abs(L[...,1])<14)).astype(np.uint8),np.ones((13,13),np.uint8)); m=m*ink
    n=np.zeros((H,W),np.float32); cv2.rectangle(n,(462,1362),(2402,H),1,-1); m=np.maximum(m,n); m=cv2.GaussianBlur(m,(0,0),4)[...,None]; im=im*(1-m)+q*m
    a=rough(H,W,5,6.); save('arch',im,a,.5)
def japan():
    """gold sand, a dark sprinkled hem, foam, dark water: the ground of the night parade"""
    w=crop('Y',(2230,3800,3560,4200)); W=w.shape[1]; w=np.concatenate([w,w[:,::-1],np.roll(w,300,1)*0+w,w[:,::-1]],1); W=w.shape[1]; g0=crop('Y',(1900,2060,2560,2420)); ps=[hp(g0[y:y+180,x:x+260],40) for y in (0,170) for x in (0,200,390)]; med=np.median(g0.reshape(-1,3),0); g=quilt(ps,W,170,med,240,1.,.05)
    y=np.arange(170)[:,None].astype(np.float32); wob=cv2.GaussianBlur(R.normal(0,1,(1,W)).astype(np.float32),(0,0),60)[0]; wob=wob/wob.std()*10; d=ss(y-wob[None],30,112); sp=cv2.GaussianBlur(R.normal(0,1,(170,W)).astype(np.float32),(0,0),1.1); sp/=sp.std(); a=np.clip((d*2.6-1.1+sp*.75)*1.4,0,1)*.86; g=g*(1-a[...,None])+np.array((40,62,86),np.float32)*a[...,None]
    e=84; o=np.zeros((e+w.shape[0],W,3),np.float32); o[:170]=g; k=cv2.GaussianBlur(R.normal(0,1,(1,W)).astype(np.float32),(0,0),50)[0]; k=k/k.std()*7; yy=np.arange(o.shape[0])[:,None]; mm=np.clip((yy-(e+14+k[None]))/7,0,1)[...,None]; o[e:]=o[e:]*(1-mm[e:])+w*mm[e:]; save('shore',o,rough(o.shape[0],W,8,3.,'t',8),1.)
def margin():
    """the grass of our own picture: the rabbits bring their own meadow"""
    p=cv2.imread('out/handover/page_full_clean.png').astype(np.float32)[1812:1962,850:3150]; g=np.concatenate([p,p[:,::-1]],1)[:, :3300]; save('meadow',g,rough(g.shape[0],g.shape[1],12,2.5,'tl',5))
def breast():
    """the small heads right behind the Fool move aside; strands close where they were. Same cut in body, breast and night (hair)"""
    D='assets/cut/s12/form/'; P=json.load(open(D+'form.json'))['parts']
    hb=P['hair']['box']; ha=cv2.imread(D+('hair_0.png' if os.path.exists(D+'hair_0.png') else 'hair.png'),-1)[...,3]; ha=(ha>200).astype(np.float32); I=cv2.integral(ha); holes=[]
    for bx_ in ((3040,2610,3235,2970),(2968,2996,3064,3236),(3096,3080,3264,3424),(3252,3176,3375,3276)):   # box in scan pixels; its strands come from the nearest place that is only strands
        w,h=int((bx_[2]-bx_[0])*.8),int((bx_[3]-bx_[1])*.8); X=int((bx_[0]-hb[0])*.8); Y=int((bx_[1]-hb[1])*.8); S_=(I[h:,w:]-I[:-h,w:]-I[h:,:-w]+I[:-h,:-w])/(w*h); yy,xx=np.mgrid[0:S_.shape[0],0:S_.shape[1]]; far=np.maximum(np.abs(xx-X)/w,np.abs(yy-Y)/h)>=1.; c=np.hypot(xx-X,1.6*(yy-Y))/600+(1-S_)*40+(~far)*99; j=np.unravel_index(np.argmin(c),c.shape); holes.append((bx_,((j[1]-X)/.8,(j[0]-Y)/.8))); print(bx_,holes[-1][1],'strands',round(float(S_[j]),3))
    for n,bx,K in (('body',P['body']['box'],.5),('breast',P['breast']['box'],.8),('hair',P['hair']['box'],.8)):
        if not os.path.exists(D+n+'_0.png'): cv2.imwrite(D+n+'_0.png',cv2.imread(D+n+'.png',-1))
        i=cv2.imread(D+n+'_0.png',-1).astype(np.float32); o=i.copy()
        for (x0,y0,x1,y1),(dx,dy) in holes:
            f=lambda v,b: int(round((v-b)*K)); X0,Y0,X1,Y1=f(x0,bx[0]),f(y0,bx[1]),f(x1,bx[0]),f(y1,bx[1]); sx,sy=int(round(dx*K)),int(round(dy*K)); h,w=Y1-Y0,X1-X0; q=i[Y0+sy:Y1+sy,X0+sx:X1+sx]
            yy,xx=np.mgrid[0:h,0:w].astype(np.float32); e=np.minimum(np.minimum(xx,w-1-xx),np.minimum(yy,h-1-yy)); m=np.clip(e/(16*K),0,1)[...,None]; print(n,(x0,y0),'donor alpha',round(float(q[...,3].mean()),1)); o[Y0:Y1,X0:X1]=o[Y0:Y1,X0:X1]*(1-m)+q*m
        cv2.imwrite(D+n+'.png',o.clip(0,255).astype(np.uint8)); 
        if n!='hair': cv2.imwrite(O+f'_{n}.jpg',cv2.resize(o[...,:3],None,fx=.5/K*1.,fy=.5/K)[100:700])
def tower():
    import shutil
    for n in ('front','back'): shutil.copy(f'assets/cut/s11/ftower_{n}.png',f'assets/cut/s12/ftower_{n}.png'); print(cv2.imread(f'assets/cut/s12/ftower_{n}.png',-1).shape)
def fixgrove():
    for n,bad in (('grove',[(700,0,1640,130),(1590,0,1640,1185)]),('pine3',[(900,0,1161,130)])):
        i=cv2.imread(O+n+'.png',-1)
        for x0,y0,x1,y1 in bad: i[y0:y1,x0:x1,3]=0
        cv2.imwrite(O+n+'.png',i)
if __name__=='__main__':
    for n in ([x for x in sys.argv[1:]] or ['persia','ethiopia','japan','margin','breast','tower','fixgrove']): globals()[n]()
