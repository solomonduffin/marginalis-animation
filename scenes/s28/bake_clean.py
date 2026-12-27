"""s28: two puppets of assets/cut/cast with their writing taken off (no letters in the film) -> assets/cut/s28/oni, assets/cut/s28/lantern"""
import cv2,numpy as np,shutil,os,glob
for n in('oni','lantern'): shutil.copytree(f'assets/cut/cast/{n}',f'assets/cut/s28/{n}',dirs_exist_ok=True)
def clean(f,P,th=150,k=7):
    a=cv2.imread(f,-1); m=np.zeros(a.shape[:2],np.uint8); cv2.fillPoly(m,[np.array(P,np.int32)],1); g=a[...,:3].max(-1); d=((g<th)&(m>0)&(a[...,3]>200)).astype(np.uint8); d=cv2.dilate(d,np.ones((k,k)))*m; a[...,:3]=cv2.inpaint(a[...,:3],d*255,5,cv2.INPAINT_TELEA); cv2.imwrite(f,a)
clean('assets/cut/s28/oni/robe.png',[(436,604),(508,604),(512,764),(420,766)],175)
q=2.236
for f in glob.glob('assets/cut/s28/lantern/body*.png'): clean(f,[(x*q,y*q) for x,y in((0,195),(55,150),(85,85),(112,62),(144,70),(128,100),(104,142),(90,180),(76,215),(66,250),(64,330),(68,400),(76,455),(0,455))],135,9); clean(f,[(x*q,y*q) for x,y in((312,164),(378,164),(378,216),(312,216))],120,7)
