"""s18: where everything on the finished page lives. Page units: (0,0) = centre of the picture frame, page centre at (0,80). No GPU here.
 s17's own units: page = H + F*w, with w = s17 stage units (hole centre at 0,0)."""
import math
HX,HY=370.,772.; F=1.                                   # the hole / the seam on the page (its lowest corner is s19's last pinhole, 385,979), and how big s17's world is on it
SEED=7; WIDTH=520.; CLIP=(-1558.,-988.,1558.,1136.); INNER=(-990.,-570.,990.,570.)
def by(x): return 1022-20*math.sin((x+500)/330.)+.000045*x*x      # s19's branch (scenes/s19/margin.py): the first stretch of the vine runs along it
def path():
    """the way round the margins: along the branch to the left, then clockwise, and back to the seam from the right"""
    X,Y0,Y1=1274,-778,852; c=200
    return [(462,1000),(405,by(405)),(320,by(320)),(180,by(180)),(0,by(0)),(-200,by(-200)),(-400,by(-400)),(-600,by(-600)),(-760,by(-760)),(-880,1050),(-985,960),(-X+c,Y1+10),(-X+c*.3,Y1-c*.3),(-X,Y1-c),(-X,0),(-X,Y0+c),(-X+c*.3,Y0+c*.3),(-X+c,Y0),(0,Y0),(X-c,Y0),(X-c*.3,Y0+c*.3),(X,Y0+c),(X,0),(X,Y1-c),(X-c*.3,Y1-c*.3),(X-c,Y1+10),(985,960),(870,1050),(720,by(720)),(600,by(600)),(505,by(505))]
HERO=[(-830.,752.,-330.,992.),(-330.,690.,-60.,992.),(-60.,560.,560.,992.)]
ROOMS=[(-1520,455,-1060,730),(-1470,-910,-1110,-668),(-90,-930,210,-650),(1210,700,1530,1100),(1080,-440,1520,-150)]        # clear skin for the big set pieces; everybody else sits in a scroll
def build(): return dict(clip=CLIP,avoid=tuple([INNER]+HERO+list(ROOMS)),fill=True,rooms=1)
def border(S=None):
    """the planned vine, minus the stalks that would run across somebody's room"""
    import numpy as np
    from kit.page import plan
    V=plan(S,path(),seed=SEED,width=WIDTH,style='acanthus',**build())
    if getattr(V,'s18',0): return V
    B=HERO+list(ROOMS); ins=lambda p:np.max([((p[:,0]>b[0])&(p[:,0]<b[2])&(p[:,1]>b[1])&(p[:,1]<b[3])).mean() for b in B]); keep=[]; drop=[]
    for r in V.rib:
        if r['w'].max()<15*.40 and r['tex']!='ink' and ins(r['p'])>.12: drop.append(r['p'][-1])
        else: keep.append(r)
    V.rib=keep
    if drop:
        d=np.array(drop); m=np.ones(len(V.ip),bool)
        for i in range(len(V.ip)): m[i]=not (V.il[i]<2 and np.hypot(*(d-V.ip[i]).T).min()<9)
        for k in('arr','ig','ip','il'): setattr(V,k,getattr(V,k)[m])
    # the first and the last stretch: bend the planned stem on to the branch, with everything that hangs on it
    st=V.stem; L=len(st); half=(st[:,1]>860)&(st[:,0]>-960)&(st[:,0]<700); xs=st[half]; o=np.argsort(xs[:,0]); X_,Y_=xs[o,0],xs[o,1]
    def dy(x): x=np.asarray(x,float); w=np.clip((x+960)/170.,0,1)*np.clip((700-x)/130.,0,1); w=w*w*(3-2*w); return w*(np.vectorize(by)(x)-np.interp(x,X_,Y_))
    def bend(p): p=np.array(p,float); m=(p[:,1]>860)&(p[:,0]>-960)&(p[:,0]<700); p[m,1]+=dy(p[m,0]) if m.any() else 0; return p
    V.stem=bend(st)
    for r in V.rib: r['p']=bend(r['p']).astype(r['p'].dtype)
    a=V.arr.copy(); q=bend(a[:,:2]); a[:,:2]=q; V.arr=a; ip=np.array(V.ip,float); q=bend(ip); top=np.where(q[:,0]<-330,746,np.where(q[:,0]<-60,686,560)); bad=(q[:,0]>-835)&(q[:,0]<562)&(q[:,1]>top)&(q[:,1]<np.vectorize(by)(q[:,0])+2); V.ip=q.astype(V.ip.dtype) if hasattr(V.ip,'dtype') else q
    for k in('arr','ig','ip','il'): setattr(V,k,getattr(V,k)[~bad])
    for q in V.perches:
        if q['y']>860 and -960<q['x']<700: q['y']+=float(dy(q['x']))
    # the pen squiggles that look like figures and letters become plain hairlines and small tendrils; none of them stacks into a column
    from kit.page import _P
    I=_P(S)['items'] if S is not None else __import__('json').load(open('assets/cut/page/atlas.json'))['items']; own={tuple(v['box']):n for n,v in I.items() if v['kind']=='squig'}; hair=[I[n] for n in('squig9','squig16','squig36','squig13','squig15','squig10')]; a=V.arr.copy(); keep=np.ones(len(a),bool)
    for i in range(len(a)):
        n=own.get(tuple(int(round(v)) for v in a[i,6:10]))
        if n is None: continue
        if (i*7)%10<4: keep[i]=False; continue
        h=hair[(i*5)%6]; k=min(1.25,max(a[i,8:10])/max(h['box'][2:])); c=np.array(V.ip[i],float); t=1.1*math.sin(c[0]*.011+c[1]*.017)+(.5 if i%2 else -.4); u=np.array([math.cos(t),math.sin(t)])*np.hypot(a[i,2],a[i,3])*k; v=np.array([-u[1],u[0]]); a[i,2:4]=u; a[i,4:6]=v; a[i,6:10]=h['box']; a[i,:2]=c-u*h['base'][0]-v*h['base'][1]; a[i,10]=.62
    V.arr=a
    for k in('arr','ig','ip','il'): setattr(V,k,getattr(V,k)[keep])
    V.s18=1; return V
