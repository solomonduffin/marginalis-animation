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
ROOMS=[(-90,-930,210,-650)]        # clear skin for the gold sun; everybody else sits in a curl
def build(): return dict(clip=CLIP,avoid=tuple([INNER]+HERO+list(ROOMS)),fill=True,rooms=1)
# one family of leaves: blue with a red or rose curl, gold, vermilion and rose flowers, blue and green berries. Out: everything with a straight scissor edge or grey smears of its old page
OUT=('crown','greenred','greentip','pinkleaf','pinktop','pinkswirl','goldpink','darkflower','trumpet','redbud','goldleafB','bluelong','berryL')
def _plan(S):
    """kit/page.py's own planner with the short list of leaves; kept on disk"""
    import json,pickle,os,hashlib
    from kit.page import Vine,_P
    P=_P(S) if S is not None else dict(items=json.load(open('assets/cut/page/atlas.json'))['items'],vines={})
    if 's18r2' in P['vines']: return P['vines']['s18r2']
    B=dict(build(),dense=.55,leafs=.92); h=hashlib.md5(repr((path(),SEED,WIDTH,sorted(B.items()),OUT)).encode()).hexdigest()[:12]; f=f'assets/cut/s18/vine_{h}.pkl'
    if os.path.exists(f): V=Vine.__new__(Vine); V.__dict__.update(pickle.load(open(f,'rb')))
    else:
        Q=dict(P); Q['items']={n:v for n,v in P['items'].items() if n not in OUT}; Q.pop('mask',None); V=Vine(S,path(),WIDTH,SEED,'acanthus',_P0=Q,**B); t=f+f'.{os.getpid()}'; pickle.dump({a:b for a,b in V.__dict__.items() if a not in('S','P')},open(t,'wb')); os.replace(t,f)
    V.S=S; V.P=P; P['vines']['s18r2']=V; return V
def curls(V):
    """the big curls: middle x, y, foot y, half width, half height"""
    return [((q[:,0].min()+q[:,0].max())/2,(q[:,1].min()+q[:,1].max())/2,q[:,1].max(),np_ptp(q[:,0])/2,np_ptp(q[:,1])/2) for r in V.rib if r['l']==0 and r['tex']!='ink' and r['w'].max()>8 for q in [r['p']]]
def P_items(S):
    from kit.page import _P
    return _P(S)['items'] if S is not None else __import__('json').load(open('assets/cut/page/atlas.json'))['items']
def np_ptp(a): return float(a.max()-a.min())
def border(S=None):
    """the planned vine, minus the stalks that would run across somebody's room"""
    import numpy as np
    from kit.page import plan
    V=_plan(S)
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
    # no pen squiggles at all; gold only where it belongs to a stem, with air round it, never in a row along the edge
    I=P_items(S); own={tuple(v['box']):v['kind'] for v in I.values()}; R=np.vstack([r['p'] for r in V.rib if r['tex']!='ink']); keep=np.ones(len(V.arr),bool); got=[]
    for i in range(len(V.arr)):
        kd=own.get(tuple(int(round(v)) for v in V.arr[i,6:10])); q=np.array(V.ip[i],float)
        if kd=='squig': keep[i]=False
        elif kd=='dot':
            d=np.hypot(*(R-q).T).min(); keep[i]=22<d<125 and abs(q[0])<1500 and -960<q[1]<1105 and all(math.hypot(q[0]-a,q[1]-b)>92 for a,b in got)
            if keep[i]: got.append(tuple(q))
    gone=[tuple(V.ip[i]) for i in range(len(keep)) if not keep[i]]; G_=np.array(gone) if gone else np.zeros((1,2))-9999
    for k in('arr','ig','ip','il'): setattr(V,k,getattr(V,k)[keep])
    V.rib=[r for r in V.rib if r['tex']!='ink' or (np.array(got).size and np.hypot(*(np.array(got)-r['p'][0]).T).min()<26)]          # the hair stalks go with their gold
    V.s18=1; return V
