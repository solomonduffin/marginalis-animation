import sys; sys.path[:0]=['out/check/solid']; from stage import *
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; L=a[1].split(',') if len(a)>1 else ['shock','delight','sad','wonder']
s=start(1920,1080,int(os.environ.get('SPP','128')))
P=dict(shock=(dict(head=(-4,-9,2),torso=(0,-3,0),armL=(22,40,0),foreL=(-30,96,0),handL=(0,-6,50),armR=(-22,40,0),foreR=(30,96,0),handR=(0,-6,-50),tasL=14,tasR=-14,crest=-6),('open','open'),6),
 delight=(dict(head=(9,-3,-6),torso=(3,-3,0),armL=(20,8,0),armR=(-20,30,0),foreR=(20,110,0),tasL=(24,0,0),tasR=(16,0,0),crest=-8),('open','fist'),-6),
 sad=(dict(head=(-9,16,12),torso=(-2,6,0),armL=(4,10,0),foreL=(-24,88,0),armR=(-4,10,0),foreR=(24,88,0),handL=(0,20,0),handR=(0,20,0),tasL=(-4,0,0),tasR=(-4,0,0),crest=18),('relaxed','relaxed'),14),
 wonder=(dict(head=(8,-20,-10),torso=(0,-3,0),armL=(8,14,0),foreL=(-26,112,0),handL=(0,-14,40),armR=(-10,0,0),tasL=(-10,0,0),tasR=(-10,0,0),crest=-4),('open','relaxed'),-10))
FL=[]
for i,f in enumerate(L):
    p,h,tn=P.get(f,P['sad']); F=Fool(faces=(f,),hands=((h[0],),(h[1],)),name=f'F{i}'); F.pose(p); F.place((i-1.45)*.292,0,tn+(1.5-i)*3,z=0)
room(wall_y=.55); mw,b=mat('w',.9,.1); t=img(mw,'assets/plates/s01/vel_a.jpg','EXTEND'); link(mw,mix(mw,1.,t.outputs[0],(.46,.41,.37),'MULTIPLY'),b.inputs['Base Color']); mesh('w',[(-1.6,.5,0),(1.6,.5,0),(1.6,.5,1.8),(-1.6,.5,1.8)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],[mw])
area((-2.0,-2.3,2.3),.36,92,(0,0,.8),(1,.90,.75)); area((2.4,-2.0,1.0),1.8,16,(0,0,.8),(.64,.76,1)); area((.2,.40,1.9),1.2,10,(0,0,.8),(1,.9,.72))
camera((0,-4.6,.86),(0,0,.715),134); shoot(out)
