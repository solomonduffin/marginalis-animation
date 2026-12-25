"""s22: the grass that moves, drawn blade by blade in the painter's own way: dark upright hatching at the foot, single pale arcs above, dabs of flowers.
Two extra rows stand before his painted edge; each swing of the scythes lays one down, and at the end the meadow looks as he painted it."""
import math, random, skia, numpy as np
from kit import *
KS,CX,CY=.690,1606.,752.
SW=[.5,1.75]
LIGHT=[(142,160,108),(130,152,100),(152,166,114),(122,146,96)]; MID=[(72,116,74),(64,108,68),(82,124,80)]; DARK=[(38,80,44),(44,88,50),(34,72,42)]; DRY=[(176,176,116),(162,168,106),(150,160,102),(188,184,130)]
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
        for who,spans in (('red',((1392,1700),(1386,1800),(1380,1890))),('sec',((2700,3230),(2668,3230),(2640,3230)))):
            for i,(xa,xb) in enumerate(spans[:len(SW)]):
                y0=(1452,1417,1382)[i]; T=[]; x=xa
                while x<xb:
                    e=min(1,(x-xa+14)/60,(xb-x+14)/90 if who=='red' else 1); 
                    for kind,n in(('d',3),('m',1 if R.random()<.8 else 0),('l',1 if R.random()<.44 else 0)):
                        for _ in range(n):
                            y=y0+R.uniform(-9,9); h={'d':R.uniform(42,74),'m':R.uniform(60,92),'l':R.uniform(74,112)}[kind]*(.45+.55*e); T.append(dict(k=kind,x=x+R.uniform(-6,6),y=y,L=h,th=R.gauss(0,11),cu=R.choice((-1,1))*R.uniform(18,75 if kind=='l' else 34),w={'d':5.4,'m':3.8,'l':3.9}[kind]*R.uniform(.8,1.15),c=R.choice({'d':DARK,'m':MID,'l':LIGHT}[kind]),c2=R.choice(DRY if kind!='d' else MID),fl=(R.choice((PINK,YEL,YEL)) if kind=='l' and R.random()<.22 else None),r=R.random(),f=R.uniform(80,104),sq=R.uniform(.75,1.)))
                    x+=6.4
                T.sort(key=lambda b:(b['y'],{'d':0,'m':1,'l':2}[b['k']])); x0,x1=(1390,1780) if who=='red' else (2660,3010)
                for b in T: b['t']=SW[i]+.5+math.floor(max(0,min(1,(b['x']-x0)/(x1-x0)))*2.99)/8
                s.rows.append((who,i,T))
        s.edge=[]; x=905.
        while x<3230:   # pale arcs over his painted edge; they only sway
            y=np.interp(x,[905,1020,1120,1250,3230],[1130,1210,1265,1300,1300])+R.uniform(-34,30); 
            if not 1255<x<1395: s.edge.append(dict(x=x,y=float(y),L=R.uniform(58,100),th=R.gauss(0,12),cu=R.choice((-1,1))*R.uniform(25,85),w=R.uniform(3.4,4.6),c=R.choice(LIGHT+MID[:1]),fl=(R.choice((PINK,YEL)) if R.random()<.12 else None),r=R.random()))
            x+=R.uniform(8,20)
        s.fl=[dict(x=R.uniform(930,3200),y=(lambda u:880+u*u*330)(R.random()),c=R.choice((PINK,PINK,YEL,YEL,YEL,(214,208,178))),r=R.random()) for _ in range(150)]
        s.fl=[f for f in s.fl if not (1230<f['x']<1700 and f['y']<1120) and not (2200<f['x']<2650)]
    def wind(s,x,p,r):
        g=.6+.5*smooth(prog(p,3.75,5.0)); gust=sum(math.exp(-((x-(700+(p-t0)*1500))/330)**2) for t0 in(.1,5.4,7.0)); return g*(6.0*math.sin(x*.0052-p*2.1)+2.2*math.sin(x*.017-p*3.1+r*6))+17*gust+s.cut(x,p)      # a breath of wind runs over the meadow from left to right
    def cut(s,x,p):
        """the grass bows where the two blades pass and stands up again; none of it falls"""
        o=0.
        for t0 in SW:
            for x0,x1 in((1300,1560),(2720,2980)):
                for k,a in((0,.5),(1,.8),(2,1.),(3,.6),(4,.25)):
                    if abs(p-(t0+.5+k/8))<.01: o+=30*a*math.exp(-((x-lerp(x0,x1,min(1,k/2)))/130)**2)
        return o
    def row(s,c,pt,T,p,lying):
        for b in T:
            u=(p-b['t'])*8
            if (u>=2)!=lying: continue
            wd=s.wind(b['x'],p,b['r'])
            if u<0: ex,ey=blade(c,pt,b['x'],b['y'],b['L'],b['th']+wd,b['cu'],b['w'],b['c'],.34 if b['k']=='d' else .5 if b['k']=='m' else .82)
            else:   # struck, tipping, down
                q=min(3,int(u)); th=(34,66,b['f']-6,b['f'])[q]; dx=(10,34,48,52)[q]; dy=(-10,-8,4,8)[q]
                if b['k']=='d' and q>=2 and b['r']<.45: continue
                L=b['L']*(1,1,.92,.88)[q]; ex,ey=blade(c,pt,b['x']+dx,b['y']+dy+10*(b['r']-.5),L,th,(b['cu'] if q<2 else abs(b['cu'])*.35),b['w'],b['c2'] if q>=1 else b['c'],.95 if b['k']=='l' else .72)
            if b['fl'] and (u<2 or b['r']<.6): dab(c,pt,ex,ey,4.2,b['fl'],.85,b['r'])
    def paint(s,S,p,fn,z=40.,box=(860,1040,3240,1545)):
        x0,y0,x1,y1=box; cx,cy=(x0+x1)/2,(y0+y1)/2; pt=skia.Paint(AntiAlias=True)
        r=max(1.,S.ss); w,h=int((x1-x0)*KS*r),int((y1-y0)*KS*r); a=np.zeros((h,w,4),np.uint8); sf=skia.Surface(a); c=sf.getCanvas(); c.translate(w/2,h/2); c.scale(KS*r,KS*r); c.translate(-cx,-cy); fn(c,pt); sf.flushAndSubmit()
        g=s.grain(w,h,r); al=a[...,3].astype(np.float32)*g; rgb=a[...,:3].astype(np.float32)*(al/255)[...,None]*(.90+.14*g)[...,None]; o=np.dstack([np.minimum(rgb,al[...,None]),al])      # dry brush: the grain of his paint breaks the strokes; colours premultiplied
        if hasattr(S,'_gl'):
            if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: o=o[...,[2,1,0,3]]
            t=S._gl.texture((w,h),4,np.ascontiguousarray(o.astype(np.uint8)).tobytes()); t.repeat_x=t.repeat_y=False; t.build_mipmaps(); S.sprite(t,(cx-CX)*KS,(cy-CY)*KS,scale=1/r,z=z); t.release()
        else: S.sprite(o,(cx-CX)*KS,(cy-CY)*KS,scale=1/r,z=z)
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
    def cur(s,p): return sum(p>=v+1.0 for v in SW[:-1])
    def flowers(s,S,p,sun):
        def f(c,pt):
            for a in s.fl:
                sc=lerp(2.6,4.8,(a['y']-880)/330); dx=s.wind(a['x'],p,a['r'])*.35; k=sun*(.45+.55*smooth(prog(p,3.4+a['r']*1.4,4.6+a['r']*1.4))); col=tuple(int(min(255,v*(1+.16*k))) for v in a['c']); dab(c,pt,a['x']+dx,a['y'],sc*(1+.12*k),col,.88,a['r'])
        s.paint(S,p,f,z=430.,box=(900,860,3240,1240))
    def back(s,S,p):
        n=s.cur(p)
        def f(c,pt):
            for e in s.edge:
                if 1535<e['x']<1715: continue
                x,y=blade(c,pt,e['x'],e['y'],e['L'],e['th']+s.wind(e['x'],p,e['r']),e['cu'],e['w'],e['c'],.74)
                if e['fl']: dab(c,pt,x,y,4.,e['fl'],.85,e['r'])
        s.paint(S,p,f)
    def front(s,S,p):
        n=s.cur(p)
        def f(c,pt):
            for e in s.edge:
                if 1535<e['x']<1715: blade(c,pt,e['x'],e['y'],e['L'],e['th']+s.wind(e['x'],p,e['r']),e['cu'],e['w'],e['c'],.74)
        s.paint(S,p,f,box=(1340,1040,3240,1545))
def build(): return G()
