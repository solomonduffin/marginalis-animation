"""s27: the one leading shape: a crest of CRUSHED paper that runs through the land from left to right. Not a fan: some thirty torn pieces of very different size and of three lands, thrown over each other along one curling line, every one with its own crooked creases. Drawn with paper3.Paper.
   W=Wave(S,R); W.draw(t,x,y,k,level,big=1)  x,y = its foot, k 0..1 how high;  W.top(u) = a point on its back (0 tail .. 1 tip) for those who ride on it"""
import numpy as np,math
from paper3 import sheet,tearmap
from kit.engine import F
from kit.motion import lerp
OUT=np.array([(-1180,40),(-980,-14),(-780,-96),(-600,-206),(-440,-330),(-290,-460),(-130,-570),(60,-650),(240,-655),(390,-580),(478,-450),(486,-318),(428,-226),(340,-206)],float)
INN=np.array([(-1160,170),(-960,170),(-740,170),(-520,170),(-330,170),(-180,160),(-60,100),(0,-60),(60,-200),(140,-320),(220,-390),(300,-380),(336,-330),(318,-262)],float)
def on(P,q): q=min(.9999,max(0,q))*(len(P)-1); j=int(q); return P[j]+(P[j+1]-P[j])*(q-j)
P2='assets/plates/s02/'; TEX=dict(W=('water2.png',2900.,.22,.98,175.),F=('field3.png',1350.,.40,.98,220.),M=('meadow2.png',3300.,.56,.99,230.))          # small brush strokes: the pieces are never enlarged past their own pixels
# where on the line, how deep under it, width, height, turn, land; big ones first, they lie below
BIG=[(.58,.62,1080,620,-9,'F'),(.36,.72,900,480,-20,'M'),(.06,.40,430,230,-8,'F'),(.17,.55,620,330,-24,'M'),(.90,.30,210,300,118,'F'),(.80,.35,260,400,64,'W'),(.70,.40,330,520,30,'F'),(.30,.50,400,520,-32,'F'),(.44,.62,700,470,-16,'M'),(.57,.45,330,690,10,'F'),(.50,.30,300,560,-24,'W'),(.36,.80,500,300,9,'F'),(.62,.80,360,420,20,'M'),(.24,.85,560,260,-5,'M'),(.76,.12,300,330,52,'M')]
class Wave:
    def __init__(w,S,R):
        w.S,w.R=S,R; r=np.random.RandomState(27); w.L=[]; w.last=(0,0,1,1); rows=list(BIG)
        for i in range(5): rows.append((.20+.62*(i+r.uniform(0,.8))/5,r.uniform(-.06,.05),r.uniform(90,250),r.uniform(170,460),r.uniform(-38,30)+60*max(0,(i-4)/4),'FMWFMFWM'[i]))          # splinters that stand up out of the crest
        for i in range(14): rows.append((r.uniform(.05,.95),r.uniform(0,.8),r.uniform(36,110),r.uniform(40,120),r.uniform(-90,90),'FMFWMF'[i%6]))
        w.FR=[]; fr=[(-60,150,470,240,-13,'M'),(200,170,330,290,16,'F'),(-380,250,400,270,-24,'F'),(20,300,560,260,6,'M')]
        for i,(q,v,bw,bh,ro,tx) in enumerate(rows+fr):
            f,tw,v0,v1,th=TEX[tx]; pn=max(48,min(bw,bh)*r.uniform(.34,.62)); g=sheet((-bw/2,-bh/2,bw/2,bh/2),pn,pn*r.uniform(1.,1.7),9999,int(r.randint(9999)),slant=r.uniform(.6,1.5),jag=.34); X,Y=g.V[:,0].copy(),g.V[:,1].copy(); yy=Y/bh; xx=X/bw
            k=min(1.,bh/th); UV=np.stack([r.uniform(.12,.6)+X/tw,v0+(v1-v0)*((yy+.5)*k+(1-k)*r.rand())],1)
            X=X*(1+r.uniform(-.25,1.25)*yy)+bh*r.uniform(-.45,.45)*yy+bw*.13*np.sin(yy*7+i); Y=Y*(1+r.uniform(-.7,.7)*xx)+bh*.11*np.sin(xx*8+i*2)          # no piece is a rectangle: tapered, skewed, with bent sides
            g.V[:,0],g.V[:,1]=X,Y; (w.L if i<len(rows) else w.FR).append(dict(t=S.tex(P2+f),g=g,dm=tearmap(S._gl,g,pad=1),UV=UV,q=q,v=v,ro=ro,s=max(bw,bh),r=r.rand(4),tn=r.uniform(.84,1.08)))
    def draw(w,t,x,y,k,level,emb=0.,hx=None,big=1.):
        if k<=.02: return
        s=(.35+.65*k)*big; w.last=(x,y,s,k); u=t*5; ky=k**.6
        for i,c in enumerate(w.L):
            r=c['r']; g=c['g']; q=c['q']; loose=1 if c['s']<200 else .45; c0=on(OUT,q)*(1-c['v'])+on(INN,q)*c['v']; e=max(0,(q-.6)/.4); a=math.radians(c['ro']+loose*13*math.sin(u*(.8+r[0])+r[1]*9)+e*14*math.sin(u)); px=c0[0]+loose*26*math.sin(u*1.3+r[2]*9); py=c0[1]*(ky if c0[1]<0 else 1)+loose*24*math.sin(u*1.7+r[3]*9)-e*20*math.sin(u); op=.45+.55*k; X=g.V[:,0]+g.jit[:,0]*7; Y=(g.V[:,1]+g.jit[:,1]*7)*op; co,si=math.cos(a),math.sin(a); z=20-i*4.; m=(F+z)/F
            Wd=np.stack([(x+(px+co*X-si*Y)*s)*m,(y+(py+si*X+co*Y)*s)*m,z-g.sig*min(62,c['s']*.2)*k],1); top=float(np.clip(1.15-c['v']*1.5,0,1)*np.clip((q-.12)/.35,0,1)); em=0. if hx is None else emb*np.clip(1-(px*s+x-hx-60)/520,0,1)**1.3; tn=c['tn']
            w.R.draw(c['t'],g,Wd,c['UV'],hgt=level+i*7+g.sig*14,op=1.,dm=c['dm'],k=.55,rimk=.30+.55*top,tint=(tn*lerp(.44,1.18,top),tn*lerp(.32,1.09,top),tn*lerp(.31,1.0,top)),crack=.45+.3*top,vell=tuple(lerp(a_,b_,top) for a_,b_ in((.34,.80),(.25,.68),(.18,.51))),shmin=.30,shmax=1.32,emb=em)
    def saddle(w,t,level,k=1.,loose=0.):
        """the pieces right under the hooves and wheels, drawn AFTER the team, so that it stands in the crest and not before it. loose: seconds since the crest broke"""
        if k<.25: return
        x,y,_=w.top(.70); s=w.last[2]; u=t*5
        for i,c in enumerate(w.FR):
            r=c['r']; g=c['g']; z0=loose; a=math.radians(c['ro']+4*math.sin(u*.9+r[1]*9)+z0*(220*(r[0]-.4))); dx=c['q']*s+z0*900*(r[1]-.45); dy=c['v']*s+(1-min(1,k*1.4))*200-z0*700*r[2]+z0*z0*1700; X=g.V[:,0]+g.jit[:,0]*7; Y=g.V[:,1]+g.jit[:,1]*7; co,si=math.cos(a),math.sin(a); tn=c['tn']*(1.0 if i<2 else .72)
            W=np.stack([x+dx+(co*X-si*Y)*s,y+30+dy+(si*X+co*Y)*s,-20-i*3.-g.sig*26],1); w.R.draw(c['t'],g,W,c['UV'],hgt=level+(3-i)*7+g.sig*12,op=1.,dm=c['dm'],k=.55,rimk=.7,tint=(tn*1.06,tn*.98,tn*.90),crack=.6,vell=(.74,.62,.46),shmin=.34,shmax=1.28)
    def top(w,u,i=2):
        """(x,y,degrees) on its back"""
        x,y,s,k=w.last; q=u*(len(OUT)-1); j=min(len(OUT)-2,int(q)); f=q-j; P=OUT[j]*(1-f)+OUT[j+1]*f; d=OUT[j+1]-OUT[j]; return x+P[0]*s,y+(P[1]*k**.6 if P[1]<0 else P[1])*s,math.degrees(math.atan2(d[1]*k**.6,d[0]))
