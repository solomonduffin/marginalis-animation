"""Test sheet of the world family. Pages of 1 s: each shows 2 puppets as rest, two acts and the lowered pose.
0..11.x = pages, 12.x and 13.x = the family at rest (for the labelled sheet), 14..20 = parade that stops and kneels, 21..25 = the screenfold opens"""
import sys,os,json; sys.path.insert(0,'scenes/t_world')
from kit import *
import moves as M
DUR=26.
ALL=['oni','red_one','cloak_one','rake_dog','mask_lady','tengu_toy','nurikabe','lantern','div','elephant_blue','elephant_pink','persian_wings','simurgh','lord_plain','lord_jaguar','lord_feather','borgia_earth','nasca_dancer','paracas_flyer','nasca_sun','ethiopian_green','ethiopian_halo']
PAIRS=[ALL[i:i+2] for i in range(0,len(ALL),2)]
def setup(S):
    S.vel='scenes/t_world/vellum.jpg'
    S.P={n:Puppet(S,f'assets/cut/cast/{n}') for n in ALL}; S.fold=M.Screenfold(S); S.lay=json.load(open('scenes/t_world/layout.json'))
def page(S): S.sprite(S.vel,0,0,w=1920)
def put(S,n,x,y,h,q,f,t,flip=False,seed=1): S.P[n].draw(x-960,y-540-(h*.45 if n=='simurgh' else 0),h*M.SIZE.get(n,1.),t=t,pose=q,face=None if f=='calm' else f,flip=flip,seed=seed,shadow=.4,rim=.4)
def draw(S,t):
    page(S); i=int(t); p=step(t)
    if i<len(PAIRS):
        for r,n in enumerate(PAIRS[i]):
            y=505+r*545; h=430
            for c,(q,f) in enumerate(M.ACT[n]+[M.KNEEL[n]]): put(S,n,250+c*475,y,h,q,f,t,seed=c+r*7)
    elif i in(12,13):
        for k,o in enumerate(S.lay):
            if o['page']==i-12: S.P[o['n']].draw(o['x']-960,o['y']-540,o['h'],t=t,seed=k,shadow=.4,rim=.4)
    elif 14<=t<21:
        u=t-14; b=smooth((u-3.6)/1.2)
        for k,(n,fl) in enumerate([('nurikabe',True),('lantern',False),('oni',False),('red_one',False),('lord_feather',False),('nasca_dancer',False),('elephant_pink',False),('ethiopian_green',False)]):
            x=250+k*215+(120-34*min(u,3.6))*1.
            if u<3.6:
                q={}
                if n in M.LEGS: q=M.stride(n,p,seed_rate(k))
                if n in M.WINGS: q={**q,**M.flap(n,p,.8)}
                f=M.look(p+k*.7)
            else: q,f=M.bow(n,round(b*8)/8)
            put(S,n,x,(860 if k%2 else 960) if n!='ethiopian_green' else 420,430,q,f,t,flip=fl,seed=k)
        q={**M.flap('simurgh',p,.7),**M.tailwave(p)} if u<3.6 else M.bow('simurgh',round(b*8)/8)[0]; put(S,'simurgh',900,480-14*math.sin(p*4.4),430,q,'left' if u<3.6 else 'down',t)
    elif t>=21: S.fold.draw(-840,-165,330,min(1,(p-21)/4))
def seed_rate(k): return .9+.05*(k%3)
