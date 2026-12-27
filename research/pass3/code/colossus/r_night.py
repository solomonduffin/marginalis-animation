import sys,cv2,numpy as np,time
sys.path[:0]=['out/check/colossus','.']
from etch import *; from r_stave import ballpic
out,W,H,SS=sys.argv[1],*map(int,sys.argv[2:5]); E=Etch('night',W,H,SS); E.tex('ball',ballpic(),1); E.tex('win','out/check/colossus/w/window.png',2)
hall=(200,300,900); pos=np.array((70,-215,0.)); f,r,u=basis(pos,(-20,30,900),roll=0); tan=.72; L=norm((-.42,-.80,-.10)); win=np.array((0,-70,900.)); ball=pos+(win+(85,-52,0)-pos)*.42
d=-L if L@f<0 else L; vpl=((L@r)/(L@f),(L@u)/(L@f)); t=time.time()
a=E.frame(dict(pos=pos,f=f,r=r,u=u,tan=tan),ink=dict(INKW=1.15*W/1920+.3,FARD=160.,TMAXI=9000.,INK=(.015,.012,.035),SOFT=0.),HALL=hall,BALL=ball,BR=8.5,BROT=.4,LD=tuple(L),WIN=(0,-62,152,152),VPL=vpl)
print('render',round(time.time()-t,2)); save(out,finish(a))
