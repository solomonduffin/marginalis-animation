"""s25: the ruled land of scene 6 (its plates and its numbers, copied), lower camera, at dusk; the broken tower far off with him on it."""
from base import *
from beast import figs,grade,darkness,fire,CLOCK
P6='assets/plates/s06/'; C6='assets/cut/s06/'; TS,TD,H0=236.,.262,690.; HZ=-50.; DY=100.       # the horizon at y=-50: scene 6, 100 px lower
HAZE=(.72,.80,.86)
def gp(X,k): Z=1+k*TD; return X/Z,HZ+H0/Z,1/Z
def setup_land(S):
    for f in('order','row_a','row_b','row_c','v_sky2','v_far3'): S.tex(P6+f+'.png')
AK=[1.75,2.95,4.15,5.35,6.55]; AVX=TS/2+82; HX=[2*TS,3*TS,5*TS,6*TS]; HK=[3.5,5.5,7.5,9.5]
def T_(X,k,seed): x,y,s=gp(X,k); return C6+f"ph_{'abcdefgh'[int(rnd(seed,'tr')*8)]}.png",x,y,344*s,rnd(seed,'fl')<.5
def sky(S,t):
    with S.group(keep=True) as g:
        S.sprite(P6+'v_sky2.png',-1150,-560,scale=.80,anchor=(0,0)); S.sprite(P6+'v_sky2.png',-1149,-560,scale=.80,anchor=(0,0),flip=True)
        S.sprite(P6+'v_far3.png',-1185,-372+DY,scale=.74,anchor=(0,0),flat=.05,flatcol=HAZE); S.sprite(P6+'v_far3.png',-1183,-372+DY,scale=.74,anchor=(0,0),flat=.05,flatcol=HAZE,flip=True)
        for x in(-1452,-1100,-752,-404,404,752,1100): S.sprite(C6+'town3.png',x,-70+DY,w=348,anchor=(.5,1),flat=.24,flatcol=HAZE)
        S.sprite(C6+'castle.png',0,-66+DY,h=288,anchor=(.5,1),flat=.05,flatcol=HAZE)
    grade(S,g,S.L,fire(t)*.55,darkness(t),0.,hy=S.project(0,HZ)[1])
def ground(S,t,p):
    """floor, tree rows, houses: all as in s06 after 10.4 s"""
    with S.group(keep=True) as g:
        S.sprite(P6+'order.png',-1500,-147+DY,w=3000,anchor=(0,0)); S.sprite(P6+'order.png',-1499,-147+DY,w=3000,anchor=(0,0),flip=True) if S.cam[0]<-300 else None
    grade(S,g,S.L,fire(t),darkness(t),0.,hy=S.project(0,HZ)[1],floor=1.,amb=.80)
    tower(S,t,p)
    with S.group(keep=True) as g:
        L=[]
        for n,k,w in(('row_a',9.2,1500),('row_b',11.8,1240),('row_c',15.,1040)):
            for sg in(1,-1): x=sg*(TS/2+30)/(1+k*TD); L.append((gp(0,k)[1],lambda n=n,x=x,y=gp(0,k)[1],w=w,sg=sg:S.sprite(P6+n+'.png',x,y+12,scale=w/1900,anchor=(0,1),flip=sg<0,shadow=.3,shadow_blur=7,shadow_off=(0,5))))
        for r,k in enumerate(HK):
            for X in[s*q for q in HX+[8*TS] for s in(1,-1)]:
                if X<0 and r<2: continue                     # room for the line of people
                x,y,s=gp(X,k); L.append((y,lambda x=x,y=y,s=s:(S.points([[x,y]],[[250*s,20*s]],[(.06,.04,.04,.4)]),S.sprite(C6+'house.png',x,y,h=236*s,anchor=(.5,1),shadow=.35,shadow_blur=8*s,shadow_off=(7*s,6*s)))))
        for i,k in enumerate(AK):
            for sg in(1,-1):
                for q,X in enumerate((AVX,AVX+3*TS,AVX+6*TS)):
                    if i<2 and sg<0: continue                     # room for the line of people
                    f1,x,y,h,f=T_(sg*X,k,(i,sg,q)); L.append((y,lambda a=(f1,x,y,h,f):(S.points([[a[1],a[2]-1]],[[a[3]*.42,a[3]*.07]],[(.05,.03,.04,.4)]),S.sprite(a[0],a[1],a[2],h=a[3],flip=a[4],anchor=(.5,1),shadow=.3,shadow_blur=6,shadow_off=(4,5)))))
        [f() for y,f in sorted(L,key=lambda q:q[0])]
    grade(S,g,S.L,fire(t),darkness(t),0.,hy=S.project(0,HZ)[1],floor=1.,amb=.80)
TREEH=440.; TY=356.; TREES=[(-262,'a'),(-478,'c'),(-694,'e')]; PULL=1      # his row of trees behind the line of people; the second one is pulled out before our eyes
def tree_(S,x,y,r=0.,n='a',root=False,**k):
    """a tree of the row; (x,y) the foot of its trunk; with its root, when it is out: a carrot"""
    a=math.radians(r)
    if root: S.sprite(S25+'root.png',x+12*math.sin(a),y-12*math.cos(a),h=172,w=None,rot=r,anchor=(.5,.0),bright=1.25,sat=1.2,**k)
    S.sprite(C6+f'ph_{n}.png',x,y,h=TREEH,rot=r,anchor=(.5,1),edge=.5,**k)
def tree_row(S,t,which,dy=0.):
    for i in which: x,n=TREES[i]; foot(S,x,TY,110); figs(S,t,lambda:tree_(S,x,TY+dy,0,n),off=(12,12),drop=.36)
def tower(S,t,p):
    """far off: his broken tower, and he, both hands on his head"""
    if S.cam[0]>200: return             # in the giant's shot only a scrap of it would stand at the edge
    k=.50; x,y=-815.,-128.
    def fn():
        S.sprite(S.twb,x,y-150*k,w=660*k,anchor=(.5,0)); h=560*k*1.1; X,Y=x+6*k,y+16*k; down=p>=CLOCK['SPIT']+1.; b=dict(torso=5,head=9,armL=-2,foreLo=6,armR=-8,foreRo=-14) if down else dict(root=(2*math.sin(p*1.5),0,0),head=6,torso=-3)          # when the crown lies there his arms sink: as in the near shot that follows
        if not down: b.update(onhead(S.fool,X,Y,h,b,True,0,2,p))
        S.fool.draw(X,Y,h,t=p,pose=add(dangle(p,.5,1.),b),face='shock' if down else 'worry',swap={'eyes':'down' if down else 'wide'},show=('robe','crown','openL','openR'),sleeves='front',seed=2,flip=True); S.sprite(S.twf,x,y-150*k,w=660*k,anchor=(.5,0))
    figs(S,t,fn,off=(6,9),drop=.35,amb=1.45,own=.9)
