"""s10: he on his tower, small, in every shot of the flood: he cannot do anything about it."""
from world import *
import act1 as A1
def tower_far(S,p,x,y,k,L,act='hands',amb=(1.04,.98,.96),eyes='wide'):
    """the same tower, the same man: both hands on his head. (x,y) middle of the wheel. act: hands | duck | up"""
    with S.group(keep=True) as g:
        S.sprite(S.twb,x,y-150*k,w=660*k,anchor=(.5,0)); X,Y=x+10*k,y+16*k; j=int(p*2)%4          # every half second one small move: he shakes his head, sways
        q=A1.pose(A1.hands,head=A1.hands['head']+(-9,0,9,0)[j],lean=A1.hands['lean']+(-3,0,3,0)[j]) if act!='duck' else A1.wob(p,A1.curled,.4)
        if act=='up': q=A1.pose(A1.hands,head=22+(-4,0,4,0)[j],lean=9)
        A1.him(S,p,X,Y,q,'worry',dict(eyes=eyes if act!='up' else 'up',brows='sad'),h=A1.H*k*1.06,wind=.4); S.sprite(S.twf,x,y-150*k,w=660*k,anchor=(.5,0))
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps(); dropsh(S,g,(9,14),.42,S.hm,2.6)
    lit(S,g,L,rw=4,rim=.7,dark=.10,amb=amb,inhole=True,rr=2.2)
