"""CPU only: stick figures of the actor's poses, to place hands and feet without the graphics card.  python scenes/s09/try_sticks.py out.jpg"""
import sys,os,math,numpy as np
R=os.getcwd(); sys.path[:0]=[R,os.path.join(R,'scenes/s09')]
from PIL import Image,ImageDraw
from kit import *
import actor as Ac
class T_: size=(100,100)
class S_:
    def tex(self,*a,**k): return T_()
    def __getattr__(self,n): return lambda *a,**k: T_()
P=Puppet(S_(),Ac.KD); ANK,HEEL,PALM=Ac.ANK,Ac.HEEL,Ac.PALM
def joints(x,y,q,h,flip=True):
    s=h/3130.; k=h/372.; fx=-1 if flip else 1; o=np.array([x,y]); G=lambda v:o+np.array(v,float)*k; ps={}
    ps['hips']=(0,q.get('hx',0)*k/s*fx,q.get('hy',0)*k/s); ps['torso']=q.get('lean',0)*fx; ps['head']=((q.get('head',0)-q.get('lean',0)*.55)*fx,0,0,1.25,1.25)
    zero={**ps,**{n:0 for n in ('legL','shinL','legR','shinR','footL','footR','slUL','slFL','slUR','slFR','foreLo','foreRo')}}; M=P.solve(x,y,h,zero,flip,0,1.,0.); pt=lambda n,v: np.array(P.point(M,n,*v)); pv=lambda n:P.parts[n]['pivot']; J={}
    for d in 'LR':
        foot=np.array([HEEL[0]*s*fx,HEEL[1]*s]); A=pt('leg'+d,pv('leg'+d)); B=pt('shin'+d,pv('shin'+d)); W=pt('shin'+d,ANK); r1,r2=Ac._two(A,B,W,G(q['f'+d])-foot,fx*q.get('k'+d,1.)); ps['leg'+d],ps['shin'+d]=r1*fx,r2*fx
        r1,r2=Ac._two(pt('slU'+d,pv('slU'+d)),pt('slF'+d,pv('slF'+d)),pt(f'fore{d}o',PALM),G(q['h'+d]),q.get('e'+d,(1. if (d=='L')==flip else -1.))); ps['slU'+d]=r1*fx; ps['slF'+d]=ps[f'fore{d}o']=r2*fx
    M=P.solve(x,y,h,ps,flip,0,1.,0.); at=lambda n,v: tuple(P.point(M,n,*v))
    for d in 'LR': J['arm'+d]=[at('slU'+d,pv('slU'+d)),at('slF'+d,pv('slF'+d)),at(f'fore{d}o',PALM)]; J['leg'+d]=[at('leg'+d,pv('leg'+d)),at('shin'+d,pv('shin'+d)),at('shin'+d,ANK)]
    J['head']=[at('head',pv('head')),at('eyes',(300,180))]; J['want']=[tuple(G(q['h'+d])) for d in 'LR']; return J
def draw(d,J,ox,oy,s):
    f=lambda v:[(ox+a*s,oy+b*s) for a,b in v]; hip=((J['legL'][0][0]+J['legR'][0][0])/2,(J['legL'][0][1]+J['legR'][0][1])/2); sh=((J['armL'][0][0]+J['armR'][0][0])/2,(J['armL'][0][1]+J['armR'][0][1])/2)
    d.line(f([hip,sh]),fill='#d33',width=8); d.line(f(J['head']),fill='#fc8',width=8); e=f([J['head'][1]])[0]; d.ellipse((e[0]-14,e[1]-14,e[0]+14,e[1]+14),outline='#fc8',width=3)
    for n,c in(('legL','#39f'),('legR','#36a'),('armL','#f80'),('armR','#a50')): d.line(f(J[n]),fill=c,width=5)
    for v in f(J['want']): d.ellipse((v[0]-5,v[1]-5,v[0]+5,v[1]+5),outline='#0f0',width=2)
