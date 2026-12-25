"""The Fool of scene 12: he hugs the Compass, pushes a stranger away, lifts the Compass, falls. ONE puppet for all of it, so that every pose has poses between.
Rig and arithmetic of scene 13 (own copy in assets/cut/s12/foolhug), so that he falls out of this scene into the next one as the same drawing. His fists are always ON a leg of the Compass: `held` finds the wrist from the leg.
He faces screen LEFT here (flip=True: right; mir=1: only his head is turned round). His wrists are given as places on his own chest (pixels of the torso picture)."""
import math
import numpy as np
from kit import *
D='assets/cut/s12/foolhug'; DK=.4415; JO=(871*DK,52*DK); LEAN=18.9; FIST=(743-478)*.264
deg=lambda v:math.degrees(math.atan2(v[1],v[0])); wr=lambda v:(v+180)%360-180
def load(S):
    F=Puppet(S,D); q=F.parts; M='../../fool/motley/'
    q['k_A']['pivot']=JO; q['k_A']['z'],q['k_B']['z'],q['k_J']['z']=8.5,8.6,8.7                       # placed by its joint, whole, before his breast
    q['handR'].update(img=M+'handL_v4.png',pivot=(743.,516.)); q['armR']['z']=7.5                     # the ochre arm lies over the robe from the shoulder on, like the blue one
    q['head']['img']='../../s13/fool13v3/head_b.png'
    q['q_P']=dict(img='hand_finger.png',scale=.264,pivot=(1400.,470.),parent='foreL',at=[201.,405.],z=12.4,grp='fingerL')      # one finger put out (bake_finger.py)
    F.rig.setdefault('hides',{})
    for n in(M+'handL_v4.png',q['head']['img'],'hand_finger.png'): S.tex(D+'/'+n)
    return F
def limb(sx,sy,tx,ty,l1,l2,sg):
    dx,dy=tx-sx,ty-sy; d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); th=math.atan2(dy,dx); e=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=th+sg*e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); return math.degrees(a1),math.degrees(math.atan2(d*math.sin(th)-ey,d*math.cos(th)-ex))
def held(c,leg,d):
    """the wrist that puts a fist on a leg of the Compass, d below its joint, and the turn of that fist"""
    x,y,g,cl=c; a=g+LEAN if leg=='A' else g+cl-LEAN; r=math.radians(a); px,py=x-math.sin(r)*d,y+math.cos(r)*d; s=-1 if leg=='A' else 1; return px+s*FIST*math.cos(r),py+s*FIST*math.sin(r),a
# KX KY = joint of the Compass, KG = its tilt, cl = how far shut; hL hR = 1: that fist is on it, dL dR below the joint; 0: the hand is free at LX LY / RX RY. OH = where the open left hand points (180: to screen left). HT = where the tassels hang
HUG=dict(KX=520.,KY=-6.,KG=-6.,cl=12.,hL=1.,hR=1.,dL=330.,dR=560.,LX=398.,LY=388.,LS=1,RX=392.,RY=600.,RS=-1,OH=180.,OR=0.)
Q0=dict(HUG,rot=0,torso=0,head=0,HT=0,crest=0,legL=0,shinL=0,legR=0,shinR=0,robe=0)
def rig(F,q):
    q={**Q0,**q}; a=F.rig['aim']; P=F.parts; ln=lambda k:math.hypot(*a[k]); w=q['rot']+q['torso']; o={k:q[k] for k in('torso','legL','shinL','legR','shinR','crest','robe')}; c=(q['KX'],q['KY'],q['KG'],q['cl'])
    u,v,FL=held(c,'A',q['dL']); LX,LY=lerp(q['LX'],u,q['hL']),lerp(q['LY'],v,q['hL']); u,v,FR=held(c,'B',q['dR']); RX,RY=lerp(q['RX'],u,q['hR']),lerp(q['RY'],v,q['hR'])
    a1,a2=limb(*P['armL']['at'],LX,LY,ln('armL'),ln('foreL'),q['LS']); b1,b2=limb(*P['armR']['at'],RX,RY,ln('armR'),ln('foreR'),q['RS'])
    al=a1-deg(a['armL']); fl=a2-al-90; ar=b1-deg(a['armR']); fr=b2-ar-90
    o.update(armL=wr(al),foreL=wr(fl),q_F=wr(FL-a2+90),armR=wr(ar),foreR=wr(fr),handR=wr(FR-b2+90+q['OR']))
    ah=a['handL']; o['handL']=(wr(q['OH']-(a2-90)-math.degrees(math.atan2(-ah[1],ah[0]))),0,0,1,-1)
    o['q_P']=wr(q['OH']-180-(a2-90))
    o['k_A']=(q['KG'],q['KX'],q['KY']); o['k_B']=q['cl']; o['k_J']=q['cl']*.5
    hd=q['head']; mir=q.get('mir',0); o['head']=(hd,0,0,-1,1) if mir else hd; hang=(q['HT']-w-hd)*.8; o['tasR']=-hang if mir else hang; o['tasL']=-clamp(hang,-150,-14) if mir else hang
    if q.get('TL'): o['tasL']=q['TL']+q['HT']*.6            # thrown aside by a jerk, clear of his face
    o['tasA']=q['HT']-w-al-fl; o['tasB']=q['HT']-w-ar-fr; o['tasC']=o['tasD']=(q['HT']-q['rot'])*.85
    if 'root' in q: o['root']=q['root']
    return o
def draw(S,F,x,y,h,q,face,t=0.,swap=None,open_=False,robe=True,flip=False,rot=0,seed=5,jitter=.5,lum=(1,1,1),pose=None,hand=None,**fx):
    sh=('crown',)+(('robe',) if robe else ())+(('fingerL',) if hand=='finger' else ('openL',) if open_ else ('fistL',))+('fistR',)
    return F.draw(x,y,h,t=t,pose=pose or rig(F,q),face=face,swap=swap or {},show=sh,flip=flip,rot=rot,seed=seed,jitter=jitter,tint=lum,sleeves='front',parts_fx={**{k:dict(glint=.35,emit=.08) for k in('k_A','k_B','k_J')},'crown':dict(glint=.4)},**{**dict(shadow=.4,rim=.4),**fx})
def tips(F,M):
    """both points of the Compass"""
    return F.point(M,'k_A',3,1138),F.point(M,'k_B',415,1083)
