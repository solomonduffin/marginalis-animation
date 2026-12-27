"""s18 / s19: the wall child of scene 4 (red, acorn cap), the first one his ring drained. He lifts it out of the hole last of all, grey; where his hand and the red thread touch it its red comes back; then it stays with him.
 Page units. opening(S,p,q): in the hole, on his hand, set down (p film pose, q pose of the old clock). line(S,p): in the line-up. home(S,t): on the branch behind him, its hand on his sleeve as in the cave; t = time of scene 19 (0 = the cut, before it negative). Pictures: wallchild.py"""
import math
from kit import *
import layout as LY
B='assets/cut/s18/wall_'; H=150.; X0,Y0=96.,1034.; XH=-624.; BW=1.22
BODY='still awe hang reach drop grab hide'.split(); HEAD='see fear o hit u shut smile front up wink'.split()
SH=dict(shadow=.40,shadow_off=(4,6),shadow_blur=7,rim=.25)
IN0,GRIP,OUTP,SET,RED,END=2.75,3.0,3.25,3.75,4.125,4.0
def setup(S): S.wc={(n,c):S.tex(f'{B}{n}_{c}.png') for n in BODY+['h'+q for q in HEAD] for c in 'rg'}
def put(S,x,y,body,head,lean=0.,tilt=0.,flip=0,hf=None,c='r',sq=1.,h=H,**fx):
    s=h/1000.; a=math.radians(lean); fx={**SH,**fx}; hf=flip if hf is None else hf; n=955*s*sq
    S.sprite(S.wc[body,c],x,y,h=1400*s,anchor=(.5,1350/1400),rot=lean,flip=bool(flip),sx=BW/sq**.5,sy=sq,**fx)
    S.sprite(S.wc['h'+head,c],x+math.sin(a)*n,y-math.cos(a)*n,h=630*s,anchor=(.5,.82),rot=lean*.5+tilt,flip=bool(hf),**fx)
def rnj(p,k): return (rnd('wc',k,int(round(p*8)))-.5)
def opening(S,p,hx,hy,inside):
    """on his hand. inside: only what is still in the hole"""
    if not IN0<=p<END or inside!=(p<OUTP): return
    if p<GRIP: put(S,hx-40,hy+(300 if p<2.875 else 282),'hang','o' if p<2.875 else 'fear',4,-6,1,c='g',bright=.80,shadow=0); return
    x,y=hx+S.palm[0]+57,hy+S.palm[1]+181          # its raised hand is where his palm is
    if p>=SET: x,y=X0,Y0
    bo,hd,ln,ti,hf=pick(p,[(GRIP,('hang','o',2,-8,1)),(3.125,('hang','fear',5,6,1)),(3.25,('hang','hit',-6,-5,1)),(3.375,('hang','o',3,4,0)),(3.5,('hang','fear',-2,-4,1)),(3.625,('hang','fear',9,-6,1)),(SET,('hang','see',0,-8,1)),(3.875,('hang','o',0,3,1))])
    k=dict(lean=ln,tilt=ti,flip=1,hf=hf,sq=.93 if p==SET else 1.); put(S,x,y,bo,hd,c='g',**k,**(dict(bright=.90,shadow=0) if inside else {}))
    r=pick(p,[(0,0),(SET,58),(3.875,104)])
    if r: red(S,x-50,y-172,r,lambda:put(S,x,y,bo,hd,**k,shadow=0))
def red(S,x,y,r,fn):
    """the red comes back from the place that was touched"""
    with S.group(keep=True) as m: S.points([(x,y)]*5,[2.*r]*5,(1.,1.,1.,1.))
    with S.group(mask=m['tex']): fn()
def over(S,x,y,r,fn):
    """only what lies within r of x, y: its fingers over the hand it holds"""
    with S.group(keep=True) as m: S.points([(x,y)]*5,[2.*r]*5,(1.,1.,1.,1.))
    with S.group(mask=m['tex']): fn()
# film pose | body, head, lean, tilt, body mirrored, head mirrored, x, y (from its place)
A=[(4.0,('awe','o',0,0,0,0,0,0)),(4.125,('awe','front',-3,4,0,0,0,-28)),(4.25,('awe','front',4,-5,0,0,0,4)),(4.375,('awe','up',0,0,0,0,0,0)),(4.625,('reach','smile',-3,-4,1,1,0,0)),(5.0,('reach','smile',-1,3,1,0,0,0)),(5.5,('reach','smile',-3,-3,1,1,0,0))]
P=[(6.75,('awe','hit',14,6,0,0,10,-24)),(6.875,('awe','hit',19,10,0,0,18,-4)),(7.0,('drop','o',-9,-6,0,0,8,0)),(7.125,('drop','front',4,4,0,0,0,0)),(7.375,('reach','smile',-2,3,1,0,0,0)),(8.25,('reach','smile',-2,-3,1,1,0,0)),(8.375,('reach','front',-1,0,1,0,0,0)),(8.625,('reach','wink',-1,0,1,0,0,0)),(8.75,('reach','front',-1,2,1,0,0,0)),(9.0,('reach','smile',-1,5,1,0,0,0))]          # after the pull; q, the old clock
W=[(9.25,('reach','smile',-1,6,1,0,0,0)),(9.5,('still','see',-2,5,0,0,0,2)),(9.625,('~still','u',-3,-5,0,0,-4,12)),(9.875,('~still','fear',-6,-9,0,0,-8,14)),(10.0,('~hide','hit',-4,-6,0,0,-8,14)),(10.25,('~still','u',-2,6,0,0,-6,13)),(10.375,('~still','up',-2,4,0,0,-6,13)),(10.625,('~grab','up',-1,-3,0,0,-6,12)),(10.875,('still','smile',-1,5,0,0,-2,0)),(11.125,('reach','up',-1,0,1,0,0,0)),(11.875,('reach','u',-6,0,1,0,-4,0)),(12.125,('hang','u',-9,-6,1,1,-6,0)),(12.375,('awe','o',-5,-8,0,0,-2,0)),(12.625,('awe','u',0,-4,0,0,0,0)),(12.875,('drop','up',0,-3,0,0,0,0)),(13.5,('drop','u',0,0,0,0,0,0)),(14.0,('still','o',0,-3,0,0,0,0)),(14.25,('still','up',0,3,0,0,0,0)),(14.5,('awe','up',0,-5,0,0,0,-22)),(14.625,('awe','up',0,-3,0,0,0,0)),(14.875,('still','up',-3,-6,0,0,0,0)),(15.0,('hang','up',-4,-5,1,1,0,0)),(15.625,('awe','o',0,-4,0,0,0,0)),(16.0,('awe','front',3,5,0,0,0,-34)),(16.125,('awe','front',-3,-4,0,0,0,-18)),(16.25,('drop','smile',-6,-4,0,1,-4,0)),(16.375,('awe','smile',-12,-6,0,1,-50,-58)),(16.5,('awe','smile',-8,-4,0,1,-104,-84)),(16.625,('awe','smile',-14,-6,0,1,-176,-190)),(16.75,('awe','smile',-10,-4,0,1,-250,-236))]          # it runs after him, over the snail
def line(S,p,q,h=0.):
    """q: the pose on the old clock (only before 9.25); h: how hard they are pulling"""
    if p<END or p>=16.875: return
    bo,hd,ln,ti,fl,hf,dx,dy=pick(p,W) if p>=9.25 else pick(q,P) if q>=6.75 else pick(p,A)
    if 5.7<p<9.25 and q<6.75: bo,hd,ln,ti,fl,hf,dx='reach','fear' if h>1.1 else 'see',-9*h+2*(int(p*8)%2)*(h>.9),-4,1,1,-7*h
    x,y=X0+dx,Y0+dy; lo=bo[0]=='~'; bo=bo.strip('~'); k=dict(lean=ln+rnj(p,1),tilt=ti+2*rnj(p,2),flip=fl,hf=hf,sq=.74 if lo else 1.05 if dy<-10 else .95 if dy>2 else 1.)
    if p<RED: put(S,x,y,bo,hd,c='g',**k); red(S,x-10,y-120,150,lambda:put(S,x,y,bo,hd,**k,shadow=0)); return
    put(S,x,y,bo,hd,**k)
def home(S,t):
    p=step(t+1e-4); y=float(LY.by(XH))+5; bo='reach'; hf=0; ti=2*math.sin(p*1.6); ln=1+.8*math.sin(p*1.3+.6)
    hd=pick(p,[(-99,'smile'),(-6,'smile'),(-2.25,'up'),(-1.25,'wink'),(-1.125,'up'),(-.375,'smile'),(1.5,'wink'),(1.625,'smile'),(2.5,'o'),(2.875,'smile'),(3.5,'see'),(4.125,'front'),(4.375,'smile'),(5.0,'front'),(5.75,'wink'),(5.875,'front'),(7.,'smile')])
    if 4.375<=p<5.: hf=1          # it, too, sees the hare
    import jokes18 as JK; JK.front(S,t)
    n=955*H/1000.; a=math.radians(ln); hx,hy=XH+math.sin(a)*n,y-math.cos(a)*n; S.sprite('assets/cut/s08/flower.png',hx+16,hy-38,h=112.,anchor=(372/560,640/960),rot=ln*.5+ti+16,shadow=.35,shadow_off=(4,6),shadow_blur=6,rim=.25)          # the poet's daisy: he has given it to the child, it wears it in its cap
    put(S,XH,y,bo,hd,ln,ti,0,hf)
