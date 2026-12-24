"""Third and last pass for frame 0, after bake_flat.py and bake_match.py: corrects the three sheets pixel by pixel from the real last picture of scene 5 (aged paper edges, the light round the sun), everywhere except behind the Fool, where the correction is guessed from around him.
python scenes/s06/bake_fine.py FIRST_FRAME_OF_S06.png LAST_FRAME_OF_S05.png      (both 1920x1080; can be repeated)"""
import sys,numpy as np,cv2; from PIL import Image
cv2.setNumThreads(4); O='assets/plates/s06/'; H,W=1080,1920; R=lambda p:np.asarray(Image.open(p).convert('RGB').resize((W,H),Image.LANCZOS)).astype(np.float32)
M,T=R(sys.argv[1]),R(sys.argv[2]); D=T-M; L={n:np.asarray(Image.open(O+f'flat_{n}.png').convert('RGBA')).astype(np.float32).copy() for n in('back','tub','front')}
comp=L['back'][...,:3]
for n in('tub','front'): a=L[n][...,3:]/255; comp=comp*(1-a)+L[n][...,:3]*a
yy,xx=np.mgrid[:H,:W]; box=(abs(xx-960)<270)&(yy>150)&(yy<745); f=((np.abs(cv2.GaussianBlur(M-comp,(0,0),1.5)).max(-1)>34)&box).astype(np.uint8); f=cv2.morphologyEx(f,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); f=cv2.dilate(cv2.morphologyEx(f,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8)),np.ones((9,9),np.uint8)).astype(np.float32); f=cv2.GaussianBlur(f,(0,0),2)
fa,ta=L['front'][...,3]/255,L['tub'][...,3]/255; near=lambda m,n:cv2.GaussianBlur(cv2.dilate((m>.015).astype(np.uint8),np.ones((n,n),np.uint8)).astype(np.float32),(0,0),1.2)
def fix(hidden,s=16):      # the exact correction where this sheet is seen, a guessed one from around where something stands before it
    hidden=np.clip(hidden,0,1); k=1-hidden; q=cv2.GaussianBlur(k,(0,0),s); slow=cv2.GaussianBlur(D*k[...,None],(0,0),s)/np.maximum(q,.05)[...,None]; return D*k[...,None]+slow*hidden[...,None]
print('mean difference',np.abs(D).mean().round(2),'fool share',f.mean().round(3))
C=dict(back=fix(np.maximum(f,np.maximum(near(fa,7),near(ta,7)))),tub=fix(np.maximum(f,near(fa,5)))*ta[...,None],front=D*(fa*(1-f*(yy<700)))[...,None])
for n in L: L[n][...,:3]=np.where(L[n][...,3:]>3,(L[n][...,:3]+C[n]*.82).clip(0,255),L[n][...,:3]); Image.fromarray(L[n].astype(np.uint8)).save(O+f'flat_{n}.png')
Image.fromarray((f*255).astype(np.uint8)).save(sys.argv[3]) if len(sys.argv)>3 else None
