"""s17: the Fool, sitting. Two views on one skeleton, from the same card (Cloisters deck, Knave of Nooses, Met, CC0):
 back  = seen from behind, turned away.   sit = turned to us, legs folded, with a lap.
Everything exists three times with identical geometry: line (bare ink), col (pigment), arr (when the colour arrives, as grey).
Head, crest, ears, tassels, sleeves, hands and shoes are the card's own; the folded legs, the skirt on the ground and the back are drawn new in the card's ink and filled with the card's own pigments.
All coordinates are card pixels. Ground is y=1850, middle x=1130.   python scenes/s17/build_fool.py"""
import sys,os; sys.path[:0]=['tools/fool']
from common import *
M='assets/cut/fool/motley/'; OUT='assets/cut/s17/'; INK=np.array([82,57,42],np.float32); PAPER=np.array([244,231,203],np.float32); CREAM=np.array([233,214,180],np.float32); rg=np.random.default_rng(3)
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
I=card('deck_knave_nooses')
skin=np.asarray(Image.open('assets/plates/s17/skin.png').convert('L')).astype(np.float32)/127.5; skin=np.tile(np.block([[skin,skin[:,::-1]],[skin[::-1],skin[::-1,::-1]]]),(2,2))
def nz(h,w,s,seed):
    r=np.random.default_rng(seed); k=max(1,int(s/3)); n=G(r.normal(size=(h//k+3,w//k+3)).astype(np.float32),max(.6,s/k)); n=(n-n.mean())/n.std(); return cv2.resize(n,(w,h),interpolation=cv2.INTER_CUBIC)
# ------------------------------------------------ pigments: patches of the card with their ink taken out, mirrored into a sheet
def pigment(box,seed,ink=True,r=8):
    a=I[box[1]:box[3],box[0]:box[2]].copy(); L=cv2.cvtColor(a,cv2.COLOR_RGB2LAB)[...,0]; bh=cv2.morphologyEx(L,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2)).astype(np.float32)-L
    if ink: m=cv2.dilate((G(bh,1.)>11).astype(np.uint8),np.ones((5,5),np.uint8)); a=cv2.inpaint(a,m,5,cv2.INPAINT_TELEA)
    a=a.astype(np.float32); lo=G(a,60); a=a/lo*(lo*.35+a.mean((0,1))*.65); t=np.concatenate([a,a[:,::-1]],1); t=np.concatenate([t,t[::-1]],0); n=int(np.ceil(1500/min(t.shape[:2])))+1; return np.tile(t,(n,n,1))[:1500,:1500]
def quilt(srcs,seed,sz=150,n=1500):
    """a sheet of pigment sewn from many random snippets of the real thing"""
    r=np.random.default_rng(seed); S=np.zeros((n,n,3),np.float32); W_=np.zeros((n,n,1),np.float32); g=np.hanning(sz+2)[1:-1]; w=(np.outer(g,g)**.8)[...,None].astype(np.float32); st=sz//2
    for y in range(-st,n,st):
        for x in range(-st,n,st):
            a=srcs[r.integers(len(srcs))]; i,j=r.integers(0,a.shape[0]-sz+1),r.integers(0,a.shape[1]-sz+1); q=a[i:i+sz,j:j+sz]; q=q[::-1] if r.random()<.5 else q; q=q[:,::-1] if r.random()<.5 else q; y0,x0=max(0,y),max(0,x); y1,x1=min(n,y+sz),min(n,x+sz); ww=w[y0-y:y1-y,x0-x:x1-x]; S[y0:y1,x0:x1]+=q[y0-y:y1-y,x0-x:x1-x]*ww; W_[y0:y1,x0:x1]+=ww
    m=S/np.maximum(W_,1e-3); lo=m.mean((0,1)); return np.clip(lo+(m-lo)*1.35,0,255)
C_=lambda *b:I[b[1]:b[3],b[0]:b[2]].astype(np.float32)
def cloth(col,box,seed,amt=1.):
    a=C_(*box).mean(-1); g=a/G(a,14); g=np.clip(g,.95,1.05)[...,None]; t=quilt([np.repeat(g*128,3,2)],seed,min(box[2]-box[0],box[3]-box[1]))/128; v=1+amt*(.05*nz(1500,1500,60,seed)+.035*nz(1500,1500,14,seed+1)+.02*nz(1500,1500,5,seed+2)); h=.5+.5*np.tanh(nz(1500,1500,90,seed+3)); return np.array(col,np.float32)*t*v[...,None]*(1+(h[...,None]-.5)*np.array([.05,.08,.14],np.float32))
PG=dict(blue=quilt([C_(1180,1165,1330,1330),C_(1175,1280,1325,1440),C_(655,1600,825,1860),C_(1200,1060,1350,1210)],1),ochre=cloth((209,166,110),(1130,1600,1250,1700),2),blue2=np.clip(quilt([C_(1105,2520,1170,2900)],3,64),0,255),flesh=cloth((226,176,140),(1130,1600,1250,1700),6),red=cloth((205,62,40),(1090,3230,1170,3440),4),gold=pigment((1000,1812,1180,1842),5,False))
PG['ochre2']=np.clip(PG['ochre']*np.array([.90,.87,.84]),0,255)
# ------------------------------------------------ drawing
def spl(p,n=16,closed=False):
    p=[np.array(q,float) for q in p]; q=[p[-1]]+p+[p[0],p[1]] if closed else [2*p[0]-p[1]]+p+[2*p[-1]-p[-2]]; o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]; t=np.linspace(0,1,n,endpoint=False)[:,None]; o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    o=np.concatenate(o); return o if closed else np.vstack([o,p[-1][None]])
class Sheet:
    """one part being drawn; canvas is a window on the card"""
    def __init__(s,box): s.x,s.y,x1,y1=box; s.w,s.h=x1-s.x,y1-s.y; s.ink=np.zeros((s.h,s.w),np.float32); s.col=np.tile(CREAM,(s.h,s.w,1)).astype(np.float32); s.al=np.zeros((s.h,s.w),np.float32); s.pg=np.zeros((s.h,s.w),np.float32)
    def poly(s,p,ss=3):
        z=np.zeros((s.h*ss,s.w*ss),np.uint8); cv2.fillPoly(z,[np.round((np.array(p)-[s.x,s.y])*ss*16).astype(np.int32)],255,cv2.LINE_AA,4); return cv2.resize(z,(s.w,s.h),interpolation=cv2.INTER_AREA).astype(np.float32)/255
    def shape(s,p,pig,rim=7,shade=.18,clip=None,off=(3,2),raw=False):
        """fill a closed outline with pigment, slightly off register, darker where it pooled at the edge"""
        c=np.array(p,float) if raw else spl(p,closed=True); m=s.poly(c); m2=s.poly(c+np.array(off))
        if clip is not None: m*=clip; m2*=clip
        k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*rim+1,)*2); s.al=np.maximum(s.al,G(cv2.dilate(m,k),.9)); t=PG[pig][(np.arange(s.h)+s.y)%1500][:,(np.arange(s.w)+s.x)%1500]; d=cv2.distanceTransform((m2>.5).astype(np.uint8),cv2.DIST_L2,5); edge=np.exp(-d/16.)*shade; f=m2*np.clip(1.02+.05*nz(s.h,s.w,5,7),0,1); s.col=s.col*(1-f[...,None])+t*(1-edge[...,None])*f[...,None]; s.pg=np.maximum(s.pg,m2); return m
    def line(s,p,w=9.,al=.92,taper=.35,seed=0,raw=False,closed=False):
        c=np.array(p,float) if raw else spl(p,closed=closed)
        if closed: c=np.vstack([c,c[:1]])
        L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; n=max(6,int(L[-1]/3)); u=np.linspace(0,L[-1],n); c=np.stack([np.interp(u,L,c[:,i]) for i in(0,1)],1); r=np.random.default_rng(int(abs(c[0,0]*7+c[0,1]*13+seed))%99991); sm=lambda k:np.convolve(np.pad(r.normal(size=n),k,'reflect'),np.hanning(2*k+1)/np.sqrt((np.hanning(2*k+1)**2).sum()),'valid')
        T=np.gradient(c,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); kk=min(14,max(2,n//3)); c=c+N*(sm(kk)*1.2)[:,None]; e=np.clip(np.minimum(u,L[-1]-u)/max(1,min(60,L[-1]*.35)),0,1) if not closed else 1.; ww=w*.5*(taper+(1-taper)*e**.7)*np.clip(1+.20*sm(kk),.5,1.5); q=np.concatenate([c+N*ww[:,None],(c-N*ww[:,None])[::-1]]); m=s.poly(q); s.ink=np.maximum(s.ink,m*al)
        return c
    def hatch(s,p,ln=34,gap=15,ang=60,w=4.6,al=.62,side=1,seed=1,curl=.25):
        """the card's little feathered ticks along the shaded side of a form"""
        c=spl(p); L=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; r=np.random.default_rng(seed); u=gap*.5
        while u<L[-1]:
            b=np.array([np.interp(u,L,c[:,i]) for i in(0,1)]); b2=np.array([np.interp(min(L[-1],u+4),L,c[:,i]) for i in(0,1)]); t=b2-b; t/=max(1e-6,np.hypot(*t)); a=np.radians(ang+r.uniform(-9,9))*side; d=np.array([t[0]*np.cos(a)-t[1]*np.sin(a),t[0]*np.sin(a)+t[1]*np.cos(a)]); l=ln*r.uniform(.6,1.25); nn=np.array([-d[1],d[0]])*side; s.line([b,b+d*l*.5+nn*l*curl*.5,b+d*l+nn*l*curl*.1],w*r.uniform(.8,1.15),al*r.uniform(.7,1.1),.15); u+=gap*r.uniform(.75,1.3)
    def knob(s,x,y,r=13):
        a=np.linspace(0,6.28,18); q=np.stack([x+r*np.cos(a),y+r*np.sin(a)],1); m=s.poly(q); s.col=s.col*(1-m[...,None])+PG['gold'][:s.h,:s.w][...,:3]*m[...,None] if s.h<=1500 and s.w<=1500 else s.col; s.line([(x+r*np.cos(t),y+r*np.sin(t)) for t in np.linspace(.4,6.5,9)],6,.9); s.line([(x+r+2,y+2),(x+r+22,y+4)],5,.75)
    def done(s,ink_grain=True):
        g=np.clip(1-.16*np.clip(nz(s.h,s.w,2.2,11),-1,2)-.12*nz(s.h,s.w,26,12),.45,1.08); k=np.clip(s.ink*g,0,1); sk=skin[:s.h,:s.w,None]; line=(PAPER*(1+(sk-1)*.55))*(1-k[...,None])+INK*k[...,None]; c=s.col*(1+(sk-1)*.35); ci=np.array([88,64,50],np.float32); c=c*(1-k[...,None]*.84)+ci*k[...,None]*.84; return line.clip(0,255),c.clip(0,255),s.al
# ------------------------------------------------ taking the ink off the card's own pieces
def inkmap(rgb,al,s=1):
    a=rgb.astype(np.float32)*al[...,None]+CREAM*(1-al[...,None]); L=cv2.cvtColor(a.clip(0,255).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); l=G(L[...,0],1.*s); r=int(9*s); k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*r+1,)*2); bh=cv2.morphologyEx(l,cv2.MORPH_CLOSE,k)-l; blue=G(np.clip((130-L[...,2])/12,0,1),5*s); g=G(l,1.5*s); gx=cv2.Sobel(g,cv2.CV_32F,1,0); gy=cv2.Sobel(g,cv2.CV_32F,0,1); A,B,C=[G(v,5*s) for v in(gx*gx,gx*gy,gy*gy)]; co=np.sqrt((A-C)**2+4*B*B)/(A+C+20/s**2)
    d=np.clip((bh-13)/26,0,1); d2=np.clip((bh-20)/34,0,1)*np.clip((co-.55)/.25,0,1)*np.clip((80-l)/22,0,1); bb=(blue>.4); q=np.where(bb,d2,d); m=(q>.12).astype(np.uint8); n,lb,st,_=cv2.connectedComponentsWithStats(m,connectivity=8); bl_=np.bincount(lb.ravel(),weights=bb.ravel().astype(float),minlength=n)/np.maximum(st[:,4],1); keep=np.zeros(n,bool); keep[1:]=(st[1:,4]>np.where(bl_[1:]>.4,260,95)*s*s)&(np.hypot(st[1:,2],st[1:,3])>np.where(bl_[1:]>.4,52,27)*s); q=q*keep[lb]; e=G(al,2*s); return q*np.clip((e-.30)/.35,0,1)
KIT=json.load(open(M+'rig.json'))['parts']
def abs0():
    o={'hips':(1130-358,1700-168)}; todo=[k for k in KIT if k!='hips']; sc={'hips':1.}
    while todo:
        for k in list(todo):
            p=KIT[k]['parent']
            if p in o: a=KIT[k]['at']; sc[k]=sc[p]*KIT[k].get('scale',1); q=(o[p][0]+a[0]*sc[p],o[p][1]+a[1]*sc[p]); o[k]=(q[0]-KIT[k]['pivot'][0]*sc[k],q[1]-KIT[k]['pivot'][1]*sc[k]); todo.remove(k)
    return o,sc
KO,KS=abs0(); TM={}; DRAWN={}; CLEAN=False          # DRAWN: pieces whose bare ink is drawn anew (build_turn.py), because the ink lifted from the card was blotchy
def kit(n,face=None):
    """a piece of the shared puppet: rgb, alpha, origin on the card, pixels per card pixel"""
    f=KIT[n]['img'] if not face else face; a=np.asarray(Image.open(M+f).convert('RGBA')).astype(np.float32); rgb=a[...,:3].copy(); al=a[...,3]/255; h,w=al.shape; ox,oy=KO[n]
    if n in('armR','foreR','handR'):                      # traces of the bauble he no longer holds
        L=cv2.cvtColor(rgb.astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); r=np.clip((L[...,1]-158)/10,0,1)*np.clip((L[...,2]-140)/12,0,1) if n!='handR' else np.clip((L[...,1]-170)/8,0,1); r=G(cv2.dilate(r,np.ones((5,5),np.uint8)),1.); t=PG['ochre'][:h,:w]*(.55+.45*np.clip(L[...,0:1]/140,0,1.1)); rgb=rgb*(1-r[...,None])+t*r[...,None]
    if n=='armL':
        c=I[int(round(oy)):int(round(oy))+h,int(round(ox)):int(round(ox))+w]; rgb=c.astype(np.float32).copy()                                         # no ball joint: the sleeve simply goes up under the cape
        X,Y=np.meshgrid(np.arange(w)+ox,np.arange(h)+oy); m=polym(al.shape,[(925,1020),(850,1060),(780,1150),(715,1255),(660,1365),(610,1480),(610,1640),(850,1640),(836,1430),(862,1330),(868,1250),(882,1170),(918,1090)],(ox,oy)); al=al*m
    if n[:3]=='tas':                                      # cut the cords, not the card round them
        lab=cv2.cvtColor(np.where(al[...,None]>.05,rgb,CREAM).astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); bg=np.median(cv2.cvtColor(I,cv2.COLOR_RGB2LAB)[1300:1700,780:800].reshape(-1,3),0); d=np.sqrt((((G(lab,1.2)-bg)*[.9,1.3,1.1])**2).sum(-1)); m=((d>27)&(al>.4)).astype(np.uint8); nn,lb,st,_=cv2.connectedComponentsWithStats(m); m=np.isin(lb,[i for i in range(1,nn) if st[i,4]>260]).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); nn,lb,st,_=cv2.connectedComponentsWithStats(1-m); m=np.where(np.isin(lb,[i for i in range(1,nn) if st[i,4]<420]),1,m).astype(np.uint8); m=(G(m.astype(np.float32),2.)>.5).astype(np.uint8); TM[n]=m; k=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)); al=np.minimum(al,G(cv2.dilate(m,k).astype(np.float32),.9))
    return rgb,al,KO[n],1/KS[n]
def lined(rgb,al,s=1,extra=None,trim=0):
    q=inkmap(rgb,al,s); 
    if extra is not None: q=np.maximum(q,extra)
    h,w=al.shape; sk=cv2.resize(skin[:h//int(max(1,s))+2,:w//int(max(1,s))+2],(w,h)) if s>1 else skin[:h,:w]; return ((PAPER*(1+(sk[...,None]-1)*.55))*(1-q[...,None])+INK*q[...,None]).clip(0,255)
def cord_ink(n):
    m=TM[n]; d=cv2.distanceTransform(m,cv2.DIST_L2,5)-cv2.distanceTransform(1-m,cv2.DIST_L2,5); h,w=m.shape; return np.clip((5.2+.9*nz(h,w,30,len(n))-np.abs(d-1.5)*1.7)/2.2,0,1)*.86*np.clip(1+.14*nz(h,w,3,5),0,1)
def contour_ink(al,s=1,w=8.,inset=7.,seed=1):
    """an ink line a little inside the cut edge, for blue cloth whose own contour drowned in pigment"""
    d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5)/s; h,w_=al.shape; j=nz(h,w_,40*s,seed)*1.6; v=nz(h,w_,70*s,seed+3); return np.clip((w*(.5+.10*v)-np.abs(d-inset-j))/1.6+.5,0,1)*.88*np.clip(1.0+.12*nz(h,w_,3*s,seed+5),0,1)
# ------------------------------------------------ writing rigs
STROKES=dict(torso=[([(1063,1088),(1034,1200),(1008,1316),(988,1430),(992,1566)],7.5,.85),([(1052,1330),(1078,1334)],5,.7),([(1034,1389),(1060,1393)],5,.7),([(1300,1230),(1270,1330),(1290,1420)],6,.55),([(1180,1500),(1250,1470),(1320,1400)],6,.5),([(900,1420),(930,1500),(975,1540)],6,.5)],
 foreL=[([(790,1510),(772,1640),(742,1850)],6,.6),([(730,1500),(692,1660),(650,1880)],6,.6),([(822,1580),(822,1700),(800,1850)],5.5,.55),([(600,1700),(640,1800),(620,1900)],5.5,.5)],armL=[([(830,1180),(780,1300),(770,1430)],6,.55),([(862,1240),(826,1360),(812,1460)],5.5,.5)])
class Set:
    def __init__(s,name): s.name=name; s.p={}; s.o={}; s.sc={}; s.dirs={k:f'{OUT}{name}_{k}' for k in('line','col','arr')}; [os.makedirs(d,exist_ok=True) for d in s.dirs.values()]
    def add(s,n,line,col,al,org,pivot,parent=None,z=0,k=1.,arr=(0,0,0,0,.5,.5),faces=None,**kw):
        """arr = (x0,y0,t0,x1,y1,t1): colour runs from the first point (time t0, 0..1) to the second (t1)"""
        ys,xs=np.where(al>.02); x0,x1,y0,y1=max(0,xs.min()-3),min(al.shape[1],xs.max()+4),max(0,ys.min()-3),min(al.shape[0],ys.max()+4); a8=(al*255).clip(0,255)[y0:y1,x0:x1]; W=lambda im,d:Image.fromarray(np.dstack([im[y0:y1,x0:x1],a8]).astype(np.uint8)).save(f'{s.dirs[d]}/{n}.png',compress_level=2); W(line,'line'); W(col,'col'); o=(org[0]+x0/k,org[1]+y0/k); s.o[n]=o; s.sc[n]=k; s.arr(n,al.shape,(x0,x1,y0,y1),org,k,a8,arr); s.p[n]=dict(img=n+'.png',pivot=[(pivot[0]-o[0])*k,(pivot[1]-o[1])*k],z=z,_piv=pivot,**kw)
        if parent: s.p[n]['parent']=parent
    def arr(s,n,sh,b,org,k,a8,A):
        x0,x1,y0,y1=b; yy,xx=np.mgrid[y0:y1,x0:x1].astype(np.float32); X=org[0]+xx/k; Y=org[1]+yy/k; d=np.array([A[3]-A[0],A[4]-A[1]],float); L=max(1.,(d**2).sum()); u=((X-A[0])*d[0]+(Y-A[1])*d[1])/L; h,w=a8.shape; q=max(1,int(k)); hh,ww=h//q+2,w//q+2; N=.55*nz(hh,ww,46,hash_(n))+.32*nz(hh,ww,15,hash_(n)+1)+.16*nz(hh,ww,4,hash_(n)+2); N=cv2.resize(N,(w,h)); t=A[2]+(A[5]-A[2])*u.clip(-.15,1.15)+N*.040; g=(t*255).clip(1,255); Image.fromarray(np.dstack([g,g,g,a8]).astype(np.uint8)).save(f'{s.dirs["arr"]}/{n}.png',compress_level=2)
    def node(s,n,pivot,parent=None): z=np.zeros((8,8,3)); [Image.fromarray(np.zeros((8,8,4),np.uint8)).save(f'{d}/{n}.png') for d in s.dirs.values()]; s.o[n]=(pivot[0]-4,pivot[1]-4); s.sc[n]=1.; s.p[n]=dict(img=n+'.png',pivot=[4,4],z=-99,_piv=pivot); s.p[n].update(dict(parent=parent) if parent else {})
    def kitpart(s,n,parent,z,arr,pivot=None,name=None,edge=0,flip=False,clip=None,**kw):
        rgb,al,o,k=kit(n)
        if clip: al=al*cv2.resize(polym((al.shape[0]//int(k)+1,al.shape[1]//int(k)+1),clip,o),(al.shape[1],al.shape[0]))
        ex=(cord_ink(n) if n[:3]=='tas' else contour_ink(al,k,seed=len(n)*7)*edge) if edge else None
        if n in('foreL','armL'): Y=(np.arange(al.shape[0])/k+o[1])[:,None]; ex=ex*(np.clip((Y-1500)/8,0,1) if n=='foreL' else np.clip((1440-Y)/8,0,1))
        st=STROKES.get(n)
        if st:
            h,w=al.shape; sh=Sheet((0,0,w,h)); [sh.line([(x-o[0],y-o[1]) for x,y in q],ww,aa,.2) for q,ww,aa in st]; [sh.line([(x-o[0]+12*np.cos(t),y-o[1]+12*np.sin(t)) for t in np.linspace(.4,6.5,9)],6,.9) for x,y in (((1036,1322),(1016,1381)) if n=='torso' else ())]; ex=np.maximum(sh.ink,ex if ex is not None else 0)
        pv=pivot or (KO[n][0]+KIT[n]['pivot'][0]*KS[n],KO[n][1]+KIT[n]['pivot'][1]*KS[n]); s.add(name or n,DRAWN[n](al,o,k) if CLEAN and n in DRAWN else lined(rgb,al,k,ex),rgb,al,o,pv,parent,z,k,arr,**kw)
    def faces(s,z):
        for n,zz in(('mouth',.1),('eyes',.2),('brows',.3)):
            d=dict(KIT[n]); d['z']=z+zz; s.p[n]=dict(d,_kit=1); 
            for v in set(d['faces'].values())|{d['img']}:
                a=np.asarray(Image.open(M+v).convert('RGBA')).astype(np.float32); al=a[...,3]/255; L=cv2.cvtColor(a[...,:3].astype(np.uint8),cv2.COLOR_RGB2LAB)[...,0]; dk=np.clip((150-L.astype(np.float32))/55,0,1)*al if 'orig' not in v else inkmap(a[...,:3],al,3); Image.fromarray(np.dstack([np.tile(INK,(*al.shape,1)),dk*255]).astype(np.uint8)).save(f'{s.dirs["line"]}/{v}'); shutil.copy(M+v,f'{s.dirs["col"]}/{v}'); g=np.full(al.shape,.93*255); Image.fromarray(np.dstack([g,g,g,(al>.05)*255]).astype(np.uint8)).save(f'{s.dirs["arr"]}/{v}')
    def save(s,foot,height):
        for n,d in s.p.items():
            if d.get('_kit'): continue
            q=d.get('parent')
            if q: d['at']=[(d['_piv'][0]-s.o[q][0])*s.sc[q],(d['_piv'][1]-s.o[q][1])*s.sc[q]]; d['scale']=s.sc[q]/s.sc[n]
        if 'eyes' in s.p:
            for n in('eyes','brows','mouth'): kx=(KO['head'][0]-s.o['head'][0])*3; ky=(KO['head'][1]-s.o['head'][1])*3; s.p[n]['at']=[KIT[n]['at'][0]+kx,KIT[n]['at'][1]+ky]
        root=next(n for n,d in s.p.items() if not d.get('parent')); r=dict(parts={n:{k:v for k,v in d.items() if k[0]!='_'} for n,d in s.p.items()},foot=[(foot[0]-s.o[root][0]),(foot[1]-s.o[root][1])],height=height); [json.dump(r,open(f'{d}/rig.json','w'),indent=1) for d in s.dirs.values()]
import shutil,zlib
hash_=lambda n:zlib.crc32(n.encode())%9973
def draw(s,n,box,fn,pivot,parent,z,arr,**kw): d=Sheet(box); fn(d); l,c,a=d.done(); s.add(n,l,c,a,(box[0],box[1]),pivot,parent,z,1.,arr,**kw)
def flipx(rgb,al): return rgb[:,::-1],al[:,::-1]
def headgear(s,back=False):
    """the crest is a node in the rig; the scene bends the crest pictures along a curve (bendy neck)"""
    s.node('crest',(1186,640),'neck'); s.p['crest']['z']=17
def crest():
    a=np.asarray(Image.open(M+'crest.png').convert('RGBA')).astype(np.float32); rgb=a[...,:3]; al=a[...,3]/255; o=KO['crest']; h,w=al.shape; lab=cv2.cvtColor(rgb.astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32); X,Y=np.meshgrid(np.arange(w)+o[0],np.arange(h)+o[1])
    # tighter scissors round the cock's head than the shared cut
    p=[(1050,612),(1056,592),(1096,538),(1158,484),(1240,446),(1320,438),(1366,444),(1366,410),(1400,400),(1438,418),(1450,470),(1450,520),(1452,560),(1434,606),(1408,608),(1402,572),(1390,562),(1386,592),(1350,594),(1320,578),(1324,546),(1342,533),(1336,520),(1292,520),(1264,548),(1260,598),(1266,628),(1240,656),(1200,672),(1160,676),(1112,664),(1070,640)]
    m=polym(al.shape,p,o); rgb=I[int(round(o[1])):int(round(o[1]))+h,int(round(o[0])):int(round(o[0]))+w].astype(np.float32); al2=G(m,.8); q=inkmap(rgb,al,1); d=cv2.distanceTransform((al2>.5).astype(np.uint8),cv2.DIST_L2,5); blue=np.clip((124-lab[...,2])/10,0,1); red=np.clip((lab[...,1]-160)/10,0,1); red=G(red,1.); rm=(red>.5).astype(np.uint8); dr=cv2.distanceTransform(rm,cv2.DIST_L2,5)-cv2.distanceTransform(1-rm,cv2.DIST_L2,5); ring=np.clip((4.6-np.abs(dr-1)*1.6)/2,0,1)*.85; bm=(G(blue,2.)>.5).astype(np.uint8); db=cv2.distanceTransform(bm,cv2.DIST_L2,5)-cv2.distanceTransform(1-bm,cv2.DIST_L2,5); bl=np.clip((5.-np.abs(db-1)*1.6)/2,0,1)*.8*(Y<640); q=np.maximum(q,np.maximum(ring,bl)); sh=Sheet((int(o[0]),int(o[1]),int(o[0])+w,int(o[1])+h)); sh.line([(1052,612),(1072,636),(1112,658),(1160,669),(1200,665),(1238,650),(1262,628)],8,.9); q=np.maximum(q,sh.ink); ln=lined(rgb,al2,1,q); rgb=rgb*(1-sh.ink[...,None]*.9)+INK*.8*sh.ink[...,None]*.9
    u=np.clip((X-1186)/250.,0,1); g=(.60+.17*u+.02*nz(h,w,40,5)+.015*nz(h,w,9,6))*255
    for k,c in(('line',ln),('col',rgb),('arr',np.dstack([g]*3))): Image.fromarray(np.dstack([c,al2*255]).clip(0,255).astype(np.uint8)).save(f'{OUT}crest_{k}.png')
    json.dump(dict(org=o),open(OUT+'crest.json','w'))
# ================================================================ BACK VIEW
def back():
    s=Set('back')
    def seat(d):
        kl=[(900,1660),(775,1640),(650,1682),(566,1752),(552,1812),(612,1846),(760,1850),(930,1846)]; kr=[(1360,1660),(1488,1640),(1612,1682),(1694,1752),(1708,1812),(1646,1846),(1500,1850),(1330,1846)]
        d.shape(kl,'ochre2'); d.shape(kr,'blue2'); d.line(kl[:8],9.5); d.line(kr[:8],9.5); d.line([(700,1688),(640,1740),(622,1800)],5,.5); d.line([(1560,1688),(1622,1740),(1642,1800)],5,.5); d.hatch([(600,1832),(700,1842),(840,1842)],36,14,-70,side=1,seed=2); d.hatch([(1690,1800),(1640,1836),(1520,1842)],40,13,70,side=1,seed=3); d.hatch([(1700,1770),(1660,1706),(1600,1672)],30,14,-75,seed=8)
    draw(s,'seat',(500,1600,1770,1900),seat,(1130,1700),None,1,(1130,1650,.06,600,1800,.30))
    def skirt(d):
        o=[(985,1545),(934,1612),(866,1690),(776,1776),(676,1862),(790,1846),(900,1850),(1014,1880),(1128,1928),(1246,1880),(1368,1850),(1480,1846),(1590,1862),(1488,1776),(1396,1690),(1330,1612),(1280,1545),(1130,1575)]
        c=spl(o,closed=True); X=np.arange(d.w)[None]+d.x; left=np.clip((1133-X)/2,0,1)*np.ones((d.h,1)); d.shape(o,'ochre',clip=left.astype(np.float32)); d.shape(o,'blue',clip=1-left.astype(np.float32)); 
        hem=[(676,1862),(790,1846),(900,1850),(1014,1880),(1128,1928),(1246,1880),(1368,1850),(1480,1846),(1590,1862)]; d.line(hem,10); d.line([(x,y-15-4*(i%2)) for i,(x,y) in enumerate(hem[1:-1])],4.5,.6); d.line([(985,1545),(934,1612),(866,1690),(776,1776),(676,1862)],9.5); d.line([(1280,1545),(1330,1612),(1396,1690),(1488,1776),(1590,1862)],9.5); d.line([(1131,1580),(1136,1700),(1130,1820),(1128,1924)],7,.8)
        for f in([(1040,1590),(1010,1690),(950,1790),(908,1846)],[(1090,1600),(1078,1720),(1040,1830)],[(1000,1580),(950,1660),(860,1770)],[(1190,1596),(1208,1720),(1240,1850)],[(1240,1588),(1290,1700),(1360,1830)],[(1290,1590),(1360,1690),(1450,1800)]): d.line(f,6.5,.72,.12)
        d.hatch([(1300,1575),(1390,1690),(1480,1770),(1570,1848)],46,14,118,seed=5); d.hatch([(1140,1640),(1142,1760),(1134,1880)],38,16,-62,seed=6); d.hatch([(1000,1580),(960,1650),(900,1720)],28,15,-60,seed=7)
        belt=[(975,1590),(1040,1612),(1130,1620),(1222,1612),(1292,1588)]; b2=[(x,y+24) for x,y in belt]; q=np.vstack([spl(belt),spl(b2)[::-1]]); d.shape(q,'gold',rim=1,off=(0,0),raw=True,shade=.1); d.line(belt,7.5); d.line(b2,7.5)
        for i in range(17): u=i/16; x=982+u*304; y=1594+26*(1-(2*u-1)**2); d.line([(x,y+3),(x+7,y+21)],4,.7)
    draw(s,'skirt',(640,1500,1630,1960),skirt,(1130,1600),'seat',6,(1130,1600,.02,1130,1920,.26))
    def torso(d):
        o=[(1000,1000),(936,1050),(902,1140),(908,1270),(936,1400),(968,1510),(984,1596),(1130,1624),(1284,1596),(1300,1510),(1332,1400),(1358,1270),(1364,1140),(1328,1050),(1262,1000),(1130,985)]
        X=np.arange(d.w)[None]+d.x; Y=np.arange(d.h)[:,None]+d.y; seam=1136+10*np.sin((Y-1000)/190.); left=np.clip((seam-X)/2,0,1).astype(np.float32); d.shape(o,'blue',clip=left); d.shape(o,'ochre',clip=1-left); d.line(o[:7],9.5); d.line(o[8:15],9.5); d.line([(984,1594),(1130,1622),(1284,1594)],8); yy=np.linspace(1040,1618,9); d.line([(1136+10*np.sin((y-1000)/190.),y) for y in yy],6.5,.8)
        for f in([(946,1180),(990,1240),(1050,1262)],[(960,1450),(1030,1490),(1110,1500)],[(1320,1440),(1250,1494),(1160,1508)],[(1000,1546),(1070,1570)],[(1270,1550),(1200,1572)]): d.line(f,6,.6,.1)
        d.hatch([(1356,1150),(1352,1280),(1326,1400),(1296,1510),(1280,1588)],52,13,62,seed=9); d.hatch([(1318,1200),(1312,1300),(1290,1400)],40,17,62,seed=10,al=.45); d.hatch([(925,1330),(950,1440),(976,1540)],30,15,-60,seed=11); d.hatch([(1146,1330),(1142,1450),(1134,1590)],24,17,-58,al=.45,seed=12)
    draw(s,'torso',(870,950,1400,1650),torso,(1130,1600),'seat',7,(1130,1610,.10,1130,1000,.44))
    def arm(sg):
        X=lambda x:1130+sg*(x-1130)
        def f(d):
            o=[(X(1282),1052),(X(1352),1068),(X(1408),1130),(X(1452),1240),(X(1492),1370),(X(1510),1490),(X(1500),1600),(X(1452),1664),(X(1370),1672),(X(1300),1600),(X(1296),1440),(X(1290),1240)]; d.shape(o,'blue' if sg>0 else 'ochre'); d.line(o[:9],9.5); d.line([o[8],o[9],o[10],o[11]],7,.7)
            for q in([(X(1360),1130),(X(1392),1280),(X(1398),1420)],[(X(1420),1240),(X(1440),1400),(X(1420),1540)],[(X(1488),1500),(X(1430),1560),(X(1352),1580)],[(X(1500),1560),(X(1440),1610),(X(1380),1622)]): d.line(q,6,.62,.1)
            d.hatch([(X(1412),1150),(X(1468),1300),(X(1498),1440),(X(1500),1580)],44,14,62*sg if sg>0 else -62,seed=13+sg,al=.6 if sg>0 else .5)
        return f
    draw(s,'armR',(1240,1010,1550,1710),arm(1),(1330,1110),'torso',5,(1330,1100,.40,1480,1640,.10)); draw(s,'armL',(710,1010,1020,1710),arm(-1),(930,1110),'torso',5,(930,1100,.40,780,1640,.10))
    def up(d):
        h=[(1346,742),(1306,716),(1286,672),(1296,628),(1326,612),(1362,622),(1396,652),(1398,700)]; d.shape(h,'flesh',rim=6); d.line(h[:8],8); d.line([(1300,664),(1330,672),(1352,690)],5.5,.8); d.line([(1304,636),(1338,646),(1366,668)],5.5,.8); d.line([(1290,700),(1322,700),(1340,712)],5.5,.8)
        o=[(1262,1090),(1330,1044),(1432,1010),(1486,956),(1462,890),(1404,820),(1346,768),(1326,740),(1362,704),(1404,684),(1478,742),(1572,850),(1640,960),(1648,1060),(1590,1130),(1500,1140),(1400,1180),(1290,1226)]; d.shape(o,'blue'); d.line(o,9.5); d.line([(1330,740),(1368,716),(1402,690)],6,.7)
        for q in([(1500,960),(1560,1000),(1600,1070)],[(1480,890),(1550,930),(1610,1000)],[(1420,790),(1480,830),(1530,890)],[(1360,1060),(1420,1080),(1470,1120)]): d.line(q,6,.62,.1)
        d.hatch([(1480,748),(1572,856),(1636,964),(1640,1056),(1590,1122)],44,13,62,seed=52)
    draw(s,'armUp',(1230,560,1700,1260),up,(1322,1110),'torso',18,(1322,1110,.40,1330,640,.50))
    s.node('neck',(1135,1040),'torso')
    def hood(d):
        o=[(1140,606),(1052,618),(980,676),(944,770),(946,870),(980,948),(992,1000),(946,1040),(884,1086),(996,1130),(1130,1150),(1268,1130),(1386,1080),(1318,1036),(1274,998),(1290,946),(1324,868),(1328,768),(1294,676),(1226,620)]
        X=np.arange(d.w)[None]+d.x; Y=np.arange(d.h)[:,None]+d.y; seam=1140+16*np.sin((Y-600)/150.); left=np.clip((seam-X)/2,0,1).astype(np.float32); d.shape(o,'ochre',clip=left); d.shape(o,'blue2',clip=1-left); d.line(o[:9],9.5); d.line(o[8:13],9.5); d.line(o[12:]+[o[0]],9.5); d.line([(x,y-15) for x,y in o[9:12]],4.5,.55); d.line([(1140+16*np.sin((y-600)/150.),y) for y in np.linspace(640,1144,8)],6.5,.8)
        for f in([(988,960),(1040,985),(1096,988)],[(1282,960),(1236,986),(1180,990)],[(1000,1004),(1050,1024),(1110,1030)],[(1266,1006),(1216,1026),(1166,1030)]): d.line(f,6,.6,.1)
        d.hatch([(1322,760),(1322,870),(1290,945)],48,13,62,seed=20); d.hatch([(952,790),(956,880),(986,950)],40,14,-62,seed=21); d.hatch([(1376,1076),(1320,1040),(1280,1006)],34,13,-80,seed=22); d.hatch([(900,1080),(950,1040),(990,1010)],32,13,80,seed=23,al=.5); d.hatch([(1160,650),(1172,740),(1160,850)],26,17,-60,seed=24,al=.42)
    draw(s,'hood',(850,560,1420,1190),hood,(1135,1040),'neck',12,(1130,1140,.44,1130,610,.60))
    def cape(d):                                           # looking over the shoulder: the back of the cape stays where it is, the head turns above it
        o=[(1006,1004),(990,1010),(946,1044),(884,1086),(996,1130),(1130,1150),(1268,1130),(1386,1080),(1318,1036),(1276,1006),(1262,996),(1204,1022),(1134,1032),(1064,1026)]
        X=np.arange(d.w)[None]+d.x; Y=np.arange(d.h)[:,None]+d.y; seam=1140+16*np.sin((Y-600)/150.); left=np.clip((seam-X)/2,0,1).astype(np.float32); d.shape(o,'ochre',clip=left); d.shape(o,'blue2',clip=1-left); d.line(o[1:9],9.5); d.line(o[9:]+[o[0]],8.,.85); d.line([(x,y-15) for x,y in o[4:7]],4.5,.55); d.line([(1140+16*np.sin((y-600)/150.),y) for y in np.linspace(1036,1144,5)],6.5,.8)
        d.hatch([(1376,1076),(1320,1040),(1290,1016)],34,13,-80,seed=22); d.hatch([(900,1080),(950,1044),(984,1018)],32,13,80,seed=23,al=.5); d.hatch([(1070,1034),(1130,1042),(1200,1032)],20,14,-8,seed=25,al=.45)
    draw(s,'cape',(850,960,1420,1190),cape,(1135,1040),'torso',12.8,(1130,1140,.44,1130,1000,.46))
    s.kitpart('head','neck',12,(1150,1060,.44,1150,620,.60),pivot=(1135,1040),clip=[(860,560),(1500,560),(1500,900),(1300,960),(1262,1010),(1262,1060),(1010,1060),(1010,1010),(960,940),(860,900)]); s.faces(12); headgear(s)
    # ears for the front head, as on the card; for the hood from behind the same two, mirrored
    s.kitpart('earL','neck',11,(1024,668,.58,970,600,.64)); s.kitpart('tasL','earL',14,(957,600,.64,870,860,.74),edge=.9); s.kitpart('earR','neck',11,(1255,782,.58,1340,700,.64)); s.kitpart('tasR','earR',14,(1370,692,.64,1500,980,.74),edge=.9)
    for a,b,px in(('earL','earBR',1136),('earR','earBL',1136)):
        rgb,al,o,k=kit(a); r,m=flipx(rgb,al); o2=(2*px-(o[0]+al.shape[1]),o[1]); pv=(KO[a][0]+KIT[a]['pivot'][0],KO[a][1]+KIT[a]['pivot'][1]); s.add(b,lined(r,m,1,contour_ink(m,1,8,8)*.8),r,m,o2,(2*px-pv[0],pv[1]+(20 if a=='earL' else 0)),'neck',11,1.,(px,800,.58,o2[0],o2[1],.64)); t='tas'+a[-1]; rgb,al,o,k=kit(t); r,m=flipx(rgb,al); o2=(2*px-(o[0]+al.shape[1]),o[1]); pv=(KO[t][0]+KIT[t]['pivot'][0],KO[t][1]+KIT[t]['pivot'][1]); s.add('tas'+b[3:],lined(r,m,1,cord_ink(t)[:,::-1]),r,m,o2,(2*px-pv[0],pv[1]),b,14,1.,(o2[0]+60,o2[1],.64,o2[0]+60,o2[1]+300,.74))
    for n,pv,pr,z,src in(('tasS1',(690,1858),'skirt',6.2,'tasC'),('tasS2',(1576,1858),'skirt',6.2,'tasD'),('tasS3',(1128,1918),'skirt',6.3,'tasB')):
        rgb,al,o,k=kit(src); q=(KO[src][0]+KIT[src]['pivot'][0],KO[src][1]+KIT[src]['pivot'][1]); s.add(n,lined(rgb,al,1,cord_ink(src)),rgb,al,(o[0]+pv[0]-q[0],o[1]+pv[1]-q[1]),pv,pr,z,1.,(pv[0],pv[1],.24,pv[0],pv[1]+330,.36))
    s.save((1130,1850),1250)
# ================================================================ FRONT VIEW, LEGS FOLDED
def shoe():
    """the card's second shoe, seen from the side, toe to the left"""
    from cv2 import grabCut
    b=(1160,3030,1530,3330); a=I[b[1]:b[3],b[0]:b[2]]; p=[(1186,3300),(1190,3262),(1216,3232),(1262,3180),(1300,3148),(1330,3128),(1400,3130),(1440,3108),(1452,3066),(1478,3070),(1500,3120),(1510,3170),(1500,3206),(1468,3228),(1400,3240),(1330,3262),(1280,3300),(1236,3316),(1200,3312)]; m=polym(a.shape,p,(b[0],b[1])); return a.astype(np.float32),G(cv2.dilate(m,np.ones((9,9),np.uint8)),1.),b
def sit(name='sit',arms=True,rim=3):
    s=Set(name); s.node('seat',(1130,1700))
    def base(d):
        o=[(960,1600),(860,1660),(760,1760),(720,1850),(900,1868),(1130,1880),(1400,1868),(1560,1850),(1500,1760),(1400,1660),(1300,1600)]; d.shape(o,'ochre2'); d.line(o[:4],8); d.line(o[7:],8)
    draw(s,'under',(680,1570,1600,1910),base,(1130,1700),'seat',.5,(1130,1650,.05,1130,1880,.2))
    TL=[(1080,1640),(960,1622),(820,1630),(690,1676),(604,1742),(580,1806),(622,1850),(740,1858),(900,1846),(1040,1812),(1130,1750)]; TR=[(1180,1640),(1300,1622),(1440,1630),(1570,1676),(1656,1742),(1682,1806),(1640,1850),(1520,1858),(1360,1846),(1220,1812),(1130,1750)]
    def thL(d): d.shape(TL,'blue2',rim=rim); d.line(TL[:10],9.5); d.hatch([(600,1790),(640,1846),(760,1852),(900,1842)],40,13,-66,seed=31); d.line([(760,1660),(690,1720),(664,1790)],6,.6,.1); d.line([(1000,1660),(900,1690),(830,1740)],6,.5,.1)
    def thR(d): d.shape(TR,'ochre2',rim=rim); d.line(TR[:10],9.5); d.hatch([(1676,1790),(1630,1846),(1510,1852),(1370,1842)],44,12,66,seed=32); d.line([(1500,1660),(1570,1720),(1596,1790)],6,.6,.1); d.hatch([(1664,1750),(1590,1690),(1480,1645)],30,15,-70,seed=33)
    draw(s,'legL',(540,1590,1170,1890),thL,(1080,1720),'seat',1,(1100,1700,.05,600,1800,.24)); draw(s,'legR',(1090,1590,1720,1890),thR,(1180,1720),'seat',1.1,(1180,1700,.05,1660,1800,.24))
    SL=[(640,1782),(760,1800),(920,1826),(1080,1850),(1200,1862),(1290,1866),(1300,1926),(1190,1934),(1040,1926),(860,1902),(720,1882),(620,1850),(596,1812)]; SR=[(1620,1782),(1500,1800),(1340,1826),(1180,1850),(1060,1866),(960,1874),(956,1934),(1060,1942),(1210,1932),(1390,1904),(1540,1882),(1640,1850),(1664,1812)]
    def shL(d): d.shape(SL,'blue2',rim=3); d.line(SL[:6],9); d.line(SL[6:]+[SL[0]],9.5); d.hatch([(1280,1924),(1100,1922),(900,1900),(740,1878)],34,13,68,seed=34)
    def shR(d): d.shape(SR,'ochre',rim=3); d.line(SR[:6],9.5); d.line(SR[6:]+[SR[0]],9.5); d.hatch([(960,1934),(1080,1940),(1230,1926),(1400,1898),(1560,1872)],36,12,-68,seed=35); d.hatch([(1640,1800),(1560,1800),(1470,1812)],24,15,64,al=.4,seed=36)
    draw(s,'shinL',(560,1750,1340,1970),shL,(640,1820),'seat',3,(700,1800,.16,1300,1890,.32)); draw(s,'shinR',(920,1750,1700,1970),shR,(1620,1820),'seat',5,(1560,1800,.16,960,1890,.32))
    a,m,b=shoe(); ln=lined(a,m,1); 
    def warp(im,M,sz): return cv2.warpAffine(im,M[:2],sz,flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE if im.ndim==3 else cv2.BORDER_CONSTANT)
    for n,fl,ax,ay,rot,z,A in(('shoeR',False,985,1905,14,5.1,(985,1900,.32,760,1920,.40)),('shoeL',True,1272,1897,-14,3.1,(1272,1897,.32,1500,1920,.40))):
        sx=1.0; W_,H_=900,700; cx,cy=(1470-b[0],3110-b[1]); r=np.radians(rot); f=-1 if fl else 1; R=np.array([[np.cos(r),-np.sin(r)],[np.sin(r),np.cos(r)]])@np.diag([f*sx,sx]); T=np.eye(3); T[:2,:2]=R; T[:2,2]=np.array([W_/2,H_/2])-R@np.array([cx,cy]); aa,mm,ll=[warp(q.astype(np.float32),T,(W_,H_)) for q in(a,m,ln)]; s.add(n,ll.clip(0,255),aa.clip(0,255),mm.clip(0,1),(ax-W_/2,ay-H_/2),(ax,ay),'shinR' if n=='shoeR' else 'shinL',z,1.,A)
    def skirt(d):
        o=[(985,1545),(922,1604),(846,1676),(776,1752),(736,1846),(852,1806),(968,1744),(1056,1694),(1120,1672),(1186,1692),(1284,1744),(1400,1812),(1530,1856),(1490,1756),(1408,1664),(1330,1598),(1272,1545),(1130,1572)]
        X=np.arange(d.w)[None]+d.x; Y=np.arange(d.h)[:,None]+d.y; sm=1010-(Y-1550)*.55; left=np.clip((sm-X)/2,0,1).astype(np.float32); d.shape(o,'blue',clip=left); d.shape(o,'ochre',clip=1-left); d.line(o[:5],9.5); d.line(o[4:13],10); d.line(o[12:17],9.5); d.line([(x,y-15) for x,y in o[5:12]],4.5,.6); d.line([(1010,1560),(950,1662),(880,1786)],7,.8); d.line([(985,1547),(1130,1573),(1272,1547)],7)
        belt=[(966,1600),(1050,1640),(1140,1650),(1240,1620),(1316,1566)]; b2=[(x-2,y+27) for x,y in belt]; q=np.vstack([spl(belt),spl(b2)[::-1]]); d.shape(q,'gold',rim=1,off=(0,0),raw=True,shade=.1); d.line(belt,7.5); d.line(b2,7.5)
        for x,y in((1040,1596),(1064,1690)): d.knob(x,y,12)
        d.hatch([(1290,1560),(1390,1660),(1470,1760),(1514,1840)],56,12,116,seed=41); d.hatch([(1240,1640),(1320,1700),(1400,1780)],38,15,112,seed=42,al=.5); d.hatch([(840,1690),(780,1770),(752,1826)],26,14,-60,seed=43,al=.5)
        for f in([(1200,1660),(1300,1700),(1420,1790)],[(930,1640),(860,1720),(800,1800)]): d.line(f,6,.6,.1)
    draw(s,'skirt',(700,1500,1570,1890),skirt,(1130,1600),'seat',4,(1130,1700,.0,1130,1560,.12))
    s.kitpart('torso','seat',7,(1130,1610,.10,1130,1000,.44),pivot=(1112,1600),edge=.75)
    if arms: s.kitpart('armR','torso',8,(1505,1437,.12,1398,1120,.36)); s.kitpart('foreR','armR',9.2,(1612,1540,.0,1700,1800,.16)); s.kitpart('handR','foreR',9.4,(1612,1540,.0,1650,1640,.03)); s.kitpart('tasB','foreR',9.1,(1750,1930,.16,1750,2300,.28),edge=.9)
    if arms: s.kitpart('armL','torso',9,(727,1482,.12,888,1100,.36),edge=.85); s.kitpart('foreL','armL',9.6,(905,1880,.0,640,1600,.14),edge=.55); s.kitpart('tasA','foreL',9.5,(572,1925,.16,560,2300,.28),edge=.9)
    s.node('neck',(1150,1015),'torso'); s.kitpart('head','neck',12,(1150,1060,.44,1150,620,.60),pivot=(1150,1015)); s.faces(12); headgear(s)
    s.kitpart('earL','neck',11,(1024,668,.58,970,600,.64)); s.kitpart('tasL','earL',14,(957,600,.64,870,860,.74),edge=.9); s.kitpart('earR','neck',11,(1255,782,.58,1340,700,.64)); s.kitpart('tasR','earR',14,(1370,692,.64,1500,980,.74),edge=.9)
    for n,pv,z,src in(('tasC',(746,1840),4.2,'tasC'),('tasD',(1522,1850),4.2,'tasD')):
        rgb,al,o,k=kit(src); q=(KO[src][0]+KIT[src]['pivot'][0],KO[src][1]+KIT[src]['pivot'][1]); s.add(n,lined(rgb,al,1,cord_ink(src)),rgb,al,(o[0]+pv[0]-q[0],o[1]+pv[1]-q[1]),pv,'skirt',z,1.,(pv[0],pv[1],.24,pv[0],pv[1]+330,.36))
    if arms: s.save((1130,1850),1250)
    return s
def mud():
    src='assets/cut/fool/marotte_short/'; O=OUT+'marotte/'; os.makedirs(O,exist_ok=True)
    for f in os.listdir(src):
        if f.endswith('.json') or f.split('_')[0] in('eyes','brows','mouth'): shutil.copy(src+f,O+f); continue
        a=np.asarray(Image.open(src+f).convert('RGBA')).astype(np.float32); h,w=a.shape[:2]; k=3 if f=='head.png' else 1; hh,ww=h//k+2,w//k+2; sd=hash_(f); n=.6*nz(hh,ww,30,sd)+.4*nz(hh,ww,9,sd+1)+.22*nz(hh,ww,3,sd+2); y=np.linspace(0,1,hh)[:,None]; bias={'stick.png':-.62+1.7*y**1.3,'head.png':-1.0+.55*(y>.75),'crest.png':-.35+0*y,'coil.png':-1.5+0*y,'thread.png':-1.4+0*y}.get(f,-.55+0*y); m=cv2.resize(np.clip((n+bias)/.35,0,1),(w,h))[...,None]*.80; ln=a[...,:3].mean(-1,keepdims=True)/255; br=np.array([116,90,62.])*(.45+.75*ln); rgb=a[...,:3]*(1-m)+br*m; e=np.clip(1-np.abs(cv2.resize(n+bias,(w,h))-.12)/.10,0,1)[...,None]*.35; rgb*=1-e*np.array([.5,.6,.7]); Image.fromarray(np.dstack([rgb,a[...,3:]]).clip(0,255).astype(np.uint8)).save(O+f,compress_level=2)
def others():
    """the ones at the edge: heads and limbs cut again without their paper rims, eyes put in"""
    C='assets/cut/cast/'; O=OUT+'others/'; os.makedirs(O,exist_ok=True)
    def cut(a,thr=46,grow=26,er=1):
        a=a.astype(np.float32); al=a[...,3]/255; lab=cv2.cvtColor(np.pad(a[...,:3],((6,6),(6,6),(0,0)),'edge').astype(np.uint8),cv2.COLOR_RGB2LAB).astype(np.float32)[...,:]; al=np.pad(al,6); cr=np.sqrt((((lab-np.array([232,128,146.]))*[.8,1.4,.9])**2).sum(-1))<thr; o=(al<.5); k=np.ones((3,3),np.uint8)
        for _ in range(grow): o=o|((cv2.dilate(o.astype(np.uint8),k)>0)&cr)
        m=(~o).astype(np.uint8); nn,lb,st,_=cv2.connectedComponentsWithStats(m); m=(lb==1+np.argmax(st[1:,4])).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))); m=G(m.astype(np.float32),1.6); m=np.clip((m-.45)/.4,0,1); return np.dstack([a[...,:3],m[6:-6,6:-6]*255]).clip(0,255).astype(np.uint8)
    rd=lambda f:np.asarray(Image.open(C+f).convert('RGBA')); sv=lambda n,a:Image.fromarray(a).save(O+n+'.png')
    for k,f in dict(front='',shock='_shock',blink='_blink').items(): sv('rabbit_'+k,cut(rd(f'rabbit/head_front{f}.png')))
    for d in('cat','cock'):
        r=json.load(open(C+d+'/rig.json'))['parts']; h=cut(rd(d+'/head.png')); x,y=[r['eye']['at'][i]-r['eye']['pivot'][i] for i in(0,1)]
        for k,f in dict(calm='',shock='_shock',blink='_blink').items(): im=Image.fromarray(h).copy(); e=Image.open(f'{C}{d}/eye{f}.png').convert('RGBA'); l=Image.new('RGBA',im.size); l.paste(e,(round(x),round(y))); sv(f'{d}_{k}',np.asarray(Image.alpha_composite(im,l)))
    for k in('left','shock','blink'): sv('angel_'+k,cut(rd(f'ethiopian_green/head_{k}.png'),60,34))
    sv('paw',cut(rd('cat/armR.png'))); sv('claw',cut(rd('cock/legR.png'),40)); sv('wing',cut(rd('ethiopian_green/tipR.png'),40,10))
    h=np.zeros((120,72,4),np.float32); Y,X=np.mgrid[0:120,0:72]; r=np.hypot((X-36)/np.interp(Y,[0,20,60,85,112,120],[1,5,17,25,14,1]),0); d=np.hypot(X-36,(Y-82)*1.0); m=np.clip((1-r)*6,0,1); e=np.clip((1-r)*2.6,0,1); h[...,:3]=np.array([176,203,214])*e[...,None]+np.array([62,70,84])*(1-e[...,None]); gl=np.exp(-(((X-28)/5.)**2+((Y-84)/11.)**2)); h[...,:3]+=gl[...,None]*70; h[...,3]=m*235; sv('tear',h.clip(0,255).astype(np.uint8))
def crown():
    a=np.asarray(Image.open(M+'crown.png').convert('RGBA')).astype(np.float32); al=a[...,3]/255; rgb=a[...,:3]; q=inkmap(rgb,al,.62); q=np.maximum(q,contour_ink(al,1,5,5)*.85); h,w=al.shape; Image.fromarray(np.dstack([((PAPER*(1+(skin[:h,:w,None]-1)*.55))*(1-q[...,None])+INK*q[...,None]).clip(0,255),al*255]).astype(np.uint8)).save(OUT+'crown_line.png')
if __name__=='__main__':
    w=sys.argv[1:] or ['back','sit','crown','crest','mud','others']
    for f in w: globals()[f](); print('done',f)
