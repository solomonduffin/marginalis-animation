"""Small helpers for the page scenes.   import sys; sys.path.insert(0,'scenes/t_page'); from moves import *   (or copy what you need)"""
import math
from kit import *
from kit.page import names
__all__=['gust','spiral_in','tug','tear_open']
def gust(S,t,n=40,seed=1,box=(-1100,-620,1100,620),to=(1300,-160),dur=5.,size=(46,92),kind='ivy'):
    """rows for kit.page.leaves(): n painted leaves blown across the page towards `to`, hopping and turning, 8 poses a second. t from 0 to dur."""
    p=step(t); N=names(kind,S)+(names('bell',S) if kind=='ivy' else []); o=[]
    for i in range(n):
        s=rnds(0,.6,seed,i,'s')*dur; u=clamp((p-s)/(dur*rnds(.38,.62,seed,i,'d'))); x0=rnds(box[0],box[2],seed,i,'x'); y0=rnds(box[1],box[3],seed,i,'y'); e=u**1.7; hop=abs(math.sin(u*rnds(7,13,seed,i,'h')))*90*u*(1-u*.4); x=x0+(to[0]-x0)*e*rnds(1.,1.4,seed,i,'f'); y=y0+(to[1]-y0)*e*.8-hop
        if u<1: o.append((N[i%len(N)],x,y,rnds(0,360,seed,i,'a')+u*rnds(300,900,seed,i,'r')*(1 if i%2 else -1)+(6*math.sin(p*9+i) if u==0 and s-p<.6 else 0),rnds(size[0],size[1],seed,i,'z'),i%3==0))
    return o
def spiral_in(S,u,n=60,seed=2,at=(0,0),R=1100,r=60,size=(40,86),kind='ivy'):
    """rows for leaves(): u 0..1, leaves whirl round the hole at `at` and go down it one after another."""
    N=names(kind,S)+names('bell',S); o=[]
    for i in range(n):
        v=clamp((u*1.35-rnds(0,.35,seed,i,'s'))); d=R*rnds(.45,1.,seed,i,'d')*(1-v)**1.4; a=rnds(0,6.283,seed,i,'a')+v*v*rnds(3.5,6.,seed,i,'w')
        if v<.985 and d>r*.3: o.append((N[i%len(N)],at[0]+math.cos(a)*d,at[1]+math.sin(a)*d*.86,math.degrees(a)+90+v*500*(1 if i%2 else -1),rnds(size[0],size[1],seed,i,'z')*(.25+.75*min(1,d/300)),i%3==0))
    return o
def tug(t,t0,a,b,sag=90,settle=.9):
    """points for kit.page.thread(): silk hanging loose between a and b that is pulled taut from t0 on, with a little twang."""
    u=clamp((step(t)-t0)/settle); s=sag*(1-ease_out(u,3))+(8*math.sin((step(t)-t0)*26)*math.exp(-(step(t)-t0)*4) if t>t0 else 0); return [(a[0]+(b[0]-a[0])*q,a[1]+(b[1]-a[1])*q+s*4*q*(1-q)+sag*.10*(1-u)*math.sin(q*9)) for q in [i/10 for i in range(11)]]
def tear_open(t,t0=0.,r0=5.,r1=360.,hold=1.,dur=3.5):
    """(r,tear) for kit.page.hole(): a prick, a second of nothing, then it rips in jerks."""
    p=step(t)-t0
    if p<0: return 0.,0.
    if p<hold: return r0*(1+.8*min(1,p*4)),0.
    u=clamp((p-hold)/dur); j=sum(ease_out(clamp((u-a)/.10))*w for a,w in((0,.10),(.16,.16),(.36,.20),(.55,.24),(.74,.30))); return r0+(r1-r0)*j,clamp(.15+j*1.1)
