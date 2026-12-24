"""Faces for the heavenhell family, painted in the page's own colours. A face is a full copy of the head picture with eyes, brows and mouth repainted."""
import numpy as np,cv2,skia,math
from hh import smoothline
def spl(p): return smoothline(p) if len(p)>2 else np.linspace(p[0],p[1],14)
def stroke(c,p,w,col,al=235,taper=.4):
    s=spl(p); n=len(s); d=np.gradient(s,axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-6; nn=np.stack([-d[:,1],d[:,0]],1); t=np.linspace(0,1,n); ww=w*.5*(taper+(1-taper)*np.sin(np.pi*np.clip(t,.02,.98))**.6)[:,None]; q=np.concatenate([s+nn*ww,(s-nn*ww)[::-1]]); path=skia.Path(); path.moveTo(*q[0]); [path.lineTo(*z) for z in q[1:]]; path.close(); c.drawPath(path,skia.Paint(AntiAlias=True,Color=skia.Color(*[int(v) for v in col],al)))
def fill(c,p,col,al=255):
    s=spl(list(p)+[p[0]]); path=skia.Path(); path.moveTo(*s[0]); [path.lineTo(*z) for z in s[1:]]; path.close(); c.drawPath(path,skia.Paint(AntiAlias=True,Color=skia.Color(*[int(v) for v in col],al))); return path
def oval(c,x,y,a,b,col,al=255): c.drawOval(skia.Rect.MakeLTRB(x-a,y-b,x+a,y+b),skia.Paint(AntiAlias=True,Color=skia.Color(*[int(v) for v in col],al)))
def rough(a,seed=1,amt=.3,k=1.):
    r=np.random.RandomState(seed); h,w=a.shape[:2]; G=lambda s:(lambda n:n/(n.std()+1e-6))(cv2.GaussianBlur(r.normal(0,1,(h,w)).astype(np.float32),(0,0),s)); n1,n2=G(1.1),G(5); X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); b=cv2.remap(a,X+G(4)*k,Y+G(4)*k,cv2.INTER_LINEAR).astype(np.float32); al=b[...,3:4]/255; rgb=np.where(al>1e-3,b[...,:3]/np.maximum(al,1e-3),0); al=np.clip(al*(1-amt*.35*np.clip(n1+n2*.8,0,2.5))[...,None],0,1); return np.clip(rgb+(n1*7+n2*6)[...,None],0,255),al
class Face:
    """draw in display coordinates on top of a figure's plate"""
    def __init__(s,fig,erase,tag='plate',base=None): s.f=fig; import hh; s.plate=hh.lama(base if base is not None else fig.rgb,fig.polys(erase),fig.name+tag); s.seed=0
    def make(s,name,fn,part='head',amt=.3):
        f=s.f; s.seed+=1; a=np.zeros((f.h,f.w,4),np.uint8); su=skia.Surface(a); c=su.getCanvas(); o=f.L((0,0)); c.translate(o[0],o[1]); c.scale(f.K,f.K); fn(c); del c,su
        if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]].copy()
        rgb,al=rough(a,s.seed,amt); al=cv2.GaussianBlur(al,(0,0),.6)[...,None]; f.faces.setdefault(part,{})[name]=s.plate*(1-al)+rgb*al
BLK=(30,22,18); LIP=(224,88,38); LIPD=(176,52,26); BONE=(233,229,218); IN=(38,20,18)
def deye(c,x,y,r,k,ring=(228,112,58),lid=(92,82,62),side=1,lash=True,white=(236,226,204)):
    """demon eye; r = radius of the coloured ring; side +1 = screen right eye"""
    if k in('happy','closed'):
        s=-1 if k=='happy' else 1; stroke(c,[(x-r*1.7,y-s*r*.3),(x-r*.7,y+s*r*.75),(x+r*.7,y+s*r*.75),(x+r*1.7,y-s*r*.3)],r*.62,BLK)
        if k=='closed': [stroke(c,[(x+r*q,y+r*.6),(x+r*q*1.3,y+r*1.35)],r*.28,BLK,200) for q in(-.8,-.25,.3,.85)]
        else: stroke(c,[(x-r*1.2,y+r*.75),(x,y+r*.25),(x+r*1.2,y+r*.75)],r*.25,BLK,160)
        return
    if k=='wide': oval(c,x,y,r*2.0,r*2.1,BLK); oval(c,x,y,r*1.68,r*1.78,white); oval(c,x,y,r*.82,r*.82,ring); oval(c,x,y,r*.36,r*.36,BLK); oval(c,x-r*.3,y-r*.35,r*.16,r*.16,white)
    elif k in('left','right','up','down'):
        dx,dy=dict(left=(-.62,.1),right=(.62,.1),up=(.1,-.6),down=(0,.6))[k]; oval(c,x,y,r*1.75,r*1.55,BLK); oval(c,x,y,r*1.42,r*1.2,white); oval(c,x+dx*r,y+dy*r,r*.72,r*.78,ring); oval(c,x+dx*r,y+dy*r,r*.36,r*.38,BLK)
    else:
        oval(c,x,y,r*1.6,r*1.5,BLK); oval(c,x,y,r*1.02,r*1.02,ring); oval(c,x,y,r*.46,r*.46,BLK); oval(c,x-r*.4,y-r*.45,r*.16,r*.16,white,210)
    if k=='half' or k=='angry':
        a=(0,0) if k=='half' else (r*.95,-r*.75); i,o=x-side*r*2.0,x+side*r*2.0; q=[(i,y-r*2.2),(x,y-r*2.6),(o,y-r*2.2),(o,y+a[1]-r*.05),(x,y+(a[0]+a[1])/2-r*.15),(i,y+a[0]-r*.05)]
        P=skia.Path(); P.moveTo(*q[0]); [P.lineTo(*z) for z in q[1:]]; P.close(); c.save(); c.clipPath(P,skia.ClipOp.kIntersect,True); oval(c,x,y,r*1.72,r*1.62,lid); c.restore(); stroke(c,[(i+side*r*.25,q[5][1]),(x,q[4][1]),(o-side*r*.25,q[3][1])],r*.55,BLK)
    if lash and k!='wide': [stroke(c,[(x+r*q,y+r*1.35),(x+r*q*1.4,y+r*2.0)],r*.26,BLK,190) for q in(-1.,-.45,.1,.65,1.1)]
def dbrow(c,x,y,w,k,side,hi=(158,164,74),wt=1.):
    i,o=x-side*w,x+side*w; q=dict(up=(-9,-17,-6),angry=(11,1,-11),sad=(-13,-4,9),one=(-14,-24,-8) if side>0 else (3,-3,1),flat=(0,-3,0))[k]; q=[v*w/26 for v in q]; stroke(c,[(i,y+q[0]),(x,y+q[1]),(o,y+q[2])],w*.27*wt,BLK); 
    if hi is not None: stroke(c,[(i+side*w*.15,y+q[0]-w*.27),(x,y+q[1]-w*.27),(o-side*w*.1,y+q[2]-w*.24)],w*.16*wt,hi,215)
def tooth(c,x,y,h,w,col=BONE):
    fill(c,[(x-w,y),(x+w*.9,y-h*.03),(x+w*.35,y+h*.6),(x,y+h),(x-w*.45,y+h*.55)],col); stroke(c,[(x+w*.95,y),(x+w*.4,y+h*.6),(x,y+h)],w*.38,(120,112,104),170)
def dmouth(c,x,y,w,k,lip=LIP,teeth=1,dark=LIPD,bone=BONE,fang=1.):
    """w = half width"""
    e=w*.11
    if k=='o':
        fill(c,[(x-w*.36,y),(x,y-w*.44),(x+w*.36,y),(x,y+w*.5)],lip); fill(c,[(x-w*.25,y),(x,y-w*.31),(x+w*.25,y),(x,y+w*.37)],IN); fill(c,[(x-w*.13,y+w*.23),(x,y+w*.13),(x+w*.13,y+w*.23),(x,y+w*.31)],(190,60,40)); tooth(c,x-w*.12,y-w*.29,w*.2*fang,w*.05,bone); tooth(c,x+w*.12,y-w*.29,w*.2*fang,w*.05,bone); return
    if k=='flat': stroke(c,[(x-w*.72,y),(x-w*.2,y+w*.03),(x+w*.3,y-w*.02),(x+w*.74,y+w*.02)],e*2.1,lip,255,.6); stroke(c,[(x-w*.66,y),(x-w*.2,y+w*.03),(x+w*.3,y-w*.02),(x+w*.68,y+w*.02)],e*.62,IN); [tooth(c,x+s*w*.5,y+w*.05,-w*.26*fang,w*.055,bone) for s in(-1,1)]; return
    if k=='frown': 
        a=[(x-w*.85,y+w*.2),(x-w*.45,y-w*.06),(x,y-w*.12),(x+w*.45,y-w*.06),(x+w*.85,y+w*.2)]; stroke(c,a,e*2.4,lip,255,.5); stroke(c,a,e*.7,IN); stroke(c,[(x-w*.4,y+w*.2),(x,y+w*.12),(x+w*.4,y+w*.2)],e*1.2,lip,235); [tooth(c,x+s*w*.52,y+w*.02,-w*.3*fang,w*.06,bone) for s in(-1,1)]; return
    if k=='wobble': 
        a=[(x-w*.8,y+w*.08),(x-w*.5,y-w*.09),(x-w*.2,y+w*.08),(x+w*.1,y-w*.09),(x+w*.42,y+w*.08),(x+w*.8,y-w*.05)]; stroke(c,a,e*2.5,lip,255,.6); stroke(c,a,e*.75,IN); [tooth(c,x+s*w*.35,y+w*.02,w*.2*fang,w*.045,bone) for s in(-1,1)]; return
    if k=='smirk': 
        a=[(x-w*.7,y+w*.1),(x-w*.15,y+w*.16),(x+w*.45,y-w*.02),(x+w*.88,y-w*.3)]; stroke(c,a,e*2.5,lip,255,.5); stroke(c,a,e*.7,IN); stroke(c,[(x+w*.9,y-w*.42),(x+w*1.0,y-w*.26)],e*.6,BLK,200); tooth(c,x+w*.42,y+w*.02,w*.26*fang,w*.055,bone); return
    if k=='pout': stroke(c,[(x-w*.32,y+w*.04),(x,y-w*.06),(x+w*.32,y+w*.04)],e*2.1,lip,255,.5); stroke(c,[(x-w*.24,y+w*.16),(x,y+w*.24),(x+w*.24,y+w*.16)],e*2.3,lip,255,.5); stroke(c,[(x-w*.32,y+w*.09),(x,y+w*.05),(x+w*.32,y+w*.09)],e*.7,IN); return
    big=1.35 if k=='laugh' else 1.; t=[(x-w,y-w*.2*big),(x-w*.4,y+w*.02),(x+w*.4,y+w*.02),(x+w,y-w*.2*big)]; b=[(x+w*.6,y+w*.28*big),(x,y+w*.42*big),(x-w*.6,y+w*.28*big)]; fill(c,t+b,lip); ti=[(x-w*.86,y-w*.09*big),(x-w*.4,y+w*.09),(x+w*.4,y+w*.09),(x+w*.86,y-w*.09*big)]; bi=[(x+w*.5,y+w*.19*big),(x,y+w*.3*big),(x-w*.5,y+w*.19*big)]; P=fill(c,ti+bi,IN)
    if k=='laugh': c.save(); c.clipPath(P,skia.ClipOp.kIntersect,True); fill(c,[(x-w*.4,y+w*.5),(x,y+w*.2),(x+w*.4,y+w*.5)],(196,66,44)); c.restore()
    for q in(-.62,-.22,.2,.6): tooth(c,x+q*w,y+w*(.09-.16*abs(q)**2*big),w*(.2 if abs(q)<.4 else .28)*fang,w*.055,bone)
    stroke(c,[t[0]]+b[::-1]+[t[3]],e*.4,dark,200)
