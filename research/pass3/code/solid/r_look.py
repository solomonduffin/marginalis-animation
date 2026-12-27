import sys; sys.path[:0]=['out/check/solid']; from stage import *
A=sys.argv[sys.argv.index('--')+1:]; view=A[0]; out=A[1]
s=start(1000,1100,64)
F=Fool(faces=('shock',),hands=(('open',),('relaxed',))); room()
F.pose(dict(armL=(12,20,0),foreL=(10,70,0),armR=(-14,0,0),foreR=(-6,25,0),head=(-5,0,12),legL=(-3,4,0),legR=(4,-4,0),tasC=6,tasD=-5)); F.place(0,0,dict(front=18,side=85,back=200)[view])
area((-2.2,-2.2,2.3),.5,90,(0,0,.5),(1,.9,.76)); area((2.4,-1.8,1.2),1.6,22,(0,0,.5),(.7,.8,1)); area((.8,1.6,1.8),.5,30,(0,0,.7),(1,.9,.75))
camera((0,-3.3,.62),(0,0,.50),118); shoot(out)
