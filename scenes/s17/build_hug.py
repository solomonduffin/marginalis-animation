"""s17 round 3: the embrace, made of the card's own arm. The Knave of Nooses holds his bauble in exactly this fist, so both hands of the hug are that fist,
and both sleeves are the card's painted sleeves, laid out for the new pose. Written into the rig emb_* (line, col, arr); sit_* is not touched.
python scenes/s17/build_hug.py            then look: python scenes/s17/build_hug.py look out.jpg"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math
import numpy as np,cv2
from PIL import Image
cv2.setNumThreads(4); A='assets/cut/s17/'
RS=json.load(open(A+'sit_col/rig.json'))['parts']
def rd(k,n): a=np.asarray(Image.open(f'{A}sit_{k}/{n}.png').convert('RGBA')).astype(np.float32); a[...,3]/=255; return a
def sim(p0,p1,q0,q1,flip=False,sx=1.):
    """similarity that takes p0->q0 and p1->q1; flip mirrors it across the axis; sx widens it across the axis"""
    p0,p1,q0,q1=[np.array(v,float) for v in(p0,p1,q0,q1)]; a=p1-p0; b=q1-q0; k=np.hypot(*b)/np.hypot(*a); u=a/np.hypot(*a); v=b/np.hypot(*b); P=np.array([u,[-u[1],u[0]]]); Q=np.array([v,[-v[1],v[0]]]); R=Q.T@np.diag([k,(k*sx)*(-1 if flip else 1)])@P; m=np.eye(3); m[:2,:2]=R; m[:2,2]=q0-R@p0; return m
def lay(cv,im,m,box):
    T=np.array([[1,0,-box[0]],[0,1,-box[1]],[0,0,1.]])@m; a=im.copy(); a[...,:3]*=a[...,3:]; b=cv2.warpAffine(a,T[:2],(box[2]-box[0],box[3]-box[1]),flags=cv2.INTER_AREA if abs(np.linalg.det(m[:2,:2]))<.7 else cv2.INTER_CUBIC); al=b[...,3:].clip(0,1); b[...,:3]=b[...,:3].clip(0,255); cv[...,:3]=cv[...,:3]*(1-al)+b[...,:3]; cv[...,3:]=cv[...,3:]*(1-al)+al
