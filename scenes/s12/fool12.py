"""The Fool of scene 12, version 2: he hugs the Compass. Rig and arithmetic of scene 13 (assets/cut/s13/fool13v3, own copy in assets/cut/s12/foolhug), so that he falls out of this scene into the next one as the same drawing.
He faces screen LEFT here (flip=True: right). His wrists are given as places on his own chest."""
import math
import numpy as np
from kit import *
from kit.puppet import mat
D='assets/cut/s12/foolhug'
deg=lambda v:math.degrees(math.atan2(v[1],v[0])); wr=lambda v:(v+180)%360-180
def load(S): return Puppet(S,D)
def limb(sx,sy,tx,ty,l1,l2,sg):
    dx,dy=tx-sx,ty-sy; d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); th=math.atan2(dy,dx); e=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=th+sg*e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); return math.degrees(a1),math.degrees(math.atan2(d*math.sin(th)-ey,d*math.cos(th)-ex))
HUG=dict(LX=398,LY=388,LS=1,LF=0,RX=392,RY=600,RS=-1,RF=0,KX=540.,KY=128.,KG=21.,cl=9,OH=180.)   # both arms round it, its head beside his chin
Q0=dict(HUG,rot=0,torso=0,head=0,HT=0,crest=0,legL=0,shinL=0,legR=0,shinR=0,robe=0)
def rig(F,q):
    """LX LY = left wrist (blue), RX RY = right wrist (ochre), KX KY KG = the Compass, cl = how far shut; HT = where the tassels hang; OH = where the open left hand points (180: to screen left)"""
    q={**Q0,**q}; a=F.rig['aim']; P=F.parts; ln=lambda k:math.hypot(*a[k]); w=q['rot']+q['torso']; o={k:q[k] for k in('torso','legL','shinL','legR','shinR','crest','robe')}
    a1,a2=limb(*P['armL']['at'],q['LX'],q['LY'],ln('armL'),ln('foreL'),q['LS']); b1,b2=limb(*P['armR']['at'],q['RX'],q['RY'],ln('armR'),ln('foreR'),q['RS'])
    al=a1-deg(a['armL']); fl=a2-al-90; ar=b1-deg(a['armR']); fr=b2-ar-90
    o.update(armL=wr(al),foreL=wr(fl),q_F=90+q['LF'],armR=wr(ar),foreR=wr(fr),handR=90+q['RF'])
    ah=a['handL']; o['handL']=(wr(q['OH']-(a2-90)-math.degrees(math.atan2(-ah[1],ah[0]))),0,0,1,-1)
    o['k_A']=(q['KG']-q['cl']*.5,q['KX'],q['KY']); o['k_B']=q['cl']; o['k_J']=q['cl']*.5
    hd=q['head']; mir=q.get('mir',0); o['head']=(hd,0,0,-1,1) if mir else hd; hang=(q['HT']-w-hd)*.8; o['tasR']=-hang if mir else hang; o['tasL']=-clamp(hang,-150,-14) if mir else hang; o['tasA']=q['HT']-w-al-fl; o['tasB']=q['HT']-w-ar-fr; o['tasC']=o['tasD']=(q['HT']-q['rot'])*.85
    if 'root' in q: o['root']=q['root']
    return o
def draw(S,F,x,y,h,q,face,t=0.,swap=None,open_=False,robe=True,flip=False,rot=0,seed=5,jitter=.5,lum=(1,1,1),**fx):
    sh=('crown',)+(('robe',) if robe else ())+(('openL',) if open_ else ('fistL',))+('fistR',)
    return F.draw(x,y,h,t=t,pose=rig(F,q),face=face,swap=swap or {},show=sh,flip=flip,rot=rot,seed=seed,jitter=jitter,tint=lum,sleeves='front',parts_fx={**{k:dict(glint=.35,emit=.08) for k in('k_A','k_B','k_J')},'crown':dict(glint=.4)},**{**dict(shadow=.4,rim=.4),**fx})
