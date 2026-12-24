from kit import *
DUR=1.
q_=lambda **k:k
R=('robe','crown','compass'); C=('crown','compass')
P=[
 ('A proud',q_(root=(-2,0,0),torso=-4,head=-8,armL=34,foreL=70,armR=-58,foreR=-40,h_compass=60,crest=10),'smug',{},R),
 ('B wind',q_(root=(6,0,3,1.03,.96),torso=9,head=6,armL=40,foreL=50,armR=30,foreR=20,h_compass=30,crest=-22),'concentrate',{},R),
 ('C lift',q_(root=(-4,0,-3,.985,1.045),torso=-6,head=-12,armL=40,foreL=62,armR=-138,foreR=-14,h_compass=50,crest=24),'power',{},R),
 ('D lift',q_(root=(-4,0,-3,.985,1.045),torso=-6,head=-12,armL=20,foreL=80,armR=-120,foreR=-30,h_compass=90,crest=24),'power',{},R),
 ('E lookL',q_(root=(-2,0,0),torso=-4,head=-12,armL=16,foreL=10,armR=-70,foreR=-34,h_compass=66,crest=-14),'curious',dict(eyes='left'),R),
 ('F lookR',q_(root=(3,0,0),torso=5,head=14,armL=16,foreL=10,armR=-30,foreR=-24,h_compass=70,crest=14),'worry',dict(eyes='right'),R),
 ('G call',q_(root=(-7,-3,0),torso=-8,head=-10,armL=62,foreLo=34,armR=-18,foreR=-16,h_compass=74,crest=-12),'worry',dict(eyes='left',mouth='o'),R+('openL',)),
 ('H drop',q_(root=(0,0,2),torso=4,head=-20,armL=12,foreLo=4,armR=-10,foreR=-6,h_compass=76,crest=-34,earL=14,earR=-14),'sad',dict(eyes='down'),R+('openL',)),
 ('I glow',q_(root=(2,0,0),torso=3,head=10,armL=12,foreL=6,armR=-12,foreR=-10,h_compass=76,crest=4),'wonder',dict(eyes='up'),R),
 ('J bare',q_(root=(2,0,0),torso=-4,head=-14,armL=14,foreL=4,armR=-14,foreR=-6,h_compass=72,crest=18),'wonder',dict(eyes='up'),C)]
def setup(S): S.f=Puppet(S,'assets/cut/fool/motley')
def draw(S,t):
    S.sprite('assets/plates/s12/silk.jpg',0,0,w=2000)
    for i,(n,q,f,sw,sh) in enumerate(P): S.f.draw(-760+380*(i%5),-40+500*(i//5),420,t=0.,pose=q,face=f,swap=sw,show=sh,seed=5,jitter=0,rim=.4,shadow=.4)
