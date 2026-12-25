"""s10: he on his tower, small, in every shot of the flood, always at the LEFT edge of the hole: he cannot do anything about it."""
from world import *
import act1 as A1
def tower_far(S,p,x,y,k,L,act='hands',amb=(1.04,.98,.96),eyes='wide'):
    """the same tower, the same man. (x,y) middle of the wheel. act: hands (on his head) | flinch | duck (down behind the wall, arms over his head) | rise | shrink (bent, away from it) | free (his hands sink, he looks up) | half (on the way there)"""
    with S.group(keep=True) as g:
        S.sprite(S.twb,x,y-150*k,w=660*k,anchor=(.5,0)); X,Y=x+10*k,y+16*k; j=int(p*2)%4; H_=A1.hands          # every half second one small move
        q=dict(hands=lambda:A1.pose(H_,head=H_['head']+(-9,0,9,0)[j],lean=H_['lean']+(-3,0,3,0)[j]),flinch=lambda:A1.pose(A1.gasp,hL=(-88,-300),hR=(96,-296),lean=20),duck=lambda:A1.pose(A1.wob(p,A1.curled,.3),hL=(-40,-216),hR=(16,-222)),
            rise=lambda:A1.mixp(A1.pose(A1.curled,hL=(-40,-216),hR=(16,-222)),H_,.55),shrink=lambda:A1.pose(A1.wob(p,H_,.35),lean=16,hy=46,ls=.86,fw=.30,head=8,hL=(-16,-292),hR=(46,-288)),free=lambda:A1.pose(A1.stand,head=22+(-3,0,3,0)[j],lean=9,hL=(-62,-150),hR=(64,-152),c1=10),half=lambda:A1.pose(A1.stand,head=16,lean=7,hL=(-66,-250),hR=(74,-246),c1=9))[act]()
        A1.him(S,p,X,Y,q,'worry',dict(eyes='up' if act in('free','half') else eyes,brows='sad'),h=A1.H*k*1.06,wind=.4); S.sprite(S.twf,x,y-150*k,w=660*k,anchor=(.5,0))
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps(); dropsh(S,g,(9,14),.42,S.hm,2.6)
    lit(S,g,L,rw=4,rim=.7,dark=.10,amb=amb,inhole=True,rr=2.2)
