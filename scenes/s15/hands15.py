"""his open hands with five painted fingers instead of the mitten of the old rig. The hand is the one of scene 3 (assets/cut/s03/p_palm8.png, read only).
    python scenes/s15/hands15.py     makes assets/cut/s15/palm_L.png, palm_R.png, sleeve_L.png, sleeve_R.png
    fingers(S,P)                     puts them on a rig: the forearm keeps its place, 'palmL' and 'palmR' hang on it"""
import os,sys,numpy as np
K=.42
def fingers(S,P):
    for s,px in(('L',185.),('R',235.)):
        U='../../s15/'; q=P.parts['fore'+s+'o']; q['img']=U+f'sleeve_{s}.png'; q.pop('faces',None); P.parts['palm'+s]=dict(img=U+f'palm_{s}.png',pivot=[320.,64.],parent='fore'+s+'o',at=[px,386.],z=q['z']-.05,scale=K,grp='open'+s)
        for n in(f'sleeve_{s}',f'palm_{s}'): S.tex(os.path.join(P.dir,U+n+'.png'))
    return P
if __name__=='__main__':
    import cv2; from PIL import Image
    rd=lambda p:np.asarray(Image.open(p).convert('RGBA')).copy()
    for s in 'LR':
        a=rd(f'assets/cut/fool/motley/fore{s}_open.png'); a[392:,:,3]=0; Image.fromarray(a).save(f'assets/cut/s15/sleeve_{s}.png')
    p=rd('assets/cut/s03/p_palm8.png').astype(np.float32); A=p[...,3:]/255; h,w=A.shape[:2]
    m=np.zeros((h+40,w+40),np.float32); C=np.zeros((h+40,w+40,3),np.float32); m[20:20+h,20:20+w]=A[...,0]; C[20:20+h,20:20+w]=p[...,:3]
    rim=cv2.GaussianBlur(cv2.dilate(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))),(0,0),1.2); rim=np.clip(rim*1.0,0,1); rim[:44]=m[:44]      # the pale edge of the cut paper, as every part of him has it; not at the wrist
    n=np.random.default_rng(3).normal(0,5,m.shape)[...,None]; o=C*m[...,None]+(np.array([222,201,164],np.float32)+n)*(1-m[...,None]); o=np.dstack([o,rim*255]).clip(0,255).astype(np.uint8)
    Image.fromarray(o).save('assets/cut/s15/palm_L.png'); Image.fromarray(o[:,::-1].copy()).save('assets/cut/s15/palm_R.png'); print(o.shape)
