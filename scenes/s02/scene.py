import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import numpy as np, skia, valley
DUR=19.; C='assets/cut/s02/'; K='assets/cut/cast/'
def setup(S):
    S.V=valley.load(S); S.plough=Puppet(S,K+'ploughman_rig'); S.horses=Puppet(S,K+'ploughhorses_rig'); S.painter=Puppet(S,K+'painter_rig'); S.poet=Puppet(S,K+'poet_rig'); S.sower=Puppet(S,C+'sower_rig')
def shadow(S,x,y,w,h=26,k=.42,z=0):
    S.points([[x,y]],[[w,h]],(.10,.06,.05,k),z=z)
def stage(S,t):
    p=step(t); x=-560+46*p
    k=.60; shadow(S,x+30,402,300); shadow(S,x+980,408,680,40)
    S.sprite(C+'plough.png',x-20+392*k-110*k,400-(1448-836)*k-2,scale=k,anchor=(0,0),tint=(1.16,1.0,.82),contrast=1.25,bright=1.05)
    S.horses.draw(x+(1744+420-110)*k,404,917*k,t=t,seed=2,shadow=.3,rim=.3)
    S.plough.draw(x,400,834*k,t=t,seed=1,shadow=.35,rim=.35)
    xe=1330; shadow(S,xe,412,620,40); s=.262
    S.sprite(C+'easel_1.png',xe+(1188-180-966)*s,408-2060*s-0+(140-176)*s,scale=s,anchor=(0,0),shadow=.3); S.painter.draw(xe,408,2135*s,t=t,seed=3,shadow=.35,rim=.35)
    shadow(S,2080,404,260); S.poet.draw(2080,404,470,t=t,seed=4,shadow=.35,rim=.35)
def draw(S,t):
    S.camera(x=valley.pan(t)); valley.draw_valley(S,t,S.V,acts=dict(stage=stage))
