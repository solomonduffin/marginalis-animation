import sys; sys.path[:0]=['out/check/solid']; from stage import *
out=sys.argv[sys.argv.index('--')+1]; s=start(1920,1080,int(os.environ.get('SPP','128')))
F=Fool(faces=('look',),hands=(('relaxed',),('open',))); room('out/check/solid/page_back.png',wall_y=.75)
# he feels behind himself and looks over his shoulder
F.pose(dict(hips=(1,0,6),torso=(-2,-3,14),head=(3,4,108),armL=(8,-14,0),foreL=(4,18,0),armR=(-16,-34,0),foreR=(26,46,0),handR=(0,0,40),legL=(-3,-4,0),shinL=(0,-3,0),legR=(4,5,0),shinR=(0,-3,0),crest=4,tasL=(6,0,0),tasR=(-6,0,0),tasA=-6,tasB=8,tasC=4,tasD=-6)); F.place(-.16,-.55,190)
area((-2.4,-2.2,2.5),.36,125,(-.1,-.4,.6),(1,.89,.72)); area((2.6,-2.6,1.0),1.8,26,(0,-.4,.5),(.64,.76,1)); area((.9,.5,2.1),.4,16,(-.1,-.5,.8),(1,.9,.72))
camera((.12,-3.1,.80),(.14,-.4,.555),68); shoot(out)
