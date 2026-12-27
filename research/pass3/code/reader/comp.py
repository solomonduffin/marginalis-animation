"""The Reader over the valley. READER_SEQ=folder of 24-a-second pictures; still: READER_PNG, READER_T. python render.py s02 --scene out/check/reader/comp.py --tag reader ..."""
import sys,os; sys.path[:0]=['scenes/s02','out/check/reader']
from kit import *; import valley,numpy as np,skia; import d2; from d2 import TREE,SHEEP,quad,T1,T2
DUR=6.; W='out/check/reader/w/'; K='assets/cut/s02/'; SEQ=os.environ.get('READER_SEQ',''); PNG=os.environ.get('READER_PNG',''); CX=1330.
FX=lambda o:dict(tint=(1.22,1.22,1.05)) if o is TREE else dict(tint=(1.04,1.04,1.04))
GR=lambda o,p:0 if o is TREE else (0,0,1.5,1.5,0,-1,0,0)[int(p*8)%8]      # it goes on grazing
def setup(S): S.V=valley.load(S); S.fool=Puppet(S,'assets/cut/fool/motley'); BL=os.environ.get('READER_BLANK','').split(',') if os.environ.get('READER_BLANK') else []; S.V.update({n:S.tex(W+f'h_{n}.png') for n in BL})
def thing(S,t,o,img,hole,p):
    q=quad(t,o); X,Y,h=o['x']-960,o['y']-540,o['h']
    return q,X,Y,h
def draw(S,t):
    if PNG: t=float(os.environ['READER_T'])
    p=step(t); S.camera(x=CX,z=0); valley.draw_valley(S,p,S.V,acts={},skip=('near_branch','near_tree','reeds','bush_a','bush_b','clump_a')); S.camera(x=0)
    f=int(round(t*24)); png=PNG or f'{SEQ}/{f:05d}.png'
    A=[(TREE,K+'tree_round.png',W+'h_tree.png'),(SHEEP,K+'sheep1.png',W+'h_sheep.png')]; later=[]
    for o,im,ho in A:
        q=quad(t,o); X,Y,h=o['x']-960,o['y']-540,o['h']
        if q=='still':
            later.append((o,im,q))
        else: S.sprite(ho,X,Y,h=h,anchor=(.5,1)); later.append((o,im,q))
    S.sprite(png,0,0,w=1920,shadow=.30,shadow_off=(-26,44),shadow_blur=26)
    for o,im,q in later:
        X,Y,h=o['x']-960,o['y']-540,o['h']; T=T1 if o is TREE else T2
        if q is None: continue
        if q=='still':
            S.sprite(im,X,Y,h=h,anchor=(.5,1),shadow=.45,shadow_off=(5,8),shadow_blur=8,edge=.3,rot=GR(o,p),**FX(o))
            continue
        g,c=q; g=g-np.array([960,540.])
        if o is SHEEP: a=math.radians(GR(o,p)); m=g[-1].mean(0); g=(g-m)@np.array([[math.cos(a),math.sin(a)],[-math.sin(a),math.cos(a)]])+m
        
        if c>.04: S.mesh(im,g+np.array([5.,8.]),opacity=.40*c,tint=(0,0,0)); S.mesh(im,g,shade=np.full(g.shape[:2],.72+.28*c),tint=FX(o)['tint'])
    S.fool.draw(-745,470,285,t=t,pose=dict(head=-16 if p<1.75 else -8 if p<2.5 else -20 if p<3.75 else -4 if p<4.5 else -14,torso=-3 if p<2.5 else -7,armL=-10,armR=-14),face='wonder' if p<2.5 else 'shock',show=('compass','crown'),flip=True,shadow=.4)
    S.post.update(paper=.42,vig=.30,sat=1.,contrast=1.04,gain=(1.02,1.,.97),bloom=.22)
_draw=draw
def draw(S,t):
    if not os.environ.get('READER_D1'): return _draw(S,t)
    p=0.; S.camera(x=CX,z=0); valley.draw_valley(S,p,S.V,acts={},skip=('near_branch','near_tree','reeds','bush_a','bush_b','clump_a')); S.camera(x=0)
    o=TREE; S.sprite(W+'h_tree.png',o['x']-960,o['y']-540,h=o['h'],anchor=(.5,1)); S.sprite(K+'sheep1.png',190,340,h=122,anchor=(.5,1),shadow=.3,**FX(SHEEP))
    S.sprite(PNG,0,0,w=1920,shadow=.30,shadow_off=(-26,44),shadow_blur=26); S.sprite(K+'tree_round.png',-300,105,h=200,rot=-16,shadow=.4,shadow_off=(10,20),shadow_blur=12,**FX(TREE))
    S.fool.draw(-745,470,285,t=0,pose=dict(head=-16,torso=-3,armL=-10,armR=-14),face='wonder',show=('compass','crown'),flip=True,shadow=.4); S.post.update(paper=.42,vig=.30,sat=1.,contrast=1.04,gain=(1.02,1.,.97),bloom=.22)
