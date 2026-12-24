"""solves the poses that touch something (see ik.py). prints them for act.py"""
import sys; sys.path.insert(0,'scenes/s15'); from ik import *
P=act.P
def comp(a,pose,tip,ang,near=None,part='tip1',H=(369,276),V=(10,1165)):
    """tip of the Compass at a screen point, its leg at the angle ang (0 = hanging straight down, positive = tip to the left)"""
    s=a['h']/3130*.86; L=math.hypot(V[0]-H[0],V[1]-H[1])*s; u=np.array([-math.sin(math.radians(ang)),math.cos(math.radians(ang))]); f=np.asarray(tip,float)-u*L
    c,x,y,e=reach(a,pose,f,near=near); q={**pose,'armR':float(x),'foreR':float(y)}; b=min(np.arange(-180,180,.5),key=lambda h:np.hypot(*(where(a,{**q,'h_compass':h})[part]-tip))); q['h_compass']=float(b); return q,e
def solve(t,h,rot,x,y,pose,tip=None,ang=30,hand=None,nR=None,nL=None):
    a=dict(x=x-960,y=y-540,h=h,rot=rot); k=h/1000.; R=pose['root']; pose={**pose,'root':(R[0],R[1]*k,R[2]*k)}
    if tip is not None: pose,e=comp(a,pose,tip,ang,nR); print('  compass miss %.1f px'%e)
    if hand is not None: c,p,q,e=reach(a,pose,hand,'handL',('armL','foreLo'),nL); pose={**pose,'armL':float(p),'foreLo':float(q)}; print('  hand miss %.1f px'%e)
    pose['root']=R; print(t,'P(dy=%g,dx=%g,%s)'%(R[2],R[1],','.join(f'{i}={round(v,1):g}' for i,v in pose.items() if i!='root')))
# the Compass on the edge of the valley, he kneels
G=1000                                   # a figure of 1000 px standing at (0,0): all targets in thousandths of his height
def S(name,pose,tip,ang,hand,nR=None,nL=None): solve(name,1000,0,0,0,pose,np.array(tip,float)if tip else None,ang,np.array(hand,float) if hand else None,nR,nL)
t0=np.array(geo.pxc(geo.TP,geo.camF(6.8))[:2]); a=act.fool(6.8); k=1000/a['h']; tp=((t0[0]-a['x'])*k,(t0[1]-a['y'])*k-2); print('touch in thousandths',tp)
S('SET',P(dy=388,dx=-60,hips=-10,torso=-46,legL=34,shinL=-112,legR=2,shinR=-80,head=26,crest=-14),tp,18,(-110,-5),nR=(60,40),nL=(0,40))
S('HOLD1',P(dy=395,dx=40,hips=-12,torso=-54,legL=36,shinL=-112,legR=0,shinR=-78,head=34,crest=12),(-300,14),20,(-170,6),nR=(60,40),nL=(0,40))
S('HOLD2',P(dy=404,dx=46,hips=-14,torso=-60,legL=42,shinL=-114,legR=-4,shinR=-72,head=44,crest=-12),(-300,14),26,(-170,6),nR=(60,40),nL=(0,40))
S('FLOAT',P(dy=500,dx=60,hips=-40,torso=-38,legL=-34,shinL=-16,legR=-58,shinR=-14,head=40,crest=22),(-500,20),50,(-370,20),nR=(90,40),nL=(60,30))
S('FLOA2',P(dy=490,dx=60,hips=-36,torso=-38,legL=-54,shinL=-20,legR=-40,shinR=-24,head=34,crest=-16),(-500,20),54,(-370,20),nR=(90,40),nL=(60,30))
