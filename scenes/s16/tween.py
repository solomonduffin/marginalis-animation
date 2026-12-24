"""python scenes/s16/tween.py a:b a:b ..   fills single missing hi frames between two rendered neighbours by optical flow (only used where the motion is slow). Lists them in hi/tween.txt"""
import sys,os,numpy as np,cv2
cv2.setNumThreads(4)
D='out/frames3d/s16/hi/'; dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); yy,xx=np.mgrid[0:1080,0:1920].astype('f4')
def rd(f): i=cv2.imread(f'{D}{f:05d}.png',cv2.IMREAD_UNCHANGED).astype('f4'); al=i[...,3:]/255.; return np.concatenate([i[...,:3]*al,i[...,3:]],-1)
g=lambda P:np.clip(P[...,:3].mean(-1)+(255-P[...,3])*.0+P[...,3]*.12,0,255).astype('u1')
def tween(A,B):
    ga,gb=g(A),g(B); F=dis.calc(ga,gb,None); G=dis.calc(gb,ga,None); w=lambda P,V:cv2.remap(P,xx-V[...,0]*.5,yy-V[...,1]*.5,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    M=(w(A,F)+w(B,G))*.5; al=np.clip(M[...,3:],0,255); return np.concatenate([np.where(al>.5,M[...,:3]/np.maximum(al/255.,1e-3),0),al],-1).clip(0,255).astype('u1')
if __name__=='__main__':
    n=0
    for q in sys.argv[1:]:      # ranges a:b in seconds
        a,b=q.split(':')
        for f in range(round(float(a)*24),round(float(b)*24)):
            p=f'{D}{f:05d}.png'
            if os.path.exists(p) or not(os.path.exists(f'{D}{f-1:05d}.png') and os.path.exists(f'{D}{f+1:05d}.png')): continue
            cv2.imwrite(p,tween(rd(f-1),rd(f+1)),[cv2.IMWRITE_PNG_COMPRESSION,2]); open(D+'tween.txt','a').write(f'{f}\n'); n+=1
    print('tweened',n)
