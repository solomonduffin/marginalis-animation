"""Every pose of every person in s08 as ONE finished drawing: joints melted together, feet flat on the ground, one thin vellum edge, and gold with planned values.
   .venv/Scripts/python.exe scenes/s08/bake_folk.py [poet,crowd,king,colossus]      -> assets/cut/s08/bk/*.png and bk_*.json (anchor, height in px, points)"""
import sys,os,json,math; sys.path[:0]=['.','scenes/t_villagers']
import cv2,numpy as np,skia; from PIL import Image; from kit.puppet import Puppet,mat
from concurrent.futures import ThreadPoolExecutor
cv2.setNumThreads(4); OUT='assets/cut/s08/bk/'; CAST='assets/cut/cast/'; FOOL='assets/cut/fool/motley/'; os.makedirs(OUT,exist_ok=True)
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1))
def lum(c): return c@np.array([.299,.587,.114],np.float32)
def load(p): return np.asarray(Image.open(p).convert('RGBA')).copy()
def border(files):
    """the colour of the paper edge that was cut round these parts"""
    v=[]
    for f in files:
        a=load(f); d=cv2.distanceTransform((a[...,3]>200).astype(np.uint8),cv2.DIST_L2,5); q=a[(d>1.5)&(d<4)][:,:3]; q=q[lum(q.astype(np.float32))>150]; v.append(q)
    v=np.concatenate(v); return np.median(v,0)
def strip(a,col,depth=17,tol=30):
    """take the old paper edge off, so that parts can lie on each other without a pale line"""
    al=(a[...,3]>200).astype(np.uint8); al=cv2.copyMakeBorder(al,1,1,1,1,cv2.BORDER_CONSTANT); d=cv2.distanceTransform(al,cv2.DIST_L2,5)[1:-1,1:-1]; c=a[...,:3].astype(np.int32); m=((np.abs(c-col).max(-1)<tol)|(c.min(-1)>205))&(d<depth)&(d>0); n,lb=cv2.connectedComponents(m.astype(np.uint8),connectivity=4); ok=np.unique(lb[(d>0)&(d<2.2)&m]); k=np.isin(lb,ok[ok>0]); k=cv2.dilate(k.astype(np.uint8),np.ones((5,5),np.uint8))*(d<depth+3); k=cv2.GaussianBlur(k.astype(np.float32),(0,0),.8); o=a.copy(); o[...,3]=np.clip(a[...,3]*(1-np.clip(k*1.6,0,1)),0,255); return o
def clean(a,raw):
    """second pass for the king's crown, crest and tassels: old paper goes from the outside inwards until it meets paint or pen; then the edge is made smooth"""
    c=raw[...,:3].astype(np.int32); al=raw[...,3]>128; L=lum(c.astype(np.float32)); s_=c.max(-1)-c.min(-1); paper=(L>128)&(c[...,0]>c[...,2]+8)&(s_<95)&al; d=cv2.distanceTransform(cv2.copyMakeBorder(al.astype(np.uint8),1,1,1,1,cv2.BORDER_CONSTANT),cv2.DIST_L2,5)[1:-1,1:-1]; g=(~al)|(d<3); m=(paper&(d<26)).astype(np.uint8); k=np.ones((3,3),np.uint8)
    f=(g&(al|True)).astype(np.uint8)
    for _ in range(26): f=np.maximum(f,cv2.dilate(f,k)&m)
    f=cv2.dilate(f,k); keep=(1-f).astype(np.uint8)*al; n,lb,st,_c=cv2.connectedComponentsWithStats(keep.astype(np.uint8)); 
    for i in range(1,n):
        if st[i,4]<260: keep[lb==i]=0
    q=cv2.GaussianBlur(keep.astype(np.float32),(0,0),3.2); q=np.clip((q-.5)*2.6+.5,0,1); o=raw.copy(); o[...,3]=(q*255*(cv2.GaussianBlur(al.astype(np.float32),(0,0),1.)>.4)).astype(np.uint8); return o
def trim(raw,w):
    """tassels and ear: white paint next to white paper, so the old edge is taken off at one even width"""
    al=(raw[...,3]>128).astype(np.uint8); d=cv2.distanceTransform(cv2.copyMakeBorder(al,1,1,1,1,cv2.BORDER_CONSTANT),cv2.DIST_L2,5)[1:-1,1:-1]; o=raw.copy(); q=cv2.GaussianBlur((d>w).astype(np.float32),(0,0),2.2); o[...,3]=(np.clip((q-.5)*2.6+.5,0,1)*255).astype(np.uint8); return o
def pre(a): f=a.astype(np.float32)/255; f[...,:3]*=f[...,3:]; return f
class Cv:
    def __init__(s,w,h): s.c=np.zeros((int(h),int(w),4),np.float32); s.w,s.h=int(w),int(h)
    def warp(s,img,M,k):
        """img premultiplied; M: image px -> canvas px, k its scale"""
        if k<.55: f=max(k*1.15,.02); im=cv2.resize(img,None,fx=f,fy=f,interpolation=cv2.INTER_AREA); M=M@np.diag([img.shape[1]/im.shape[1],img.shape[0]/im.shape[0],1]); img=im
        return cv2.warpAffine(img,M[:2],(s.w,s.h),flags=cv2.INTER_LINEAR if k<1 else cv2.INTER_CUBIC)
    def over(s,w,shade=.42,off=None,bl=None):
        """lay a part on, with its own small shadow on what is under it"""
        w=np.clip(w,0,1); u=s.h*.0045
        if shade: sh=cv2.GaussianBlur(w[...,3],(0,0),bl or u*1.3); ox,oy=off or (-u*.7,u*1.1); sh=cv2.warpAffine(sh,np.float32([[1,0,ox],[0,1,oy]]),(s.w,s.h)); s.c[...,:3]*=(1-shade*np.clip(sh,0,1)*(1-w[...,3]))[...,None]
        s.c=s.c*(1-w[...,3:])+w
def crop(c,pts,pad=6):
    ys,xs=np.where(c[...,3]>.02); y0,y1,x0,x1=max(0,ys.min()-pad),ys.max()+pad,max(0,xs.min()-pad),xs.max()+pad; return c[y0:y1,x0:x1],{k:[float(v[0]-x0),float(v[1]-y0)] for k,v in pts.items()}
def rgb(c): return c[...,:3]/np.maximum(c[...,3:],1e-3)
def edge(c,r=2.4,col=(.44,.32,.21)):
    """one thin edge of old vellum round the whole figure, lighter on the lit side"""
    a=c[...,3]; n=cv2.resize(np.random.default_rng(1).random((a.shape[0]//14+2,a.shape[1]//14+2)).astype(np.float32),(a.shape[1],a.shape[0]),interpolation=cv2.INTER_CUBIC); d=cv2.distanceTransform((a<.5).astype(np.uint8),cv2.DIST_L2,5); m=np.clip(r*(.75+.5*n)-d+.6,0,1); g=cv2.GaussianBlur(a,(0,0),r*2.2); gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=3); gy=cv2.Sobel(g,cv2.CV_32F,0,1,ksize=3); li=np.clip((gx*.5+gy)/(np.hypot(gx,gy)+1e-4),-1,1); b=np.array(col,np.float32)*(.78+.34*li[...,None]); e=np.dstack([b*m[...,None],m]); return e*(1-a[...,None])+c
LEAF=None
def gold(c,relief=1.,face=None):
    """c: finished figure. Four planned values: hollow, shade, gold, light; hard small lights along the folds. Drawing lines stay dark."""
    global LEAF
    if LEAF is None: q=load('assets/cut/s08/leafwall.png')[...,:3].astype(np.float32)/255; q=lum(q); LEAF=q/cv2.GaussianBlur(q,(0,0),30)
    a=c[...,3]; H=c.shape[0]; col=rgb(c); L=lum(col).astype(np.float32); nb=lambda x,s_:cv2.GaussianBlur(x*a,(0,0),s_)/np.maximum(cv2.GaussianBlur(a,(0,0),s_),1e-3)
    Lf=nb(L,H*.0016); Lw=nb(L,H*.022); fold=np.clip((Lf-Lw)*2.6,-.55,.42); d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); u=np.clip(d/(H*.030),0,1); hgt=np.sqrt(u*(2-u)); hgt=cv2.GaussianBlur(hgt,(0,0),H*.004)*H*.020+nb(L,H*.004)*H*.015*relief
    gx=cv2.Sobel(hgt,cv2.CV_32F,1,0,ksize=5)/32.; gy=cv2.Sobel(hgt,cv2.CV_32F,0,1,ksize=5)/32.; nz=1/np.sqrt(1+gx*gx+gy*gy); li=(-gx*(-.55)-gy*(-.62)+.56)*nz; v=.56+.50*np.clip(li-.56,-.42,.5)+fold*.80+.16*(Lw-.4); y=np.linspace(0,1,H,dtype=np.float32)[:,None]; v+=.10*(.45-y)
    v+=np.clip((L-nb(L,H*.005))*1.5,-.22,.16); v=cv2.GaussianBlur(v.astype(np.float32),(0,0),max(.6,H*.0007)); lv=v*5.; f=np.floor(lv); v2=(f+ss(.22,.78,lv-f))/5.; v=np.clip(v*.35+v2*.65,0,1)
    ks=[0,.16,.34,.52,.72,.90,1.]; cs=[(.055,.018,.008),(.20,.075,.012),(.46,.22,.030),(.74,.43,.085),(.95,.67,.21),(1.,.88,.52),(1.,.96,.78)]; G=np.stack([np.interp(v,ks,[q[i] for q in cs]) for i in range(3)],-1).astype(np.float32); lf=np.tile(LEAF,(H//LEAF.shape[0]+1,c.shape[1]//LEAF.shape[1]+1))[:H,:c.shape[1]]; G*=(.74+.26*np.clip(lf,.35,1.5))[...,None]; ink=ss(.34,.12,Lf)*ss(-.02,-.12,Lf-Lw)*.85; G=G*(1-ink[...,None])+np.array([.07,.022,.008],np.float32)*ink[...,None]
    return np.dstack([G*a[...,None],a])
J={}; ONLY=set()
def save(name,c,pts,fh,**kw):
    c,pts=crop(c,pts); a=np.maximum(c[...,3:],1e-3); im=np.dstack([np.clip(c[...,:3]/a,0,1),np.clip(c[...,3],0,1)]); Image.fromarray((im*255).round().astype(np.uint8)).save(OUT+name+'.png',compress_level=1); J[name]=dict(p=pts,h=fh,**kw)
class _D: tex=staticmethod(lambda *a:None)
_px={}
def part(p,f,col,depth=17):
    k=(p.dir,f)
    if k not in _px:
        raw=load(os.path.join(p.dir,f)); st=strip(raw,col,depth); kg='motley' in p.dir and f.split('.')[0] in('crest','tasL','tasR','earL','earR','crown'); _px[k]=pre((trim(raw,raw.shape[0]*(.026 if f[:3]=='ear' else .036)) if f.split('.')[0] in('tasL','tasR','earR') else clean(st,raw)) if kg else st)
    return _px[k]
# ------------------------------------------------ the citizens
HATS=.92; NOCAP={'sol_red','sol_green','vil_redhood','vil_pointer'}; HFIT={'vil_overseer':(4,6,.90,4),'vil_green':(-6,1,.94,-4),'vil_yellow':(-4,2,.88,-6),'vil_pilgrim':(0,4,.84,3),'vil_redlady':(2,2,.90,3),'vil_orange':(-2,1,.88,-3),'vil_rosegown':(-2,3,.90,4)}; FOLK_I=lambda n:(FOLK+TR).index(n)     # cap fitted to each skull: dx, dy, size, tilt; helmets and hoods wear none
FOLK='vil_overseer vil_green vil_yellow vil_redhood vil_pilgrim sol_green vil_redlady sol_red vil_pointer vil_orange vil_pinkrobe vil_rosegown'.split(); TR=['trm_red','trm_pink']
def gait(P,u,k=1.):
    """goose step with a planted, flat standing foot. u 0..1; returns pose and the standing shin"""
    o={}; L0=P.rig.get('leg0',{}); hip=P.rig.get('hip',{})
    if 'legL' not in P.parts: return dict(root=(3.2*math.sin(2*math.pi*u),0,0)),None
    for n,q in(('L',u),('R',(u+.5)%1)):
        z0=L0.get('leg'+n,0)
        if q<.5: s=q/.5; fw=25*k-47*k*s; a=z0-fw; sh=-a+(10 if s>.7 else 0)
        else: s=(q-.5)/.5; fw=-22*k+(66*k)*s**.8; a=z0-fw; sh=-a*(1-s)+62*math.sin(math.pi*min(1,s*1.15))*(1 if s<.87 else 0)
        o['leg'+n]=(a,hip.get('leg'+n,0),0); o['shin'+n]=sh
    return o,('shinL' if u<.5 else 'shinR')
CAPS=[]
def noise(h,w,s_,seed): n=np.random.default_rng(seed).normal(0,1,(int(h/s_)+3,int(w/s_)+3)).astype(np.float32); return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
def wear(c,k):
    """make a clean cap look as old as the heads: a wandering edge, a pen line that skips, hatching on the dark side, rubbed paint"""
    h,w=c.shape[:2]; y,x=np.mgrid[0:h,0:w].astype(np.float32); c=cv2.remap(c,x+1.5*noise(h,w,17,k)+.5*noise(h,w,6,k+9),y+1.5*noise(h,w,19,k+1)+.5*noise(h,w,6,k+8),cv2.INTER_LINEAR); a=c[...,3:]; col=rgb(c); L=lum(col); wide=cv2.GaussianBlur(c,(0,0),9); wide=wide[...,:3]/np.maximum(wide[...,3:],1e-3)
    skip=(ss(.32,.16,L)*ss(.35,1.0,noise(h,w,11,k+2)))[...,None]*.8; col=col*(1-skip)+wide*1.1*skip; col*=(1+.13*noise(h,w,26,k+3)+.07*noise(h,w,4,k+4))[...,None]
    buf=np.zeros((h,w,4),np.uint8); sf=skia.Surface(buf,colorType=skia.kRGBA_8888_ColorType); cv=sf.getCanvas(); r=np.random.default_rng(k+20)
    for i in range(520):
        px,py=r.random()*w,r.random()*h; l=9+18*r.random(); t=1.05+.35*r.random(); cv.drawLine(px,py,px+l*math.cos(t),py+l*math.sin(t),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.12,.05,.04,.85),StrokeWidth=1.3+1.3*r.random(),StrokeCap=skia.Paint.kRound_Cap))
    sf.flushAndSubmit(); g=cv2.GaussianBlur(c[...,3],(0,0),14); gx=cv2.Sobel(g,cv2.CV_32F,1,0,ksize=5)/24; dark=np.clip(-gx*14,0,1)*(L>.2); ht=(buf[...,3].astype(np.float32)/255*dark*.75)[...,None]; col=col*(1-ht)+np.array([.13,.05,.04],np.float32)*ht
    rub=(ss(1.5,2.2,noise(h,w,7,k+5)+.55*noise(h,w,40,k+6)))[...,None]*.45; col=col*(1-rub)+np.array([.80,.68,.49],np.float32)*rub; return np.dstack([np.clip(col*.93,0,1)*a,a]).astype(np.float32)
def caps():
    """three caps of the king's own striped cloth, two horns with bells and a fur band; the same livery, never the same fall. pivot (260,330) on a 520x380 sheet"""
    raw=load(FOOL+'robe.png'); red=np.ascontiguousarray(raw[330:1330,235:560]); fur=np.ascontiguousarray(raw[2150:2300,260:470]); l=lum(red[...,:3].astype(np.float32))/255; l=np.clip((l-l.mean())*1.5+.60,0,1); och=np.ascontiguousarray(np.dstack([(np.stack([l*235,l*170,l*62],-1)).astype(np.uint8),red[...,3]])); blk=np.ascontiguousarray(np.dstack([(np.stack([l*92,l*50,l*48],-1)).astype(np.uint8),red[...,3]])); rng=np.random.default_rng(4)
    def horn(C,P,w,tx): t,e,an=tube(520,380,P,w,tx,ink=(.13,.05,.04),st=5.,vs=1.3); C.over(t,.45,bl=5,off=(2,4)); return e,an
    for L_,R_,ta,tb in ((((232,300),(150,40),(40,196)),((292,300),(372,70),(470,222)),red,och),(((236,300),(120,90),(66,250)),((286,300),(350,-10),(462,150)),och,red),(((230,300),(190,-40),(62,120)),((290,300),(420,110),(440,262)),red,blk)):
        C=Cv(520,380); ends=[horn(C,R_,[150,128,74,30],tb),horn(C,L_,[150,132,78,30],ta)]
        for (x,y),an in ends:
            buf=np.zeros((380,520,4),np.uint8); sf=skia.Surface(buf,colorType=skia.kRGBA_8888_ColorType); c=sf.getCanvas(); P=lambda col,st=None:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col),**({} if st is None else dict(Style=skia.Paint.kStroke_Style,StrokeWidth=st,StrokeCap=skia.Paint.kRound_Cap))); y+=12; c.drawCircle(x,y,22,P((.80,.55,.16,1))); c.drawCircle(x-6,y-7,8,P((.98,.84,.46,1))); c.drawArc(skia.Rect.MakeLTRB(x-20,y-20,x+20,y+20),20,120,False,P((.45,.24,.06,1),5)); c.drawCircle(x,y,22,P((.13,.05,.04,1),5)); c.drawLine(x-11,y+5,x+11,y+5,P((.13,.05,.04,1),4.5)); c.drawCircle(x,y+11,3.5,P((.13,.05,.04,1))); sf.flushAndSubmit(); C.over(buf.astype(np.float32)/255,.35,bl=4,off=(1,3))
        b,_,_=tube(520,380,((140,318),(260,372),(380,318)),[40,54,40],fur,ink=(.16,.08,.06),st=5.,vs=1.4); C.over(b,.5,bl=6,off=(0,5)); CAPS.append(wear(C.c.copy(),len(CAPS)))
def person(n,name,pose,stand,H=800,order=True,face='order',rim=False,**kw):
    P=Puppet(_D,CAST+n); files=[os.path.join(P.dir,v['img']) for k,v in P.parts.items() if k in('torso','head','hips')]; col=border(files); C=Cv(H*1.9,H*1.75); X,Y=H*.95,H*1.5; M=P.solve(X,Y,H,pose,jitter=0); hid=set(P.rig.get('hides',{}).get('order',())) if order else set(); k0=H/P.h; low=None; ks=sorted(P.parts,key=lambda m:P.parts[m].get('z',0))
    for m in ks:
        q=P.parts[m]
        if m in hid or (m=='order_hat' and n in NOCAP) or (q.get('grp') and not(order and q['grp']=='order')): continue
        D=M[m]; k=math.hypot(D[0,0],D[1,0]); img=part(P,q.get('faces',{}).get(face,q['img']),col,24 if m[:4]=='shin' else 17) if m!='order_hat' else CAPS[FOLK_I(n)%3]; hf=HFIT.get(n,(0,8,.9,0)); D=D if m!='order_hat' else D@mat(q['pivot'][0]+hf[0],q['pivot'][1]+hf[1],-q.get('rest',0)*.45+hf[3],hf[2]*(-1 if FOLK_I(n)%2 else 1),hf[2],260,334); k=k if m!='order_hat' else k*hf[2]; w=C.warp(img,D,k); C.over(w,.62 if m=='order_hat' else .34,off=(0,H*.012) if m=='order_hat' else None,bl=H*.008 if m=='order_hat' else None)
        if m==stand: ys=np.where(w[...,3].max(1)>.5)[0]; low=ys.max() if len(ys) else None
    if low is None: low=np.where(C.c[...,3].max(1)>.5)[0].max()
    e=edge(C.c,H*.0036); save(name,e,dict(foot=(X,low-H*.004)),H,**kw)
    if rim: glow(name,e,H)
def glow(name,c,H):
    """the light of the gold on the side they turn towards him (the right of the drawing): thin and bright at the edge, soft further in, broken by the folds"""
    a=c[...,3]; col=rgb(c); L=lum(col); n1=-cv2.Sobel(cv2.GaussianBlur(a,(0,0),H*.007),cv2.CV_32F,1,0,ksize=5)/24; n2=-cv2.Sobel(cv2.GaussianBlur(a,(0,0),H*.030),cv2.CV_32F,1,0,ksize=5)/24; f=-cv2.Sobel(cv2.GaussianBlur(L*a,(0,0),H*.004),cv2.CV_32F,1,0,ksize=5)/24; v=np.clip(n1*H*.026,0,1)**1.5*.95+np.clip(n2*H*.060,0,1)*.42*(.55+.9*L)+np.clip(f*H*.02,0,.35)*np.clip(n2*H*.09,0,1); v=np.clip(v,0,1)*a*(.45+.75*L); g=np.stack([np.minimum(1,v*1.25),v*.74,v*.26],-1); ys,xs=np.where(a>.02); y0,y1,x0,x1=max(0,ys.min()-6),ys.max()+6,max(0,xs.min()-6),xs.max()+6; Image.fromarray((np.dstack([np.clip(g/np.maximum(v,1e-3)[...,None],0,1),v])[y0:y1,x0:x1]*255).round().astype(np.uint8)).save(OUT+name+'_r.png',compress_level=1); J[name+'_r']=J[name]
# the witnesses: each has one thing to do when the man in blue turns to gold. name, key, pose, face, legs (phase of the step, None: stands)
WIT=[('vil_orange','x0',dict(head=2,torso=-1),'calm',None),('vil_orange','x1',dict(armR=-30,torso=-4,head=-6),'shock',None),('vil_orange','x2',dict(armR=-62,torso=-9,head=-4),'shock',None),('vil_orange','x3',dict(armR=-66,torso=-12,head=2),'scared',None),('vil_orange','x4',dict(armR=-50,torso=-4,head=16),'sad',None),
 ('vil_green','x0',dict(armL=6,armR=-4,torso=1,head=-2),'calm',None),('vil_green','x1',dict(armL=-40,foreL=-10,armR=-38,foreR=-20,torso=3,head=-4),'shock',.1),('vil_green','x2',dict(armL=-74,foreL=-4,armR=-78,foreR=-4,torso=8,head=-6),'scared',.35),('vil_green','x3',dict(armL=-78,foreL=-16,armR=-84,foreR=-14,torso=-8,head=0),'scared',.62),('vil_green','x4',dict(armL=-76,foreL=-24,armR=-82,foreR=-20,torso=-13,head=4),'scared',.9),('vil_green','x5',dict(armL=-66,foreL=-30,armR=-72,foreR=-30,torso=-6,head=12),'sad',None),
 ('vil_yellow','x0',dict(torso=0,head=0),'calm',None),('vil_yellow','x1',dict(armL=-70,foreL=10,armR=-40,torso=-3,head=-4),'shock',.12),('vil_yellow','x2',dict(armL=-104,foreL=-34,armR=-70,torso=-7,head=0),'shock',.62),('vil_yellow','x3',dict(armL=-92,foreL=-46,armR=-64,torso=-9,head=6),'scared',None),('vil_yellow','x4',dict(armL=-40,foreL=-30,armR=-20,torso=2,head=20),'sad',None),
 ('vil_pilgrim','x0',dict(torso=-4,head=-8),'calm',None),('vil_pilgrim','x1',dict(armL=-30,foreL=30,torso=-8,head=-8),'shock',.6),('vil_pilgrim','x2',dict(torso=0,head=22),'shock',None),('vil_pilgrim','x3',dict(armL=-12,foreL=14,torso=3,head=19),'scared',None),('vil_pilgrim','x4',dict(torso=5,head=24),'sad',None),
 ('vil_overseer','x0',dict(torso=0,head=-3),'calm',None),('vil_overseer','x1',dict(armL=-10,foreL=-20,armR=-10,torso=-6,head=-4),'shock',.12),('vil_overseer','x2',dict(armL=-40,foreL=-40,armR=-20,torso=-10,head=0),'scared',None),('vil_overseer','x3',dict(armL=-42,foreL=-36,armR=-20,torso=-3,head=14),'sad',None),
 ('vil_green','y0',dict(armL=6,armR=-4,torso=1,head=-2),'calm',None),('vil_green','y1',dict(armL=-30,foreL=-88,armR=-24,foreR=-92,torso=-4,head=-5),'shock',.1),('vil_green','y2',dict(armL=-98,foreL=-46,armR=-10,foreR=-14,torso=-10,head=0),'scared',.62),('vil_green','y3',dict(armL=-92,foreL=-56,armR=-6,foreR=-20,torso=-7,head=4),'scared',.62),('vil_green','y4',dict(armL=4,foreL=-6,armR=-6,foreR=-4,torso=3,head=20),'sad',None),
 ('vil_redhood','y0',dict(torso=-1,head=6),'calm',None),('vil_redhood','y1',dict(armL=-52,foreL=-6,armR=-4,torso=-5,head=8),'shock',.62),('vil_redhood','y2',dict(armL=-78,foreL=-16,armR=-10,torso=-11,head=16),'scared',.12),('vil_redhood','y3',dict(armL=-86,foreL=-22,armR=-13,torso=-8,head=20),'scared',.12),('vil_redhood','y4',dict(armL=-6,foreL=-20,torso=3,head=28),'sad',None),
 ('sol_red','x0',dict(),'order',None),('sol_red','x1',dict(legL=-34,shinL=58),'order',None),('sol_red','x2',dict(legR=-34,shinR=58),'order',None),('sol_red','x3',dict(head=4),'scared',None)]
def crowd():
    caps()
    jobs=[]
    for n in FOLK+TR:
        P=Puppet(_D,CAST+n); side=P.rig.get('side',{})
        for i in range(8):
            g,st=gait(P,(i+.01)/8); sw=math.sin(2*math.pi*i/8); arms={} if n in TR or 'tool' in P.parts else dict(armL=9*sw,armR=-9*sw); pose={**side}; 
            for k,v in arms.items():
                if k in P.parts: pose[k]=pose.get(k,0)+v
            pose.update(g); pose['torso']=-2 if n not in TR else -3; pose['head']=(-9 if i%8<4 else 2) if n in TR else 0
            if 'spear' in P.parts: pose['spear']=-(pose.get('arm'+P.parts['spear']['parent'][-1],0)+pose['torso'])
            jobs.append((n,f'{n}_m{i}',pose,st))
            if n in('vil_overseer','vil_green','vil_yellow','vil_redhood','vil_pilgrim','vil_pointer'):
                up=P.rig.get('up',{}); b=dict(pose); b.update({k:v*(.52 if k.startswith('arm') else .8) for k,v in up.items()}); b['torso']=9; b['head']=7; jobs.append((n,f'{n}_b{i}',b,st))
        pose={**side}; [pose.update({'spear':-(pose.get('arm'+P.parts['spear']['parent'][-1],0))}) for _ in(1,) if 'spear' in P.parts]; jobs.append((n,n+'_s',pose,None)); jobs.append((n,n+'_t',{**pose,'head':-13,'torso':-3},None)); up=P.rig.get('up',{}); jobs.append((n,n+'_f',{**pose,**{k:v*(.42 if k.startswith('arm') else .7) for k,v in up.items()},'torso':-9,'head':-8},None)); jobs.append((n,n+'_d',{**pose,'head':15,'torso':4},None))
    def wit(j):
        n,k,pose,fc,u=j; P=Puppet(_D,CAST+n); q={**P.rig.get('side',{})}; st=None
        if u is not None: g,st=gait(P,u,.8); g.pop('root',None); q.update(g)
        for a_,b_ in pose.items(): q[a_]=((q[a_][0]+b_,)+tuple(q[a_][1:]) if isinstance(q.get(a_),tuple) else b_)
        if 'spear' in P.parts: q['spear']=-(q.get('arm'+P.parts['spear']['parent'][-1],0) if not isinstance(q.get('arm'+P.parts['spear']['parent'][-1],0),tuple) else 0)-q.get('torso',0)
        person(n,f'{n}_{k}',q,st,face=fc,rim=True)
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda j:person(*j),[j for j in jobs if not ONLY or j[1] in ONLY])); list(ex.map(wit,[j for j in WIT if not ONLY or f'{j[0]}_{j[1]}' in ONLY]))
# ------------------------------------------------ the man in blue
PD=CAST+'poet_rig/'; PF=2.                                                            # canvas px = rig px * PK
def faces():
    """his head at twice its size, with painted looks: down (as painted), shut, look (up, frightened), dread (down at his feet), last (at the flower)"""
    col=border([PD+f for f in('head.png','torso.png')]); a=strip(load(PD+'head.png'),col,18); base=cv2.resize(a,None,fx=3,fy=3,interpolation=cv2.INTER_CUBIC); o={}
    def go(kind):
        b=base.copy(); r=b[...,:3].copy(); m=np.zeros(r.shape[:2],np.uint8); E=[(156,182,23,15,16),(209,229,17,13,14)]
        for x,y,w,h,g in E: cv2.ellipse(m,(int(x*3),int(y*3)),(int(w*3),int(h*3)),g,0,360,255,-1)
        if kind in('look','dread','last','lift'): cv2.ellipse(m,(int(141*3),int(255*3)),(int(27*3),int(13*3)),28,0,360,255,-1)
        r=cv2.inpaint(r,m,9,cv2.INPAINT_TELEA); q=cv2.GaussianBlur(r,(0,0),5); mm=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),3)[...,None]; r=(r*(1-mm)+q*mm); g=np.random.default_rng(2).normal(0,3.2,r.shape[:2]).astype(np.float32); r+=cv2.GaussianBlur(g,(0,0),1.2)[...,None]*mm*2; im=np.dstack([np.clip(r,0,255).astype(np.uint8),b[...,3]]); im=np.ascontiguousarray(im); sf=skia.Surface(im,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kUnpremul_AlphaType) if False else None
        buf=np.zeros(im.shape,np.uint8); sf=skia.Surface(buf,colorType=skia.kRGBA_8888_ColorType); c=sf.getCanvas(); c.scale(3,3); P=lambda col,st=None:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col),**({} if st is None else dict(Style=skia.Paint.kStroke_Style,StrokeWidth=st,StrokeCap=skia.Paint.kRound_Cap))); ink=(.17,.10,.09,1); wht=(.93,.90,.86,1)
        def q3(p0,p1,p2,w,cc=ink): p=skia.Path(); p.moveTo(*p0); p.quadTo(*p1,*p2); c.drawPath(p,P(cc,w))
        if kind=='shut':
            q3((138,177),(155,200),(176,190),3.); q3((195,221),(206,240),(223,232),2.7); [q3(p,((p[0]+e[0])/2,(p[1]+e[1])/2),e,1.4) for p,e in(((146,187),(142,193)),((154,191),(152,198)),((163,193),(163,199)),((203,231),(200,237)),((211,234),(210,240)))]; q3((141,170),(158,172),(175,183),1.2,(.45,.33,.30,.8)); q3((121,236),(112,232),(108,224),2.2)
        else:
            dx,dy={'look':(-2,-4),'dread':(-3,5),'last':(6,2),'lift':(6.5,-2.5)}[kind]; op={'look':1.25,'dread':1.05,'last':.95,'lift':1.08}[kind]
            for x,y,w,h,g in((156,182,18.5,10.5*op,16),(209,229,13.5,8.6*op,14)):
                c.save(); c.translate(x,y); c.rotate(g); R=skia.Rect.MakeLTRB(-w,-h,w,h); p=skia.Path(); p.moveTo(-w,0); p.quadTo(0,-h*1.9,w,0); p.quadTo(0,h*1.6,-w,0); c.drawPath(p,P(wht)); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); c.rotate(-g); c.drawCircle(dx*w/18,dy*w/18,w*.40,P((.24,.15,.12,1))); c.drawCircle(dx*w/18,dy*w/18,w*.20,P((.05,.03,.03,1))); c.drawCircle(dx*w/18-w*.14,dy*w/18-w*.15,w*.09,P((1,1,.97,1))); c.restore(); p=skia.Path(); p.moveTo(-w-1,0); p.quadTo(0,-h*1.9,w+1,0); c.drawPath(p,P(ink,2.9)); p=skia.Path(); p.moveTo(-w,0); p.quadTo(0,h*1.6,w,0); c.drawPath(p,P((.40,.27,.24,1),1.4)); c.restore()
            if kind=='look': q3((126,151),(152,131),(190,163),3.); q3((213,196),(228,190),(238,206),2.6); c.save(); c.translate(142,256); c.rotate(28); c.drawOval(skia.Rect.MakeLTRB(-11,-7.5,11,7.5),P((.30,.06,.05,1))); c.drawOval(skia.Rect.MakeLTRB(-11,-7.5,11,7.5),P((.62,.27,.24,1),2.6)); c.restore()
            elif kind=='dread': q3((133,142),(160,140),(186,170),3.); q3((209,190),(226,190),(236,210),2.6); q3((119,254),(143,243),(163,275),3.2); q3((128,258),(144,254),(156,271),3.4,(.70,.33,.30,1))
            else: q3((134,146),(158,142),(186,168),3.); q3((208,192),(224,192),(236,210),2.6); q3((121,248),(143,247),(160,269),3.); q3((130,256),(145,257),(156,269),3.2,(.72,.36,.33,1))
        sf.flushAndSubmit(); al=buf[...,3:].astype(np.float32)/255; im=im.astype(np.float32); im[...,:3]=im[...,:3]*(1-al)+buf[...,:3].astype(np.float32); return pre(np.clip(im,0,255).astype(np.uint8))
    o['down']=pre(base); 
    for k in('shut','look','dread','last','lift'): o[k]=go(k)
    return o
def poet():
    col=border([PD+f for f in('head.png','torso.png')]); T=strip(load(PD+'torso.png'),col,18); hh,ww=T.shape[:2]; sm=np.zeros((hh,ww),np.uint8); cv2.polylines(sm,[np.array([(576,372),(520,470),(470,556),(424,610),(384,656)])],False,255,62,cv2.LINE_AA); rr=T[...,:3].copy(); ip=cv2.inpaint(rr,sm,7,cv2.INPAINT_TELEA).astype(np.float32); dn=np.roll(rr,-120,0).astype(np.float32); ip+=(dn-cv2.GaussianBlur(dn,(0,0),9))*.9; q_=cv2.GaussianBlur(sm.astype(np.float32)/255,(0,0),3)[...,None]; T[...,:3]=np.clip(rr*(1-q_)+ip*q_,0,255).astype(np.uint8); Yy,Xx=np.mgrid[0:hh,0:ww].astype(np.float32); PIV=(345.,700.); d=np.hypot(Xx-PIV[0],Yy-PIV[1]); T[530:620,20:75]=0; op=cv2.dilate(cv2.morphologyEx((T[...,3]>100).astype(np.uint8),cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))),np.ones((3,3),np.uint8)); T[...,3]=np.minimum(T[...,3],cv2.GaussianBlur(op.astype(np.float32),(0,0),.8)*255).astype(np.uint8); tf=pre(T); up=np.maximum((Yy<PIV[1]).astype(np.float32),ss(238,214,d)); ch=tf*up[...,None]; sk=tf*np.maximum((Yy>PIV[1]-1),(d<232)).astype(np.float32)[...,None]
    A=strip(load(PD+'armL.png'),col,18); af=pre(A); y,x=np.mgrid[0:A.shape[0],0:A.shape[1]].astype(np.float32); af=af*ss(352,322,x+.12*np.abs(y-190))[...,None]; ar=af[:,::-1].copy(); R=load(PD+'foreR.png'); R=strip(R,col,18); pm=np.zeros(R.shape[:2],np.uint8); cv2.fillPoly(pm,[np.array([(36,48),(60,41),(100,40),(128,42),(146,44),(157,56),(160,80),(158,108),(152,136),(146,165),(140,198),(128,236),(70,238),(36,212),(48,178),(62,150),(38,112)])],255); fr=pre(R)*cv2.GaussianBlur(cv2.erode(pm,np.ones((5,5),np.uint8)).astype(np.float32)/255,(0,0),3)[...,None]; fist=np.zeros(R.shape[:2],np.uint8); cv2.fillPoly(fist,[np.array([(36,50),(62,42),(98,46),(112,62),(100,96),(74,112),(44,108)])],255); fs=pre(R)*cv2.GaussianBlur(fist.astype(np.float32)/255,(0,0),1.2)[...,None]
    tu=np.ascontiguousarray((np.clip(tf,0,1)*255).round().astype(np.uint8)); Y0,Y1=860.,470.
    def coat(M,bend):
        """the whole coat on one curve: straight below Y0, turned by bend above Y1. returns the picture and the matrix of the chest"""
        ys=np.concatenate([np.arange(0,Y1,60.),np.arange(Y1,Y0,13.),np.arange(Y0,hh+59,60.)]); xs=np.linspace(0,ww,15); yy=np.linspace(Y0,Y1,200); th=math.radians(bend)*ss(Y0,Y1,yy); st=(Y0-Y1)/199; px=PIV[0]+np.concatenate([[0],np.cumsum(np.sin(th[1:])*st)]); py=Y0-np.concatenate([[0],np.cumsum(np.cos(th[1:])*st)]); c=mat(float(px[-1]),float(py[-1]),bend,1,1,PIV[0],Y1); V=[]; T_=[]
        for y_ in ys:
            for x_ in xs:
                if y_>=Y0: v=np.array([x_,y_,1.])
                elif y_<=Y1: v=c@np.array([x_,y_,1.])
                else: a=float(np.interp(Y0-y_,Y0-yy,th)); v=np.array([np.interp(Y0-y_,Y0-yy,px)+(x_-PIV[0])*math.cos(a),np.interp(Y0-y_,Y0-yy,py)+(x_-PIV[0])*math.sin(a),1.])
                v=M@v; V.append(skia.Point(float(v[0]),float(v[1]))); T_.append(skia.Point(float(x_),float(y_)))
        n=len(xs); ix=[]; [ix.extend([j*n+i,j*n+i+1,(j+1)*n+i,(j+1)*n+i,j*n+i+1,(j+1)*n+i+1]) for j in range(len(ys)-1) for i in range(n-1)]; buf=np.zeros((H_,W_,4),np.uint8); s_=skia.Surface(buf,colorType=skia.kRGBA_8888_ColorType); im=skia.Image.fromarray(tu,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType) if False else skia.Image.fromarray(tu,colorType=skia.kRGBA_8888_ColorType); s_.getCanvas().drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,V,T_,[skia.ColorWHITE]*len(V),ix),skia.Paint(Shader=im.makeShader(skia.TileMode.kDecal,skia.TileMode.kDecal,skia.SamplingOptions(skia.FilterMode.kLinear)),AntiAlias=True),skia.BlendMode.kModulate); s_.flushAndSubmit(); return buf.astype(np.float32)/255,M@c
    # the outstretched arm gets a hand that closes: the fist of his other arm, turned into the wrist
    hd0=np.zeros(A.shape[:2],np.uint8); cv2.fillPoly(hd0,[np.array([(0,300),(40,236),(84,228),(132,300),(128,322),(80,433),(0,433)])],255); ag=(af*(1-cv2.GaussianBlur(hd0.astype(np.float32)/255,(0,0),1.5))[...,None]); fw=cv2.warpAffine(fs,mat(104,266,-68,1.02,1.02,116,82)[:2],(A.shape[1],A.shape[0]),flags=cv2.INTER_CUBIC); ag=(ag*(1-fw[...,3:])+fw)[:,::-1].copy(); fw=fw[:,::-1].copy()
    hm=np.zeros(A.shape[:2],np.uint8); cv2.fillPoly(hm,[np.array([(0,300),(70,250),(112,262),(128,300),(80,400),(0,400)])],255); hf=(af*cv2.GaussianBlur(hm.astype(np.float32)/255,(0,0),1.5)[...,None])[:,::-1].copy()
    au=ar*(ss(300,235,np.hypot((x-95)*1.25,y-40)))[...,None]; LL,LR=[pre(strip(load(PD+f'leg{s}.png'),col,18)) for s in 'LR']; F=faces(); K=.92; W_,H_=2300,1950; OX,OY=1000.,1790.; Pk=np.zeros((230,330,4),np.float32); cv2.ellipse(Pk,(146,72),(100,70),0,0,360,(.40,.315,.27,1.),-1,cv2.LINE_AA); Pk=cv2.GaussianBlur(Pk,(0,0),2.); Pk[...,:3]*=(.8+.4*cv2.GaussianBlur(np.random.default_rng(5).random((230,330)).astype(np.float32),(0,0),2.2))[...,None]
    def one(name,bend=0,dy=0,dx=0,rot=0,head=0,armL=0,armF=None,foreR=None,face='down',el=0,grip=False,lL=0,lR=0,hL=0,hR=0,g=False,hx=0,hy=0,**kw):
        C=Cv(W_,H_); B=np.array([[K,0,OX-378*K],[0,K,OY-1383*K],[0,0,1.]]); q=lambda im,M,sh=.40,s=1.:C.over(C.warp(im,M,K*s),sh)
        q(LL,B@mat(233,1118+hL,lL,1,1,154,63),0); q(LR,B@mat(553,1113+hR,lR,1,1,79,63),0)
        r=B@mat(345+dx,1118+dy,rot,1,1,345,1118); w,c=coat(r,bend); C.over(w,.5); q(Pk,c@mat(393,118,head*.5,1,1,150,118),0); hd=c@mat(393+hx,118+hy,head,1/3,1/3,131*3,323*3); pts={}
        if foreR is not None: ea=math.radians(el); ex,ey=548+40*math.cos(ea)-247*math.sin(ea),236+40*math.sin(ea)+247*math.cos(ea); fm=c@mat(ex,ey,foreR,1,1,94,236); q(au,c@mat(548,236,14+foreR*(.5 if el==0 else .12)+el,.86,.92,A.shape[1]-261,58),.40); q(fr,fm,.42)
        q(F[face],hd,.45,1/3)
        am=c@mat(80,233,armL,1,1,261,58); q(af,am,.42)
        if armF is not None: fa=c@mat(556,262,armF,1,1,A.shape[1]-261,58); q(ag if grip else ar,fa,.42)
        P2=lambda M,x,y:tuple((M@np.array([x,y,1.]))[:2]); pts['foot']=(OX,OY); pts['eyes']=P2(hd,182*3,205*3); pts['eyeL']=P2(hd,156*3,182*3)
        O=Cv(W_,H_)
        if foreR is not None: pts['hand']=P2(fm,70,82); O.over(O.warp(fs,fm,K),0); ang=bend+rot+foreR
        elif armF is not None: pts['hand']=P2(fa,A.shape[1]-1-78,318) if grip else P2(fa,A.shape[1]-58,352); O.over(O.warp(fw if grip else hf,fa,K),0); ang=bend+rot+armF
        else: ang=0; pts['hand']=pts['foot']
        nn_,lb,st_,_c=cv2.connectedComponentsWithStats((C.c[...,3]>.25).astype(np.uint8)); C.c[np.isin(cv2.dilate(lb.astype(np.float32),np.ones((5,5),np.uint8)).astype(int),[i for i in range(1,nn_) if st_[i,4]<1500])]=0      # loose crumbs
        fh=1651*K; e=edge(C.c,5.2); save('poet_'+name,e,pts,fh,ang=ang,**kw)
        if O.c[...,3].max()>0: save('poet_'+name+'_h',O.c,pts,fh)
        if g: save('poet_'+name+'_g',edge(gold(C.c),4.,(.66,.42,.12)),pts,fh)
    jobs=[(f'w{i}',dict(bend=1.5*math.sin(i*math.pi/4),head=3*math.sin(i*math.pi/2),armL=9*math.sin(i*math.pi/4),foreR=5*math.sin(i*math.pi/4),lL=20*math.sin(i*math.pi/4),lR=-20*math.sin(i*math.pi/4),dy=-14*abs(math.cos(i*math.pi/4)),hL=-26*max(0,math.cos(i*math.pi/4)),hR=-26*max(0,-math.cos(i*math.pi/4)))) for i in range(8)]
    jobs+=[('stop',dict(bend=-5,head=-10,armL=12,foreR=6)),('see',dict(bend=13,head=15,armL=14,armF=-34)),('go',dict(bend=30,dy=95,head=12,armL=22,armF=-26,lL=-6,lR=6)),
      ('pick',dict(bend=42,dy=178,head=0,armL=30,armF=-9,lL=-10,lR=10)),('grip',dict(bend=45,dy=180,head=4,armL=34,armF=-11,grip=True,lL=-10,lR=10)),('tug',dict(bend=34,dy=150,head=-4,armL=44,armF=-6,grip=True,lL=-10,lR=10,face='shut')),('tug2',dict(bend=39,dy=172,head=-10,armL=54,armF=-9,grip=True,lL=-11,lR=11,face='shut')),('pop',dict(bend=25,dy=104,head=-8,armL=40,armF=-34,grip=True,lL=-7,lR=7,face='last')),('stp1',dict(bend=13,rot=8,dy=-14,dx=34,head=-6,armL=58,foreR=-2,face='look',g=True,lL=-6,lR=15,hR=-24)),('stp2',dict(bend=-4,rot=-3,dy=26,dx=6,head=14,armL=46,foreR=6,face='dread',g=True,lL=-3,lR=2)),('free',dict(bend=12,dy=60,head=0,armL=20,armF=-52,grip=True,lL=-4,lR=4)),('up',dict(bend=-7,dy=-8,head=-4,armL=-4,foreR=-10)),
      ('nose',dict(bend=3,head=16,armL=10,foreR=0)),('in1',dict(bend=-3,dy=-10,head=8,armL=4,foreR=-6,face='shut',hy=-4)),('in2',dict(bend=-6,dy=-16,head=3,armL=0,foreR=-9,face='shut',hy=-8)),('out',dict(bend=2,dy=0,head=13,armL=9,foreR=-2,face='shut')),
      ('hear',dict(bend=0,head=2,armL=6,foreR=2,face='last')),('look',dict(bend=-7,head=-17,armL=16,foreR=10,face='look',g=True)),('feet',dict(bend=11,head=19,armL=30,foreR=6,face='dread',g=True)),('pul1',dict(bend=-9,rot=-4,dy=-8,dx=-16,head=8,armL=52,foreR=4,face='dread',g=True,lL=-5,lR=-5)),('pul2',dict(bend=15,rot=5,dy=-12,dx=24,head=6,armL=34,foreR=-4,face='dread',g=True,lL=5,lR=5)),('pul3',dict(bend=-14,rot=-5,dy=-10,dx=-20,head=2,armL=60,foreR=0,face='look',g=True,lL=-7,lR=-7)),
      ('sq',dict(bend=17,dy=62,head=2,armL=26,foreR=6,face='dread',g=True,lL=-4,lR=4)),('hv1',dict(bend=-9,rot=-7,dy=-22,dx=-6,head=-8,armL=62,foreR=2,face='look',g=True,lL=-6,lR=-3)),('hv2',dict(bend=-7,rot=-9,dy=-16,dx=-14,head=-6,armL=70,foreR=4,face='look',g=True,lL=-8,lR=-4)),
      ('lift1',dict(bend=6,dy=6,head=-4,armL=22,foreR=8,el=-14,face='dread',g=True)),('lift2',dict(bend=1,dy=-4,head=-12,armL=14,foreR=18,el=-34,face='lift',g=True)),('hold',dict(bend=2,dy=-6,head=-15,armL=8,foreR=24,el=-50,face='lift',g=True)),('holdb',dict(bend=2,dy=-6,head=-15,armL=8,foreR=24,el=-50,face='shut',g=True)),
      ('str1',dict(bend=1,dy=-10,head=-22,hx=4,hy=-8,armL=14,foreR=30,el=-56,face='look',g=True)),('str2',dict(bend=0,dy=-12,head=-27,hx=6,hy=-12,armL=12,foreR=34,el=-60,face='lift',g=True)),('hold3',dict(bend=2,dy=-6,head=-24,hx=5,hy=-9,armL=8,foreR=24,el=-50,face='look',g=True)),
      ('turn',dict(bend=8,rot=2,head=8,armL=-34,foreR=-8,face='dread',g=True)),('shld',dict(bend=15,rot=3,dy=10,head=15,armL=-66,foreR=-12,face='last',g=True)),('end',dict(bend=17,rot=3,dy=12,head=19,armL=-72,foreR=-14,face='last',g=True))]
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j:one(j[0],**j[1]),[j for j in jobs if not ONLY or j[0] in ONLY]))
# ------------------------------------------------ the king: robe with real sleeves; and his colossus
def tube(w,h,P,wd,tex,ink=(.20,.06,.05),st=6.,v0=0.,vs=1.,melt=False):
    """cloth swept along a curve: P points (canvas px), wd widths; tex RGBA uint8, u across, v along"""
    P=np.array(P,float); t=np.linspace(0,1,60); b=((1-t)**2)[:,None]*P[0]+(2*t*(1-t))[:,None]*P[1]+(t*t)[:,None]*P[2]; d=np.gradient(b,axis=0); n=np.stack([-d[:,1],d[:,0]],1); n/=np.linalg.norm(n,axis=1)[:,None]; ww=np.interp(t,np.linspace(0,1,len(wd)),wd)[:,None]/2; L,R=b+n*ww,b-n*ww; ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(b,axis=0),axis=1))]); buf=np.zeros((int(h),int(w),4),np.uint8); s=skia.Surface(buf,colorType=skia.kRGBA_8888_ColorType); c=s.getCanvas(); im=skia.Image.fromarray(np.ascontiguousarray(tex),colorType=skia.kRGBA_8888_ColorType); sh=im.makeShader(skia.TileMode.kMirror,skia.TileMode.kMirror,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); pos=[]; uv=[]
    for i in range(60): pos+=[skia.Point(*L[i]),skia.Point(*R[i])]; uv+=[skia.Point(2,v0+ln[i]*vs),skia.Point(tex.shape[1]-2,v0+ln[i]*vs)]
    p=skia.Path(); p.addPoly([skia.Point(*q) for q in L[10 if melt else 0:]],False); p.addPoly([skia.Point(*q) for q in R[10 if melt else 0:]],False); p.moveTo(*L[-1]); p.lineTo(*R[-1]); 
    if not melt: p.moveTo(*L[0]); p.lineTo(*R[0])
    c.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*ink,1),Style=skia.Paint.kStroke_Style,StrokeWidth=st*2,StrokeJoin=skia.Paint.kRound_Join,StrokeCap=skia.Paint.kRound_Cap)); vc=[skia.ColorSetARGB(*[int(255*min(1,max(0,(i-1)/8))) if melt else 255]*4) for i in range(60) for _ in(0,1)]; c.drawVertices(skia.Vertices(skia.Vertices.kTriangleStrip_VertexMode,pos,uv,vc),skia.Paint(Shader=sh,AntiAlias=True),skia.BlendMode.kModulate); s.flushAndSubmit(); f=buf.astype(np.float32)/255; x=d[-1]/np.linalg.norm(d[-1]); return f,b[-1],math.degrees(math.atan2(x[1],x[0]))
ROBE=[(415,38),(560,30),(720,30),(815,48),(880,110),(905,215),(842,330),(822,400),(792,540),(772,700),(816,900),(858,1085),(866,1260),(878,1500),(930,1720),(1004,1905),(1050,1962),(1236,2098),(1062,2388),(1000,2392),(840,2210),(800,2262),(640,2262),(606,2350),(560,2450),(470,2535),(400,2548),(375,2490),(330,2470),(192,2412),(224,2290),(278,2140),(262,1990),(232,1760),(206,1500),(200,1180),(186,900),(170,640),(166,460),(186,290),(236,170),(320,86)]
_K={}
TILT={'see':-34,'sad1':-38,'sad2':-42,'vain1':-30,'turn':-26,'rec2':-40,'rec3':-32,'glad':-36,'shock1':-76,'shock2':-68,'shock3':-72,'rec1':-60,'comp1':-66,'comp2':-58}
def king(name,K,pose,face,aL,aR,W,Hh,O,swap={},big=1.,fistL=False,turn=False,compass=False,goldit=False,facehole=False):
    """aL, aR: (elbow, hand) measured from the shoulder, in rig px, unflipped (he looks LEFT). O: where the feet stand on the canvas"""
    P=Puppet(_D,FOOL[:-1]); 
    if not _K:
        col=border([FOOL+f for f in('head.png','crown.png','armL.png','foreL.png')]); _K['col']=col; r=load(FOOL+'robe.png'); m=np.zeros(r.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(ROBE)],255); r=strip(r,col,16); r[...,3]=np.minimum(r[...,3],cv2.GaussianBlur(m,(0,0),1.4)); _K['robe']=pre(r); raw=load(FOOL+'robe.png'); _K['cloth']=np.ascontiguousarray(raw[330:1330,235:560]); _K['fur']=np.ascontiguousarray(raw[2150:2300,260:470]); h=load(FOOL+'foreL.png'); m=np.zeros(h.shape[:2],np.uint8); cv2.fillPoly(m,[np.array([(262,352),(292,344),(330,336),(384,350),(350,372),(312,382),(304,398),(316,412),(334,410),(338,396),(356,398),(378,428),(386,500),(388,536),(352,508),(300,446),(262,428),(246,396)])],255); bl=cv2.dilate(((h[...,2].astype(int)>h[...,0].astype(int)-14)&(lum(h[...,:3].astype(np.float32))>40)).astype(np.uint8)*255,np.ones((5,5),np.uint8)); h[...,3]=np.minimum(h[...,3],cv2.GaussianBlur(cv2.subtract(m,bl),(0,0),1.)); o=load(FOOL+'foreL_open.png'); o[:392]=0; o[...,3]=np.minimum(o[...,3],255); _K['hand']=pre(strip(o,col,8,22)); _K['fist']=pre(strip(load(FOOL+'handR.png'),np.array([190,150,100]),8,20))
    c=Cv(W,Hh); M=P.solve(O[0],O[1],P.h*K,pose,jitter=0); f=P.rig['hides']['robe']; T=M['torso']; pt=lambda M_,x,y:(M_@np.array([x,y,1.]))[:2]
    def arm(S0,q,fist,shade=.45):
        if S0[0]<100: q=[(a_-92,b_-6) for a_,b_ in q]; S0=(S0[0]+92,S0[1]+6)
        S1=pt(T,*S0); a=T[:2,:2]; E=S1+a@np.array(q[0],float); H=S1+a@np.array(q[1],float); t,e,an=tube(W,Hh,(S1,E*1.0,H),[170*K,215*K,240*K,262*K],_K['cloth'],st=6*K,vs=1/K*.9,melt=not fist or fistL); d=np.array([math.cos(math.radians(an)),math.sin(math.radians(an))])
        s=1.12*K if not fist else 1.5*K; hm=mat(*(e+d*4*K),an-90,s,s,*((184,398) if not fist else (82,30)))
        c.over(c.warp(_K['fist' if fist else 'hand'],hm,s),shade); tip=pt(hm,*((190,600) if not fist else (82,110)))
        c.over(t,shade); cf,_,_=tube(W,Hh,(e-d*46*K,e-d*10*K,e+d*30*K),[270*K,282*K],_K['fur'],ink=(.30,.19,.13),st=8*K,vs=1/K*.8); c.over(cf,.5); return tip,hm
    def grp(sel,shade=.40):
        for n in sorted(P.parts,key=lambda n:P.parts[n].get('z',0)):
            if n not in sel: continue
            q=P.parts[n]; fc=q.get('faces',{}); im=fc.get(swap.get(n,face),q['img']) if fc else q['img']; k=math.hypot(M[n][0,0],M[n][1,0]); D=M[n]
            if turn: px=pt(M['head'],573,1150)[0]+turn; D=np.array([[-1,0,2*px],[0,1,0],[0,0,1.]])@D
            if big!=1: z=mat(*pt(M['head'],573,1150),0,big,big,*pt(M['head'],573,1150)); D=z@D; k*=big
            c.over(c.warp(part(P,im,_K['col'],16),D,k),0 if n in('eyes','brows','mouth') else shade)
    tR,hR=arm((560,265),aR,True)
    compass=TILT.get(name[2:],compass)
    if compass: q=P.parts['h_compass']; D=mat(*tR,compass,K*1.15,K*1.15,*q['pivot']); c.over(c.warp(part(P,q['img'],_K['col']),D,K*1.15),.4)
    c.over(c.warp(_K['robe'],M['robe'],K*1.03),.35); g=['head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown']; grp(g); tL,_=arm((8,250),aL,fistL)
    z=mat(*pt(M['head'],573,1150),0,big,big,*pt(M['head'],573,1150)) if big!=1 else np.eye(3); pts=dict(foot=O,face=pt(z@M['head'],325,655),eL=pt(z@M['eyes'],172,172),eR=pt(z@M['eyes'],502,172),tL=tL,tR=tR); a=M['head']
    if turn: px=pt(M['head'],573,1150)[0]+turn; [pts.__setitem__(k,(2*px-pts[k][0],pts[k][1])) for k in('face','eL','eR')]; a=np.diag([1.,1.,1.])@a; a=a.copy(); a[1,0]*=-1
    ang=math.degrees(math.atan2(a[1,0],a[0,0]))
    save(name,edge(gold(c.c),3.,(.50,.28,.06)) if goldit else edge(c.c,1.8,(.10,.065,.05)) if name[:2]=='m_' else edge(c.c,4.6),pts,P.h*K,ang=ang,fs=math.hypot(a[0,0],a[1,0])*big)
def kings():
    dn=((-150,430),(-110,800)); dnR=((230,420),(210,740)); cheek=((-420,250),(120,-215))
    MR=lambda q:[(('m_'+j[0][2:],)+j[1:]) for j in q if 'comp' in j[0]]      # for the close-up in the mirror: almost no cut edge
    J_=[('k_stand',dict(torso=-3,head=-6),'smug',dn,dnR,0),('k_vain1',dict(torso=3,head=9,crest=-6),'smug',((-450,330),(-330,-120)),dnR,3),('k_vain2',dict(torso=1,head=-7,crest=8),'delight',((-470,300),(-390,-60)),dnR,-4),('k_lean',dict(torso=-10,head=-10,crest=-12),'curious',((-330,390),(-420,560)),((260,400),(300,700)),6),
     ('k_face1',dict(torso=-8,head=-4,crest=-6),'curious',((-450,280),(-70,-130)),dnR,3),('k_face2',dict(torso=-9,head=2,crest=2),'curious',cheek,dnR,2),
     ('k_shock1',dict(torso=8,head=16,crest=30,earL=-20,earR=22),'shock',((-430,60),(-520,-520)),((430,120),(590,-330)),-26),('k_shock2',dict(torso=10,head=12,crest=-14,earL=14,earR=-16),'shock',((-450,90),(-560,-470)),((440,120),(620,-290)),-18),('k_shock3',dict(torso=9,head=14,crest=10),'shock',((-450,110),(-570,-440)),((430,130),(600,-300)),-22),
     ('k_rec1',dict(torso=4,head=8,crest=8),'worry',((-440,240),(-560,-160)),((400,250),(560,60)),-14),('k_rec2',dict(torso=-3,head=0,crest=-4),'curious',((-400,330),(-470,250)),((330,340),(420,480)),-4),('k_rec3',dict(torso=-9,head=-6,crest=-6),'smug',((-400,350),(-450,330)),((280,390),(330,650)),3),('k_glad',dict(torso=-8,head=-3,crest=4),'power',((-400,350),(-450,330)),((280,390),(330,650)),3),
     ('k_see',dict(torso=-12,head=-16,crest=-8),'smug',((-450,300),(-430,60)),dnR,3,dict(eyes='down')),('k_sad1',dict(torso=-13,head=-18,crest=-34,earL=10,earR=-8),'worry',((-440,360),(-400,380)),dnR,3,dict(eyes='down')),('k_sad2',dict(torso=-7,head=-15,crest=-42,earL=16,earR=-14),'sad',((-430,330),(-70,250)),dnR,2,dict(eyes='down')),('k_turn',dict(torso=2,head=6,crest=-30,earL=10,earR=-10),'sad',dn,dnR,1),('k_go',dict(torso=-7,head=-8,crest=-12),'calm',dn,dnR,4),
     ('k_grin1',dict(torso=2,head=4,crest=6),'power',((-420,330),(-420,240)),((350,330),(480,330)),4),('k_comp1',dict(torso=6,head=-10,crest=12,earL=8,earR=-8),'power',((-330,400),(-330,520)),((430,130),(560,-330)),-14),('k_comp2',dict(torso=8,head=-15,crest=-8,earL=-6,earR=8),'power',((-330,390),(-350,480)),((430,90),(550,-400)),-10)]
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j:king(j[0],.52,{**j[1],**{q:4 for q in('tasL','tasR')}},j[2],j[3],j[4],2300,2050,(1080,1790),compass=j[5] or .01,turn=-34 if 'comp' in j[0] else 0,swap=j[6] if len(j)>6 else {}),[j for j in J_+MR(J_) if not ONLY or j[0] in ONLY]))
def colossus():
    """his golden image on the litter: the same puppet with his real forearms (last round), the head 1.2 times larger, then gold()"""
    K=.36; W,Hh=1400,1500; O=(680,1300); big=1.2; P=Puppet(_D,FOOL[:-1]); col=border([FOOL+f for f in('head.png','crown.png','armL.png','foreL.png')]); sw=dict(mouth='grin',brows='wild',eyes='goldwide'); HD=('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown'); hid=set(P.rig['hides']['robe'])|set(P.rig['hides']['openL'])
    for i,v in enumerate((0,.5,1.)):
        c=Cv(W,Hh); q=dict(torso=-1,head=4-6*v,crest=12-18*v,earL=-10+14*v,earR=10-12*v,tasL=8-14*v,tasR=-8+16*v,armL=92+4*v,foreLo=52-12*v,armR=-92-4*v,foreR=-30+12*v); q['h_compass']=(-28+8*v)-(q['torso']+q['armR']+q['foreR']); M=P.solve(O[0],O[1],P.h*K,q,jitter=0); pt=lambda M_,x,y:tuple((M_@np.array([x,y,1.]))[:2]); nk=pt(M['head'],573,1150); Z=mat(*nk,0,big,big,*nk)
        for n in sorted(P.parts,key=lambda n:P.parts[n].get('z',0)):
            a=P.parts[n]
            if n in hid or n in('tasA','tasB') or a.get('grp') not in(None,'robe','crown','compass','openL'): continue
            f=a.get('faces',{}); im=f.get(sw.get(n,'power'),a['img']) if f else a['img']; D=Z@M[n] if n in HD else M[n]; c.over(c.warp(part(P,im,col,16),D,math.hypot(D[0,0],D[1,0])),0 if n in('eyes','brows','mouth') else .42)
        h=M['head']; pts=dict(foot=O,face=pt(Z@h,325,655),eL=pt(Z@M['eyes'],172,172),eR=pt(Z@M['eyes'],502,172),tL=pt(M['foreLo'],192,560),tR=pt(M['handR'],78,106)); save(f'col_{i}',edge(gold(c.c),3.,(.50,.28,.06)),pts,P.h*K,ang=math.degrees(math.atan2(h[1,0],h[0,0])),fs=math.hypot(h[0,0],h[1,0])*big)
if __name__=='__main__':
    if len(sys.argv)>2: ONLY|=set(sys.argv[2].split(','))
    for j in (sys.argv[1].split(',') if len(sys.argv)>1 else ['poet','crowd','kings','colossus']): J.clear(); J.update(json.load(open(OUT+f'bk_{j}.json')) if ONLY and os.path.exists(OUT+f'bk_{j}.json') else {}); globals()[j](); json.dump(J,open(OUT+f'bk_{j}.json','w')); print(j,len(J))
