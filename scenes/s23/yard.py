"""The yard of s23 as a set that any scene can use: painting, people, animals, pigeons, all in the state you ask for.
  import importlib.util as iu; sp=iu.spec_from_file_location('yard23','scenes/s23/yard.py'); Y=iu.module_from_spec(sp); sp.loader.exec_module(Y)
  setup: Y.setup(S)                       draw: Y.yard(S, **Y.still())             = the first picture of s23, dead still
  Y.yard(S, **dict(Y.still(), red='hit', straw=[(0.5,'red',n)]))                    = somebody does something; every state is one key, see still()
  hooks={'barn':fn,'floor':fn,'men':fn,'front':fn}: your own painting between the layers: in the dark of the barn, on the floor under the men, just before the men, over everything
  without=('blue','fed',...): left out, when you draw him yourself. The set does NOT touch S.camera or S.post: call look(S) and S.camera(0,0,0) for the picture of s23.
All places are pixels of the scan (canvas = scan from 1160,3720): stage x=(cx-VX)*K, y=(cy-VY)*K."""
from kit import *
import json,math,numpy as np,skia
from types import SimpleNamespace
C='assets/cut/s23/'; PL='assets/plates/s23/'; K=1920/2940.; VX,VY=1579.,945.          # what the camera frames at rest: 2940 px of the scan, centre VX,VY
RX,BX,PX=-70,105,150          # the men stand a little further apart than on the page, so that the tools have room; the pig makes way
sin,cos=math.sin,math.cos; rad=math.radians
def setup(S):
    Q=S.y23=SimpleNamespace(); Q.J=json.load(open(C+'parts.json')); Q.MJ=json.load(open(C+'men.json')); Q.BJ=json.load(open(C+'pig8/pig8.json')); Q.LJ=json.load(open(C+'live/live.json')); Q.back=S.tex(PL+'back.png'); Q.mid=S.tex(PL+'mid.png'); Q.gold=S.tex(PL+'gold.png'); Q.dove=S.tex(PL+'dove.png')
    Q.men={n:S.tex(C+f'men/{n}.png') for n in Q.MJ}; Q.sit=[S.tex(C+f'pig8/p{i}.png') for i in range(NB)]; Q.live={n:S.tex(C+f'live/{n}.png') for n in Q.LJ}; Q.tail={n:S.tex(C+n+'.png') for n in('pigC_t','pigD_t')}
    Q.bird={f'{c}_{p}':S.tex(C+f'birds3/{c}_{p}.png') for c in('ash','white','umber','roux') for p in('sit','look','peck','open','up','mid','down','bank','land')}
def look(S): S.post.update(bloom=.08,vig=.16,paper=.16,grain=.006,contrast=1.09,sat=1.08,expo=1.07,gain=(1.0,1.,1.0),sharpen=.18)
def still():
    """every state of the yard. men: a name out of men.json; flax up|back|mid|hit|low; barn up|back|mid|hit|low; fed 0..3 (0 as painted, 2 = basket turned over), slop: -1 or number of the drawing;
    hogs: dip of the two heads 0..1; pigC: (x, foot y, size, looks left, drawing); pigD: h0..; pigB, pigA (the two small ones): (dx, dy, size, looks left, drawing), 0,0,1 = where they are painted, g0..g2 run, h0..h2 stand and root; straw: [(seed, who, n poses since the blow, hard)]; tow: poses since her last stroke; birds: time in the flight of the pigeons (0 = all sit), 1.5 to 3.75 three of them come down to the floor beside the man in blue, after 7.0 the white one is there again"""
    return dict(red='red_rest',blue='blue_high',flax='up',barn='up',fed=0,slop=-1,hogs=(0,0),pigC=(2050+PX,1512,.97,False,'h0'),pigD='h0',pigB=(0,0,1.,False,'g0'),pigA=(0,0,1.,False,'g2'),straw=[],shine=.22,tow=99,rummage=-1,birds=0.)
# ---------- space ----------
XB=[(-200,430),(330,430),(640,440),(1018,780),(1300,1500),(1590,1500),(1600,1080),(1950,1080),(1960,820),(2280,810),(2700,600),(3400,560)]
YG=[(0,1500),(860,1500),(965,1080),(1060,810),(1190,560),(1310,400),(1560,120),(1760,-40),(1900,-120)]
yg=lambda y:float(np.interp(y,*zip(*YG)))
def depth(x,y): return min(float(np.interp(x,*zip(*XB))),yg(y))
near=lambda x,y:min(420.,yg(y))
def plate(S,tex,x0,y0,w,h,z,nx=48,ny=30,**fx):
    """a whole painted plate; every point of it has its own depth, so the yard opens a little when the camera comes nearer"""
    X=np.linspace(x0,x0+w,nx); Y=np.linspace(y0,y0+h,ny); P=np.zeros((ny,nx,2))
    for j,y in enumerate(Y):
        for i,x in enumerate(X): P[j,i]=S.project((x-VX)*K,(y-VY)*K,z(x,y) if callable(z) else z)
    S.mesh(tex,P,screen=True,**fx)
def patch(S,n,z=depth,dx=0,dy=0,**fx): x,y,w,h=S.y23.LJ[n]; plate(S,S.y23.live[n],x+dx,y+dy,w,h,z,max(4,w//40),max(4,h//40),**fx)
def A(rot=0,px=0,py=0,dx=0,dy=0): r=rad(rot); c,s=cos(r),sin(r); return np.array([[c,-s,px+dx-(c*px-s*py)],[s,c,py+dy-(s*px+c*py)],[0,0,1.]])
STAGE=np.array([[K,0,-VX*K],[0,K,-VY*K],[0,0,1.]])
def lay(S,tex,x,y,M=None,z=0,**fx): S.sprite_m(tex,STAGE@(np.eye(3) if M is None else M)@np.array([[1,0,x],[0,1,y],[0,0,1.]]),z=z,**fx)
def shadow(S,x,y,w,a=.34,h=15,z=0): S.points([[(x-VX)*K,(y-VY)*K]],[[w*K*2.1,h]],[(.10,.07,.05,a)],z=z)
def ink(S,fn,key,box,z=0,**fx):
    """vector drawing in scan pixels inside box=(x0,y0,x1,y1)"""
    x0,y0,x1,y1=box; cx,cy=(x0+x1)/2,(y0+y1)/2
    def f(c): c.scale(K,K); c.translate(-cx,-cy); fn(c)
    S.draw2d(f,key=key,w=(x1-x0)*K+4,h=(y1-y0)*K+4,x=(cx-VX)*K,y=(cy-VY)*K,z=z,res=2,**fx)
# ---------- the two men: whole drawings (men.py) ----------
def man(S,d,z):
    who=d.split('_')[0]; po=d.split('_')[1]; x,y,w,h=S.y23.MJ[d]; dx=RX if who=='red' else BX
    for fx,fy,fw in ([(1000,1652,64),(1196,1664,72)] if who=='red' else [(1450,1598,70),(1590,1648,92)]): shadow(S,fx+dx,fy,fw,z=z)
    if po in('hit','hitH','rest','look1','look2','look3'): tx,ty=(1318,1706) if who=='red' else (1740,1612); S.points([[(tx+dx-VX)*K,(ty-VY)*K]],[[120*K*1.6,14]],[(.12,.09,.05,.30)],z=z)
    lay(S,S.y23.men[d],x+dx,y,z=z)
# ---------- straw ----------
def shine(S,a): plate(S,S.y23.gold,0,0,3160,1880,depth,80,60,opacity=a,blend='add')          # the painter's own gold strokes in the straw catch the light
def stalk(c,x,y,ro,l,m,fl,dim=1.):
    c.save(); c.translate(x,y); c.rotate(ro); b=l*(.10+.20*((l*3.7)%1))*(1 if m%2 else -1); th=1.15+.6*((l*7.3)%1)
    for col,w,o,al in(((104,90,66),2.4,.7,.30 if fl else .42),(((190,152,78),(212,178,102),(164,128,64),(228,202,142))[m],1.7,-.1,.95),((244,226,170),.8,-.7,.0 if fl else .6)):
        pa=skia.Path(); pa.moveTo(-l/2,o); pa.quadTo(0,b+o,l/2,o+.4*b); c.drawPath(pa,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*[(v/255*dim)**g for v,g in zip(col,(1.9,1.72,1.9))],al),Style=skia.Paint.kStroke_Style,StrokeWidth=w*th,StrokeCap=skia.Paint.kRound_Cap))
    if m==1:          # an ear
        for e in range(4): c.drawOval(skia.Rect.MakeXYWH(l/2-4+e*3.,-2+(e%2)*1.8,5.2,2.5),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.38,.31,.13,.95)))
    c.restore()
def straws(S,L,back):
    """ears and stalks jump where the tool comes down, fall in a bow and stay where they fall for a while. L: (seed, who, poses since the blow, hard)"""
    for i,who,n,hard in L:
        if not 0<=n<(16 if hard else 9): continue
        cx,cy=(1322+RX,1694) if who=='red' else (1776+BX,1610); r=np.random.RandomState(20+i); N=84 if hard else 40; q=[]; T=n/8.+.045
        for k in range(N):
            a=-1.57+(-1 if k%2 else 1)*r.uniform(.25,1.32); v=r.uniform(330,860)*(1.45 if hard else 1.); x0=cx+r.uniform(-42,42)+cos(a)*34; y0=cy+r.uniform(-14,14)+sin(a)*12; land=cy+r.uniform(-26,40); ro=r.uniform(0,360); r.uniform(-420,420); l=r.uniform(15,38); m=r.randint(4); g=2500.; vy=sin(a)*v; vx=cos(a)*v*.58; tl=(-vy+math.sqrt(max(0,vy*vy+2*g*(land-y0))))/g if land>y0 or vy<0 else 0; u=min(T,tl); fl=T>=tl
            if (k%2==0)!=back: continue
            if fl and n>(5 if hard else 3)+k%4: continue          # it is one of the many on the floor again
            if fl and not back and who=='blue' and not cx-70<x0+vx*u<cx+44: continue          # none lies on his shoe, none on the pigeon
            an=math.degrees(math.atan2(vy+g*u,vx))+(ro%36-18)          # a stalk flies along its own way, it does not stand upright
            q.append((x0+vx*u,y0+vy*u+g*u*u/2,((x0-cx)*.35+ro%26-13) if fl else an,l,m,fl))
        def f(c,q=q):
            for v in q: stalk(c,*v)
        if q: ink(S,f,('straw23',i,who,n,hard,back),(cx-620,cy-760,cx+620,cy+130),20 if back else 60)
def tow(S,n):
    """short pale fibres fly off the board under the flax woman's blade"""
    if not 0<=n<5: return
    r=np.random.RandomState(7); T=n/8.+.05; q=[]
    for k in range(15): vx=r.uniform(-60,330); vy=-r.uniform(90,330); q.append((r.uniform(470,560)+vx*T,1262+r.uniform(-6,6)+vy*T+900*T*T,math.degrees(math.atan2(vy+1800*T,vx))+r.uniform(-20,20),r.uniform(11,22),(1,3)[r.randint(2)],False))
    ink(S,lambda c:[stalk(c,*v) for v in q],('tow23',n),(380,1080,800,1480),300)
# ---------- the woman with the basket and the hogs ----------
def corner(S,q,out=()):
    z=near; patch(S,'corner_bg',z)
    if 'hogs' not in out:
        for n,px,py,d in(('hog1',2436,1336,q['hogs'][0]),('hog2',2640,1330,q['hogs'][1])):
            x,y,w,h=S.y23.LJ[n]; s=1 if n=='hog1' else -1; lay(S,S.y23.live[n],x,y,A(-7*d*s,px,py,3*d*s,13*d),z=near(0,1430))
    if q['slop']>=0:
        k=q['slop']%4
        def f(c):          # scraps and grain: a short thick fall out of the basket, a heap where it lands
            r=np.random.RandomState(k+3); P=lambda col,a,w:skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*[v/255 for v in col],a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
            pal=((158,132,88),(116,94,60),(176,156,112),(98,92,58),(140,116,84))
            for i in range(26): x=2586+r.normal()*30; y=1556-abs(r.normal())*4-9*max(0,1-abs(x-2586)/40)*r.uniform(0,1); c.drawLine(x-4,y,x+4,y-1.5,P((60,50,40),.5,6.)); c.drawLine(x-4,y,x+4,y-1.5,P(pal[i%5],.95,3.6))
            for i in range(46):
                u=r.uniform(0,1); x=2622-34*u**.65+r.uniform(-13,13)*(.45+.8*u); y=1488+66*u*u+r.uniform(-4,4); l=r.uniform(4,10); a=1.8+r.uniform(-.8,.8)
                for col,w,al in(((60,50,40),6.2,.45),(pal[(i+k)%5],4.1,.95)): c.drawLine(x,y,x+cos(a)*l*.6,y+sin(a)*l,P(col,al,w))
        ink(S,f,('slop23',k),(2500,1440,2700,1600),near(0,1520))
    if 'fed' not in out: patch(S,f"fed_p{q['fed']}",z)
# ---------- the pigs ----------
def small(S,n,st,ox,oy,dz):
    """one of the two small pigs; ox, oy = its feet in the painting"""
    x,y,s,left,d=st; X0,Y0,w,h=S.y23.LJ[n+'_'+d]; m=-1. if left else 1.; y1=oy+y; z=yg(y1); T=np.array([[s*m,0,ox+x-s*m*ox],[0,s,y1-s*oy],[0,0,1.]]); shadow(S,ox+x,y1-5*s,(88 if n=='pigB' else 52)*s,.24,11*s,z); lay(S,S.y23.live[n+'_'+d],X0,Y0,T,z)
def pigA(S,q): L=[(q['pigA'],'pigA',1366,990),(q['pigB'],'pigB',1318,1100)]; L.sort(key=lambda a:a[3]+a[0][1]); [small(S,n,a,ox,oy,0) for a,n,ox,oy in L]
def pigC(S,q):
    """feet at x, y; size 1 = as painted at y 1558; the drawing looks right, left=True turns him, a number = narrow while he turns"""
    x,y,s,left,d=q['pigC']; X0,Y0,w,h=S.y23.LJ['pigC_'+d]; ox,oy=2058,1558; z=near(0,y) if y<1500 else 130; m=-1. if left is True else (1. if left is False else float(left)); T=np.array([[s*m,0,x-s*m*ox],[0,s,y-s*oy],[0,0,1.]])
    shadow(S,x+2*m,y-(8 if y>1500 else 19)*s,320*s*abs(m)*.48+10,.26 if y>1500 else .2,(16 if y>1500 else 24)*s,z); lay(S,S.y23.live['pigC_'+d],X0,Y0,T,z); tx,ty=S.y23.J['pigC_t'][:2]; lay(S,S.y23.tail['pigC_t'],tx,ty+(-6 if d in('t1','t3') else 0),T,z)
def rummage(S,k,x,y):
    """what a snout throws up in the sheaf"""
    if k<0 or k//4%2: return
    n=k%4; r=np.random.RandomState(31+k//4); T=n/8.+.05; q=[]
    for i in range(9): vx=r.uniform(-120,150); vy=-r.uniform(120,300); q.append((x+r.uniform(-14,14)+vx*T,y+vy*T+800*T*T,math.degrees(math.atan2(vy+1600*T,vx)),r.uniform(12,24),r.randint(4),False))
    ink(S,lambda c:[stalk(c,*v) for v in q],('rum23',k,x),(x-160,y-160,x+160,y+110),near(0,y+40))
def pigD(S,q):          # he stands before the trough, 24 px nearer to it than painted: room for the white pigeon
    [shadow(S,x,1741,w,.30,12,60) for x,w in((2142,70),(2330,86))]; patch(S,'pigD_'+q['pigD'],60,24); x,y=S.y23.J['pigD_t'][:2]; lay(S,S.y23.tail['pigD_t'],x+24,y,z=60)
# ---------- the pigeons: p is the time of s23 (the blow at 3.75 wakes them, the last one is home at 7.5); before 3.75 and after 7.6 they sit ----------
HARD=3.75
def nr(p,t0): return int(round((p-t0)*8))
# where they sit = where he painted them (assets/cut/s23/pig8). Colour of the flying drawing, and when each one goes: three first, the others after them
NB=23
COLS=['roux','ash','ash','white','umber','umber','white','white','umber','umber','umber','white','umber','roux','roux','ash','ash','ash','roux','roux','white','white','white']
DOWN={5:(1.5,2.5,2046,1506),4:(1.625,2.625,2176,1436),3:(1.75,2.75,1984,1654)}          # three come down to the straw beside the man in blue: when they leave the ridge, when they stand, where. The hard blow falls right beside them
ORD=[4,5,3, 6,2, 8,7,10, 1,11,0,12, 9,13,15,16, 14,17,20, 21,18,22, 19]          # from the ridge above the blow outwards
GO={}; _t=[3.875]*3+[4.25]*2+[4.375]*3+[4.5]*4+[4.625]*4+[4.75]*3+[4.875]*3+[5.0]          # half a breath between the three at the blow and the roofs
for _i,_n in enumerate(ORD): GO[_n]=_t[_i]
LAST=3                                                     # the white one comes back last, and not to the ridge: down to the straw again
LAND={n:6.25+.125*(k*6//NB) for k,n in enumerate(ORD)}; LAND[LAST]=7.0          # home in the same order, two or three on every pose
CX,CY,AX=2075.,300.,655.
def orbit(f):
    """f in degrees round the dovecote and over the yard: 0 = right, 90 = near us, 180 = left, 270 = behind. x, y, nearness 0..1"""
    a=rad(f); n=(sin(a)+1)/2; return CX+AX*cos(a),CY+(325*sin(a) if sin(a)>0 else 92*sin(a))-30*cos(a),n
sm=lambda u:u*u*(3-2*u)
def seat(S,i): x,y,w,h=S.y23.BJ[f'p{i}'][:4]; return x+w/2.,y+h/2.
def fly(S,i,p):
    """place, nearness of bird i in the air; w = how much it still belongs to its seat"""
    sx,sy=seat(S,i); t0,t1=GO[i],LAND[i]; g=i in DOWN; hx,hy=(DOWN[i][2],DOWN[i][3]-46) if i==LAST else (sx,sy); wa,wb=(1.0,1.05) if g else (.6,.65); u=max(0.,min(1.,(p-t0)/(t1-t0))); lane=((i*.618034+.3)%1*2-1); late=((i*.7548777+.1)%1*2-1); hump=sin(math.pi*u)**.6
    f=238+(sx-1900)/900*22-360*(u*.90+.10*u*u)+late*34*hump; x,y,n=orbit(f); k=1+.21*lane*hump; x=CX+(x-CX)*k; y=CY+(y-CY)*k+(lane*46+26*sin(i*2.4))*hump
    a=sm(max(0.,1-(p-t0)/wa)); b=sm(max(0.,1-(t1-p)/(wb if i==LAST else .65))); w=max(a,b)
    if g and a>=b: q=max(0.,1-(p-t0+.05)/wa); a=.5*sm(q)+.5*q**1.6; w=a; sx,sy=DOWN[i][2],DOWN[i][3]-46; return x*(1-a)+(sx+60*(1-a)+{5:30,4:330,3:150}[i]*sin(math.pi*a))*a,y*(1-a)+(sy-120*(1-a)*a)*a,n*(1-w)+(1.6*a),w          # up from the floor, past his face
    if b>a: x,y=x*(1-b)+hx*b,y*(1-b)+(hy-10-54*(1-b))*b
    if i==LAST: return x,y,n*(1-w)+1.6*w,w
    else: x,y=x*(1-a)+(sx-26*(1-a))*a,y*(1-a)+(sy-64*(1-a))*a
    return x,y,n*(1-w)+.2*w,w
def flock(S,p):
    """places of all birds in the air; they keep clear of one another (no two wings in one spot)"""
    L=[i for i in range(NB) if GO[i]<=p<LAND[i]]
    if not L: return {}
    Q=[fly(S,i,p) for i in L]; q=np.array([a[:2] for a in Q],float); fr=np.array([1-a[3] for a in Q])[:,None]*.5; sz=np.array([size(a[2]) for a in Q]); far=(sz[:,None]+sz[None])*165          # two birds need as much room as their wings
    for _ in range(40):
        d=q[:,None]-q[None]; d[...,1]*=1.25; l=np.sqrt((d**2).sum(-1))+1e-3; f=np.clip(far-l,0,None)/2.4; np.fill_diagonal(f,0); q+=((d/l[...,None])*f[...,None]).sum(1)*fr
    return {i:(q[k,0],q[k,1],Q[k][2],Q[k][3]) for k,i in enumerate(L)}
size=lambda n:.15+.25*max(0.,n)**1.3 if n<=1 else .40+.22*(n-1)          # far and small behind the roofs, twice as large when they pass before the barns, larger still on the floor beside us
def bird(S,i,po,x,y,s,ro=0,right=True,z=60.,shade=0.,near_=1.):
    white=COLS[i]=='white'; fx=dict(tint=(.90,.885,.86)) if white and i!=LAST else {}; hz=.42*(1-max(0.,min(1.,near_))); fx.update(flat=hz,flatcol=(.60,.655,.69))
    if shade: shadow(S,x-6,y+34,76,shade,12,z)
    S.sprite(S.y23.bird[f'{COLS[i]}_{po}'],(x-VX)*K,(y-VY)*K,scale=s*K,rot=ro,flip=not right,z=z,anchor=(.5,.5),**fx)
SG=.62          # size on the floor; the feet are 72 px of the drawing under its middle
def floor(S,p):
    """the pigeons that stand in the straw: three before the hard blow, the white one at the end"""
    for i,(t0,t1,x,y) in DOWN.items():
        k=nr(p,t1); m=p>=t1-.001 and p<GO[i]-.001; e=i==LAST and p>=LAND[i]-.001
        if m: po=('look','sit','peck','peck','look','peck','peck','sit','peck')[(k+i)%9]; po='look' if nr(p,HARD)>=0 else po; hop=0
        elif e: k=nr(p,LAND[i]); po=('sit','look','look','peck','peck','look','look','open','look','look','peck','look')[min(k,11)]; hop=34 if po=='open' else 0          # the next blow falls beside it: one hop, a look at the tool, and it stays
        else: continue
        bird(S,i,po,x-(k*0),y-72*SG-hop,SG,0,i!=3,70,.30 if not hop else .18)
def swoop(S,i,p):
    """from the ridge down to the straw; the dark ones swing out before the pale dovecote, the white one before the dark door"""
    t0,t1,gx,gy=DOWN[i]; sx,sy=seat(S,i); bx={5:640,4:620,3:120}[i]; f=lambda q:(lambda u:((1-u)**2*sx+2*u*(1-u)*(gx+bx)+u*u*gx,(1-u)**2*(sy-30)+2*u*(1-u)*(sy+180)+u*u*(gy-60),u))(max(0.,min(1.,(q-t0)/(t1-t0)))); return f(p),f(p+.05)
def pigeons(S,p,layer):
    """layer 'far' is painted before the dovecote, 'near' after it"""
    F=flock(S,p)
    if layer=='near':
        for i,(t0,t1,gx,gy) in DOWN.items():
            if t0<=p<t1-.001: (x,y,u),(x2,y2,_)=swoop(S,i,p); n=nr(p,t0); bird(S,i,'open' if n==0 else 'land' if n>=5 else ('up','bank','mid','down')[(n+i)%4],x,y,.24+(SG-.24)*u**.8,18 if n<5 else 0,True if n<5 else i!=3,300*(1-u)+60)
    for i in range(NB):
        sx,sy=seat(S,i); dov=i in(15,16,17,18,19,20,21,22); t0,t1=GO[i],LAND[i]
        if i in DOWN and (DOWN[i][0]<=p<t0 or (i==LAST and p>=t1)): continue          # he is on the floor, or on his way there
        if p<t0 or p>=t1:
            if layer!=('near' if dov else 'far'): continue
            x,y=S.y23.BJ[f'p{i}'][:2]; hop=0
            if t0-p<=.125 and p>=HARD-.01: hop=-5          # he draws himself up
            if 0<=p-t1<.125: hop=-6
            lay(S,S.y23.sit[i],x,y+hop,z=near(sx,sy) if dov else depth(sx,sy)); continue
        x,y,n,w=F[i]; x2,y2=fly(S,i,min(p+.05,t1))[:2]; x1,y1=fly(S,i,p)[:2]; vx,vy=x2-x1,y2-y1; g=i in DOWN and (p-t0<1.0 or i==LAST); lay_='near' if n>.5 or ((dov or g) and w>.05) else 'far'
        if lay_!=layer: continue
        m=nr(p,t0)+i%4; right=vx>0; ro=0
        if t1-p<=.13: po='land'
        elif p-t0<.12: po='open'; right=i%2==0
        else:
            po=('up','mid','down','mid')[m%4]; ro=max(-30,min(30,math.degrees(math.atan2(vy,abs(vx)+1e-3))))*(1 if right else -1)*.8+5*sin(i*3.1)
            if (n>.6 and n<=1 and (m+i)%8==1) or (abs(vx)<9 and w<.3 and m%2): po='bank'
        if i==LAST and t1-p<=.4: right=False
        bird(S,i,po,x,y,size(n)*(.94+.12*((i*.4142)%1)),ro,right,max(60.,900-650*n),0.,n)
# ---------- the whole picture ----------
def yard(S,hooks={},without=(),**q):
    """paints the yard, back to front, in the state q (all keys of still())"""
    q=dict(still(),**q); Q=S.y23; h=lambda n:hooks[n](S) if n in hooks else None; w=without
    plate(S,Q.back,0,0,3160,905,2600,24,10); plate(S,Q.mid,0,0,3160,1880,depth,80,60)
    if 'flax' not in w: patch(S,'flax_'+q['flax'])
    if q['barn']!='up': patch(S,'barn_'+q['barn'])
    h('barn'); shine(S,q['shine'])
    if 'birds' not in w: pigeons(S,q['birds'],'far')
    x,y,a,b=Q.J['dove']; plate(S,Q.dove,x,y,a,b,near,24,30); h('floor')
    if 'pigA' not in w: pigA(S,q)
    c=q['pigC']; far=c[1]<1500
    if 'pigC' not in w and far: pigC(S,q); rummage(S,q['rummage'],c[0]-150*c[2],c[1]-62*c[2])
    corner(S,q,w)
    if 'pigC' not in w and not far: pigC(S,q)
    if 'pigD' not in w: pigD(S,q)
    if 'birds' not in w: floor(S,q['birds'])
    tow(S,q['tow']); h('men'); straws(S,q['straw'],True)
    if 'blue' not in w: man(S,q['blue'],45)
    if 'red' not in w: man(S,q['red'],35)
    straws(S,q['straw'],False)
    if 'birds' not in w: pigeons(S,q['birds'],'near')
    h('front')
