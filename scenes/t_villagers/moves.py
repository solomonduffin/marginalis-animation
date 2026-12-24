"""Motion helpers for the villagers.  import sys; sys.path.insert(0,'scenes/t_villagers'); from moves import *"""
import math
def KNEEL(P,height,u=1.):
    """kneeling pose for a villager with legs (parts shinL, shinR): the shins fold flat behind and the body sinks by just their length. u: 0 standing .. 1 down"""
    r=P.rig; p=P.parts
    if 'shinL' not in p: return {}
    side=1; o={}
    for s in 'LR':
        n='shin'+s
        if n not in p: continue
        a=r.get('kneel',{}).get(n,72); o[n]=side*a*u; o['leg'+s]=-side*r.get('kneel_leg',0)*u
    o['root']=(0,0,r.get('kneel_drop',.17)*height*u); return o
