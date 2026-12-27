"""s32 THE BRAKE (version 3). 18 s. Everything stops. Then the many-headed one."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import stop as ST, deep as DP
DUR=18.0; X0,X1=4.875,5.25
def setup(S): ST.setup(S); DP.setup(S)
def early(S,t):
    """the flames of the hole take their colours from the clock of the stage (S.T): it goes on from the end of s31, or they change colour at the cut"""
    T=S.T; S.T=t+ST.F0; (ST.still if t<ST.NEAR else ST.faces if t<ST.FOLD else ST.folds)(S,t); S.T=T
def draw(S,t):
    if t<X0: early(S,t)
    elif t<X1:                      # soft: one picture goes over into the other in the gold light
        early(S,t); post=dict(S.post)
        with S.group(opacity=smooth(prog(t,X0,X1))): DP.rise(S,t)
        S.post.update(post)
    elif t<10: DP.rise(S,t)
    elif t<13.5: DP.awe(S,t)
    else: DP.fall_(S,t)
