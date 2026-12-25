"""s10: he on his tower, small, in every shot of the flood, always at the LEFT edge of the hole, his face to it: he cannot do anything about it."""
from world import *
import act1 as A1
def mirror(q):
    """a pose for facing left, turned to the right"""
    o=dict(q); [o.__setitem__(n,-q[n]) for n in('hx','lean','head','sk','c1','eL','eR') if n in q]; [o.__setitem__(n,(-q[n][0],q[n][1])) for n in('fL','fR','hL','hR')]; return o
def tower_far(S,p,x,y,k,L,act='hands',amb=(1.04,.98,.96),eyes='wide'):
    """the same tower, the same man. (x,y) middle of the wheel. act: hands (on his head) | flinch | duck (down, arms over his head) | rise | shrink (bent, away from it) | sink (his hands come down, he looks up) | reach (one arm stretched up after them)"""
    with S.group(keep=True) as g:
        S.sprite(S.twb,x,y-150*k,w=660*k,anchor=(.5,0)); X,Y=x+10*k,y+16*k; j=int(p*2)%4; H_=A1.hands          # every half second one small move
        q=dict(hands=lambda:A1.pose(H_,head=H_['head']+(-9,0,9,0)[j],lean=H_['lean']+(-3,0,3,0)[j]),flinch=lambda:A1.pose(A1.gasp,hL=(-88,-300),hR=(96,-296),lean=20,fw=.24,sk=4,c1=12),duck=lambda:A1.wob(p,A1.crouch,.3),rise=lambda:A1.mixp(A1.crouch,H_,.55),
            shrink=lambda:A1.pose(A1.wob(p,H_,.35),lean=17,hy=46,ls=.86,fw=.30,head=8,hL=(-12,-292),hR=(46,-288)),sink=lambda:A1.pose(A1.stand,head=16,lean=7,hL=(-66,-240),hR=(70,-220),c1=9),reach=lambda:A1.pose(A1.stand,head=20+(-3,0,3,0)[j],lean=-9,hL=(-104,-338),hR=(52,-160),fL=(-40,1),c1=12))[act]()
        A1.him(S,p,X,Y,mirror(q),'worry',dict(eyes='up' if act in('sink','reach') else eyes,brows='sad'),h=A1.H*k*1.06,wind=.4,flip=True,light=(1.,0.)); S.sprite(S.twf,x,y-150*k,w=660*k,anchor=(.5,0))
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps(); dropsh(S,g,(9,14),.42,S.hm,2.6)
    lit(S,g,L,rw=4,rim=.7,dark=.10,amb=amb,inhole=True,rr=2.2)
