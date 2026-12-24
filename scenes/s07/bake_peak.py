"""THE LETTING GO: the emperor's hand opens finger by finger, in the pen and at the size of his fist (bake_r1.fist, recoloured as in bake_r2.hands). Same wrist, same grip point.
Pictures king2/let_{fist,a,b,c,d}.png: canvas of the fist (589 x 521, 2 px each) with PT more above, PR more at the right, PB more below. Also eyes_onegold.png: one eye gold, one still his own.
bake_peak.py [hands] [eyes]"""
import sys,os; sys.path[:0]=['scenes/s07',os.getcwd()]; from bake_r2 import *
PT,PR,PB=230,200,40; F=2
SK=np.array([.885,.725,.565],np.float32)
def finger(K,ang,ln,r,bend):
    """an outstretched finger, seen from its back: centre line from the knuckle K, bent by `bend` degrees over its length"""
    n=40; t=np.linspace(0,1.09,n); a=np.radians(ang+bend*np.clip(t-.25,0,1)); st=ln*(t[1]-t[0]); x=K[0]+np.concatenate([[0],np.cumsum(np.cos(a[:-1])*st)]); y=K[1]+np.concatenate([[0],np.cumsum(np.sin(a[:-1])*st)])
    def pt(u,v): i=np.clip(u/1.09,0,1)*(n-1); X=np.interp(i,range(n),x); Y=np.interp(i,range(n),y); A=np.interp(i,range(n),a); return (float(X-math.sin(A)*v*r),float(Y+math.cos(A)*v*r))
    W=[(-.0,1.04),(.14,1.03),(.30,.97),(.44,.93),(.54,1.03),(.66,.94),(.80,.91),(.92,.80),(1.01,.52)]; L=[pt(u,-w) for u,w in W]+[pt(1.075,0)]+[pt(u,w) for u,w in W[::-1]]; return L,pt
def draw(pose):
    w,h=(589+PR)*F,(521+PT+PB)*F; c=SK*np.ones((h,w,3),np.float32); al=np.zeros((h,w),np.float32); q=lambda L:[(x*F,(y+PT)*F) for x,y in L]; gr=grain(h,w,2.2,2); th=15.
    def shape(L): return fill(h,w,q(L))
    def ink(Ls,s,k=.8): z=np.zeros((h,w),np.float32); [pen(z,q(L),b,s+i) for i,(L,b) in enumerate(Ls)]; over(c,PEN,blur(z,.7)*k)
    def lay(L,seed,pink=None,shade=None,openend=None):
        nonlocal c,al
        m=shape(L); f=SK*np.ones((h,w,3),np.float32)
        if shade is not None: over(f,np.array([.70,.47,.35],np.float32),blur(shape(shade),7*F)*.62)
        if pink is not None: over(f,np.array([.90,.50,.40],np.float32),blur(shape(pink),8*F)*.55)
        rf=1.
        if openend is not None: ox,oy,rr=openend; yy,xx=np.mgrid[:h,:w].astype(np.float32); rf=ss(rr*1.0,rr*1.45,np.hypot(xx/F-ox,yy/F-PT-oy))       # the finger grows out of the hand: no line across its root
        sh=np.roll(np.roll(m,5*F,0),-3*F,1)*(1-m)*al*rf; over(c,np.array([.50,.30,.22],np.float32),blur(sh,1.5)*.55); c=c*(1-m[...,None])+f*m[...,None]; al=np.maximum(al,m); z=np.zeros((h,w),np.float32); pen(z,q(L),21. if openend is not None else th,seed,True); z*=ss(0,2,blur(al,1))
        z*=rf
        over(c,PEN,blur(z,.8)); return m
    P=pose; lay(P['palm'],1,shade=[(120,380),(200,350),(300,400),(200,440),(90,480)])
    for i,(K,ang,ln,r,bd) in enumerate(P['out']):                       # stretched fingers, the lowest first
        L,pt=finger(K,ang,ln,r,bd); lay(L,60+i,pink=[pt(.44,-.7),pt(.60,-.7),pt(.60,.6),pt(.44,.6)],shade=[pt(.05,.35),pt(.5,.45),pt(1.0,.3),pt(1.0,1.),pt(.5,1.1),pt(.05,1.05)],openend=(*pt(-.0,0),r*.98))
        ink([([pt(.86,-.46),pt(1.0,-.44),pt(1.035,0),pt(1.0,.40),pt(.86,.42),pt(.825,0),pt(.86,-.46)],6),([pt(.50,-.52),pt(.545,-.02),pt(.50,.46)],7),([pt(.42,-.40),pt(.45,-.02),pt(.42,.32)],5),([pt(.04,-.62),pt(-.05,-.02),pt(.04,.56)],8)],i*5+20)
    if P.get('tend'): ink([(L,6) for L in P['tend']],90,.42)
    for i in P['grip']:                                                 # fingers that still hold: exactly those of the fist
        x0,y0,x1,y1,r=((232,384,452,392,30),(212,326,494,330,34),(204,262,514,258,36),(212,196,508,184,36))[i]
        L=[(x0,y0-r*.72),(x0+60,y0-r*.98),((x0+x1)/2+20,(y0+y1)/2-r*1.02),(x1-34,y1-r*1.04),(x1-4,y1-r*.62),(x1+6,y1+r*.1),(x1-10,y1+r*.75),(x1-50,y1+r),((x0+x1)/2,(y0+y1)/2+r*.94),(x0+44,y0+r*.92),(x0+4,y0+r*.66),(x0-12,y0)]; lay(L,i+3,pink=[(x1-60,y1-r*.6),(x1-14,y1-r*.4),(x1-14,y1+r*.4),(x1-60,y1+r*.5)],shade=[(x0+20,y0+r*.4),(x1-60,y1+r*.4),(x1-60,y1+r),(x0+20,y0+r)])
        jx=(x0+x1)/2+16; ink([([(x0+14,y0-r*.44),(x0+44,y0-r*.40),(x0+50,y0+r*.06),(x0+18,y0+r*.16)],7),([(jx,y0-r*.62),(jx+8,y0-r*.2),(jx+3,y0+r*.2)],7),([(x1-46,y1-r*.55),(x1-36,y1-r*.1),(x1-44,y1+r*.35)],7)],i+20)
    lay(P['thumb'],12,pink=P['tpink'],shade=[(150,300),(220,240),(200,310),(160,325)]); ink([(L,7) for L in P['tline']]+[([(128,262),(150,322),(196,352)],9)],50)
    d=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); over(c,np.array([.84,.75,.58],np.float32),(1-ss(2,5,d))); c=np.clip(c*(1+(gr-1)*.8),0,1); return c,blur(al,.9)
def tint(c):
    """from the first fist to the skin of his face (bake_r2.hands, the same numbers)"""
    l=c.mean(-1,keepdims=True); ln=1-ss(.24,.52,l[...,0]); fl=np.clip(SKN*(l/.70)**.9*np.array([1.06,1.0,.97],np.float32),0,1); red=np.clip((c[...,0]-c[...,1]-.22)*2.4,0,1); fl=fl*(1-red[...,None]*.45)+np.array([.86,.42,.33],np.float32)*red[...,None]*.45; h,w=l.shape[:2]; nz=fbm(h,w,20,5,3)-.5
    X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)-PT*F); d=ss(.55,.8,Y/1042*.8+X/1178*.2+nz*.5); fl=fl*(1-d[...,None]*np.array([.14,.22,.24],np.float32)); hat=np.zeros((h,w),np.float32); R=np.random.RandomState(3)
    for i in range(24): x=70+i*13; t=np.linspace(0,1,8); brush(hat,np.stack([x+34*t,PT*F+880-i*4.5-70*t*R.uniform(.7,1.3)],1),6.*(1-.7*t))
    over(fl,LN,hat*.45); over(fl,LN*.85,ln*(.72+.28*ss(.3,.6,fbm(h,w,60,8,2)))); return fl
WRIST=[(210,424),(130,470),(70,486),(26,440),(8,370),(14,300),(40,262),(110,214)]
TH0=dict(thumb=[(120,252),(150,190),(214,140),(290,112),(380,104),(420,122),(424,152),(392,170),(312,176),(258,204),(222,262),(196,318),(150,330)],tpink=[(250,130),(300,120),(300,165),(250,180)],tline=[[(414,122),(384,122),(380,148),(410,152)],[(286,122),(296,144),(288,168)]])
TH1=dict(thumb=[(120,252),(140,184),(188,126),(250,84),(318,44),(356,36),(376,58),(362,88),(306,124),(256,170),(226,250),(198,318),(150,330)],tpink=[(236,104),(282,76),(300,112),(252,146)],tline=[[(362,48),(334,54),(334,80),(360,80)],[(262,86),(280,106),(278,130)]])
TH2=dict(thumb=[(120,252),(130,182),(158,118),(196,56),(232,8),(262,-6),(284,12),(280,48),(250,104),(232,170),(222,250),(198,318),(150,330)],tpink=[(178,96),(212,50),(246,72),(222,128)],tline=[[(268,2),(246,16),(250,42),(274,40)],[(188,86),(212,94),(228,112)]])
OPEN=[(176,164),(250,142),(330,138),(392,150),(432,192),(450,246),(444,306),(416,366),(362,400),(290,412)]
TEND=[[(262,214),(320,200),(372,190)],[(262,262),(330,250),(396,244)],[(262,312),(330,306),(388,304)]]
POSES=dict(
    fist=dict(palm=[(170,150),(236,116),(330,110),(420,122),(480,170),(500,240),(492,320),(452,384),(380,412),(290,416)]+WRIST,out=[],grip=(0,1,2,3),**TH0),
    a=dict(palm=[(170,150),(236,120),(330,118),(420,134),(474,180),(498,240),(492,320),(452,384),(380,412),(290,416)]+WRIST,out=[((424,186),-50,212,33,26)],grip=(0,1,2),**TH0),
    b=dict(palm=[(172,156),(240,128),(330,124),(412,140),(456,186),(480,250),(488,320),(452,384),(380,412),(290,416)]+WRIST,out=[((418,250),-20,236,35,24),((398,192),-42,216,33,16)],grip=(0,1),**TH1),
    c=dict(palm=OPEN+WRIST,out=[((384,358),24,172,29,14),((414,304),6,216,33.5,16),((418,246),-12,236,35,14),((392,190),-33,214,33,10)],grip=(),tend=TEND,**TH2),
    d=dict(palm=OPEN+WRIST,out=[((384,358),34,176,29,-10),((414,304),10,222,33.5,-8),((418,246),-14,242,35,-8),((392,190),-42,220,33,-10)],grip=(),tend=TEND,**TH2))
def hands():
    for n,p in POSES.items(): c,al=draw(p); wr(K2+f'let_{n}.png',tint(c),al)
def eyes():
    a=rgba('assets/cut/fool/motley/eyes_right.png'); b=rgba('assets/cut/fool/motley/eyes_gold.png'); w=a.shape[1]; k=ss(w*.5-3,w*.5+3,np.arange(w,dtype=np.float32))[None,:,None]; o=a*(1-k)+b*k; wr(K2+'eyes_onegold.png',o[...,:3],o[...,3]); rj=json.load(open(K2+'rig.json',encoding='utf-8')); rj['parts']['eyes']['faces']['onegold']='eyes_onegold.png'; json.dump(rj,open(K2+'rig.json','w',encoding='utf-8'))
if __name__=='__main__':
    for n in(sys.argv[1:] or ['hands','eyes']): globals()[n]()
    r=[]
    for n in ('fist_r2','let_fist','let_a','let_b','let_c','let_d'):
        a=cv2.imread(K2+n+'.png',-1); A=a[...,3:]/255.; b=(a[...,:3]*A+np.array([150,130,110])*(1-A)).astype(np.uint8); s=.42; b=cv2.resize(b,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); z=np.full((670,670,3),90,np.uint8); z[:b.shape[0],:b.shape[1]]=b[:670,:670]; r.append(z)
    os.makedirs('out/tmp/s07peak',exist_ok=True); cv2.imwrite('out/tmp/s07peak/let.png',np.vstack([np.hstack(r[:3]),np.hstack(r[3:])]))
