"""s15, 4.25 to 5.875 s: THE WISH. His face large over the little valley. First he looks at the small people of home: a small smile, his open hand goes out to them and does not touch. Then the ring eyes come back (the tool has him), the hand goes, the points of the Compass come up between him and them."""
import numpy as np, math
from kit import *
import geo
W0,W1=4.25,5.875; RING0=5.25      # from, to; the ring eyes
Z0,CX,CY=1.52,760.,640.             # the plate: shot B, nearer; the pixel of it that lies in the middle of the picture
HH=3750.
def on(t): return W0-1e-6<=t<W1-1e-6
def platet(t): return 5.0+(t-W0)*(W1-5.0)/(W1-W0)      # the people walk on through the cut back
def head_at(P,tx,ty,h,**k):
    x,y=P.point(P.solve(0,0,h,**k),'head',573,900); return tx-x,ty-y
def acting(p):
    """who he looks at and how: a start; fond; a blink; the ring eyes"""
    i=int(round((p-W0)*8))
    if i<1: f=dict(eyes='left',brows='up',mouth='o')
    elif i<7: f=dict(eyes='fond',brows='sad',mouth='smirk')
    elif i<8: f=dict(eyes='closed',brows='sad',mouth='smirk')
    else: f=dict(eyes='gold',brows='flat',mouth='flat')
    return i,f
def load(S):
    """the shared rig, with one pair of eyes more (softeyes.py)"""
    from kit.hands import fists
    P=fists(S,Puppet(S,'assets/cut/fool/motley')); P.parts['eyes']['faces']=dict(P.parts['eyes']['faces'],fond='../../s15/eyes_fond.png'); S.tex('assets/cut/s15/eyes_fond.png'); return P
def wish(S,t,plate):
    p=step(t); i,f=acting(p); q=(t-W0)/(W1-W0); z=Z0*(1+.035*q); S.camera(); X=lambda x,y:((x-CX)*z,(y-CY)*z)
    S.sprite(plate,(960-CX)*z,(540-CY)*z,w=1920*z,screen=True)
    # the people of the valley, sharp at this size: the same cut-outs on the same places
    tp=platet(t); CF=geo.camF(tp); L=[]
    for w,M,K in geo.place(geo.told(tp),geo.tpeople(tp),geo.paper(tp),CF[0]):
        if M is None or 'path' not in w or w['name']=='marotte': continue
        a=np.array([(-w['w']/2,0,w['h']),(w['w']/2,0,w['h']),(-w['w']/2,0,0),(w['w']/2,0,0)])@M[:3,:3].T+M[:3,3]; b=geo.pxc(a,CF)
        if b[:,2].min()>1: L.append((float(b[:,2].mean()),w['tex']%K,b[:,:2]))
    for d,im,b in sorted(L,key=lambda a:-a[0]):
        if d<40: S.mesh(S.tex(im),((b+[960,540])-[CX,CY]).reshape(2,2,2)*z,tint=(.90,.86,.79))
    # he
    j=min(i,12); pose=dict(torso=-8,head=[4,9,12,13,14,14,13,10,-1,0,2,4,5][j],armR=-26,foreR=20,h_compass=0,earL=-6 if i>=8 else 4,earR=6 if i>=8 else -3,tasL=2)
    A=[(40,30),(52,36),(60,37),(63,36),(65,35),(66,35),(66,35),(63,36),(63,36),(44,28)]
    if i<10: pose.update(armL=A[i][0],foreLo=A[i][1]); show=('crown','openL')
    else: pose.update(armL=10,foreLo=10); show=('crown',)
    hide=['crest','tasA','handR','foreR']
    if i>=10: hide=['crest','tasA','armL','foreL','handL']; show+=('compass',); pose.update(armR=(96,112,115)[j-10],foreR=(40,30,28)[j-10],h_compass=(-30,-14,-12)[j-10])
    pose=add(pose,dangle(t,.8)); x,y=head_at(S.near,480,-70,HH,pose=dict(torso=-8),rot=-6,jitter=0)
    S.near.draw(x,y,HH,t=t,pose=pose,rot=-6,jitter=.35,seed=3,face='calm',swap=f,show=show,hide=hide,shadow=.55,shadow_blur=46,shadow_off=(-30,34),tint=(.97,.93,.87),parts_fx={'eyes':dict(emit=.25)} if i>=8 else None)
