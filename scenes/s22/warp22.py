"""s22: one-piece limbs. A limb is cut whole (shoulder to finger tips) and bent like a wet drawing: the turn runs smoothly along the paint, so there are no pins, caps or seams.
A joint = dict(p=pivot, n=direction towards the tip, c=(from,to) px along n in which the turn grows from 0 to 1, a=degrees, k=length factor, ax=axis, L=length of the bone that k shortens). Joints go root -> tip. All in P pixels."""
import cv2,numpy as np,math
def rot(q,p,a):
    r=np.radians(a); c,s=np.cos(r),np.sin(r); x,y=q[...,0]-p[0],q[...,1]-p[1]; return np.stack([p[0]+c*x-s*y,p[1]+s*x+c*y],-1)
def wgt(q,j): u=np.clip(((q[...,0]-j['p'][0])*j['n'][0]+(q[...,1]-j['p'][1])*j['n'][1]-j['c'][0])/(j['c'][1]-j['c'][0]),0,1); return u*u*(3-2*u)
def squeeze(q,j,inv=False):
    k=j.get('k',1.)
    if abs(k-1)<1e-3: return q
    ax=np.array(j['ax']); L=j['L']; s=(q[...,0]-j['p'][0])*ax[0]+(q[...,1]-j['p'][1])*ax[1]
    d=np.where(s<=0,0,np.where(s<=L*k,s/k-s,L-L*k)) if inv else np.where(s<=0,0,np.where(s<=L,s*(k-1),L*(k-1))); return q+d[...,None]*ax
def fwd(q,js):
    q=np.asarray(q,float); w=[wgt(q,j) for j in js]
    for j,u in list(zip(js,w))[::-1]: q=rot(squeeze(q,j),j['p'],u*j['a'])
    return q
def back(q,js,p):
    """one step of looking for the painted point p that lands on q"""
    w=[wgt(p,j) for j in js]
    for j,u in zip(js,w): q=squeeze(rot(q,j['p'],-u*j['a']),j,True)
    return q
def bend(img,o,js,step=4):
    """img: premultiplied float RGBA whose upper left corner is the P pixel o. Gives (bent picture, its corner)"""
    h,w=img.shape[:2]; X,Y=np.meshgrid(np.linspace(0,w-1,26),np.linspace(0,h-1,26)); al=cv2.remap(img[...,3],X.astype(np.float32),Y.astype(np.float32),1); al=cv2.dilate(al,np.ones((3,3),np.uint8)); f=fwd(np.stack([X+o[0],Y+o[1]],-1),js)[al>0]
    x0,y0=np.floor(f.min(0)).astype(int)-8; x1,y1=np.ceil(f.max(0)).astype(int)+9; gx=np.arange(x0,x1+step,step); gy=np.arange(y0,y1+step,step); q=np.stack(np.meshgrid(gx,gy),-1).astype(float); best=None; ba=None
    sm=cv2.GaussianBlur(img[...,3],(0,0),3)
    for s in range(len(js)+1):      # start from every bone; the start that ends inside the limb wins
        p=q
        for i,j in enumerate(js): p=squeeze(rot(p,j['p'],-j['a']*(1 if i<s else 0)),j,True) if i<s else p
        for _ in range(14): p=.35*p+.65*back(q,js,p)
        e=np.linalg.norm(fwd(p,js)-q,axis=-1); a=cv2.remap(sm,(p[...,0]-o[0]).astype(np.float32),(p[...,1]-o[1]).astype(np.float32),1)-e*60
        if best is None: best,ba=p,a
        else: u=a>ba+1; best=np.where(u[...,None],p,best); ba=np.maximum(ba,a)
    H,W=y1-y0,x1-x0; m=[]
    sx=((np.arange(W))/step).astype(np.float32); sy=((np.arange(H))/step).astype(np.float32); SX,SY=np.meshgrid(sx,sy)
    for c in(0,1): m.append(cv2.remap((best[...,c]-o[c]).astype(np.float32),SX,SY,1))
    return np.clip(cv2.remap(img,m[0],m[1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT),0,255),(int(x0),int(y0))
def ang(v): return math.degrees(math.atan2(v[1],v[0]))
def limb(sh,el,ha,tg,side,ws=(-10,62),we=34,kmin=.86):
    """two joints that bring the painted hand ha to tg (both in the frame of the body). side: on which side the elbow stays (+1/-1)"""
    sh,el,ha,tg=[np.array(v,float) for v in(sh,el,ha,tg)]; L1,L2=np.linalg.norm(el-sh),np.linalg.norm(ha-el); d=tg-sh; D=np.linalg.norm(d); st=D/np.linalg.norm(ha-sh); k=max(kmin,min(1.,st**.7)) if st<1 else st if D>L1+L2 else 1.
    a,b=L1*k,L2*k; D=min(max(D,abs(a-b)+2),(a+b)*.9999); th=ang(d)+side*math.degrees(math.acos(max(-1,min(1,(a*a+D*D-b*b)/(2*a*D))))); e=sh+a*np.array([math.cos(math.radians(th)),math.sin(math.radians(th))])
    wrap=lambda v:(v+180)%360-180; A=wrap(th-ang(el-sh)); B=wrap(ang(tg-e)-ang(ha-el)-A); u=(el-sh)/L1; v=(ha-el)/L2; n=u+v; n/=np.linalg.norm(n)
    return [dict(p=sh,n=u,c=ws,a=A,k=k,ax=u,L=L1),dict(p=el,n=n,c=(-we,we),a=B,k=k,ax=v,L=L2)]
