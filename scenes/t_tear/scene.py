"""Test pictures for kit/tear.py. t chooses the picture: see PICS."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from kit import *
from kit import tear as TR
from kit.tear import *
from kit.page import page
import numpy as np, math
DUR=40.
def setup(S):
    S.fool=Puppet(S,'assets/cut/fool/motley'); S.sit=Puppet(S,'assets/cut/s17/sit_line'); S.sky=S.tex('assets/plates/s10/sky3.jpg')
def draw(S,t):
    k=int(t); u=t-k; S.post['paper']=.35
    if k==0:                       # the blaze
        S.camera(0,0,0,1); S.sprite(S.sky,0,0,w=2100); tear(S,0,0,380,3+u)
    if k==1:                       # embers on bare skin
        S.camera(0,0,0,1); page(S,'bare',0,-80,1.,paper=None); tear(S,0,0,380,3+u,glow=.25)
    if k==2: S.camera(0,0,0,1); S.sprite(S.sky,0,0,w=2100); tear(S,0,0,380,3+u,open=.12+u*.8)
    if k==3: S.camera(0,0,0,1); S.sprite(S.sky,0,0,w=2100); tear(S,-200,0,380,3+u,grow=u*1.02)
    if k==4: S.camera(0,0,0,1); page(S,'bare',0,-80,1.,paper=None); tear(S,0,0,380,3+u,glow=.5,shut=u*1.02)
    if k==5: S.camera(0,0,0,1); S.sprite(S.sky,0,0,w=2100); tear(S,0,0,380,3+u,haul=u*1.02)
    if k==6: S.camera(0,0,0,2.4); S.sprite(S.sky,0,0,w=2100); tear(S,300,200,380,3+u)
    if k==7:                       # things push up under the floor of the tower (s09)
        S.camera(0,0,0,1); S.sprite('assets/cut/_inputs/tear/s09_15.12.png',0,0,w=1920); a=keys(u,[(0,1.),(.5,.6),(.9,.25)])
        def th():
            S.sprite('assets/cut/cast/worrier/head.png',-520,-40,h=640,rot=-14); hand(S,470,60,760,n=5,spread=1.1,claw=1.,rot=12); S.sprite('assets/cut/cast/simurgh/wingL.png',60,-330,h=330,rot=8,opacity=.7)
        bulge(S,th,a,crack=clamp(a*1.6-.6),height=1.1); S.post['paper']=0
    if k==8:                       # the same under the painted sky
        S.camera(0,0,0,1); S.sprite('assets/cut/_inputs/tear/s09_8.00.png',0,0,w=1920)
        def th(): hand(S,-430,-150,620,n=8,spread=1.2,rot=160); S.sprite('assets/cut/cast/oni/head_shock.png',480,-60,h=520,rot=10)
        bulge(S,th,.9,crack=.5,height=1.1); S.post['paper']=0
    if k==9: S.camera(0,80,0,.4655); page_after(S,3+u); S.post['paper']=.18
    if k==10:                      # close: he sits beside it (a stand-in for his sitting drawing)
        S.camera(-190,70,0,1.12)
        with S.group(keep=True) as g: S.sit.draw(-640,SEAT_Y,450,t=t,face='sad',flip=False)
        page_after(S,3+u,fig=g); S.layer(g); S.post['paper']=.18
    if k==11: S.camera(0,0,0,1); S.sprite(S.sky,0,0,w=2100); [small(S,x,y,r,3+u) for x,y,r in((-560,-160,130),(120,-240,70),(560,100,190))]
    if k==12: S.camera(0,0,0,1); page(S,'bare',0,-80,1.,paper=None); crack(S,[(-900,260),(-500,120),(-120,200),(260,-40),(620,-60),(900,-240)],3+u,width=[60,52,44,34,24,12],run=.3+.75*u)
    if k==13:                      # sewing
        S.camera(-60,70,0,1.); n=7; j=u*n*1.02; T=page_after(S,3+u,shut=shut_for(j,n),zip=1.5); sew(S,T,j,n); S.post['paper']=.18
    if k==14:                      # figures in the light and over the edge
        S.camera(0,0,0,1); S.sprite(S.sky,0,0,w=2100); P=S.fool
        def b(): S.sprite('assets/cut/cast/worrier/head.png',-60,120,h=420,flat=.75,flatcol=(.10,.03,.20))
        T=tear(S,-150,0,380,3+u,between=b)
        with S.group(keep=True) as g: P.draw(420,480,560,t=t,face='shock',flip=True)
        lit(S,g,T)
    if k==15: S.camera(0,0,0,1); S.sprite(S.sky,0,0,w=2100); tear(S,0,0,380,3+u,ring=u*1.05,snap=0,ringhot=1,shut=.35,haul=1,glow=lambda q:ramp(q,3,4,1,.4))      # he draws his circle round it
    if k==16:                      # a fist, a many-fingered hand
        S.camera(0,0,0,1); page(S,'bare',0,-80,1.,paper=None); bulge(S,lambda:(hand(S,-480,60,620,curl=1.),hand(S,420,60,620,n=8,spread=1.2,rot=-20)),1.,crack=.6)
    if k==17: S.camera(0,80,0,12*math.exp(-3.25*u)); page_after(S,3+u); S.post['paper']=.18       # out of the black heart of the tear to the wide page
