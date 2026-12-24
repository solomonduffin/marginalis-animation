"""s23 November, the yard. The November page of the Spinola Hours, alive for eight seconds. All places are in pixels of the scan (canvas = scan from 1160,3720); at() turns them into stage units.
Times of the events are the constants below; what is heard is in NOTES.md."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import json,math,numpy as np,skia
DUR=8.5
C='assets/cut/s23/'; PL='assets/plates/s23/'; K=1920/2940.; VX,VY=1579.,945.          # what the camera frames at rest: 2940 px of the scan, centre VX,VY
HITS=[(.75,'blue'),(1.5,'red'),(2.25,'blue'),(3.0,'red'),(3.75,'blue')]; HARD=3.75; UP=3.875; LOOK=4.5
sin,cos=math.sin,math.cos; rad=math.radians
def setup(S):
    S.J=json.load(open(C+'parts.json')); S.t_={n:S.tex((PL if n=='dove' else C)+n+'.png') for n in S.J}; S.back=S.tex(PL+'back.png'); S.mid=S.tex(PL+'mid.png'); S.gold=S.tex(PL+'gold.png')
    S.bird={f'{c}_{p}':S.tex(C+f'birds/{c}_{p}.png') for c in('ash','white','umber','roux') for p in('sit','look','open','up','mid','down','bank','land')}
# ---------- space ----------
XB=[(-200,430),(330,430),(640,440),(1018,780),(1300,1500),(1590,1500),(1600,1080),(1950,1080),(1960,820),(2280,810),(2700,600),(3400,560)]
YG=[(0,1500),(860,1500),(965,1080),(1060,810),(1190,560),(1310,400),(1560,120),(1760,-40),(1900,-120)]
def depth(x,y): return min(float(np.interp(x,*zip(*XB))),float(np.interp(y,*zip(*YG))))
def plate(S,tex,x0,y0,w,h,z,nx=48,ny=30,**fx):
    """a whole painted plate; every point of it has its own depth, so the yard opens a little when the camera comes nearer"""
    X=np.linspace(x0,x0+w,nx); Y=np.linspace(y0,y0+h,ny); P=np.zeros((ny,nx,2))
    for j,y in enumerate(Y):
        for i,x in enumerate(X): P[j,i]=S.project((x-VX)*K,(y-VY)*K,z(x,y) if callable(z) else z)
    S.mesh(tex,P,screen=True,**fx)
A=lambda rot=0,sx=1,sy=1,px=0,py=0,dx=0,dy=0:mat_(px+dx,py+dy,rot,sx,sy,px,py)
def mat_(tx,ty,rot,sx,sy,px,py): r=rad(rot); c,s=cos(r),sin(r); return np.array([[c*sx,-s*sy,tx-(c*sx*px-s*sy*py)],[s*sx,c*sy,ty-(s*sx*px+c*sy*py)],[0,0,1.]])
STAGE=np.array([[K,0,-VX*K],[0,K,-VY*K],[0,0,1.]]); I3=np.eye(3)
def put(S,n,M=I3,z=0,**fx): x,y,w,h=S.J[n]; S.sprite_m(S.t_[n],STAGE@M@np.array([[1,0,x],[0,1,y],[0,0,1.]]),z=z,**fx)
def tr(M,p): v=M@np.array([p[0],p[1],1.]); return float(v[0]),float(v[1])
def ink(S,fn,key,box,z=0,**fx):
    """vector drawing in scan pixels inside box=(x0,y0,x1,y1)"""
    x0,y0,x1,y1=box; cx,cy=(x0+x1)/2,(y0+y1)/2
    def f(c): c.scale(K,K); c.translate(-cx,-cy); fn(c)
    S.draw2d(f,key=key,w=(x1-x0)*K+4,h=(y1-y0)*K+4,x=(cx-VX)*K,y=(cy-VY)*K,z=z,res=2,**fx)
def limb(a0,b0,a1,b1,smax=1.12):
    """matrix that lays the painted limb a0->b0 on a1->b1; its length may give a little"""
    u=(b0[0]-a0[0],b0[1]-a0[1]); v=(b1[0]-a1[0],b1[1]-a1[1]); l0,l1=math.hypot(*u),math.hypot(*v); s=max(.62,min(smax,l1/l0)); t0=math.atan2(u[1],u[0]); r=math.atan2(v[1],v[0])-t0; R=lambda q:np.array([[cos(q),-sin(q),0],[sin(q),cos(q),0],[0,0,1.]]); T=lambda p,k=1:np.array([[1,0,k*p[0]],[0,1,k*p[1]],[0,0,1.]])
    return T(a1)@R(r+t0)@np.diag([s,1+(1-s)*.35,1])@R(-t0)@T(a0,-1)
def elbow(S0,H,l1,l2,side):
    dx,dy=H[0]-S0[0],H[1]-S0[1]; d=max(abs(l1-l2)+2,min(l1+l2-1,math.hypot(dx,dy))); a=(l1*l1-l2*l2+d*d)/(2*d); h=math.sqrt(max(0,l1*l1-a*a)); ux,uy=dx/math.hypot(dx,dy),dy/math.hypot(dx,dy); c=[(S0[0]+ux*a-k*uy*h,S0[1]+uy*a+k*ux*h) for k in(1,-1)]; return max(c,key=lambda v:side*v[0]+v[1])
# ---------- the flails ----------
RST=[(1118,1290),(1130,1304),(1205,1372),(1262,1462),(1300,1560),(1322,1645)]      # the red man's stick as painted, butt first
BST=[(1806,1208),(1765,1172),(1732,1126),(1713,1092),(1693,1038),(1676,985),(1655,900)]
def stick(c,P,M,w=12.5):
    q=[tr(M,p) for p in P]; pts=[]
    for i in range(len(q)-1):
        a,b,d,e=q[max(0,i-1)],q[i],q[i+1],q[min(len(q)-1,i+2)]
        for k in range(8): u=k/8.; pts.append(tuple(.5*((2*b[j])+(-a[j]+d[j])*u+(2*a[j]-5*b[j]+4*d[j]-e[j])*u*u+(-a[j]+3*b[j]-3*d[j]+e[j])*u**3) for j in(0,1)))
    pts.append(q[-1]); p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*v) for v in pts[1:]]
    L=lambda col,wd,a=1.,off=0:c.drawPath(p if not off else p.makeTransform(skia.Matrix.Translate(off,-off*.4)) if hasattr(p,'makeTransform') else p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(col[0]/255,col[1]/255,col[2]/255,a),Style=skia.Paint.kStroke_Style,StrokeWidth=wd,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
    L((54,46,44),w+3.,.95); L((108,97,88),w-1.6); r=np.random.RandomState(6); n=len(pts); N=[]
    for i in range(n): a,b=pts[max(0,i-1)],pts[min(n-1,i+1)]; d=(-(b[1]-a[1]),b[0]-a[0]); l=math.hypot(*d)+1e-6; N.append((d[0]/l,d[1]/l))
    sg=1 if N[n//2][1]<0 else -1          # the light comes from above
    def hair(o0,col,a,wd,i0,i1):
        q=skia.Path(); q.moveTo(pts[i0][0]+N[i0][0]*o0,pts[i0][1]+N[i0][1]*o0)
        for i in range(i0+1,i1+1): o=o0+.7*sin(i*1.7+o0); q.lineTo(pts[i][0]+N[i][0]*o,pts[i][1]+N[i][1]*o)
        c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(col[0]/255,col[1]/255,col[2]/255,a),Style=skia.Paint.kStroke_Style,StrokeWidth=wd,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
    hair(-sg*3.6,(74,64,60),.8,3.2,0,n-1); hair(sg*2.8,(150,138,122),.75,2.4,0,n-1)
    for k in range(9): i0=r.randint(0,n-4); hair(sg*r.uniform(-1.5,4.2),((196,176,104),(132,118,104),(84,74,66))[k%3],.8,r.uniform(1.,1.7),i0,min(n-1,i0+r.randint(2,6)))
def grip(P0,P1,A1,th):
    """matrix that carries the stick so that the painted fist places P0 (near the butt), P1 lie at A1 and in direction th"""
    t0=math.degrees(math.atan2(P1[1]-P0[1],P1[0]-P0[0])); return A(th-t0,1,1,P0[0],P0[1],A1[0]-P0[0],A1[1]-P0[1])
# ---------- the two men: a pose is a row of numbers ----------
# red: lift = body rises, tor = body turns, hd = head turns, hy = head rises, A = left fist on the stick, th = direction of the stick there, bt = beater against the stick
R0=dict(lift=0,tor=0,hd=0,hy=0,ax=1130,ay=1304,th=41.5,bt=0,sq=1.)
RED=dict(rest=R0,
 lift1=dict(R0,lift=-5,hy=-3,hd=-2,ax=1146,ay=1262,th=24,bt=-8,sq=.86),
 lift2=dict(R0,lift=-10,tor=-1,hy=-5,hd=-4,ax=1258,ay=1158,th=-84,bt=-25,sq=.8),
 high=dict(R0,lift=-14,tor=-2,hy=-7,hd=-6,ax=1262,ay=1112,th=-101,bt=-16),
 high2=dict(R0,lift=-16,tor=-2.5,hy=-8,hd=-7,ax=1258,ay=1104,th=-108,bt=-34),
 down1=dict(R0,lift=-7,tor=1,hy=-3,hd=-1,ax=1222,ay=1190,th=14,bt=-40,sq=.56),
 hit=dict(R0,lift=3,tor=1.5,hy=4,hd=3,ax=1134,ay=1312,th=41.5,bt=0),
 turn=dict(R0,lift=-13,tor=-1,hy=-7,hd=-9,ax=1222,ay=1198,th=-92,bt=-22),
 look=dict(R0,lift=-10,tor=-1,hy=-10,hd=-13,ax=1093,ay=1222,th=-137,bt=8))
B0=dict(lean=0,hd=0,hy=0,ax=1713,ay=1092,th=-110,bt=0,sq=1.,low=0)
BLUE=dict(high=B0,high2=dict(B0,lean=-2,hd=-2,ax=1706,ay=1084,th=-116,bt=-14),
 down1=dict(B0,lean=8,hd=4,ax=1700,ay=1200,th=-32,bt=-30,sq=.8,low=1),
 hit=dict(B0,lean=16,hd=8,ax=1656,ay=1298,th=46,bt=-48,low=1),
 hitH=dict(B0,lean=21,hd=10,ax=1660,ay=1312,th=48,bt=-50,low=1),
 rest=dict(B0,lean=14,hd=7,ax=1655,ay=1292,th=44,bt=-46,low=1),
 lift1=dict(B0,lean=9,hd=5,ax=1690,ay=1240,th=8,bt=38,low=1),
 lift2=dict(B0,lean=3,hd=2,ax=1712,ay=1150,th=-60,bt=30),
 half=dict(B0,lean=10,hd=-2,ax=1668,ay=1290,th=30,bt=-8,low=1),
 look=dict(B0,lean=-4,hd=-19,hy=-4,ax=1602,ay=1134,th=-160,bt=4,low=2))
def seq(p,who):
    """which drawing: every man strikes each 1.5 s = 12 poses, the two of them six poses apart"""
    if who=='blue':
        n=int(round((p-HITS[0][0])*8))
        if n<-2: return 'high'
        if p>=HARD:
            m=int(round((p-HARD)*8)); return 'hitH' if m<4 else 'half' if m<5 else 'lift1' if m<6 else 'look'
    else:
        n=int(round((p-HITS[1][0])*8))
        if n<-8: return 'rest'
        if p>=HARD+.625: return 'look' if p>=HARD+.75 else 'turn'
        if p>=HARD+.25: return 'high2'          # the flail stays up: he has forgotten it
    return seqN(n)
def seqN(n): return ('hit','rest','rest','rest','lift1','lift2','lift2','high','high','high2','high2','down1')[n%12]
def red(S,p,t,z=35):
    q=RED[seq(p,'red')]; jt=.35*sin(p*9.1); lk=q is RED['look']; dy=q['lift']+(1.5*sin(p*2.1) if lk else 0)
    if lk: q=dict(q,hd=q['hd']+headturn(p)*7)
    T=A(q['tor']+jt*.4,1,1-dy/420.,1085,1420); Hd=T@A(q['hd']+jt,1,1,1165,1062,0,q['hy']); s0,s1=tr(T,(1024,1096)),tr(T,(1226,1092)); G=grip((1130,1304),(1205,1372),(q['ax'],q['ay']),q['th'])
    if q['sq']!=1: G=G@A(0,q['sq'],q['sq'],1130,1304)
    fL=tr(G,(1130,1308)); fR=tr(G,(1205,1374)) if not lk else (1222,1352+dy)
    eL0,eR0=(1008,1236),(1236,1236); hL0,hR0=(1130,1308),(1205,1374); l=lambda a,b:math.hypot(a[0]-b[0],a[1]-b[1])
    L0,L1=(1024,1096),(1226,1092); eL=elbow(s0,fL,l(L0,eL0),l(eL0,hL0),-1); eR=elbow(s1,fR,l(L1,eR0),l(eR0,hR0),1)
    if q is R0: eL,eR=eL0,eR0
    Bt=G@A(q['bt'],1,1,1320,1640)
    ground(S,[(1000,1652,64),(1196,1664,72)],z)
    put(S,'red_legs',z=z)
    if lk: put(S,'red_beater',Bt,z)
    put(S,'red_torso',T,z)
    if not lk and seq(p,'red') not in('rest','hit','lift1'): put(S,'red_uR',limb(L1,eR0,s1,eR),z)
    else: put(S,'red_uR',limb(L1,eR0,s1,eR),z)
    put(S,'red_head_look' if lk else 'red_head',Hd,z)
    if lk: put(S,'red_fR',limb(eR0,hR0,eR,fR),z)
    if not lk: flail(S,RST,G,Bt,'red_beater',z,('r',seq(p,'red')))
    put(S,'red_uL',limb(L0,eL0,s0,eL),z)
    if not lk: put(S,'red_fR',limb(eR0,hR0,eR,fR),z)
    else: flail(S,RST,G,Bt,None,z,('r','look'))
    put(S,'red_fL',limb(eL0,hL0,eL,fL),z)
def flail(S,P,G,Bt,bn,z,key):
    q=np.array([tr(G,p) for p in P]); x0,y0=q.min(0)-14; x1,y1=q.max(0)+14; k=(key,round(float(q[0,0]),1),round(float(q[-1,1]),1)); bn and put(S,bn,Bt,z); ink(S,lambda c:stick(c,P,G),k,(x0,y0,x1,y1),z)
def blue(S,p,t,z=45):
    nm=seq(p,'blue'); q=BLUE[nm]; jt=.35*sin(p*8.3+1); lk=nm=='look'
    if lk: q=dict(q,hd=q['hd']+headturn(p)*6,lean=q['lean']+.8*sin(p*2))
    T=A(q['lean']+jt*.4,1,1,1455,1262); Hd=T@A(q['hd']+jt,1,1,1545,1062,0,q['hy']); N0,F0=(1475,1108),(1586,1086); nH,fH=(1716,1098),(1697,1040); G=grip((1713,1092),(1693,1038),(q['ax'],q['ay']),q['th']) if not lk else grip((1754,1156),(1732,1126),(q['ax'],q['ay']),q['th'])
    if q['sq']!=1: G=G@A(0,q['sq'],q['sq'],1713,1092)
    n1,f1=tr(G,nH) if not lk else (q['ax']+2,q['ay']+5),tr(G,fH); Bt=G@A(q['bt'],1,1,1658,902); sN=tr(T,N0)
    ground(S,[(1450,1598,70),(1590,1648,92)],z); put(S,'blue_low',z=z)
    if lk: put(S,'blue_beater',Bt,z)
    if q['low']==1: put(S,'blue_aN',limb(N0,nH,tr(T,(1540,1100)),f1,1.25),z,bright=.80)       # the far arm, when it comes down in front
    put(S,'blue_torso',T,z)
    if lk: AN=limb(N0,nH,sN,n1,1.12); put(S,'blue_aN',AN,z); flail(S,BST,G,Bt,None,z,('b',nm)); put(S,'blue_hN',AN,z)
    if nm in('lift2','down1'): put(S,'blue_aN',limb(N0,nH,tr(T,(1544,1122)),(f1[0]-6,f1[1]+16),1.12),z,bright=.9)          # cloth between the two sleeves
    put(S,'blue_head_look' if lk else 'blue_head',Hd,z)
    if not lk: flail(S,BST,G,Bt,'blue_beater',z,('b',nm))
    if q['low']==0: put(S,'blue_aF',limb(F0,fH,tr(T,F0),f1,1.2),z)
    if not lk: put(S,'blue_aN',limb(N0,nH,sN,n1,1.12),z)
def ground(S,L,z):
    for x,y,w in L: S.points([[(x-VX)*K,(y-VY)*K]],[[w*K*2.1,15]],[(.10,.07,.05,.34)],z=z)
def headturn(p):
    """-1..1: the heads go after the birds, on few poses"""
    return pick(p,[(0,0),(LOOK,0.),(4.875,-.5),(5.375,.5),(5.75,1.),(6.25,.2),(6.75,-.2)])
# ---------- straw ----------
def shine(S,p):
    """the painter's own gold strokes in the straw catch the light; every blow wakes them for a moment"""
    a=.30+.05*sin(p*2.3)
    for t0,_ in HITS:
        n=(p-t0)*8
        if 0<=n<5: a+=(.34 if t0==HARD else .20)*(1-n/5.)
    plate(S,S.gold,0,0,3160,1880,depth,80,60,opacity=a,blend='add')
def straws(S,p):
    for i,(t0,who) in enumerate(HITS):
        n=int(round((p-t0)*8)); hard=t0==HARD
        if not 0<=n<(8 if hard else 5): continue
        cx,cy=(1318,1690) if who=='red' else (1802,1492); r=np.random.RandomState(20+i); N=34 if hard else 16; q=[]
        for k in range(N):
            a=r.uniform(-2.75,-.4); v=r.uniform(170,380)*(1.6 if hard else 1.); u=(n+.55)/8.; x=cx+r.uniform(-46,46)+cos(a)*v*u*1.1; y=cy+r.uniform(-8,14)+sin(a)*v*u*1.7+1150*u*u*(.62 if hard else 1.); land=cy+r.uniform(-4,40); 
            if y>land and u>.2: y=land
            q.append((x,y,r.uniform(0,360)+n*r.uniform(-70,70),r.uniform(22,46),r.randint(3)))
        def f(c,q=q):
            for x,y,ro,l,m in q:
                c.save(); c.translate(x,y); c.rotate(ro)
                for col,w,o in(((84,68,42),4.6,0),(((196,170,108),(222,202,146),(206,184,96))[m],2.7,-.3)): pa=skia.Path(); pa.moveTo(-l/2,0); pa.quadTo(0,-2.2,l/2,.6); c.drawPath(pa,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(col[0]/255,col[1]/255,col[2]/255,1),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
                c.restore()
        ink(S,f,('straw',i,n),(cx-520,cy-560,cx+520,cy+130),30)
# ---------- the pigeons ----------
SEATS=[]
def ridge(a,b,xs): return [(x,a[1]+(b[1]-a[1])*(x-a[0])/(b[0]-a[0])) for x in xs]
r_=np.random.RandomState(8)
MAIN=ridge((1733,401),(2085,394),[1752,1786,1822,1855,1888,1953,1985,2020,2052,2082]); GAP=(1920.,397.5)
SEATS=MAIN+ridge((1440,485),(1690,478),[1478,1514,1560,1636])+ridge((2144,356),(2390,426),[2186,2222,2282,2330])+[(2500,311),(2534,311),(2600,312),(2634,312)]+[GAP]
COLS=['ash','white','ash','umber','white','roux','ash','white','umber','ash','white','ash','roux','umber','white','ash','ash','umber','white','ash','umber','white','white']
FLIP=[0,0,1,0,1,1,0,1,1,0,0,1,0,1,0,1,1,0,0,1,0,1,0]
NB=len(SEATS)
LANDT=[v+.25 for v in(6.0,6.125,6.25,6.0,6.375,6.125,6.375,6.25,6.5,6.0,6.125,6.375,6.5,6.25,6.625,6.0,6.25,6.5,6.125,6.375,6.625,6.0,7.125)]          # the last one is the one that pushes in
CX,CY,AX=2190.,318.,650.
def orbit(f):
    """f in degrees round the dovecote: 0 = right, 90 = near us, 180 = left, 270 = behind. x, y, nearness 0..1"""
    a=rad(f); n=(sin(a)+1)/2; return CX+AX*cos(a),CY+118*sin(a)-46*cos(a)*-1*.0-62*(cos(a)<0)*(-cos(a)),n
def fly(i,p):
    """place, nearness and drawing of bird i in the air"""
    r=np.random.RandomState(100+i); sx,sy=SEATS[i]; t1=LANDT[i]; off=((i*.618034+.3)%1*2-1,(i*.754878+.1)%1*2-1); T0=UP; u=(p-T0)/(t1-T0); u=max(0.,min(1.,u)); start=232+(sx-1900)/900*26; f=start-360*(u*.86+.14*u*u)+off[0]*40*sin(math.pi*u)**.4; x,y,n=orbit(f); x+=((i*.569840+.5)%1*2-1)*150*sin(math.pi*u)**.5; y+=(off[1]*.75+((i*.569840)%1*2-1)*.55)*125*sin(math.pi*u)**.45*(.6+.55*n)
    a=max(0.,1-(p-T0)/.55); a=a*a*(3-2*a); b=max(0.,1-(t1-p)/.62); b=b*b*(3-2*b); w=max(a,b); lx,ly=sx,sy-40
    if b>a: ly=sy-26-70*(1-b)
    return x*(1-w)+lx*w,y*(1-w)+ly*w-(55*sin(math.pi*min(1,a))*(1+.9*off[1]) if a>0 else 0),n*(1-w)+.12*w,w
def bird(S,k,x,y,s,flip,rot=0,z=700,ay=.5,**fx): S.sprite(S.bird[k],(x-VX)*K,(y-VY)*K,scale=s*K,rot=rot,flip=flip,z=z,anchor=(.5,ay),**fx)
SIT=.225
def pigeons(S,p,layer):
    """layer 'far' is painted before the dovecote, 'near' after it"""
    L=[]
    for i in range(NB):
        sx,sy=SEATS[i]; c=COLS[i]; fl=bool(FLIP[i]); r=np.random.RandomState(300+i); t0=UP+(0 if i%3 else .125); t1=LANDT[i]; last=i==NB-1; zb=1000 if sx<2400 else 520
        if p<t0 or p>=t1:
            if last and p<t0: sx=1920.
            if layer!=('near' if sx>2450 else 'far'): continue
            po='sit'; dx=0; ro=0
            if p<UP and p>=HARD: po='look'
            if p<HARD:
                if int(p*8+r.randint(40))%26<3: po='look'
                if any(0<=p-h[0]<.125 for h in HITS[:-1]): ro=0
            else:
                if p>=t1 and p<t1+.125: po='open'
                elif p>=t1 and p<t1+.5: po='look'
            if p>=LANDT[-1]-.01 and i in(4,5): dx=(-9 if i==4 else 9); ro=(-5 if i==4 else 5) if p<LANDT[-1]+.25 else 0; po='look' if p<LANDT[-1]+.375 else po
            if p<LANDT[-1] and p>=UP and i in(4,5): dx=(13 if i==4 else -13)
            bird(S,f'{c}_{po}',sx+dx,sy+3,SIT,fl,ro,z=zb,ay=.5+72/480.); continue
        x,y,n,w=fly(i,p); x2,y2,n2,_=fly(i,p+.06); vx,vy=x2-x,y2-y; far=n<.5 and not(w>.5 and p<UP+.5); lay='far' if (far or (w>.02 and SEATS[i][0]<2450 and w>.35)) else 'near'
        if lay!=layer: continue
        m=int(round((p-t0)*8))+i%4; go=vx>0; flp=not go
        if t1-p<=.26: po='land'; flp=fl; ro=0
        elif p-t0<.13: po='open'; flp=fl if abs(vx)<4 else flp; ro=0
        else:
            po=('up','mid','down','mid')[m%4]; ang=math.degrees(math.atan2(vy,abs(vx)+1e-3)); ro=max(-38,min(38,ang))*(-1 if flp else 1)
            if abs(vx)<30 and w<.3 or (n>.72 and m%4==1): po='bank'; 
        s=(.235+.20*max(0,n-.12))*(1-w)+SIT*1.04*w
        bird(S,f'{c}_{po}',x,y,s,flp,ro,z=900-700*n)
# ---------- the others ----------
def flaxwoman(S,p):
    z=20; b=int(round((p-1.125)*8)); n=b%12 if b>=0 else 99; quiet=p>=HARD+.125
    a=(100,96,70,40,14,0,0,0,0,-6,-6,54)[(n+0)%12] if n!=99 and not quiet else 0
    if n!=99 and quiet: a=0
    put(S,'wL_body',A(.5*sin(p*2.2)+(1.2 if a>60 else 0),1,1,300,1560),z)
    F=A(a*.45,1,1,368,1262); Hn=F@A(a*.55,1,1,424,1184); put(S,'wL_hand',Hn,z); put(S,'wL_fore',F,z)
SLOP=[]
def feeder(S,p):
    """she tips the basket: down, held, up again; the pigs' supper falls into the trough"""
    z=-30; k=pick(p,[(0,0),(.875,.5),(1.0,1),(2.125,.6),(2.25,.25),(2.875,.6),(3.0,1),(4.0,.5),(4.125,0)]); put(S,'wR',A(-1.0*k,1,1,2850,1735),z); B=A(-15*k,1,1,2694,1384,0,2*k)
    if k>=1:
        n=int(p*8)%3
        def f(c):
            r=np.random.RandomState(n+3)
            for i in range(8):          # slops: pale strokes, like the few the painter put there himself
                x=2626+r.uniform(-15,11); y=1484+r.uniform(0,22); l=r.uniform(26,48); pa=skia.Path(); pa.moveTo(x,y); pa.quadTo(x-7,y+l*.3,x-9-r.uniform(0,5),y+l)
                for col,w,a in(((92,88,86),4.4,.45),(((152,140,110),(128,120,102),(174,162,130))[i%3],2.3,.9)): c.drawPath(pa,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(col[0]/255,col[1]/255,col[2]/255,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
            for i in range(4): x=2606+r.uniform(-20,16); y=1540+r.uniform(-5,5); c.drawLine(x-7,y,x+5,y-1,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.62,.58,.47,.7),StrokeWidth=2.,StrokeCap=skia.Paint.kRound_Cap))
        ink(S,f,('slop',n),(2540,1440,2660,1620),z)
    put(S,'basket',B,z); put(S,'wR_h1',A(-1.*k,1,1,2850,1735),z); put(S,'wR_h2',B,z)
def hogs(S,p):
    for n,px,py,s in(('hog1',2440,1330,0),('hog2',2636,1335,1.7)): a=(0,0,5,5,0,-3,-3,0)[int(p*4+s*2)%8]; put(S,n,A(a,1,1,px,py,0,(0,0,6,6,2,0,0,0)[int(p*4+s*2)%8]),z=300)
def pigs(S,p):
    k=lambda s,q=1.:(0,1,1,0,-1,-1,0,0)[int(p*2*q+s)%8]
    for n,px,py,s,z in(('pigA',1400,985,0,1050),('pigB',1260,1095,3,740)): put(S,n,A(1.6*k(s),1,1,px,py),z)
    B=A(1.1*k(2),1,1,1935,1550); curl(S,B,(1925,1370),TC,tail(p,0),130); put(S,'pigC',B,130)
def pigD(S,p): B=A((0,0,1.5,1.5,0,0,-1,-1)[int(p*2+1)%8],1,1,2110,1740); curl(S,B,(2092,1646),TD,tail(p,2),-20); put(S,'pigD',B,-20)
TC=[(0,0),(-13,1),(-23,-7),(-18,-18),(-5,-21),(2,-13),(-7,-3),(-21,4),(-32,9)]; TD=[(0,0),(-13,6),(-25,2),(-28,-10),(-19,-19),(-7,-16),(-6,-6),(-17,2)]      # the two curls as painted, from the root
def tail(p,seed): u=(p+seed*.6)%2.5; return (0,1,0,-1,0,1,1,0)[int(u*8)] if u<1 else 0        # three quick wags in a second, then still
def curl(S,B,o,P,w,z):
    """a tail of one stroke: 0 the painter's curl, 1 flicked up and opened, -1 dropped"""
    a=rad((0,38,-26)[w]); k=(1.12,1.28,1.2)[w]; q=[]
    for i,(x,y) in enumerate(P): f=1+(.16*i/len(P) if w==1 else 0); x,y=x*k*f,y*k*(1. if w!=1 else .8); q.append(tr(B,(o[0]+x*cos(a)-y*sin(a),o[1]+x*sin(a)+y*cos(a))))
    def f(c):
        pa=skia.Path(); pa.moveTo(*q[0])
        for i in range(1,len(q)-1): pa.quadTo(*q[i],(q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2)
        pa.lineTo(*q[-1])
        for col,wd,al in(((98,78,60),5.6,.85),((132,102,70),3.0,.9)): c.drawPath(pa,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(col[0]/255,col[1]/255,col[2]/255,al),Style=skia.Paint.kStroke_Style,StrokeWidth=wd,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join))
    ink(S,f,('curl',P is TC,w,round(q[0][0],1),round(q[0][1],1)),(o[0]-75,o[1]-75,o[0]+40,o[1]+75),z)
def barnman(S,p):
    z=880; n=int(round((p-HITS[1][0])*8)); a=0
    if n>=0 and p<HARD+.3: a=(34,34,33,30,18,6,0,0,0,-3,-3,16)[(n+3)%12]
    put(S,'man_low',z=z); put(S,'man_up',A(a,1,1,2160,908),z)
def draw(S,t):
    p=step(t); e=ramp(t,.4,DUR-.4,ease=lambda u:u*u*(3-2*u)); S.camera(8*e,3*e,44*e)
    S.post.update(bloom=.10,vig=.16,paper=.22,grain=.012,contrast=1.10,sat=1.13,expo=1.07,gain=(1.05,1.,.945),sharpen=.18)
    plate(S,S.back,0,0,3160,905,2600,24,10); plate(S,S.mid,0,0,3160,1880,depth,80,60); shine(S,p); barnman(S,p)
    pigeons(S,p,'far'); x,y,w,h=S.J['dove']; plate(S,S.t_['dove'],x,y,w,h,lambda x,y:min(420.,float(np.interp(y,*zip(*YG)))+0.),4,24); hogs(S,p)
    pigs(S,p); flaxwoman(S,p); blue(S,p,t); red(S,p,t); straws(S,p); pigD(S,p); feeder(S,p); pigeons(S,p,'near')
