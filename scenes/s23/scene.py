"""s23 November, the yard. The November page of the Spinola Hours, alive for eight and a half seconds. All places are in pixels of the scan (canvas = scan from 1160,3720); at() turns them into stage units.
One event: a hard blow wakes the pigeons, they go round once and sit down again. The rest of the picture is the painting and holds still. What is heard is in NOTES.md."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import json,math,numpy as np,skia
DUR=8.5
C='assets/cut/s23/'; PL='assets/plates/s23/'; K=1920/2940.; VX,VY=1579.,945.          # what the camera frames at rest: 2940 px of the scan, centre VX,VY
HITS=[(.75,'blue'),(1.5,'red'),(2.25,'blue'),(3.0,'red'),(3.75,'blue')]; HARD=3.75
RX,BX,PX=-70,105,150          # the men stand a little further apart than on the page, so that the tools have room; the pig makes way
sin,cos=math.sin,math.cos; rad=math.radians
def setup(S):
    S.J=json.load(open(C+'parts.json')); S.MJ=json.load(open(C+'men.json')); S.BJ=json.load(open(C+'pig8/pig8.json')); S.t_={n:S.tex((PL if n=='dove' else C)+n+'.png') for n in('dove','corner','wR_edge','pigA','pigB','pigC','pigD','pigC_t','pigD_t')}
    S.back=S.tex(PL+'back.png'); S.mid=S.tex(PL+'mid.png'); S.gold=S.tex(PL+'gold.png'); S.men={n:S.tex(C+f'men/{n}.png') for n in S.MJ}; S.sit=[S.tex(C+f'pig8/p{i}.png') for i in range(NB)]
    S.bird={f'{c}_{p}':S.tex(C+f'birds/{c}_{p}.png') for c in('ash','white','umber','roux') for p in('open','up','mid','down','bank','land')}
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
def A(rot=0,px=0,py=0,dx=0,dy=0): r=rad(rot); c,s=cos(r),sin(r); return np.array([[c,-s,px+dx-(c*px-s*py)],[s,c,py+dy-(s*px+c*py)],[0,0,1.]])
STAGE=np.array([[K,0,-VX*K],[0,K,-VY*K],[0,0,1.]])
def lay(S,tex,x,y,M=None,z=0,**fx): S.sprite_m(tex,STAGE@(np.eye(3) if M is None else M)@np.array([[1,0,x],[0,1,y],[0,0,1.]]),z=z,**fx)
def ink(S,fn,key,box,z=0,**fx):
    """vector drawing in scan pixels inside box=(x0,y0,x1,y1)"""
    x0,y0,x1,y1=box; cx,cy=(x0+x1)/2,(y0+y1)/2
    def f(c): c.scale(K,K); c.translate(-cx,-cy); fn(c)
    S.draw2d(f,key=key,w=(x1-x0)*K+4,h=(y1-y0)*K+4,x=(cx-VX)*K,y=(cy-VY)*K,z=z,res=2,**fx)
# ---------- the two men: whole drawings (men.py) ----------
def nr(p,t0): return int(round((p-t0)*8))
CYC=('hit','rest','rest','rest','lift1','lift2','high','high','high','high2','high2','down')          # twelve poses: down, held; up, held
def drawing(p,who):
    if p>=(6.625 if who=='red' else 6.875): return 'look2'          # the last ones are coming down: the heads follow them a little
    if who=='blue':
        if p>=HARD:          # the hard one: held, then he straightens, step by step, and lifts his face
            m=nr(p,HARD); return 'hitH' if m<4 else 'rest' if m<5 else 'look1' if m<7 else 'look2' if m<9 else 'look3'
        if p>=2.25+.875: m=nr(p,HARD); return 'down' if m==-1 else 'up'          # he takes a longer breath and goes up on his toes
        n=nr(p,HITS[0][0]); return 'high' if n<-2 else 'high2' if n==-2 else CYC[n%12]
    if p>=HITS[3][0]+.125:
        m=nr(p,HARD); return 'rest' if m<5 else 'look1' if m<7 else 'look2' if m<9 else 'look3'
    n=nr(p,HITS[1][0]); return 'rest' if n<-8 else CYC[n%12]
def man(S,p,who,z):
    d=drawing(p,who); x,y,w,h=S.MJ[f'{who}_{d}']; dx=RX if who=='red' else BX
    for fx,fy,fw in ([(1000,1652,64),(1196,1664,72)] if who=='red' else [(1450,1598,70),(1590,1648,92)]): S.points([[(fx+dx-VX)*K,(fy-VY)*K]],[[fw*K*2.1,15]],[(.10,.07,.05,.34)],z=z)
    if (who=='red' and d in('hit','rest','look1','look2','look3')) or (who=='blue' and d in('hit','hitH','rest','look1','look2','look3')): tx,ty=(1318,1706) if who=='red' else (1740,1612); S.points([[(tx+dx-VX)*K,(ty-VY)*K]],[[120*K*1.6,14]],[(.12,.09,.05,.30)],z=z)
    lay(S,S.men[f'{who}_{d}'],x+dx,y,z=z)
# ---------- straw ----------
def shine(S,p):
    """the painter's own gold strokes in the straw catch the light; every blow wakes them for a moment"""
    a=.22
    for t0,_ in HITS:
        n=nr(p,t0)
        if 0<=n<5: a+=(.34 if t0==HARD else .20)*(1-n/5.)
    plate(S,S.gold,0,0,3160,1880,depth,80,60,opacity=a,blend='add')
def straws(S,p,back):
    """ears and stalks jump where the tool comes down, fall in a bow and stay where they fall for a while"""
    for i,(t0,who) in enumerate(HITS):
        n=nr(p,t0); hard=t0==HARD
        if not 0<=n<(16 if hard else 9): continue
        cx,cy=(1322+RX,1694) if who=='red' else (1742+BX,1606); r=np.random.RandomState(20+i); N=46 if hard else 17; q=[]; T=n/8.+.045
        for k in range(N):
            a=-1.57+(-1 if k%2 else 1)*r.uniform(.25,1.32); v=r.uniform(330,760)*(1.5 if hard else 1.); x0=cx+r.uniform(-42,42)+cos(a)*34; y0=cy+r.uniform(-14,14)+sin(a)*12; land=cy+r.uniform(-26,40); ro=r.uniform(0,360); r.uniform(-420,420); l=r.uniform(11,30); m=r.randint(4); g=2500.; vy=sin(a)*v; vx=cos(a)*v*.58; tl=(-vy+math.sqrt(max(0,vy*vy+2*g*(land-y0))))/g if land>y0 or vy<0 else 0; u=min(T,tl); fl=T>=tl
            if (k%2==0)!=back: continue
            if fl and n>(5 if hard else 3)+k%4: continue          # it is one of the many on the floor again
            if fl and not back and who=='blue' and x0+vx*u<cx-70: continue          # none lies on his shoe
            an=math.degrees(math.atan2(vy+g*u,vx))+(ro%36-18)          # a stalk flies along its own way, it does not stand upright
            q.append((x0+vx*u,y0+vy*u+g*u*u/2,((x0-cx)*.35+ro%26-13) if fl else an,l,m,fl))
        def f(c,q=q):
            for x,y,ro,l,m,fl in q:
                c.save(); c.translate(x,y); c.rotate(ro); b=l*(.10+.20*((l*3.7)%1))*(1 if m%2 else -1); th=.8+.5*((l*7.3)%1)
                for col,w,o,al in(((104,90,66),2.4,.7,.30 if fl else .42),(((146,128,90),(164,146,108),(126,108,74),(186,170,132))[m],1.7,-.1,.95),((206,192,156),.7,-.7,.0 if fl else .45)):
                    pa=skia.Path(); pa.moveTo(-l/2,o); pa.quadTo(0,b+o,l/2,o+.4*b); c.drawPath(pa,skia.Paint(AntiAlias=True,Color4f=skia.Color4f((col[0]/255)**1.9,(col[1]/255)**1.72,(col[2]/255)**1.9,al),Style=skia.Paint.kStroke_Style,StrokeWidth=w*th,StrokeCap=skia.Paint.kRound_Cap))
                if m==1:          # an ear
                    for e in range(4): c.drawOval(skia.Rect.MakeXYWH(l/2-4+e*3.,-2+(e%2)*1.8,5.2,2.5),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.38,.31,.13,.95)))
                c.restore()
        if q: ink(S,f,('straw',i,n,back),(cx-620,cy-760,cx+620,cy+130),20 if back else 60)
# ---------- the pigeons ----------
# where they sit = where he painted them (assets/cut/s23/pig8). Colour of the flying drawing, and when each one goes: three first, the others after them
NB=23
COLS=['roux','ash','ash','white','umber','umber','white','white','umber','umber','umber','white','umber','roux','roux','ash','ash','ash','roux','roux','white','white','white']
ORD=[4,5,3, 6,2, 8,7,10, 1,11,0,12, 9,13,15,16, 14,17,20, 21,18,22, 19]          # from the ridge above the blow outwards
GO={}; _t=[3.875]*3+[4.0]*2+[4.125]*3+[4.25]*4+[4.375]*4+[4.5]*3+[4.625]*3+[4.75]
for _i,_n in enumerate(ORD): GO[_n]=_t[_i]
LAST=3                                                     # the white one on the ridge comes home last
LAND={n:6.25+.125*(k*8//NB) for k,n in enumerate(ORD)}; LAND[LAST]=7.5          # home in the same order, two or three on every pose
CX,CY,AX=2075.,300.,655.
def orbit(f):
    """f in degrees round the dovecote and over the yard: 0 = right, 90 = near us, 180 = left, 270 = behind. x, y, nearness 0..1"""
    a=rad(f); n=(sin(a)+1)/2; return CX+AX*cos(a),CY+(325*sin(a) if sin(a)>0 else 92*sin(a))-30*cos(a),n
sm=lambda u:u*u*(3-2*u)
def seat(S,i): x,y,w,h=S.BJ[f'p{i}'][:4]; return x+w/2.,y+h/2.
def fly(S,i,p):
    """place, nearness of bird i in the air; w = how much it still belongs to its seat"""
    sx,sy=seat(S,i); t0,t1=GO[i],LAND[i]; u=max(0.,min(1.,(p-t0)/(t1-t0))); lane=((i*.618034+.3)%1*2-1); late=((i*.7548777+.1)%1*2-1); hump=sin(math.pi*u)**.6
    f=238+(sx-1900)/900*22-360*(u*.90+.10*u*u)+late*21*hump; x,y,n=orbit(f); k=1+.21*lane*hump; x=CX+(x-CX)*k; y=CY+(y-CY)*k+(lane*46+26*sin(i*2.4))*hump
    a=sm(max(0.,1-(p-t0)/.6)); b=sm(max(0.,1-(t1-p)/.65)); w=max(a,b)
    if b>a: x,y=x*(1-b)+sx*b,y*(1-b)+(sy-10-54*(1-b))*b
    else: x,y=x*(1-a)+(sx-26*(1-a))*a,y*(1-a)+(sy-64*(1-a))*a
    return x,y,n*(1-w)+.2*w,w
def flock(S,p):
    """places of all birds in the air; they keep clear of one another (no two wings in one spot)"""
    L=[i for i in range(NB) if GO[i]<=p<LAND[i]]
    if not L: return {}
    Q=[fly(S,i,p) for i in L]; q=np.array([a[:2] for a in Q],float); fr=np.array([1-a[3] for a in Q])[:,None]*.5
    for _ in range(14):
        d=q[:,None]-q[None]; d[...,1]*=1.25; l=np.sqrt((d**2).sum(-1))+1e-3; f=np.clip(74-l,0,None)/2; np.fill_diagonal(f,0); q+=((d/l[...,None])*f[...,None]).sum(1)*fr
    return {i:(q[k,0],q[k,1],Q[k][2],Q[k][3]) for k,i in enumerate(L)}
def pigeons(S,p,layer):
    """layer 'far' is painted before the dovecote, 'near' after it"""
    F=flock(S,p)
    for i in range(NB):
        sx,sy=seat(S,i); dov=i in(15,16,17,18,19,20,21,22); t0,t1=GO[i],LAND[i]
        if p<t0 or p>=t1:
            if layer!=('near' if dov else 'far'): continue
            x,y=S.BJ[f'p{i}'][:2]; hop=0
            if t0-p<=.125 and p>=HARD-.01: hop=-5          # he draws himself up
            if 0<=p-t1<.125: hop=-6
            lay(S,S.sit[i],x,y+hop,z=near(sx,sy) if dov else depth(sx,sy)); continue
        x,y,n,w=F[i]; x2,y2=fly(S,i,min(p+.05,t1))[:2]; x1,y1=fly(S,i,p)[:2]; vx,vy=x2-x1,y2-y1; lay_='near' if n>.5 or (dov and w>.3) else 'far'
        if lay_!=layer: continue
        m=nr(p,t0)+i%4; right=vx>0; ro=0; q=.92+.16*((i*.4142)%1); k=.215
        if t1-p<=.13: po='land'
        elif p-t0<.12: po='open'; right=i%2==0
        else:
            po=('up','mid','down','mid')[m%4]; ro=max(-30,min(30,math.degrees(math.atan2(vy,abs(vx)+1e-3))))*(1 if right else -1)*.8+5*sin(i*3.1)
            if (n>.6 and (m+i)%8==1) or (abs(vx)<9 and w<.3 and m%2): po='bank'
        s=(k+.085*max(0,n-.2)-.03*(n<.3))*q; s*=1+(.38*(1-.6*w)*max(0.,min(1.,(p-6.)/.75)) if i==LAST else 0); fx=dict(tint=(.80,.785,.765) if i!=LAST else (1.,.985,.96),contrast=.9) if COLS[i]=='white' else {}; S.sprite(S.bird[f'{COLS[i]}_{po}'],(x-VX)*K,(y-VY)*K,scale=s*K,rot=ro,flip=not right,z=900-650*n,anchor=(.5,.5),**fx)
# ---------- the pigs: they only breathe, and now and then one shifts its weight ----------
def pigs(S,p):
    k=lambda s:(0,0,1,1,1,0,0,0,0,-1,-1,0)[int(p*2+s)%12]; J=S.J
    for n,px,py,s,z in(('pigA',1400,985,2,1050),('pigB',1260,1095,8,740)): lay(S,S.t_[n],*J[n][:2],M=A(1.2*k(s),px,py),z=z)
def pigC(S,p):
    M=A(.8*(0,0,1,1,1,0,0,0,0,-1,-1,0)[int(p*2+4)%12],1935+PX,1550,PX,-6); S.points([[(2060+PX-VX)*K,(1548-VY)*K]],[[320*K,16]],[(.10,.08,.06,.26)],z=130); lay(S,S.t_['pigC'],*S.J['pigC'][:2],M=M,z=130); lay(S,S.t_['pigC_t'],*S.J['pigC_t'][:2],M=M,z=130)
def pigD(S,p):
    M=np.eye(3)
    for n in('pigD','pigD_t'): lay(S,S.t_[n],*S.J[n][:2],M=M,z=60)
def draw(S,t):
    p=step(t); e=ramp(t,.4,DUR-.4,ease=lambda u:u*u*(3-2*u)); S.camera(8*e,3*e,44*e)
    S.post.update(bloom=.08,vig=.16,paper=.16,grain=.006,contrast=1.09,sat=1.08,expo=1.07,gain=(1.0,1.,1.0),sharpen=.18)
    plate(S,S.back,0,0,3160,905,2600,24,10); plate(S,S.mid,0,0,3160,1880,depth,80,60); shine(S,p); pigeons(S,p,'far')
    x,y,w,h=S.J['dove']; plate(S,S.t_['dove'],x,y,w,h,near,24,30); pigs(S,p); pigC(S,p); pigD(S,p); x,y,w,h=S.J['wR_edge']; plate(S,S.t_['wR_edge'],x,y,w,h,near,12,20); x,y,w,h=S.J['corner']; plate(S,S.t_['corner'],x,y,w,h,near,24,30)
    straws(S,p,True); man(S,p,'blue',45); man(S,p,'red',35); straws(S,p,False); pigeons(S,p,'near')
