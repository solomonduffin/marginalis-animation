import sys; sys.path[:0]=['out/check/solid']; from stage import *
out=sys.argv[sys.argv.index('--')+1]; s=start(1920,1080,int(os.environ.get('SPP','128')))
F=Fool(faces=('shock',),hands=(('open',),('relaxed',))); room('out/check/solid/page_front.png',wall_y=.62)
F.pose(dict(hips=(-2,0,-4),torso=(2,-4,6),armL=(16,38,10),foreL=(20,72,0),handL=(0,10,60),armR=(-20,-8,0),foreR=(-14,30,0),handR=(0,0,10),head=(-4,-6,16),legL=(-5,9,0),shinL=(0,-14,0),legR=(6,-3,0),shinR=(0,-3,0),crest=6,tasL=(8,0,0),tasR=(-6,0,0),tasA=(-10,0,0),tasB=8,tasC=6,tasD=-5)); F.place(-.38,-.30,14)
area((-2.3,-2.5,2.4),.34,128,(-.1,0,.5),(1,.89,.72)); area((2.6,-2.3,1.0),2.0,20,(0,0,.5),(.64,.76,1)); area((-.9,.45,2.2),.4,16,(-.4,-.4,.8),(1,.9,.72))
camera((-.02,-3.6,.72),(.03,-.2,.495),61.5); shoot(out)
