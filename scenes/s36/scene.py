"""s36 THE STAVE. The pictures are made by scenes/s36/stave.py (a shader of its own) and lie in out/frames3d/s36_r3/0000.png to 0302.png; here they are only played, unchanged: the house look is off, because the frames bring their own paper and their own dark edge."""
from kit import *
import os,cv2,moderngl,numpy as np
DUR=12.625
D=os.environ.get('S36DIR','out/frames3d/s36_r3')
def setup(S): S.old=[]
def draw(S,t):
    n=min(302,int(round(t*24)))
    while n>0 and not os.path.exists(f'{D}/{n:04d}.png'): n-=1
    a=cv2.imread(f'{D}/{n:04d}.png')[...,::-1].astype('f4')/255
    a=np.where(a>.8,.8-np.log(np.maximum(1-(a-.8)/.2,.012))/3,a)      # the house softens everything above .8; undone here beforehand
    for x in S.old: x.release()
    h,w=a.shape[:2]; T=S._gl.texture((w,h),4,np.dstack([a,np.ones((h,w),'f4')]).astype('f2').tobytes(),dtype='f2'); T.filter=(moderngl.LINEAR,)*2; T.repeat_x=T.repeat_y=False; S.old=[T]
    S.sprite(T,0,0,w=1920,sharp=0,screen=True)
    S.post.update(bloom=0,vig=0,grain=0,paper=0,sharpen=0,sat=1,contrast=1,expo=1)
