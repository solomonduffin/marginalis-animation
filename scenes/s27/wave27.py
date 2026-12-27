"""s27, 2c: the one leading shape: a wave of torn paper that runs through the land from left to right, three sheets one behind the other (ploughed earth, river, meadow), curled over at the top. Drawn with paper3.Paper.
   W=Wave(S,R); W.draw(t,x,k,level)  x = where its front foot stands (world, depth z), k 0..1 how high; W.top(u) = a point on its back (0 tail .. 1 tip) for those who ride on it"""
import numpy as np,math
from paper3 import Geo,tearmap
from kit.engine import F
OUT=np.array([(-1180,40),(-980,-14),(-780,-96),(-600,-206),(-440,-330),(-290,-460),(-130,-570),(60,-650),(240,-655),(390,-580),(478,-450),(486,-318),(428,-226),(340,-206)],float)
INN=np.array([(-1160,70),(-960,60),(-740,60),(-520,60),(-330,60),(-180,60),(-60,20),(-24,-130),(24,-270),(104,-390),(204,-456),(300,-440),(346,-360),(318,-262)],float)
def samp(P,n):
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; q=np.linspace(0,s[-1],n); return np.stack([np.interp(q,s,P[:,i]) for i in(0,1)],1)
class Sheet:
    def __init__(c,S,tex,uv,seed,n=20,rows=3,L=1900.,H=480.):
        r=np.random.RandomState(seed); c.tex=tex; c.n,c.rows=n,rows; O,I=samp(OUT,n),samp(INN,n); V=[];c.P=[];c.sig=[]; c.UV=[]
        for i in range(n):
            for j in range(rows):
                v=j/(rows-1); ju=r.uniform(-.25,.25)*(0<i<n-1)*(0<j<rows-1); w=(1-v); P=O[i]*w+I[i]*v
                if 0<i<n-1: P=P+r.normal(0,10,2)
                V.append(((i+ju)*L/(n-1),v*H*(1-.55*(i/(n-1))**3))); c.P.append(P); c.sig.append((1 if i%2 else -1)*(.55+.45*r.rand())*(1.2 if j==1 else 1)); c.UV.append((uv[0]+(uv[2]-uv[0])*(i+ju)/(n-1),uv[1]+(uv[3]-uv[1])*v))
        T=[]
        for i in range(n-1):
            for j in range(rows-1): a=i*rows+j; b=a+rows; T+=[(a,b,a+1),(b,b+1,a+1)] if (i+j)%2 else [(a,b,b+1),(a,b+1,a+1)]
        c.g=Geo(V,T,np.zeros(len(T),int)); c.P=np.array(c.P); c.sig=np.array(c.sig); c.UV=np.array(c.UV); c.dm=tearmap(S._gl,c.g,pad=1); c.r=r.rand(len(V),3); c.O=O
class Wave:
    def __init__(w,S,R):
        T=S.tex; P='assets/plates/s02/'; w.S,w.R=S,R
        w.L=[(Sheet(S,T(P+'water2.png'),(.10,.22,.48,.98),3),-250,-46,1.10,60.,.95),(Sheet(S,T(P+'field3.png'),(.05,.40,.86,.98),5),-120,-18,1.05,0.,1.),(Sheet(S,T(P+'meadow2.png'),(.30,.56,.64,.99),7),0,30,.92,-60.,1.05)]
    def draw(w,t,x,y,k,level,emb=0.,hx=None,big=1.):
        if k<=.02: return
        for i,(c,dx,dy,s,z,tn) in enumerate(w.L):
            u=t*5+i*1.3; s=s*(.35+.65*k)*big; dx,dy=dx*big,dy*big; br=.5+.5*math.sin(u); P=c.P.copy(); e=np.clip((P[:,0]+300)/800,0,1)**1.5; a=np.radians((-10+16*br)*e+3*np.sin(u*1.7+P[:,0]*.01)); px,py=P[:,0]+60,P[:,1]+300; co,si=np.cos(a),np.sin(a); X=-60+co*px-si*py; Y=-300+si*px+co*py; X=X+(c.r[:,0]-.5)*16*np.sin(u*3+c.r[:,1]*9); Y=Y+(c.r[:,1]-.5)*14*np.sin(u*3.4+c.r[:,0]*9)
            Y=np.where(Y<0,Y*k**.6,Y); m=(F+z)/F; Wd=np.stack([(x+dx+X*s)*m,(y+dy+Y*s)*m,z-c.sig*62*k],1); w.last=getattr(w,'last',{}); w.last[i]=(x+dx,y+dy,s,k,co,si)
            em=0. if hx is None else emb*np.clip(1-(X*s+x+dx-hx-60)/520,0,1)**1.3
            w.R.draw(c.tex,c.g,Wd,c.UV,hgt=level+i*26+c.sig*16,op=1.,dm=c.dm,k=1.25,rimk=1.5,tint=(tn*1.06,tn*1.03,tn*.98),crack=.85,vell=(.93,.83,.66),shmin=.34,shmax=1.35,emb=em)
    def top(w,u,i=2):
        """(x,y,degrees) on the back of sheet i"""
        x,y,s,k,_,_=w.last[i]; O=OUT; q=u*(len(O)-1); j=min(len(O)-2,int(q)); f=q-j; P=O[j]*(1-f)+O[j+1]*f; d=O[j+1]-O[j]; return x+P[0]*s,y+P[1]*s*k**.6,math.degrees(math.atan2(d[1]*k**.6,d[0]))
