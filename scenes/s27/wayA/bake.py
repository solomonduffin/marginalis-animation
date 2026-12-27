"""Bakes the valley of s02 (first picture) into parts for the 3D sheet: one wide ground painting and standing cut-outs, all in the picture coordinates of s02 with the camera at 0.
  .venv/Scripts/python.exe -m kit.gpuq run "crumpleA bake" -- .venv/Scripts/python.exe scenes/s27/wayA/bake.py
writes assets/plates/s27/wayA_*.png and wayA_parts.json : name -> [x0,y0] of the picture's upper left corner in s02 units (1 px = 1 unit)."""
import os,sys,json; R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..','..')); os.chdir(R); sys.path[:0]=[R,os.path.join(R,'scenes','s02')]
import numpy as np
from PIL import Image
from kit.engine import Stage
import scene as s2, valley, zonec, act2
OUT='assets/plates/s27/wayA_'; W,H=7200,1800; S=Stage(ss=1,w=W,h=H); S.begin(0); s2.setup(S); PARTS={}
P2=s2.P2; C=s2.C; T0=.125
OLD=(s2.rdraw,s2.rig,s2.old)
s2.rdraw=lambda S,n,t,*a,**k:getattr(S,n).draw(*a,t=t,**{**k,'shadow':0}); s2.rig=lambda S,n,t:getattr(S,n)
s2.old=lambda t:.85
class Skip:
    """leave out ground dirt and contact shadows while a card is baked"""
    def __init__(s,*names,points=True,mesh=True,only=None): s.n=names; s.p=points; s.m=mesh; s.only=only
    def __enter__(s):
        s.o=(S.sprite,S.points,S.mesh); f=S.sprite
        def sp(img,*a,**k):
            if isinstance(img,str) and any(q in img for q in s.n): return
            if s.only and not(isinstance(img,str) and any(q in img for q in s.only)): return
            k['shadow']=0; f(img,*a,**k)
        S.sprite=sp
        if s.p: S.points=lambda *a,**k:None
        if s.m: S.mesh=lambda *a,**k:None
    def __exit__(s,*a): S.sprite,S.points,S.mesh=s.o
def bake(name,fn,box=None,pad=4):
    S.begin(0); S.camera()
    with S.group(keep=True) as g: fn()
    a=np.frombuffer(g['fbo'].read(components=4,dtype='f2'),np.float16).reshape(H,W,4)[::-1].astype(np.float32); S._pool+=S._stack; S._stack=[]
    x0,y0=0,0
    if box: x0,y0,x1,y1=[int(v) for v in(box[0]+W/2,box[1]+H/2,box[2]+W/2,box[3]+H/2)]; a=a[max(0,y0):y1,max(0,x0):x1]; x0,y0=max(0,x0),max(0,y0)
    m=a[...,3]>.02; ys,xs=np.where(m.any(1))[0],np.where(m.any(0))[0]
    if len(ys)==0: print('EMPTY',name); return
    a0,a1,b0,b1=max(0,ys[0]-pad),ys[-1]+pad+1,max(0,xs[0]-pad),xs[-1]+pad+1; a=a[a0:a1,b0:b1]; al=np.clip(a[...,3:],0,1); rgb=np.where(al>.004,a[...,:3]/np.maximum(al,.004),0)
    import cv2                       # bleed the colour outwards so that no dark rim appears when the picture is filtered
    q=(np.clip(rgb,0,1)*255).astype(np.uint8); k=(al[...,0]>.5).astype(np.float32); c=cv2.GaussianBlur(q.astype(np.float32)*k[...,None],(0,0),4)/np.maximum(cv2.GaussianBlur(k,(0,0),4),1e-3)[...,None]; q=np.where(al>.5,q,np.clip(c,0,255)).astype(np.uint8)
    Image.fromarray(np.dstack([q,(al[...,0]*255).astype(np.uint8)])).save(OUT+name+'.png'); PARTS[name]=[int(x0+b0-W//2),int(y0+a0-H//2),q.shape[1],q.shape[0]]; print(name,PARTS[name])
PL=dict(s2.SET); pl=lambda *n,**fx:[valley.plane(S,S.V,k,PL,**{'shadow':0,**fx}) for k in n]
def gnd():
    f=PL['field']
    for i in range(4): S.sprite(f[0],-3000+i*1700,-60,scale=.86,anchor=(0,0),z=300,flip=bool(i%2),tint=(.55,.75,.45))      # what lies under hedge and hills
    for dx in(-1700,0,1700,3400): S.sprite(PL['meadow'][0],-3300+dx,-20,scale=.5,anchor=(0,0),tint=(.8,.85,.8))
    pl('water','bank','bank2'); S.sprite(f[0],-1070,130,scale=.86,anchor=(0,0),z=300,sx=-1) 
    valley.plane(S,S.V,'field',PL)
    with Skip('horse','plough','wheel',points=False,mesh=False):
        s2.rdraw_=s2.rdraw; o=s2.rdraw; s2.rdraw=lambda *a,**k:None; d2=S.draw2d; S.draw2d=lambda *a,**k:None; pt=S.points; S.points=lambda *a,**k:None; s2.team(S,T0); S.points=pt; s2.rdraw=o; S.draw2d=d2
    valley.plane(S,S.V,'meadow',PL); s2.knoll(S)
    for y,x,n,k,fl,ro in s2.FLW: S.sprite(P2+n+'.png',x,y,scale=k,flip=fl,rot=ro,anchor=(.5,1))
    for i in range(3): S.sprite(P2+'verge.png',-1240+i*1900,440,scale=.8,anchor=(0,0),z=-90)
bake('ground',gnd,(-3000,-60,3600,900))
bake('sky',lambda:pl('sky'))
bake('far',lambda:pl('far')); bake('patmos',lambda:pl('patmos','clump_far'))
bake('castle',lambda:pl('castle')); bake('cliff',lambda:pl('cliff')); bake('july',lambda:pl('july')); bake('hedge',lambda:pl('hedge'),(-1100,-100,700,360))
bake('clump_a',lambda:pl('clump_a')); bake('bush_a',lambda:pl('bush_a')); bake('bush_b',lambda:pl('bush_b')); bake('clump_b',lambda:pl('clump_b'))
def team(): 
    with Skip('earthbank','curl'): s2.team(S,T0)
sp=lambda im,x,y,**k:S.sprite(im,x,y,anchor=(.5,1),**k)
bake('man',team,(-1000,-300,-622,500)); bake('plough',team,(-622,-300,-112,500)); bake('horse',team,(-112,-300,400,500))
def terror(who):
    """the same puppets in the air, all limbs flung out: one pose each"""
    k=.375
    if who=='horse': S.horse.draw(-705+868,334,1386*.29,t=0,pose=dict(foreN=-62,foreF=-38,hindN=34,hindF=52,head=-24,tail=38,torso=-4),seed=2,z=140)
    if who=='man': S.plough.draw(-705,330,834*k,t=0,pose=dict(legL=48,legR=-42,head=-22,torso=-16),seed=1,z=140)
    if who=='sower': S.sower.draw(-452,152,196,t=0,pose=dict(legL=50,legR=-40,armL=-120,head=-20,torso=-10),seed=5,z=520)
bake('horse2',lambda:terror('horse')); bake('man2',lambda:terror('man')); bake('sower2',lambda:terror('sower'))
def sow():
    with Skip(): s2.sower(S,T0)
bake('sower',sow)
bake('swan1',lambda:sp(C+'v2/swan1.png',760,236,scale=.5,z=400)); bake('swan2',lambda:sp(C+'v2/swan2.png',842,226,scale=.44,sy=.94,flip=True,z=400))
for i,(n,x,dy,h,f) in enumerate((('sheep1',800,120,88,0),('sheep2',905,152,102,1),('lamb1',842,172,60,0),('sheep3',985,122,96,0),('sheep1',1082,146,92,1),('lamb2',1010,176,58,1))): bake(f'sheep{i}',lambda:S.sprite(C+'v2/'+n+'.png',x,valley.meadow_y(x)+dy,h=h,anchor=(.5,1),flip=bool(f),tint=(1.1,1.07,1.),edge=.85))
def pnt():
    with Skip(): s2.painter(S,4.0,s2.T_HER)
bake('painter',pnt)
bake('house',lambda:S.sprite(P2+'house_done.png',3052,318,scale=.80,anchor=(.5,1)))
bake('tree',lambda:S.sprite(C+'tree_flora3.png',2206,394,h=680,anchor=(.62,1)))
bake('grass',lambda:pl('verge','fg_hedge')); bake('reeds',lambda:valley.reeds(S,0,300))
bake('boat',lambda:S.sprite(P2+'boat.png',1185,214,scale=.30,anchor=(.5,1),z=430))
s2.rdraw,s2.rig,s2.old=OLD
def first(): s2.draw(S,0.)
S.begin(0)
with S.group(keep=True) as g: first()
a=np.frombuffer(g['fbo'].read(components=4,dtype='f2'),np.float16).reshape(H,W,4)[::-1][H//2-540:H//2+540,W//2-960:W//2+960,:3]; Image.fromarray((np.clip(a.astype(np.float32),0,1)*255).astype(np.uint8)).save(OUT+'first.png')      # the first picture of s02 before the grade
json.dump(PARTS,open(OUT+'parts.json','w'),indent=0)
