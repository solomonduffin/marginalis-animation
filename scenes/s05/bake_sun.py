"""s05: the engraved sun. Face and bands: Robert Fludd, Utriusque cosmi historia (fludd_sun_face), re-inked at three times its size so that every stipple is sharp, on gold leaf (gold_worn_luke), in a gold ring tooled like the halo of s07.
python bake_sun.py [look.jpg]   ->  sun2_asleep sun2_awake sun2_happy sun2_ring sun2_rays sun2_disc . 2 px = 1 unit, ring radius 330 units"""
import sys,os; sys.path.insert(0,'scenes/s07'); _a=sys.argv; sys.argv=_a[:1]
from bake_top import goldtex
sys.argv=_a
import numpy as np,cv2; cv2.setNumThreads(4)
C='assets/cut/s05/'; K=2.; FX,FY=957.,1307.; FS=1.42       # centre of the face in the scan; units per scan pixel
ss=lambda a,b,x:(lambda u:u*u*(3-2*u))(np.clip((x-a)/(b-a),0,1)); bl=lambda a,s:cv2.GaussianBlur(a,(0,0),s)
def wr(n,rgb,m): cv2.imwrite(C+n+'.png',np.dstack([np.clip(rgb[...,::-1],0,1)*255,np.clip(m,0,1)*255]).round().astype(np.uint8)); print(n,rgb.shape)
def grid(n): y,x=np.mgrid[0:n,0:n].astype(np.float32); return x-n/2,y-n/2
def ink_of(n):
    """the engraving as clean black strokes 0..1 on an n x n sheet"""
    a=cv2.imread('research/raw/cosmos/fludd_sun_face.jpg').astype(np.float32).mean(-1)/255; k=K*FS; M=np.array([[1/k,0,FX-n/2/k],[0,1/k,FY-n/2/k]],np.float32)
    q=cv2.warpAffine(a,M,(n,n),flags=cv2.INTER_CUBIC|cv2.WARP_INVERSE_MAP); q=bl(q,1.5); lo=bl(q,34); hi=cv2.dilate(bl(q,3),np.ones((25,25))); hi=bl(hi,12); d=(hi-q)/np.maximum(hi,.3); return ss(.185,.285,d),bl(d,7)
def stroke(z,pts,w,al=1.):
    """a graver's line: thin, thick, thin; points in scan pixels"""
    n=z.shape[0]; s=4; P=np.array(pts,float); t=np.linspace(0,1,120)[:,None]; q=(1-t)**2*P[0]+2*t*(1-t)*P[1]+t*t*P[2]; L=np.zeros((n*2,n*2),np.uint8)
    for i,(x,y) in enumerate(q):
        w_=w*2.5; cv2.circle(L,(int(((x-FX)*K*FS+n/2)*2*8),int(((y-FY)*K*FS+n/2)*2*8)),max(8,int(8*w_*2*(.25+.75*np.sin(np.pi*i/119)))),255,-1,cv2.LINE_AA,3)
    return np.maximum(z,cv2.resize(L,(n,n),interpolation=cv2.INTER_AREA)/255.*al)
def patch(ink,sh,cx,cy,rx,ry,sx,sy):
    """lay a clean piece of skin from (sx,sy) over (cx,cy)"""
    n=ink.shape[0]; X,Y=grid(n); k=K*FS; e=((X/k+FX-cx)/rx)**2+((Y/k+FY-cy)/ry)**2; m=ss(1.25,.7,e); M=np.array([[1,0,(cx-sx)*k],[0,1,(cy-sy)*k]],np.float32); f=lambda a:a*(1-m)+cv2.warpAffine(a,M,(n,n))*m; return f(ink),f(sh)
def faces():
    n=1120; X,Y=grid(n); R=np.hypot(X,Y)/K; T=np.arctan2(Y,X); ink0,sh0=ink_of(n); g=goldtex(n,n,5); g=g/np.array((.86,.635,.235),np.float32); m=ss(268,266,R)
    E=((900,1287),(1006,1285))
    def dress(ink,sh,name):
        e=(X/(K*FS*131))**2+(Y/(K*FS*157))**2; inn=ss(1.03,.97,e)[...,None]; tone=np.clip(sh*2.1,0,1)[...,None]
        skin=np.array((1.,.83,.40))*(1-tone)+np.array((.93,.52,.13))*tone; band=np.array((.96,.70,.22))*(1-tone*.8)+np.array((.84,.36,.08))*tone*.8; c=(skin*inn+band*(1-inn))*(.62+.38*g)
        for cx in (878,1030): c=c*(1-.42*np.exp(-(((X/(K*FS)+FX-cx)/20)**2+((Y/(K*FS)+FY-1338)/16)**2))[...,None])+np.array((.93,.34,.13))*.42*np.exp(-(((X/(K*FS)+FX-cx)/20)**2+((Y/(K*FS)+FY-1338)/16)**2))[...,None]
        i=(ink*.92)[...,None]; c=c*(1-i)+np.array((.42,.13,.035))*i; wr(name,c,m)
    dress(ink0,sh0,'sun2_awake')
    a,s=ink0.copy(),sh0.copy()          # asleep: the lids come down
    for (x,y) in E:
        a,s=patch(a,s,x,y+1,40,19,957,1232); s=np.maximum(s,.16*np.exp(-(((X/(K*FS)+FX-x)/30)**2+((Y/(K*FS)+FY-y+2)/11)**2)))
        a=stroke(a,((x-31,y+1),(x,y+21),(x+31,y+0)),1.9); a=stroke(a,((x-28,y-9),(x,y-17),(x+28,y-10)),.8,.8)
        for k in (-.8,-.5,-.2,.15,.45,.75): b=(k+1)/2; yy=y+1+40*b*(1-b); a=stroke(a,((x+31*k,yy),(x+34*k,yy+4),(x+39*k,yy+7)),.85)
    dress(a,s,'sun2_asleep')
    a,s=ink0.copy(),sh0.copy()          # glad: corners up, cheeks up
    a,s=patch(a,s,957,1385,40,17,957,1232); a=stroke(a,((914,1374),(957,1420),(1000,1373)),2.3); a=stroke(a,((909,1378),(912,1371),(920,1370)),1.4); a=stroke(a,((994,1369),(1003,1370),(1005,1377)),1.4); a=stroke(a,((938,1412),(957,1421),(976,1412)),1.2,.9)
    for k in np.linspace(-.72,.72,13): xx=957+43*k; yy=1374+23*(1-k*k)+5; a=stroke(a,((xx,yy),(xx+k*2,yy+3),(xx+k*3,yy+6-3*abs(k))),.6,.8)
    for d,x in ((-1,893),(1,1021)): a=stroke(a,((x-15,1318-d*2),(x,1327),(x+15,1318+d*2)),.9,.85)
    dress(a,s,'sun2_happy')
def dots(n,r0,k,s): z=np.zeros((n,n),np.float32); [cv2.circle(z,(int((n/2+K*r0*np.cos(a))*16),int((n/2+K*r0*np.sin(a))*16)),int(K*s*16),1.,-1,cv2.LINE_AA,4) for a in np.arange(k)*2*np.pi/k]; return z
def ringart(X,Y,n,L):
    """gold bands, a red one between them, punched dots: s07's halo"""
    R=np.hypot(X,Y)/K; T=np.arctan2(Y,X); br=.92+.17*np.cos(T*2-1.1)+.08*np.cos(T*5+.4); L=L*br[...,None]; rd=ss(11.4,10.2,np.abs(R-297))[...,None]; L=L*(1-rd)+np.array((.60,.075,.045))*(.86+.28*(L[...,:1]))*rd
    db=bl(dots(n,297,56,4.0)+dots(n,275.5,96,2.3)+dots(n,319,96,2.6),.8); L=L*(1-.55*np.roll(db,3,0)[...,None])*(1-db[...,None]*.75)+db[...,None]*np.array((1.,.84,.42))*.95
    for r0,w in ((266.5,1.6),(285.2,1.1),(308.8,1.1),(329,1.7)): L=L*(1-.86*np.exp(-((R-r0)/w)**2))[...,None]
    return L
def ring():
    n=1332; X,Y=grid(n); R=np.hypot(X,Y)/K; L=ringart(X,Y,n,goldtex(n,n,12)*1.12); wr('sun2_ring',L,ss(330.6,329.6,R)*ss(262.6,263.6,R))
def rays():
    """after Fludd: straight and wavy by turns, with the graver's lines on the shadow side"""
    n=2080; X,Y=grid(n); R=np.hypot(X,Y)/K; T=np.arctan2(Y,X); N=16; g=goldtex(n,n,21); st=2*np.pi/N; o=np.zeros((n,n,3),np.float32); A=np.zeros((n,n),np.float32)
    for i in range(N):
        wavy=i%2; L=(496 if not wavy else 452); wob=(0 if not wavy else 1)*.052*np.sin((R-330)/21.)*ss(325,360,R); d=np.mod(T-i*st-wob+np.pi,2*np.pi)-np.pi; u=np.clip((R-318)/(L-318),0,1); w=(.128 if not wavy else .115)*(1-u)**(1. if not wavy else .8)*R; e=w-np.abs(d)*R; m=ss(-.5,.5,e)*(R>300)*(R<L)
        base=g*1.22 if not wavy else np.array((.86,.25,.07))*(.80+.32*(g/np.array((.86,.635,.235))))
        side=d*R; sha=ss(0,.5,side/np.maximum(w,1)); hat=ss(.28,.42,np.abs(np.mod(R/5.2+side*.06,1)-.5))*ss(.15,.3,side/np.maximum(w,1)); c=base*(1-.24*sha)[...,None]; c=c*(1-.55*hat[...,None]*np.ones(3)); 
        mid=np.exp(-(side/1.1)**2)*(u<.93); c=c*(1-.55*mid)[...,None]; ed=ss(2.7,1.4,e); c=c*(1-ed)[...,None]+np.array((.26,.08,.03))*ed[...,None]; o=o*(1-m)[...,None]+c*m[...,None]; A=np.maximum(A,m)
    wr('sun2_rays',o,A)
def disc():
    """his halo: the same ring, the face gone. A dark red ground so that face, cap and crown stand clear"""
    global K; K=4.; n=2200; X,Y=grid(n); R=np.hypot(X,Y)/K; T=np.arctan2(Y,X); g=goldtex(n,n,33); q=g/np.array((.86,.635,.235)); u=np.clip(R/262,0,1)[...,None]; c=(np.array((.66,.15,.055))*(1-u**2)+np.array((.47,.055,.045))*u**2)*(.70+.30*q)
    N=64; p=np.abs(np.mod(T/(2*np.pi)*N,1)-.5)*2; w=ss(.0,1.,R/262); long=(np.round(T/(2*np.pi)*N-.5).astype(int)%2==0); r1=np.where(long,250,205); ln=ss(1.15,.55,(1-p)*np.pi*R/N)*ss(74,96,R)*ss(r1+1,r1-1,R); lg=1; tip=dots(n,252,32,2.6)+dots(n,78,32,1.7); ln=np.clip(ln+np.roll(tip,0)*1.,0,1)[...,None]; c=c*(1-ln)+g*1.15*ln
    wr('sun2_disc',c,ss(268,266,R)); K=2.          # four pixels a unit: the camera comes close
if __name__=='__main__':
    P=[a for a in sys.argv[1:] if a in globals()]; [globals()[a]() for a in (P or ('faces','ring','rays','disc'))]
    if len(sys.argv)>1 and sys.argv[-1].endswith('.jpg'):
        o=np.full((1060*2,1060*2,3),(140,72,34),np.uint8).astype(np.float32); S=lambda f:cv2.imread(C+f+'.png',-1).astype(np.float32)
        for i,f in enumerate(('sun2_asleep','sun2_awake','sun2_happy','sun2_disc')):
            for q in ('sun2_rays',f,'sun2_ring'): a=S(q); a=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA) if q=='sun2_disc' else a; n=a.shape[0]//2*2; a=a[:n,:n]; x=(i%2)*1060+530-n//4; y=(i//2)*1060+530-n//4; a=cv2.resize(a,(n//2,n//2),interpolation=cv2.INTER_AREA); al=a[...,3:]/255; v=o[y:y+n//2,x:x+n//2]; v[:]=v*(1-al)+a[...,:3]*al
        cv2.imwrite(sys.argv[1],o)
