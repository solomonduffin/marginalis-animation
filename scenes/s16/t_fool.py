from kit import *
DUR=4.
Q=[(12,70),(25,75),(40,60),(55,45),(70,20),(35,95),(15,110),(-60,-15)]
def setup(S): S.fool=Puppet(S,'assets/cut/fool/motley'); S.line=Puppet(S,'assets/cut/fool/outline'); S.comp=Puppet(S,'assets/cut/fool/compass')
def draw(S,t):
    S.post.update(paper=.3,vig=.2)
    for i,(a,b) in enumerate(Q): S.fool.draw(-770+i*220,460,620,t=t,face='wonder',flip=True,pose=dict(armR=a,foreR=b,armL=60 if i==7 else 10,h_compass=[0,30,60,0,0,-60,0,70][i]),show=('compass',),swap={'eyes':'up'} if i%2 else {},rim=.4)
