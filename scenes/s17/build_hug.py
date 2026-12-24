"""s17 round 3: the embrace as ONE drawing. Everything of the seated Fool that is not cut from the card itself is drawn again with one pen that behaves like the card's:
thin, brown, uneven, broken here and there, and filled with cloth sewn from the scan of the card (ink taken out, real wear and real tooth of the paper).
Upper arms = the card's own sleeves, the same pieces as in the last second (so nothing changes when he takes the thread). Fore-arms: the blue one is the card's own sleeve turned,
the ochre one is drawn; both hands are the card's own fist, closed round the stick.
  emb_* = seat, legs, skirt (new pen), the card's arms, and the drawn ones: aL_rest aR_rest aL_open aR_open aL_hug (child of armL) aR_hug (child of armR)
  sit_* = the same pieces without the drawn arms (s18 goes on with them; same geometry as before)
  crest_* = the cap's cock: clean pen for the bare ink, scissors close to the drawing
python scenes/s17/build_hug.py [emb sit crest]"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import build_turn as BT, build_fool as B
from build_turn import *
cv2.setNumThreads(4)
B.M=BT.M='assets/cut/s17/_motley0/'; B.KIT=json.load(open(B.M+'rig.json'))['parts']; B.KO,B.KS=B.abs0(); KIT,KO,KS,M=B.KIT,B.KO,B.KS,B.M          # the shared Fool as he was when this scene's last second was made: no pins on his shoulders, no slit in the sleeve
AGED=np.array([188,160,118],np.float32); INKC=np.array([88,64,52],np.float32); RIM=2
mi=lambda a:np.where(a%3000<1500,a%3000,2999-a%3000)
# ------------------------------------------------ cloth, sewn from the card
C2=lambda *b:I[b[1]:b[3],b[0]:b[2]].astype(np.float32)
def noink(a,r=9,th=7):
    """a snippet of the card with its pen strokes painted out"""
    L=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2LAB)[...,0]; bh=cv2.morphologyEx(L,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)).astype(np.float32)-L; m=cv2.dilate((G(bh,1.2)>th).astype(np.uint8),np.ones((5,5),np.uint8)); return cv2.inpaint(a.clip(0,255).astype(np.uint8),m,5,cv2.INPAINT_TELEA).astype(np.float32)
def sew(srcs,seed,sz,con=1.,raw=False):
    r=np.random.default_rng(seed); n=1500; S=np.zeros((n,n,3),np.float32); W_=np.zeros((n,n,1),np.float32); g=np.hanning(sz+2)[1:-1]; w=(np.outer(g,g)**.7)[...,None].astype(np.float32); st=sz//2
    for y in range(-st,n,st):
        for x in range(-st,n,st):
            a=srcs[r.integers(len(srcs))]; i,j=r.integers(0,a.shape[0]-sz+1),r.integers(0,a.shape[1]-sz+1); q=a[i:i+sz,j:j+sz]; q=np.rot90(q,r.integers(4)); q=q[::-1] if r.random()<.5 else q; q=q[:,::-1] if r.random()<.5 else q; y0,x0=max(0,y),max(0,x); y1,x1=min(n,y+sz),min(n,x+sz); ww=w[y0-y:y1-y,x0-x:x1-x]; S[y0:y1,x0:x1]+=q[y0-y:y1-y,x0-x:x1-x]*ww; W_[y0:y1,x0:x1]+=ww
    return S/np.maximum(W_,1e-3) if raw else np.clip((lambda m:m.mean((0,1))+(m-m.mean((0,1)))*con)(S/np.maximum(W_,1e-3))+.7*sew([a-G(a,2.) for a in srcs[:2]],seed+50,52,raw=True),0,255)          # sewing averages the tooth of the paper away: put it back
def wash(t,seed,pale,deep,am=.5):
    """water-colour: it pooled here and ran thin there"""
    u=np.clip(.5+.34*nz(1500,1500,150,seed)+.16*nz(1500,1500,48,seed+1),0,1)[...,None]; tg=np.array(pale,np.float32)*(1-u)+np.array(deep,np.float32)*u; return np.clip(t*(1-am+am*tg/t.mean((0,1))),0,255)
flat=lambda a,s,e=1.:a*(a.mean((0,1))/np.maximum(G(a,s),1))**e          # its slow blotches go; the wash brings new ones that do not repeat
_och=[noink(C2(872,1130,980,1470)),noink(C2(872,1150,974,1490),7,5)]
_blu=[C2(1105,1170,1300,1400),C2(1090,1330,1240,1500),C2(670,1520,830,1840)]; _dkb=[C2(1110,2310,1220,2560),C2(1085,1420,1240,1540)]
def calm(a,k):          # the ghosts of the card's other side, blue-green, go
    l=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); m=np.median(l,(0,1)); l[...,1:]=m[1:]+(l[...,1:]-m[1:])*k; return cv2.cvtColor(l.clip(0,255).astype(np.uint8),cv2.COLOR_LAB2RGB).astype(np.float32)
_och=[calm(flat(a,12),.35)[10:-10,10:-12] for a in _och]
PG['ochreC']=wash(sew(_och,5,64,1.35),51,(230,170,102),(211,137,70),1.); PG['ochreD']=PG['ochreC']*np.array([.90,.86,.80],np.float32); PG['blueC']=sew(_blu,6,110,1.12); PG['blueD']=np.clip(wash(sew(_blu[:1]+_dkb+_dkb,7,100,1.),53,(44,104,146),(24,78,122),.5),0,255)
_t=PG['ochreC']/G(PG['ochreC'],40).clip(1); PG['fleshC']=np.clip(np.array([240,199,168],np.float32)*(1+(_t.mean(2,keepdims=True)-1)*.9)*(1+.05*nz(1500,1500,30,55)[...,None]*np.array([.1,.6,.8],np.float32)),0,255)
SWAP=dict(blue='blueC',blue2='blueD',ochre='ochreC',ochre2='ochreD',ochreA='ochreC',ochreB='ochreD',fleshA='fleshC')
# ------------------------------------------------ the pen
def penw(h,w,s): return np.clip(.86+.20*nz(h,w,46,s)+.13*nz(h,w,13,s+1),.42,1.35)          # how wide
def pend(h,w,s): f=.80+.20*nz(h,w,64,s+2)+.12*nz(h,w,17,s+3); br=np.clip((nz(h,w,24,s+4)-1.55)/.45,0,1); return np.clip(f,.34,1.)*(1-.85*br)*np.clip(1-.13*nz(h,w,1.9,s+5),.6,1.15)          # how dark, and where it ran dry
class Pen(B.Sheet):
    def __init__(s,box): super().__init__(box); s.col[:]=AGED; s.own=np.zeros((s.h,s.w),np.float32); s.seed=int(box[0]*3+box[1])%9000
    def tex(s,pig): t=PG[SWAP.get(pig,pig)]; oy,ox=[(s.seed*k)%max(1,1500-n) for k,n in((37,s.h),(61,s.w))]; return t[mi(np.arange(s.h)+oy)][:,mi(np.arange(s.w)+ox)]          # every piece is cut from another place of the cloth
    def shape(s,p,pig,rim=7,shade=.18,clip=None,off=(3,2),raw=False):
        c=np.array(p,float) if raw else spl(p,closed=True); m=s.poly(c); m2=s.poly(c+np.array((2,1))) if not raw else m
        if clip is not None: m*=clip; m2*=clip
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*RIM+1,)*2); s.al=np.maximum(s.al,G(cv2.dilate(m,k),.8)); t=s.tex(pig); d=cv2.distanceTransform((m2>.5).astype(np.uint8),cv2.DIST_L2,5); s.paint(m2,t,d,shade); s.pg=np.maximum(s.pg,m2); return m
    def paint(s,m,t,d,shade):
        e=np.exp(-d/(20.+7*nz(s.h,s.w,60,s.seed+9)).clip(8))*shade; thin=np.clip((nz(s.h,s.w,26,s.seed+7)+.7*nz(s.h,s.w,8,s.seed+8)-1.75)/.7,0,1)*np.exp(-np.maximum(d-3,0)/60.)*.5          # worn paint, most near the edges
        c=t*(1-e[...,None]*np.array([.75,1.,1.15],np.float32)); c=c*(1-thin[...,None])+np.array([232,212,174],np.float32)*thin[...,None]; s.col=s.col*(1-m[...,None])+c*m[...,None]
    def line(s,p,w=9.,al=.92,taper=.35,seed=0,raw=False,closed=False): return super().line(p,w*.80,al*.92,taper,seed,raw,closed)
    def done(s,ink_grain=True):
        sk=skin[:s.h,:s.w,None]; g=pend(s.h,s.w,s.seed); k=np.clip(s.ink*g,0,1); kl=np.clip(np.maximum(s.ink*(.35+.65*g),s.own),0,1); line=(PAPER*(1+(sk-1)*.55))*(1-kl[...,None])+INK*kl[...,None]; kk=k[...,None]*.80; c=s.col*(1-kk)+(INKC*.72+s.col*.28*np.array([.5,.45,.45],np.float32))*kk; return line.clip(0,255),c.clip(0,255),s.al
def form(d,m,pig,w=8.5,shade=.18,rim=5,al=.92,seed=1,tex=None,edge=1.):
    """a filled shape with the card's kind of contour: thin, uneven, sometimes doubled, sometimes gone"""
    ct,_=cv2.findContours((m>.5).astype(np.uint8),cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); f=np.zeros((d.h,d.w),np.uint8); cv2.drawContours(f,ct,-1,1,-1); m=np.maximum(m,cv2.erode(f,np.ones((3,3),np.uint8)).astype(np.float32)); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*RIM+1,)*2); d.al=np.maximum(d.al,G(cv2.dilate(m,k),.8)); b=(m>.5).astype(np.uint8); di=cv2.distanceTransform(b,cv2.DIST_L2,5); do=cv2.distanceTransform(1-b,cv2.DIST_L2,5)
    d.paint(m,d.tex(pig) if tex is None else tex,di,shade); d.ink*=1-m; d.own*=1-m; sd=di-do; ww=w*.80*penw(d.h,d.w,seed*7+d.seed); wob=1.5*nz(d.h,d.w,40,seed+3); q=np.clip((ww*.5-np.abs(sd-w*.32-wob))/1.5+.5,0,1); dbl=np.clip((nz(d.h,d.w,80,seed+5)-.75)/.4,0,1); q2=np.clip((1.5-np.abs(sd-w*1.35-wob*2))/1.2+.5,0,1)*dbl*.62; d.ink=np.maximum(d.ink,np.maximum(q,q2)*al*edge); return m
B.Sheet=BT.Sheet=Pen; BT.form=form; Sheet=Pen
# ------------------------------------------------ the card's own ink, as it is: grey where it is grey
def softink(rgb,al,k=1,r=10,lo=11.,hi=66.):
    s=(1./k); a=cv2.resize(rgb.clip(0,255).astype(np.uint8),None,fx=s,fy=s,interpolation=cv2.INTER_AREA) if k>1 else rgb.clip(0,255).astype(np.uint8); L=cv2.cvtColor(a,cv2.COLOR_RGB2LAB)[...,0].astype(np.float32); L=G(L,1.5); bh=cv2.morphologyEx(L,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2))-L; q=np.clip((bh-lo)/(hi-lo),0,1)**.8*.92; q=cv2.resize(q,(rgb.shape[1],rgb.shape[0]),interpolation=cv2.INTER_CUBIC) if k>1 else q; return q.clip(0,1)*(al>.3)
_kit=B.kit; LASTRGB={}
def kit2(n,face=None): r=_kit(n,face); LASTRGB[n]=(r[0],r[1]); return r
B.kit=kit2
def cardink(n,blue=False):
    def f(al,o,k):
        h,w=al.shape; rgb,al0=LASTRGB[n]; q=np.zeros((h,w),np.float32) if blue else softink(rgb,al0,k)
        if blue: q=contour_ink(al,k,7,5,seed=len(n)*7)*.85
        d=Pen((0,0,w,h)); [d.line([(x-o[0],y-o[1]) for x,y in p],ww,aa,.2) for p,ww,aa in B.STROKES.get(n,())]; q=np.maximum(q*pend(h,w,31),d.ink*.9); return paper(np.clip(q,0,1),w,h)
    return f
def armR_ink(d,T):
    L=lambda q,w=8.,a=.9,t=.3:d.line(T(q),w,a,t)
    L([(1346,1164),(1340,1224),(1352,1300),(1374,1362),(1410,1440),(1452,1512)]); L([(1458,1112),(1500,1190),(1540,1290),(1580,1380)]); L([(1346,1164),(1360,1122),(1396,1098),(1440,1102),(1458,1116)],7); L([(1444,1262),(1444,1242),(1464,1240),(1504,1294),(1566,1362)],7.5); L([(1512,1330),(1486,1340),(1470,1400),(1456,1490)],7.5); L([(1420,1346),(1404,1392),(1420,1380)],6,.7); L([(1500,1376),(1560,1380)],6,.6); L([(1370,1180),(1372,1240),(1380,1292)],6,.7); L([(1392,1112),(1398,1164)],5.5,.7); L([(1414,1106),(1424,1160)],5.5,.7); L([(1436,1110),(1450,1160)],5.5,.6)
B.DRAWN.update(armR=BT.inked(armR_ink),foreR=cardink('foreR'),handR=cardink('handR'),armL=cardink('armL',True),foreL=cardink('foreL',True))
# ------------------------------------------------ the fist of the card
FP=[(1586,1467),(1606,1450),(1630,1437),(1648,1462),(1668,1482),(1682,1513),(1689,1551),(1685,1580),(1671,1604),(1660,1628),(1629,1633),(1591,1630),(1565,1624),(1553,1592),(1546,1548),(1550,1503),(1563,1476)]; FC=(1611.,1541.)
def fistcut():
    x0,y0,x1,y1=1520,1410,1716,1660; a=I[y0:y1,x0:x1].astype(np.float32); al=polym(a.shape,spl(FP,closed=True),(x0,y0)); lab=cv2.cvtColor(a.astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); X,Y=np.meshgrid(np.arange(x0,x1),np.arange(y0,y1))
    red=np.clip((lab[...,1]-166)/8,0,1)*((Y<1480)|(Y>1612)); red=G(cv2.dilate(red,np.ones((5,5),np.uint8)),1.)[...,None]; a=a*(1-red)+np.array([236,196,166],np.float32)*red; return a,G(cv2.dilate(al,np.ones((3,3),np.uint8)),.9),softink(a,np.ones(al.shape,np.float32)),(x0,y0)
FL=dict(out=[(437,100),(474,140),(500,188),(562,252),(610,330),(640,420),(655,510),(656,560),(666,620),(642,690),(604,752),(580,822),(548,868),(480,884),(390,880),(290,884),(206,866),(168,816),(150,740),(130,640),(124,550),(130,440),(146,346),(182,284),(236,244),(292,208),(362,150)],
 pen=[([(268,272),(330,242),(420,228),(500,256),(556,306),(568,350)],6),([(268,272),(236,326),(236,384),(270,406),(332,392),(388,344),(440,332),(504,366),(572,396),(616,432)],6.5),([(270,406),(238,448),(252,488),(312,502),(400,482),(480,500),(544,536),(622,562)],6.5),([(312,536),(262,580),(242,620),(272,654),(342,662),(440,666),(520,686),(596,692)],6),([(236,312),(192,370),(172,450),(166,540),(180,608),(214,640),(248,642)],6),([(446,700),(332,706),(272,722),(238,778),(252,812),(302,848)],6),([(488,698),(530,750),(556,812)],5.5),([(424,798),(432,832)],4),([(437,106),(470,160),(466,212)],5),([(604,470),(622,500),(618,536)],4),([(600,596),(622,622),(612,660)],4)])
def finefist():
    """the card's fist traced line by line at four times its size, with the thin brown pen of the face; the skin under it is the card's own, its wide strokes taken out"""
    a,_,_,o=fistcut(); h,w=a.shape[:2]; f=lambda z:[(x/4,y/4) for x,y in z]; base=G(calm(noink(a,11,4),1.15),2.2); hp=PG['ochreC'][:h,:w]-G(PG['ochreC'][:h,:w],2.5); base=base*(1+hp/PG['ochreC'][:h,:w].mean((0,1))*1.0)*np.array([1.02,.925,.835],np.float32)
    d=Pen((0,0,w,h)); d.seed=77; c=spl(f(FL['out']),closed=True); m=d.poly(c); al=G(cv2.dilate(m,np.ones((5,5),np.uint8)),.8); d.line(f(FL['out']+FL['out'][:1]),7.2,.95,.6); [d.line(f(z),k,.95,.3,seed=n) for n,(z,k) in enumerate(FL['pen'])]; q=np.clip(d.ink*pend(h,w,177),0,1); sh=np.clip(G(d.ink,5)-.12,0,1)*.42; X,Y=np.meshgrid(np.arange(w),np.arange(h)); sh=sh+np.clip((X/w-.62),0,1)*.35
    bl=sum(np.exp(-(((X-x/4)/11.)**2+((Y-y/4)/8.)**2)) for x,y in((585,478),(590,625),(560,735),(330,560)))[...,None]*.34; base=base*(1-bl)+np.array([226,122,88],np.float32)*bl          # rubbed red at the knuckles, as on his cheeks
    c=base*(1-sh[...,None]*np.array([.55,1.,1.2],np.float32)); c=np.where(m[...,None]>.3,c,AGED); c=c*(1-q[...,None]*.86)+INKC*.80*q[...,None]*.86; return c.clip(0,255),al,q*.95,o
FIST=finefist()
def fist(d,x,y,deg,k=1.,flip=False):
    """closed round a shaft that runs through (x,y); deg = lean of the shaft; not flipped, the arm comes from the right"""
    a,al,q,o=FIST; r=np.radians(deg); R=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])@np.diag([-k if flip else k,k]); T=np.zeros((2,3)); T[:,:2]=R; T[:,2]=np.array([x-d.x,y-d.y])-R@(np.array(FC)-o); W=lambda im:cv2.warpAffine(im,T,(d.w,d.h),flags=cv2.INTER_CUBIC)
    m=W(al).clip(0,1); c=W(a*al[...,None])/np.maximum(m,1e-3)[...,None]; c=c*np.array([1.03,1.0,.97]); d.al=np.maximum(d.al,m); d.col=d.col*(1-m[...,None])+c.clip(0,255)*m[...,None]; d.ink*=1-m; d.own=d.own*(1-m)+W(q)*m*.95
def cardcloth(d,p0,p1,q0,q1,box,k=None,ink=True):
    """the card's own sleeve, turned: p0->q0 with the direction p0p1 -> q0q1. returns picture and mask"""
    p0,p1,q0,q1=[np.array(v,float) for v in(p0,p1,q0,q1)]; a=p1-p0; b=q1-q0; s=k or np.hypot(*b)/np.hypot(*a); t=np.arctan2(b[1],b[0])-np.arctan2(a[1],a[0]); R=s*np.array([[np.cos(t),-np.sin(t)],[np.sin(t),np.cos(t)]]); T=np.zeros((2,3)); T[:,:2]=R; T[:,2]=q0-[d.x,d.y]-R@(p0-[box[0],box[1]]); im=C2(*box); im=im if ink else noink(im); bl=polym(im.shape,[(846,1330),(900,1330),(900,1560),(868,1586),(838,1640),(818,1668),(810,1640),(824,1500)],(box[0],box[1]))[...,None]; bl=G(bl[...,0],1.)[...,None]; im=im*(1-bl)+PG['blueC'][:im.shape[0],:im.shape[1]]*bl; return cv2.warpAffine(im,T,(d.w,d.h),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
def strip(im,A,B,P,Q,wh,n=48):
    """im between its two long edges A and B -> between P and Q (upper, lower edge of the target). returns picture, mask"""
    e=lambda p:(lambda c,u:np.stack([np.interp(np.linspace(0,1,n),u,c[:,i]) for i in(0,1)],1))(*(lambda c:(c,np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]/np.hypot(*np.diff(c,axis=0).T).sum()))(spl(p))); a,b,p,q=[e(np.array(z,float)) for z in(A,B,P,Q)]; w,h=wh; mx=np.zeros((h,w),np.float32); my=mx.copy(); k=np.zeros((h,w),np.uint8)
    for i in range(n-1):
        t=np.array([p[i],p[i+1],q[i+1],q[i]],np.float32); H,_=cv2.findHomography(t,np.array([a[i],a[i+1],b[i+1],b[i]],np.float32)); m=np.zeros((h,w),np.uint8); cv2.fillConvexPoly(m,np.round(t*16).astype(np.int32),1,cv2.LINE_8,4); y,x=np.where(m>0); z=H@np.stack([x,y,np.ones(len(x))]); mx[y,x]=z[0]/z[2]; my[y,x]=z[1]/z[2]; k|=m
    return cv2.remap(im.astype(np.float32),mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).clip(0,255),k.astype(np.float32)
def sleevecloth():
    """the hanging sleeve of the card, stick and fist gone, the ghosts of the other side and the red of the stick calmed"""
    rgb,al,o,k=B.kit('foreR'); a=rgb*al[...,None]+np.array([214,160,98],np.float32)*(1-al[...,None]); l=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); m=np.median(l[al>.9],0); l[...,1:]=m[1:]+np.array([.5,3.],np.float32)+(l[...,1:]-m[1:])*.45; lo=G(l[...,0],26); l[...,0]+=(lo.mean()-lo)*.35; return cv2.cvtColor(l.clip(0,255).astype(np.uint8),cv2.COLOR_LAB2RGB).astype(np.float32)
SLV=sleevecloth(); ARMO=(lambda r:np.median(r[0][(r[1]>.9)&(r[0][...,0]>r[0][...,2]+45)],0))(B.kit('armR'))          # its colour is the colour of the upper arm
def fade(d,p0,p1,wd):
    """the piece melts into the one under it along a line; what lies to the right of p0->p1 stays"""
    X,Y=np.meshgrid(np.arange(d.w)+d.x,np.arange(d.h)+d.y); t=np.array(p1,float)-p0; t/=np.hypot(*t); s=(X-p0[0])*-t[1]+(Y-p0[1])*t[0]; s=s+5*nz(d.h,d.w,14,77); s=np.maximum(s,(p0[0]+14-X)*1.2); u=np.clip(s/wd,0,1); d.al=d.al*(u*u*(3-2*u)).astype(np.float32)
def hooks(d,L):
    """the card's folds: a long stroke that ends in a hook, and its fainter twin"""
    for p,w,a in L: d.line(p,w*1.2,min(1.,a*1.35),.15); d.line([(x+7,y+5) for x,y in p[:-1]],w*.6,a*.45,.1,seed=3)
# ------------------------------------------------ arms
def arms3(s):
    BT.arms.__globals__['form']=form
    keep=s.p.copy(); BT.arms(s)          # rest and open, in the new pen (and the old hug, thrown away below)
    for n in('aL_hugU','aL_hug','aR_hug'): s.p.pop(n,None)
    def hl(d):
        t=cardcloth(d,(905,1800),(868,1560),(872,1466),(684,1374),(560,1330,912,1866),k=1.12)          # wrist to wrist, up the arm; its gold edge runs along the top
        o=[(664,1360),(730,1352),(790,1384),(838,1424),(872,1452),(884,1500),(872,1570),(846,1660),(806,1736),(752,1708),(700,1644),(656,1560),(634,1450)]; form(d,d.poly(spl([(872,1452),(902,1500),(904,1580),(866,1670),(806,1736),(840,1650),(862,1570)],closed=True)),'ochreD',7,shade=.45,seed=41); form(d,d.poly(spl(o,closed=True)),'blueC',8.5,seed=42,tex=t)
        hooks(d,[([(704,1410),(770,1448),(836,1482)],6,.6),([(690,1470),(744,1560),(800,1620)],6,.55),([(676,1440),(690,1540),(740,1640)],5,.45)]); d.hatch([(648,1500),(690,1624),(746,1700),(796,1728)],36,13,-64,seed=43,al=.55);
        fist(d,938,1524,-13,.96,flip=True)
    draw(s,'aL_hug',(590,1330,1090,1830),hl,(727,1482),'armL',9.6,(980,1560,.0,660,1500,.16))
    def hf(d):
        """the forearm from the elbow to the cuff: the card's own sleeve with its own folds and ticks. Its elbow goes in under the upper arm"""
        cap=[(1505+88*np.cos(z),1437+88*np.sin(z)) for z in np.linspace(0,6.283,18)[:-1]]; form(d,d.poly(spl(cap,closed=True)),'ochreC',8,seed=54,shade=.3)          # the point of the elbow
        up=[(1530,1330),(1420,1338),(1300,1322),(1180,1284),(1084,1240),(1010,1206)]; lo=[(1508,1526),(1440,1538),(1340,1534),(1210,1494),(1090,1420),(972,1330)]; t,m=strip(SLV,[(20,120),(50,235),(96,322),(150,402),(212,478)],[(186,20),(284,104),(316,245),(331,362),(334,470)],[(x-d.x,y-d.y) for x,y in up],[(x-d.x,y-d.y) for x,y in lo],(d.w,d.h))
        m=G(m,1.); q=softink(t,np.ones(m.shape,np.float32),1,10,20,74); lq=(q>.22).astype(np.uint8); n_,lb_,st_,_=cv2.connectedComponentsWithStats(lq,connectivity=8); q=q*(np.hypot(st_[:,2],st_[:,3])>34)[lb_]; t=t*ARMO/np.median(t[m>.5],0); cl=d.tex('ochreC'); u=np.clip(.40+.22*nz(d.h,d.w,34,5),.1,.8)[...,None]; t=t*(1-u*(1-q[...,None]))+cl*u*(1-q[...,None]); d.al=np.maximum(d.al,G(cv2.dilate(m,np.ones((5,5),np.uint8)),.8)); di=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); X,Y=np.meshgrid(np.arange(d.w)+d.x,np.arange(d.h)+d.y); v=np.clip((Y-np.interp(X,[x for x,_ in up][::-1],[y for _,y in up][::-1]))/210.,0,1)
        t=t*(1-(.02+.22*v**2.2+.10*np.exp(-di/16.))[...,None]*np.array([.8,1.,1.1],np.float32)); d.col=d.col*(1-m[...,None])+t.clip(0,255)*m[...,None]; d.own=np.maximum(d.own,q*m*(.95-.55*v))
        d.line(up,7.5,.86,.2); d.line(lo,8,.92,.2,seed=4); d.line([(x,y-9) for x,y in lo[1:4]],4,.4,.1,seed=8)
        hooks(d,[([(1448,1346),(1420,1410),(1366,1452),(1330,1448)],6,.62),([(1392,1348),(1340,1400),(1290,1412)],5,.5),([(1060,1246),(1104,1290),(1160,1310)],5,.5),([(1032,1300),(1076,1356),(1130,1380)],5,.5)]); d.hatch([(1586,1470),(1545,1512),(1440,1532),(1340,1526),(1210,1486),(1100,1420)],30,12,66,seed=52,al=.62)
    draw(s,'aR_fore',(900,1120,1660,1640),hf,(1505,1437),'armR',7.95,(900,1190,.0,1560,1480,.24))
    def hr(d):
        """a gathered blue cuff and the fist, closed round the stick"""
        cuff=[(1046,1188),(1034,1236),(1012,1292),(986,1344),(948,1330),(914,1300),(926,1240),(950,1170),(1000,1170)]; t=cardcloth(d,(905,1800),(868,1560),(1046,1300),(930,1246),(560,1330,912,1866),k=1.0); form(d,d.poly(spl(cuff,closed=True)),'blueC',7.5,seed=50,shade=.34)
        d.line([(1026,1194),(1012,1238),(992,1290),(968,1332)],5.5,.75,.15); d.line([(998,1182),(982,1232),(962,1282),(942,1318)],4.5,.6,.2,seed=9); d.hatch([(1040,1200),(1022,1262),(990,1338)],26,11,118,seed=53,al=.6)
        fist(d,868,1206,-13,.95)
    draw(s,'aR_hug',(760,1080,1120,1420),hr,(1505,1437),'armR',9.3,(900,1190,.0,1560,1480,.24))
    def hc(d):
        """the card's own hanging sleeve, but the hand is still closed round the stick: the arm that lifts the little one out of his lap and puts it down"""
        a,al,o,k=B.kit('foreL'); h,w=al.shape; x0,y0=int(round(o[0]-d.x)),int(round(o[1]-d.y)); X,Y=np.meshgrid(np.arange(w),np.arange(h)); al=al*(1-G(polym((h,w),[(268,322),(300,318),(420,318),(420,560),(290,560),(250,446),(236,420),(246,360)],(0,0)),1.5)); q=softink(a,al); d.al[y0:y0+h,x0:x0+w]=al; d.col[y0:y0+h,x0:x0+w]=a; d.own[y0:y0+h,x0:x0+w]=np.maximum(q*al,(contour_ink(al,1,7,5,seed=35)*al*.8 if 'contour_ink' in globals() else 0)); fist(d,CARRY[0],CARRY[1],-100,.95)
    ox,oy=B.KO['foreL']; draw(s,'aL_carry',(int(ox)-20,int(oy)-20,int(ox)+520,int(oy)+620),hc,(ox+176-B.KIT['foreL']['pivot'][0]*0,oy+13),'armL',9.6,(980,1560,.0,660,1500,.16))
CARRY=(B.KO['foreL'][0]+292,B.KO['foreL'][1]+392)
SHOE=np.array([(12,350),(30,300),(60,255),(110,215),(160,185),(200,150),(250,115),(320,88),(360,108),(420,122),(500,122),(560,106),(605,80),(636,14),(650,8),(662,20),(668,70),(702,130),(724,190),(716,238),(680,266),(620,276),(540,270),(460,276),(380,287),(310,322),(240,366),(190,401),(140,408),(80,391),(30,378)],float)/2
def finish(name):
    """scissors close to the shoe; the ink of shoe and tassels as grey as it is on the card"""
    for n,fl in(('shoeR',0),('shoeL',1)):
        a=np.asarray(Image.open(f'{OUT}{name}_col/{n}.png')).astype(np.float32); h,w=a.shape[:2]; p=SHOE.copy(); p[:,0]=w-p[:,0] if fl else p[:,0]; m=G(cv2.dilate(polym((h,w),spl([tuple(q) for q in p],closed=True)),np.ones((3,3),np.uint8)),1.)*a[...,3]/255; q=softink(a[...,:3],np.ones((h,w)),1,12,14,80); lab=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); pig=G((np.clip((lab[...,1]-160)/8,0,1)+np.clip((lab[...,2]-160)/8,0,1)).clip(0,1),2.); d=Pen((0,0,w,h)); f=lambda *z:[((w-x/2) if fl else x/2,y/2) for x,y in z]; [d.line(f(*z),6,.7,.2) for z in(((40,262),(110,212),(160,186)),((160,186),(240,130),(330,92)),((160,190),(190,232),(240,222)),((240,222),(300,170),(350,112)),((110,268),(98,300),(118,322)))]; q=np.maximum(q*(1-pig),d.ink*.9)
        for k,c in(('line',paper(q.clip(0,1)*.95,w,h)),('col',a[...,:3]),('arr',np.asarray(Image.open(f'{OUT}{name}_arr/{n}.png')).astype(np.float32)[...,:3])): Image.fromarray(np.dstack([c,m*255]).clip(0,255).astype(np.uint8)).save(f'{OUT}{name}_{k}/{n}.png')
    for n in('tasC','tasD'): tasline(name,n)
def tasline(name,n):
    a=np.asarray(Image.open(f'{OUT}{name}_col/{n}.png')).astype(np.float32); al=a[...,3]/255; h,w=al.shape; m=(al>.5).astype(np.uint8); dd=cv2.distanceTransform(m,cv2.DIST_L2,5); q=np.clip((6-np.abs(dd-6))/3,0,1)*.8*pend(h,w,61); lab=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); d=Pen((0,0,w,h)); cx=w*.55
    s=softink(a[...,:3],al,1,9,16,80)*.45; q=np.maximum(q,s*(dd>8)); Image.fromarray(np.dstack([paper(q.clip(0,1),w,h),a[...,3]]).clip(0,255).astype(np.uint8)).save(f'{OUT}{name}_line/{n}.png')
def agecrest(rgb,al):
    d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); L=rgb.mean(-1); k=np.clip(1-d/6.,0,1)*np.clip((L-150)/40,0,1)*np.clip((60-(rgb.max(-1)-rgb.min(-1)))/30+.6,0,1); return rgb*(1-k[...,None]*np.array([.30,.42,.56],np.float32))
def bust():
    """the ones at the edge get necks and shoulders that sink into the dark; the pink dog of the same book takes the place of the angel"""
    import look_fool as LF; from look_fool import D,comp; from kit.puppet import Puppet
    C='assets/cut/cast/'; O=OUT+'others/'
    for n,fs in(('cat',('calm','shock','blink')),('dog',('calm','shock','blink')),('cock',('calm','shock','blink')),('rabbit',('front','shock','blink'))):
        r=json.load(open(C+n+'/rig.json'))['parts']; P=Puppet(D,C+n); M=P.solve(700,1500,1100,{},jitter=0); sc=np.hypot(*M['head'][:2,0]); Z=np.diag([1/sc,1/sc,1.]); M={k:Z@m for k,m in M.items()}          # everything at the head's own pixels
        for f in fs:
            hd=C+n+'/head'+({'front':'_front','shock':'_front_shock','blink':'_front_blink'}[f] if n=='rabbit' else '')+'.png'; hw,hh=Image.open(hd).size; mh=M['head']; bx,by=(mh@np.array([hw/2,hh,1.]))[:2]; x0,y0=int(bx-420),int(by-560); T=np.array([[1,0,-x0],[0,1,-y0],[0,0,1.]]); im=np.zeros((1080,840,4),np.float32)
            def over(path,m,dark=None):
                a=np.asarray(Image.open(path).convert('RGBA')).astype(np.float32); a[...,3]=G(cv2.erode((a[...,3]>200).astype(np.uint8),np.ones((3,3),np.uint8),iterations=4).astype(np.float32),1.)*255 if 'eye' not in path else a[...,3]; a[...,:3]*=a[...,3:]/255; b=cv2.warpAffine(a,(T@m)[:2],(840,1080),flags=cv2.INTER_CUBIC).clip(0,255); al=b[...,3:]/255
                if dark is not None: b[...,:3]*=dark
                im[:]=im*(1-al)+b
            Y=np.arange(1080)[:,None,None].astype(np.float32); over(C+n+'/body.png',M['body'],np.clip(1-(Y-520)/150,0,1)**1.3*.62+.0)
            for e in(('earL','earR') if n=='rabbit' else ()): over(f'{C}{n}/{e}_front{dict(front="",shock="_shock",blink="_blink")[f]}.png',M[e])
            over(hd,M['head'])
            if n!='rabbit': over(C+n+'/eye'+dict(calm='',shock='_shock',blink='_blink')[f]+'.png',M['eye'])
            c=im[...,:3]/np.maximum(im[...,3:]/255,1e-3); fd=np.clip(1-(Y-640)/160,0,1); Image.fromarray(np.dstack([c,im[...,3:]*fd]).clip(0,255).astype(np.uint8)).save(f'{O}bust_{n}_{f}.png')
        json.dump(dict(hh=hh),open(f'{O}bust_{n}.json','w')); print(n,hw,hh)
    a=np.asarray(Image.open(C+'cock/wing.png').convert('RGBA')).astype(np.float32); al=G(cv2.erode((a[...,3]>200).astype(np.uint8),np.ones((3,3),np.uint8),iterations=4).astype(np.float32),1.); Image.fromarray(np.dstack([a[...,:3],al*255]).clip(0,255).astype(np.uint8)).save(O+'wing2.png')
    g=PG['gold'][200:264,200:264]; m=polym((64,64),spl([(6,30),(18,8),(40,4),(58,22),(52,46),(34,60),(14,52)],closed=True)); e=np.exp(-cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5)/4.); Image.fromarray(np.dstack([g*1.25*(1-e[...,None]*.5),m*255]).clip(0,255).astype(np.uint8)).save(O+'flake.png')
def leaf():
    """a torn flake of gold leaf, crumpled, seen from four sides (2 = nearly edge-on, 3 = its dull back). The gold is the belt of the card; and the glint"""
    O=OUT+'others/'; b=C2(1010,1822,1240,1884); b=G(b,.6); t=np.concatenate([b,b[:,::-1]],1); t=np.concatenate([t,t[::-1]]*3)[:240,:240]; hp=t.mean(-1); hp=hp/np.maximum(G(hp,24),1); O_=[(26,100),(20,78),(38,56),(62,50),(70,30),(96,34),(112,18),(140,30),(164,22),(178,44),(200,58),(190,84),(196,104),(216,122),(204,146),(186,154),(178,182),(156,172),(140,190),(122,210),(104,188),(84,196),(66,206),(56,178),(44,160),(22,146),(34,124)]; F=[[(24,96),(40,52),(98,20),(112,112)],[(98,20),(170,24),(196,66),(112,112)],[(196,66),(214,138),(182,170),(112,112)],[(182,170),(124,206),(88,188),(112,112)],[(88,188),(62,200),(18,132),(112,112)],[(18,132),(24,96),(112,112)]]
    for i,(sx,lum,k) in enumerate(((1.,(1.0,1.75,1.15,.62,.92,1.4),1.),(.72,(.62,1.2,1.9,1.35,.7,.55),1.),(.26,(1.5,1.9,2.0,1.6,1.4,1.5),1.),(.86,(.60,.46,.74,.52,.80,.42),.92))):
        z=lambda p:[(120+(x-118)*sx+(y-112)*.16*(1-sx),120+(y-112)) for x,y in p]; m=polym((240,240),[tuple(q) for q in np.array(z(O_))+np.random.default_rng(5+i).normal(size=(len(O_),2))*2.5]); L=np.full((240,240),1.,np.float32)
        for f,l in zip(F,lum): L=L*(1-(g_:=polym((240,240),z([(118+(x-118)*1.25,112+(y-112)*1.25) if (x,y)!=(112,112) else (x,y) for x,y in f]))))+l*g_
        L=(.70*G(L,8.)+.30*G(L,2.2))*(1+.10*nz(240,240,16,31+i)+.05*nz(240,240,5,41+i))*(.45+.55*hp)*k; c=np.stack([np.interp(L,[0,.45,.85,1.3,1.9],v) for v in((84,138,212,250,255),(38,72,130,190,234),(8,16,34,78,168))],-1); d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); e=np.clip(1.3-d/5.,0,1)[...,None]*.55; c=c*(1-e)+np.array([84,46,18],np.float32)*e; Image.fromarray(np.dstack([c,m*255]).clip(0,255).astype(np.uint8)).save(f'{O}leaf_{i}.png')
    y,x=np.mgrid[-128:128,-128:128].astype(np.float32)/128; r=np.hypot(x,y); ray=lambda u,v,l,w:np.exp(-(np.abs(v)/(w*(1-np.abs(u)/l).clip(.02,1)))**1.6)*(1-np.abs(u)/l).clip(0,1); q=np.maximum(np.maximum(ray(x,y,.98,.030),ray(y,x,.80,.030)),.0)+.55*np.exp(-(r/.06)**2)+.13*np.exp(-(r/.26)**2); q=(q*(r<1)).clip(0,1); Image.fromarray(np.dstack([np.full((256,256,3),255.),q*255]).astype(np.uint8)).save(O+'star.png')
def back():
    """the knots of the tassels on the back view with the ink as grey as it is on the card"""
    for n in('tasS1','tasS2'): tasline('back',n)
def emb():
    B.CLEAN=True; s=B.sit('emb',arms=True,rim=RIM)
    def flank(d): form(d,d.poly(spl([(1250,985),(1370,1000),(1440,1070),(1446,1170),(1424,1300),(1384,1430),(1304,1532),(1244,1550),(1180,1520),(1180,1000)],closed=True)),'blueC',8.5,seed=60); d.hatch([(1440,1180),(1420,1300),(1380,1430),(1320,1535)],50,13,62,seed=61)
    draw(s,'flank',(1140,950,1480,1640),flank,(1112,1600),'torso',6.9,(1130,1610,.10,1130,1000,.44)); arms3(s); s.save((1130,1850),1250); finish('emb')
def sit(): B.CLEAN=True; s=B.sit('sit2',arms=True,rim=RIM); finish('sit2')
def crest():
    f=lambda *z:[(x*.5163,y*.5163) for x,y in z]; src='out/versions/s17_dir2/assets_cut_s17/'; a=np.asarray(Image.open(src+'crest_col.png')).astype(np.float32); arr=np.asarray(Image.open(src+'crest_arr.png')).astype(np.float32); h,w=a.shape[:2]; d=Pen((0,0,w,h)); L=lambda z,ww=8.5,aa=.9:d.line(f(*z),ww,aa,.3)
    top=[(42,412),(120,298),(230,198),(340,138),(450,108),(560,97),(650,104),(712,122)]; bot=[(42,415),(80,465),(150,505),(240,525),(330,510),(400,475),(452,445)]; nk=[(452,445),(442,380),(448,320),(470,275),(510,245),(560,232),(610,238),(650,262),(684,288),(722,292)]; bk=[(740,150),(775,188),(793,225),(788,258),(768,280)]; cb=[(744,150),(692,122),(670,95),(672,62),(712,34),(752,56),(782,92),(794,130),(786,168)]; wl=[(655,270),(610,290),(586,325),(600,352),(640,354),(672,326),(680,290)]; wr=[(768,266),(797,300),(792,342),(766,384),(738,388),(736,350),(718,310),(735,284)]
    [L(z) for z in(top,bot,nk,bk,cb,wl,wr)]; L([(145,480),(200,385),(270,290),(370,200),(470,152),(560,135),(650,138),(738,152)],6.5,.8); L([(690+20*np.cos(t),250+20*np.sin(t)) for t in np.linspace(0,6.6,12)],6,.9); L([(686,250),(694,254)],9,.9)
    for z in([(445,312),(380,318),(300,336)],[(441,346),(370,350),(282,366)],[(441,380),(380,386),(300,410)],[(442,412),(380,420),(290,440)],[(434,440),(370,450),(330,476)],[(476,268),(420,276),(330,300)],[(500,246),(440,248),(352,268)],[(530,234),(456,222),(392,234)],[(570,230),(504,204),(426,200)],[(612,236),(560,204),(502,182)],[(650,252),(612,214),(572,192)],[(690,214),(660,190),(620,176)]): L(z,5.5,.72)
    P=[*top,(712,122),*cb[1:7],(796,150),*bk[1:4],*wr[1:6],(722,300),*wl[::-1][1:6],(655,268),*nk[::-1][3:],*bot[::-1][1:]]; m=G(cv2.dilate(polym((h,w),f(*P)),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))),1.1)*(a[...,3]/255); q=d.ink*(.35+.65*pend(h,w,71))
    for k,c in(('line',paper(q.clip(0,1),w,h)),('col',agecrest(a[...,:3],m)),('arr',arr[...,:3])): Image.fromarray(np.dstack([c,m*255]).clip(0,255).astype(np.uint8)).save(f'{OUT}crest_{k}.png')
if __name__=='__main__':
    for f in sys.argv[1:] or ['emb','sit','crest','bust','back']: globals()[f](); print('done',f)
