"""24 Dec, 15:05: scene 5's round 2 redrew six people of the kneeling crowd in its last picture. Only they are carried over into cloth.png, from the finished film pictures, no GPU needed:
  ffmpeg -sseof -0.1 -i out/scenes/s05.mp4 -update 1 assets/cut/_inputs/s06/s05last.png ; first picture of the s06 final made with the old cloth -> assets/cut/_inputs/s06/s06_oldcloth.png ; then this, once."""
import numpy as np,cv2; from PIL import Image
L=lambda p:np.asarray(Image.open(p)).astype(np.float32); O='assets/plates/s06/cloth.png'
new,old,c=L('assets/cut/_inputs/s06/s05last.png')[...,:3],L('assets/cut/_inputs/s06/s06_oldcloth.png')[...,:3],L(O).copy(); D=new-old
m=(np.abs(D).max(-1)>14).astype(np.uint8); m[:630]=0; m[:,1000-430:1060]=0      # not the Fool, not the Marotte
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3))); m=cv2.dilate(m,np.ones((15,15))); w=cv2.GaussianBlur(m.astype(np.float32),(0,0),2.5)[...,None]; print('share of the picture',m.mean().round(3))
c[...,:3]+=D*w; Image.fromarray(c.clip(0,255).round().astype(np.uint8)).save(O); Image.fromarray((w[...,0]*255).astype(np.uint8)).save('out/frames/s06_patchmask.png')
