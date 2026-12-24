"""a drawing-board tool, not used by the film: where his joints are on screen for a pose, and the arm angles that bring the Compass to a point. No GPU."""
import sys,os,math,numpy as np
sys.path.insert(0,'.'); sys.path.insert(0,'scenes/s15')
import act,geo
from kit.puppet import Puppet
class _S:
    def tex(self,*a,**k): pass
F=Puppet(_S(),'assets/cut/fool/motley')
KEY=dict(hip=('hips',358,168),kneeL=('shinL',194,95),toeL=('shinL',60,1190),kneeR=('shinR',194,95),toeR=('shinR',60,1190),shL=('armL',265,82),elL=('foreLo',200,70),handL=('foreLo',200,640),shR=('armR',82,71),elR=('foreR',82,82),fist=('handR',78,106),tip1=('h_compass',10,1165),tip2=('h_compass',765,1155),chin=('head',330,1150),crown=('head',507,0))
def where(a,pose=None):
    M=F.solve(a['x'],a['y'],a['h'],pose or a['pose'],rot=a['rot'],jitter=0); return {k:np.array(F.point(M,*v))+[960,540] for k,v in KEY.items()}
def reach(a,pose,target,part='fist',keys=('armR','foreR'),near=None):
    """two arm angles that bring `part` to the screen point; the solution nearest to `near`"""
    best=None
    for x in np.arange(-70,175,6.):
        for y in np.arange(-10,140,6.):
            q={**pose,keys[0]:x,keys[1]:y}; e=np.hypot(*(where(a,q)[part]-target)); c=e+(0 if near is None else .1*(abs(x-near[0])+abs(y-near[1])))
            if best is None or c<best[0]: best=(c,x,y,e)
    for s in (2.,.7,.25):
        for _ in range(12):
            c0=best
            for dx in (-s,0,s):
                for dy in (-s,0,s):
                    x,y=c0[1]+dx,c0[2]+dy; e=np.hypot(*(where(a,{**pose,keys[0]:x,keys[1]:y})[part]-target)); c=e+(0 if near is None else .01*(abs(x-near[0])+abs(y-near[1])))
                    if c<best[0]: best=(c,x,y,e)
    return best
if __name__=='__main__':
    for t in map(float,sys.argv[1].split(',')):
        a=act.fool(t); w=where(a); print(t,'foot',round(a['x']+960),round(a['y']+540),'h',round(a['h']),'rot',round(a['rot'],1),'touch',np.round(geo.pxc(geo.TP,geo.camF(t))[:2]+[960,540]) if t<8 else ''); print('   ',{k:tuple(int(round(z)) for z in v) for k,v in w.items()})
