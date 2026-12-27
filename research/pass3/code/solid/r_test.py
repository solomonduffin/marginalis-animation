import sys; sys.path[:0]=['out/check/solid']; from stage import *
a=sys.argv[sys.argv.index('--')+1:]; out=a[0]; only=[int(x) for x in a[1].split(',')] if len(a)>1 else None
s=start(960,540,96); F=Fool(faces=('shock','look','delight'),hands=(('relaxed','open'),('relaxed','open'))); room('out/check/solid/page_front.png',wall_y=.62)
mc,b=mat('card',.8,.1); t=img(mc,'out/check/solid/card.png','CLIP'); link(mc,t.outputs[0],b.inputs['Base Color']); link(mc,t.outputs[1],b.inputs['Alpha']); q_=.93; w,h=300/350*q_,420/350*q_; card=mesh('card',[(-w*.52,0,-14/350*q_),(w*.48,0,-14/350*q_),(w*.48,0,h-14/350*q_),(-w*.52,0,h-14/350*q_)],[[0,1,2,3]],[(0,0),(1,0),(1,1),(0,1)],[mc])
line=mesh('line',[(-.0035,0,.004),(.0035,0,.004),(.0035,0,.93),(-.0035,0,.93)],[[0,1,2,3]],None,[mat('edge',.8,.1)[0]]); line.data.materials[0].node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value=(.42,.30,.16,1)
X,Y,TN=-.26,-.30,8
FLAT=dict(torso=-2,head=-3,crest=6,armL=8,foreL=6,armR=-8,foreR=-6,legL=2,legR=2)
OUTP=dict(hips=(-2,0,-3),torso=(3,-5,4),head=(-4,-7,8),armL=(34,20,0),foreL=(18,40,0),handL=(0,0,60),armR=(-34,16,0),foreR=(-18,40,0),handR=(0,0,-60),legL=(-6,7,0),shinL=(0,-12,0),legR=(7,2,0),shinR=(0,-10,0),crest=-8,tasL=(26,0,0),tasR=(-26,0,0),tasC=16,tasD=-16)
SEE=dict(hips=(-1,0,-3),torso=(-2,3,6),head=(-9,12,16),armL=(22,42,0),foreL=(-14,86,0),handL=(0,-10,-10),armR=(-9,-6,0),foreR=(-4,16,0),legL=(-5,5,0),shinL=(0,-8,0),legR=(5,0,0),shinR=(0,-6,0),crest=8,tasL=(-4,0,0),tasR=(-4,0,0),tasC=2,tasD=-2)
SEE2={**SEE,'handL':(0,-16,150),'head':(-12,9,14),'foreL':(-12,92,0)}
JOY=dict(hips=(1,0,-2),torso=(4,-5,2),head=(8,-6,2),armL=(30,36,0),foreL=(-22,100,0),handL=(0,-8,60),armR=(-30,34,0),foreR=(24,100,0),handR=(0,-8,-60),legL=(-5,12,0),shinL=(0,-22,0),legR=(6,4,0),shinR=(0,-14,0),crest=-10,tasL=(22,0,0),tasR=(18,0,0),tasC=-12,tasD=12)
sw=lambda P,k,a:{**P,**{q:tuple(np.array((tuple(P[q])+(0,0))[:3] if isinstance(P[q],tuple) else (P[q],0,0))+np.array([a*np.sin(k*1.9+j)*np.exp(-k*.35),0,0])) for j,q in enumerate(('tasL','tasR','tasC','tasD','crest')) if q in P}}      # bells go on swinging
TURN={0:90,1:90,2:90,3:90,4:68,5:38,6:14,7:-4,8:0,9:0,10:0,11:0}; TH={12:.04,13:.22,14:.48,15:.78,16:1.10,17:.96}
def setup(i):
    flat=i<12; card.hide_render=not flat; line.hide_render=not(flat and TURN[i]>85); F.root.hide_render=flat
    for o in F.M.values():
        for q in o.values(): q.hide_viewport=False
    if flat: M=Matrix.Translation((X,Y,.004))@Matrix.Rotation(math.radians(-TURN[i]),4,'Z'); card.matrix_world=M; card.hide_render|=TURN[i]>85; line.matrix_world=Matrix.Translation((X,Y,0)); F.place(X,Y,0,z=-9); return
    if i<17: p=lerp(FLAT,OUTP,[.0,.12,.35,.7,1.][i-12]); f='shock'
    elif i<25: p=sw(OUTP,i-17,14); f='shock'
    elif i<28: p=lerp(OUTP,SEE,[.35,.75,1.][i-25]); f='shock' if i<26 else 'look'
    elif i<33: p=sw(SEE,i-28,10); f='look'
    elif i<35: p=lerp(SEE,SEE2,[.5,1.][i-33]); f='look'
    elif i<38: p=sw(SEE2,i-35,6); f='look'
    elif i<40: p=lerp(SEE2,JOY,[.5,1.][i-38]); f='delight'
    else: p=sw(JOY,i-40,14); f='delight'
    F.face(f); F.hand('open' if i>=14 else 'relaxed','open' if i in range(14,26) or i>=39 else 'relaxed'); F.pose(p); F.place(X,Y,TN if i>=17 else TN*(i-12)/5,thick=TH.get(i,1.),z=(.02 if i==39 else None) and None)
area((-2.3,-2.5,2.4),.34,128,(-.1,0,.5),(1,.89,.72)); area((2.6,-2.3,1.0),2.0,20,(0,0,.5),(.64,.76,1)); area((-.9,.45,2.2),.4,16,(-.4,-.4,.8),(1,.9,.72))
cam=camera((-.02,-3.6,.72),(.03,-.2,.495),64)
_s=setup
def setup(i):
    _s(i); aim(cam,*(((-.02,-3.6,.72),(.03,-.2,.495)) if i<25 else ((-.12,-3.3,.86),(-.17,-.3,.745)))); cam.data.lens=64 if i<25 else 112
loop(48,setup,out,100,only)
