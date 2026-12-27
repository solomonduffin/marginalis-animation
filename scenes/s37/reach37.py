"""where a hand of the solid Fool is, and the angles that bring it to a point: python scenes/s37/reach37.py   (torso coordinates: x screen right, y away from us, z up; belly front about (0,-.05,.06))"""
import numpy as np, math
from scipy.optimize import minimize
def rot(v): a,b,c=[math.radians(q) for q in v]; b=-b; ca,sa,cb,sb,cc,sc=math.cos(a),math.sin(a),math.cos(b),math.sin(b),math.cos(c),math.sin(c); return np.array([[ca,0,sa],[0,1,0],[-sa,0,ca]])@np.array([[1,0,0],[0,cb,-sb],[0,sb,cb]])@np.array([[cc,-sc,0],[sc,cc,0],[0,0,1.]])
SH=dict(L=((-.076,-.002,.146),.1242),R=((.095,-.002,.146),.1024))
def fk(s,arm,fore): o,l=SH[s]; A=rot(arm); e=np.array(o)+A@(0,0,-l); return e,e+A@rot(fore)@(0,0,-.108)
def solve(s,hand,elbow,w=.15):
    f=lambda q:((fk(s,q[:3],(0,q[3],0))[1]-hand)**2).sum()+w*((fk(s,q[:3],(0,q[3],0))[0]-elbow)**2).sum()+1e-4*max(0,q[3]-128)**2+1e-4*max(0,-q[3])**2
    b=min((minimize(f,x0,method='Nelder-Mead',options=dict(maxiter=6000,xatol=1e-3,fatol=1e-10)) for x0 in((40,20,60,90),(20,20,80,110),(50,-10,40,90),(-40,20,-60,90),(-20,20,-80,110))),key=lambda r:r.fun); q=b.x; e,h=fk(s,q[:3],(0,q[3],0)); return q.round(0),e.round(3),h.round(3)
if __name__=='__main__':
    for n,a in dict(feel_flat=('L',(.0,-.030,.045),(-.17,-.03,.05)),feel_flat2=('L',(.02,-.030,.085),(-.18,-.03,.07)),knock_up=('L',(-.03,-.125,.110),(-.18,-.06,.08)),knock_hit=('L',(-.015,-.072,.105),(-.18,-.03,.07)),back=('R',(.01,.055,.07),(.19,.03,.05)),back2=('R',(-.005,.05,.10),(.19,.035,.06))).items(): print(n,*solve(*a))
