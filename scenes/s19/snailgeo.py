"""The modelled snail without Blender: the functions of book3d19.py (its body, its poses) run on numpy alone, to find its mouth, its horns and what it touches. Used by scene.py (the breath) and for checks."""
import os,math,numpy as np
import path as PT
from path import sm,smr,pr,mix
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); G=dict(np=np,math=math,os=os,PT=PT,ROOT=R,sm=sm,smr=smr,pr=pr,LATE=True)
exec("PSI=math.radians(31); ca,sa=math.cos(PSI),math.sin(PSI); PV=(.55,.0)\ndef tb(x,y,z=0.): return (PV[0]+x*ca-y*sa,PV[1]+x*sa+y*ca,z)",G)
L=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'book3d19.py'),encoding='utf-8').read(); a=L.index('SNP=('); b=L.index('def livesnail'); T=L[a:b]; i=T.index('STK=[]'); j=T.index('SNOB={}'); c=T.index('def cap('); d=T.index('def snailpose'); exec(T[:i]+T[j:c]+T[d:],G); a=L.index('def mouthv'); exec(L[a:L.index('def posesnail')],G)
import walk19 as WK
def place(V,st):
    """from the snail's own space to the book units: st = place and heading (walk19.stand)"""
    V=np.asarray(V,float); h=PSI+math.radians(st[2]); q=np.array(G['tb'](st[0],st[1])); c,s=math.cos(h),math.sin(h); return q+V[...,:1]*np.array([c,s,0.])+V[...,1:2]*np.array([-s,c,0.])+V[...,2:3]*np.array([0,0,1.])
PSI=math.radians(31)
def mouth(t): return place(G['mouthv'](WK.late(t)),WK.stand(t)).mean(0)
def body(t): q=WK.late(t); return place(G['bodyv'](q),WK.stand(t)),[place(G['hornv'](k,q)[0],WK.stand(t)) for k in range(4)]
def shell(t): q=WK.late(t); return place(G['shellv'](q),WK.stand(t))
