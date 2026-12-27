"""which film frames Blender has to make -> plan.json. python scenes/s37/plan.py
Every pose (one frame in three), and the frames between only where the camera moves so much that wall and figure slide against each other. The rest is the last pose, enlarged and shifted by scene.py (near()): the camera drifts there by less than a pixel of depth."""
import sys,json,math,numpy as np; sys.path.insert(0,'scenes/s37'); import act37 as A
def proj(t,P):
    e,to=map(np.array,A.cam(t)); f=(to-e)/np.linalg.norm(to-e); r=np.cross(f,(0,0,1.)); r/=np.linalg.norm(r); u=np.cross(r,f); d=np.array(P)-e; k=64/36*1920/(d@f); return np.array((d@r*k,-(d@u)*k)),k
def near(t,b):
    """scale and shift that carry the picture of camera time b to camera time t, true at his place"""
    x=A.act(b)[4][0]; p0,k0=proj(b,(x,0,.6)); p1,k1=proj(t,(x,0,.6)); return k1/k0,p1-p0*(k1/k0)
def err(n):
    b=n-n%3; t,tb=n/24,b/24; s,o=near(t,tb); x=A.act(tb)[4][0]; return max(np.abs(proj(tb,P)[0]*s+o-proj(t,P)[0]).max() for P in((x+.45,.36,.9),(x-.45,.36,.2),(x,0,.95)))
def gap(n):
    """pixels by which the last pose, enlarged and shifted, leaves the edge of the frame bare (scene.py lays it 1.2 % larger underneath)"""
    s,o=near(n/24,(n-n%3)/24); q=s*1.012; return max(960+o[0]-960*q-0,960-o[0]-960*q,540+o[1]-540*q,540-o[1]-540*q)
if __name__=='__main__':
    P=[i for i in range(81,408) if i%3==0]; Q=[i for i in range(81,408) if i%3 and(err(i)>2.2 or gap(i)>0)]; json.dump(dict(render=[78]+P+Q,poses=[78]+P),open('scenes/s37/plan.json','w')); import os
    miss=[i for i in P+Q if not os.path.exists(f'out/frames3d/s37/{i:05d}.png')]; print(len(P)+len(Q),'frames; missing',len(miss),'poses',len([i for i in miss if i%3==0])); print(Q)
