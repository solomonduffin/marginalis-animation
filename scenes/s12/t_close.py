import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import fool12 as F2
DUR=6.
def setup(S): S.F=F2.load(S); S.fool=Puppet(S,'assets/cut/fool/motley')
def draw(S,t):
    S.camera(0,0,0,1); S.sprite('assets/plates/s12/silk.jpg',0,0,w=2900); H=1400; Y=1180; i=int(t)
    if i==0: F2.draw(S,S.F,-420,Y,H,dict(torso=4,head=-6),'worry',t); F2.draw(S,S.F,420,Y,H,dict(torso=4,head=-6),'concentrate',t,swap=dict(eyes='tight'))
    if i==1: F2.draw(S,S.F,-200,Y,H,dict(torso=-6,head=-10,LX=-330,LY=250,LS=1,OH=185),'sad',t,open_=True); F2.draw(S,S.F,520,Y,H,dict(torso=-6,head=-10,LX=-250,LY=330,LS=-1,OH=175),'shock',t,open_=True)
    if i==2: S.fool.draw(-300,Y,H,t=t,pose=dict(torso=-4,head=-8,armL=20,foreL=20,armR=-100,foreR=2,h_compass=0),face='concentrate',swap=dict(eyes='tight'),show=('robe','crown','compass'))
