"""s22: the grass that moves, drawn blade by blade in the painter's own way: dark upright hatching at the foot, single pale arcs above, dabs of flowers.
Before his painted edge stand more rows of his own painted grass (bake_v3.py). Every stroke of a scythe takes one of them away; the blades drawn here tip over at that moment and stay lying as a swath."""
import math, random, skia, numpy as np
from kit import *
KS,CX,CY=.690,1606.,752.
RS=[.125,1.625,3.125,3.125]             # the red man's blade starts through the grass; the third stroke takes the last two rows. He stands from 4.0 to 7.5
BS=[.75,2.25,3.75,5.25,6.75,8.25]      # the second man, half a cycle later, without a stop; the cut falls into the last stroke
RB=[1462,1426,1390,1354]; BB=[1466,1444,1421,1399,1376,1354]      # where the rows stand (bake_v3.py)
LIGHT=[(142,160,108),(130,152,100),(152,166,114),(122,146,96)]; MID=[(72,116,74),(64,108,68),(82,124,80)]; DARK=[(38,80,44),(44,88,50),(34,72,42)]; DRY=[(176,176,116),(162,168,106),(150,160,102),(188,184,130)]
SX=-100.      # the second man and his grass stand this much nearer to the middle than painted
HX=2000.      # here the hare comes out of the grass
PINK=(176,86,94); YEL=(214,196,122)
def blade(c,pt,x,y,L,th,curl,w,col,al):
    """tapering stroke: th lean from upright (deg, right positive), curl bends the tip further"""
    a=math.radians(th); b=math.radians(th+curl); mx,my=x+L*.55*math.sin(a),y-L*.55*math.cos(a); ex,ey=mx+L*.55*math.sin(b),my-L*.55*math.cos(b); nx,ny=math.cos(a)*w*.5,math.sin(a)*w*.5
    q=skia.Path(); q.moveTo(x-nx*.3,y-ny*.3); q.quadTo(mx-nx*1.35,my-ny*1.35,ex,ey); q.quadTo(mx+nx*1.35,my+ny*1.35,x+nx*.3,y+ny*.3); q.close(); pt.setColor(skia.Color(*col,int(al*255))); c.drawPath(q,pt); return ex,ey
def dab(c,pt,x,y,r,col,al=1.,k=0):
    """two or three touches of a small brush"""
    R=random.Random(int(k*9973)+7); pt.setColor(skia.Color(*col,int(al*255)))
    for i in range(3):
        a=R.uniform(0,6.28); d=r*R.uniform(.2,.75); w,h=r*R.uniform(.7,1.25),r*R.uniform(.5,.95); c.save(); c.translate(x+d*math.cos(a),y+d*math.sin(a)*.8); c.rotate(R.uniform(-50,50)); c.drawOval(skia.Rect.MakeXYWH(-w*.75,-h*.75,w*1.5,h*1.5),pt); c.restore()
class G:
    def __init__(s):
        R=random.Random(22); s.rows=[]; s.gc={}
        for who,S0,B0,xa,xb,x0,x1 in(('red',RS,RB,1400,1880,1384,1870),('sec',BS,BB,2660,3230,2650,2990)):
            for i,y0 in enumerate(B0):
                T=[]; x=xa
                xb+=R.randint(-26,26)
                while x<xb:
                    e=min(1,(x-xa+14)/60,(xb-x+14)/110 if who=='red' else 1)
                    for kind,n in(('d',2),('m',1 if R.random()<.8 else 0),('l',1 if R.random()<.55 else 0)):
                        for _ in range(n):
                            y=y0+R.uniform(-9,9); h={'d':R.uniform(42,74),'m':R.uniform(60,92),'l':R.uniform(74,112)}[kind]*(.45+.55*e); T.append(dict(k=kind,x=x+R.uniform(-6,6),y=y,L=h,th=R.gauss(0,11),cu=R.choice((-1,1))*R.uniform(18,75 if kind=='l' else 34),w={'d':5.4,'m':3.9,'l':4.3}[kind]*R.uniform(.8,1.2),c=R.choice({'d':DARK,'m':MID,'l':LIGHT}[kind]),c2=R.choice(DRY if kind!='d' else MID),fl=(R.choice((PINK,YEL,YEL)) if kind=='l' and R.random()<.22 else None),r=R.random(),f=R.uniform(80,104)))
                    x+=7.
                T.sort(key=lambda b:(b['y'],{'d':0,'m':1,'l':2}[b['k']]))
                for b in T: b['t']=S0[i]+math.floor(max(0,min(1,(b['x']-x0)/(x1-x0)))*2.99)/8
                s.rows.append((who,i,T))
        s.wall=[dict(x=R.uniform(1876,2690),y=1462+R.uniform(-60,6),L=R.uniform(62,112),th=R.gauss(0,12),cu=R.choice((-1,1))*R.uniform(25,85),w=R.uniform(3.4,4.6),c=R.choice(LIGHT+MID[:1]),fl=(R.choice((PINK,YEL)) if R.random()<.10 else None),r=R.random()) for _ in range(90)]; s.wall=[e for e in s.wall if e['x']<2585]; s.wall.sort(key=lambda e:e['y'])
        s.edge=[]; x=905.
        while x<3230:   # pale arcs over his painted edge; they only sway
            y=np.interp(x,[905,1020,1120,1250,3230],[1130,1210,1265,1300,1300])+R.uniform(-34,30); 
            if not 1255<x<1395: s.edge.append(dict(x=x,y=float(y),L=R.uniform(58,100),th=R.gauss(0,12),cu=R.choice((-1,1))*R.uniform(25,85),w=R.uniform(3.4,4.6),c=R.choice(LIGHT+MID[:1]),fl=(R.choice((PINK,YEL)) if R.random()<.12 else None),r=R.random()))
            x+=R.uniform(8,20)
        s.fl=[dict(x=R.uniform(930,3200),y=(lambda u:880+u*u*330)(R.random()),c=R.choice((PINK,PINK,YEL,YEL,YEL,(214,208,178))),r=R.random()) for _ in range(150)]
        s.fl=[f for f in s.fl if not (1230<f['x']<1700 and f['y']<1120) and not (2200<f['x']<2650)]
    def wind(s,x,p,r):
        gust=sum(math.exp(-((x-(700+(p-t0)*1500))/330)**2) for t0 in(-.6,1.9,4.2,7.0)); return 6.0*math.sin(x*.0052-p*2.1)+2.2*math.sin(x*.017-p*3.1+r*6)+15*gust+s.hare(x,p)*(1 if r<.5 else -1)      # breaths of wind run over the meadow from left to right
    def hare(s,x,p):
        """the grass shakes where the hare runs under it, from the second man's blade to the place where it breaks out; it swings on for a moment"""
        p+=.5      # version 4: hare and grass come half a second earlier
        if not 4.99<=p<6.3: return 0.
        c=lerp(2440,HX,min(1,(p-5.)/.45)); return 50*math.exp(-((x-c)/95)**2)*(1 if p<5.45 else .55 if p<5.8 else 1.2 if p<5.95 else -.7 if p<6.05 else .4 if p<6.2 else -.2)
    def row(s,c,pt,T,p,what):
        """what: 'lying' the swath, 'up' what stands or is falling (behind the scythe), 'over' the few falling blades that cross it"""
        for b in T:
            u=(p-b['t'])*8; few=0<=u<2 and b['r']<.2
            if ('lying' if u>=2 else 'over' if few else 'up')!=what: continue
            wd=s.wind(b['x'],p,b['r'])
            if u<0:
                if b['k']=='d' or (b['k']=='m' and b['r']<.6): continue      # the painted rows stand there
                ex,ey=blade(c,pt,b['x'],b['y'],b['L'],b['th']+wd,b['cu'],b['w'],b['c'],.72)
            else:   # struck, tipping, down
                q=min(3,int(u)); th=(34,66,b['f']-6,b['f'])[q]; dx=(10,34,48,52)[q]; dy=(-10,-8,4,8)[q]
                if b['k']=='d' and q>=2 and b['r']<.45: continue
                L=b['L']*(1,1,.92,.88)[q]; ex,ey=blade(c,pt,b['x']+dx,b['y']+dy+10*(b['r']-.5),L,th,(b['cu'] if q<2 else abs(b['cu'])*.35),b['w'],b['c2'] if q>=1 else b['c'],.95 if b['k']=='l' else .72)
            if b['fl'] and (u<2 or b['r']<.6): dab(c,pt,ex,ey,4.2,b['fl'],.85,b['r'])
    def paint(s,S,p,fn,z=40.,box=(860,1040,3240,1545),dx=0.):
        x0,y0,x1,y1=box; cx,cy=(x0+x1)/2,(y0+y1)/2; pt=skia.Paint(AntiAlias=True)
        r=max(1.,S.ss); w,h=int((x1-x0)*KS*r),int((y1-y0)*KS*r); a=np.zeros((h,w,4),np.uint8); sf=skia.Surface(a); c=sf.getCanvas(); c.translate(w/2,h/2); c.scale(KS*r,KS*r); c.translate(-cx,-cy); fn(c,pt); sf.flushAndSubmit()
        g=s.grain(w,h,r); al=a[...,3].astype(np.float32)*g; rgb=a[...,:3].astype(np.float32)*(al/255)[...,None]*(.90+.14*g)[...,None]; o=np.dstack([np.minimum(rgb,al[...,None]),al])      # dry brush: the grain of his paint breaks the strokes; colours premultiplied
        if hasattr(S,'_gl'):
            if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: o=o[...,[2,1,0,3]]
            t=S._gl.texture((w,h),4,np.ascontiguousarray(o.astype(np.uint8)).tobytes()); t.repeat_x=t.repeat_y=False; t.build_mipmaps(); S.sprite(t,(cx-CX+dx)*KS,(cy-CY)*KS,scale=1/r,z=z); t.release()
        else: S.sprite(o,(cx-CX+dx)*KS,(cy-CY)*KS,scale=1/r,z=z)
    def grain(s,w,h,r):
        k=(w,h)
        if k not in s.gc:
            import cv2; R=np.random.RandomState(3); n=cv2.GaussianBlur(R.normal(0,1,(h,w)).astype(np.float32),(0,0),.55*r); n/=n.std(); m=cv2.GaussianBlur(R.normal(0,1,(h,w)).astype(np.float32),(0,0),2.6*r); m/=m.std(); s.gc[k]=np.clip(.80+.17*n+.12*m,.25,1.)
        return s.gc[k]
    def tail(s,S,p,z):
        """the grey's tail: hangs behind the bay's neck, flicks up twice"""
        u=[p-t for t in(.75,5.0)]; q=max([int(round(v*8)) for v in u if 0<=v<1.25] or [-1]); a,cu=((.0,-34),(.30,-20),(.62,8),(.86,44),(.92,62),(.74,20),(.46,-16),(.22,-34),(.08,-40),(.0,-34))[q] if 0<=q<10 else (0,-34)
        def f(c,pt):
            R=random.Random(5)
            for i in range(84): u=i/83; blade(c,pt,462+R.uniform(-6,6),892+u*34,R.uniform(118,182)*(1-.3*abs(u-.5)),-(172-100*a)+(u-.5)*34+R.uniform(-5,5),cu+(u-.5)*16,R.uniform(4.5,8.),R.choice(((176,162,136),(196,184,158),(150,136,112),(126,112,92))),.92)
        s.paint(S,p,f,z=z,box=(300,740,560,1080))
    def tuft(s,S,p,x,y,seed):
        """a few blades out of which a butterfly comes"""
        def f(c,pt):
            R=random.Random(seed)
            for i in range(17): X=x+R.uniform(-34,34); blade(c,pt,X,y+R.uniform(-6,8),R.uniform(52,96),R.gauss(0,13)+s.wind(X,p,.5),R.choice((-1,1))*R.uniform(18,60),R.uniform(3.4,5.2),R.choice(LIGHT[:2]+MID+DARK[:1]),.92)
        s.paint(S,p,f,box=(int(x)-140,int(y)-150,int(x)+140,int(y)+30))
    def flowers(s,S,p,sun):
        def f(c,pt):
            for a in s.fl:
                sc=lerp(2.6,4.8,(a['y']-880)/330); dx=s.wind(a['x'],p,a['r'])*.35; k=sun*(.45+.55*smooth(prog(p,3.4+a['r']*1.4,4.6+a['r']*1.4))); col=tuple(int(min(255,v*(1+.16*k))) for v in a['c']); dab(c,pt,a['x']+dx,a['y'],sc*(1+.12*k),col,.88,a['r'])
        s.paint(S,p,f,z=430.,box=(900,860,3240,1240))
    def arcs(s,c,pt,E,p):
        for e in E:
            x,y=blade(c,pt,e['x'],e['y'],e['L'],e['th']+s.wind(e['x'],p,e['r']),e['cu'],e['w'],e['c'],.74)
            if e['fl']: dab(c,pt,x,y,4.,e['fl'],.85,e['r'])
    def back(s,S,p):
        E=[e for e in s.edge if e['x']<1390]; s.paint(S,p,lambda c,pt:s.arcs(c,pt,E,p),box=(860,1000,1440,1400))
    def mid(s,S,p): s.paint(S,p,lambda c,pt:s.arcs(c,pt,s.wall,p),box=(1800,1260,2760,1500))
    def front(s,S,p,who,what):
        """far rows before near ones. The scythe always lies before the grass that still stands: it cuts the nearest row first"""
        R=[(i,T) for w,i,T in s.rows if w==who][::-1]
        def f(c,pt):
            for i,T in R: s.row(c,pt,T,p,what)
        s.paint(S,p,f,box=(1340,1180,2140,1545) if who=='red' else (2560,1180,3440,1545),dx=0. if who=='red' else SX)
    def shin(s,S,p):
        """single long blades before red's rear leg, which goes down into the grass"""
        if not hasattr(s,'sh'): R=random.Random(41); s.sh=sorted([dict(x=R.uniform(1500,1712),y=R.uniform(1236,1312),L=R.uniform(50,112),th=R.gauss(0,15),cu=R.choice((-1,1))*R.uniform(20,85),w=R.uniform(3.6,5.6),c=R.choice(LIGHT+LIGHT+MID+DARK),fl=None,r=R.random()) for _ in range(110)],key=lambda e:e['y'])
        s.paint(S,p,lambda c,pt:s.arcs(c,pt,s.sh,p),box=(1400,1080,1820,1320))
    def burst(s,S,p,t0):
        """stalks that the hare throws up when it leaps out of the grass"""
        n=int(round((p-t0)*8))
        if not 0<=n<5: return
        def f(c,pt):
            R=random.Random(77)
            for i in range(26): vx=R.uniform(-46,26); vy=R.uniform(-62,-22); r0=R.uniform(-60,60); q=n+.6; blade(c,pt,HX-60+R.uniform(-60,60)+vx*q,1340+R.uniform(-20,20)+vy*q+9.5*q*q,R.uniform(26,50),r0+n*R.uniform(-60,60),R.uniform(-40,40),R.uniform(3.4,5.2),R.choice(DRY+LIGHT),.95)
        s.paint(S,p,f,box=(1600,1020,2400,1545))
    def drops(s,S,q):
        """what he spills when the hare runs between his legs"""
        n=int(round(q*8))
        def f(c,pt):
            R=random.Random(12)
            for i in range(20): vx=R.uniform(-34,30); vy=R.uniform(-34,-8); m=n+.7; x=1470+R.uniform(-14,14)+vx*m; y=742+vy*m+13*m*m; r=R.uniform(4.,7.5); a=math.degrees(math.atan2(vy+26*m,vx)); c.save(); c.translate(x,y); c.rotate(a); pt.setColor(skia.Color(58,92,120,235)); c.drawOval(skia.Rect.MakeXYWH(-r*1.7-1,-r*.7-1,r*3.4+2,r*1.4+2),pt); pt.setColor(skia.Color(214,230,232,245)); c.drawOval(skia.Rect.MakeXYWH(-r*1.7,-r*.7,r*3.4,r*1.4),pt); c.restore()
        s.paint(S,0,f,box=(1200,480,1760,1200))
    def fringe(s,S,p,x,y=1482,half=210,n=84,L=(44,96)):
        """the feet of the grass in front of the hare while it is still in it"""
        def f(c,pt):
            R=random.Random(int(p*8))
            for i in range(n): X=x+R.uniform(-half,half); blade(c,pt,X,y+R.uniform(-10,8),R.uniform(*L),R.gauss(0,14)+s.wind(X,p,.3)*.5,R.choice((-1,1))*R.uniform(18,70),R.uniform(3.6,5.6),R.choice(LIGHT+MID+DARK),.9)
        s.paint(S,p,f,box=(int(x)-260,1340,int(x)+260,1545))
    def feet(s,S,p,x,y):
        """short stubble that stands still in the meadow, before the feet of the running hare"""
        if not hasattr(s,'st'): R=random.Random(91); s.st=[dict(x=R.uniform(-200,2100),y=R.uniform(-8,10),L=R.uniform(16,40),th=R.gauss(0,20),cu=R.choice((-1,1))*R.uniform(20,70),w=R.uniform(3.4,5.),c=R.choice(LIGHT[:2]+MID+DARK)) for _ in range(620)]
        def f(c,pt):
            for e in s.st:
                k=1-abs(e['x']-x)/215
                if k>0: blade(c,pt,e['x'],y+e['y'],e['L']*min(1,k*4),e['th'],e['cu'],e['w'],e['c'],.9)
        s.paint(S,p,f,box=(int(x)-260,int(y)-90,int(x)+260,int(y)+30))
def build(): return G()
