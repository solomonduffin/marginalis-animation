"""the walk at 8 poses a second, four poses to a step: r_walk.py out_dir [frames]"""
import sys; sys.path[:0]=['out/check/solid']; from stage import *
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=[int(x) for x in a[1].split(',')] if len(a)>1 else None
s=start(960,540,96); F=Fool(faces=('look','happy'),hands=(('relaxed',),('relaxed',))); room('out/check/solid/page_front.png',wall_y=.62)
area((-2.3,-2.5,2.4),.34,128,(-.1,0,.5),(1,.89,.72)); area((2.6,-2.3,1.0),2.0,20,(0,0,.5),(.64,.76,1)); area((-.9,.45,2.2),.4,16,(-.4,-.4,.8),(1,.9,.72)); camera((-.02,-3.6,.72),(.03,-.2,.495),64)
STEP=.30
def setup(i): p=i/4.; F.pose(walk(p)); F.face('look' if i<12 else 'happy'); F.place(.80-STEP*p,-.34,62)
loop(24,setup,out,100,only)
