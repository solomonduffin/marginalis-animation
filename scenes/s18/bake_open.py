"""the open hands of the standing Fool with five fingers (the shared ones are mittens): his own sleeves (assets/cut/fool/motley/fore?_open.png), the hand of fore5_lie.png (bake_hand5.py). Same size and joints -> assets/cut/s18/open5_L.png, open5_R.png. And from the same hand the thumb alone (lie_thumb.png), to lay over what he holds"""
from PIL import Image; import numpy as np,cv2
H=np.asarray(Image.open('assets/cut/s18/fore5_lie.png').convert('RGBA')).copy(); h=H.copy(); h[:399]=0; ys,xs=np.where(h[...,3]>30); print('hand',xs.min(),xs.max(),ys.min(),ys.max())
hand=Image.fromarray(h[ys.min():ys.max()+1,xs.min():xs.max()+1]); cx=232-xs.min()
for sd in 'LR':
    a=Image.open(f'assets/cut/fool/motley/fore{sd}_open.png').convert('RGBA'); s=np.asarray(a).copy(); row=np.where(s[380,:,3]>128)[0]; mid=(row.min()+row.max())/2; s[389:]=0; k=.98; q=hand.resize((int(hand.width*k),int(hand.height*k)),3); c=cx*k
    if sd=='L': q=q.transpose(Image.FLIP_LEFT_RIGHT); c=q.width-c
    o=Image.new('RGBA',a.size,(0,0,0,0)); o.alpha_composite(q,(int(mid-c),384)); o.alpha_composite(Image.fromarray(s)); o.save(f'assets/cut/s18/open5_{sd}.png'); print(sd,a.size,mid)
# the same arm turned over (thumb above), joint at x=234 as before; and its thumb alone, to lie over the hand of the child
g=np.zeros_like(H); m=H[:,::-1]; g[:,20:]=m[:,:-20]; Image.fromarray(g).save('assets/cut/s18/fore5_grip.png'); k=np.zeros(g.shape[:2],np.uint8); f=lambda x:H.shape[1]-1-x+20; cv2.fillPoly(k,[np.array([(f(x),y) for x,y in((112,565),(112,515),(168,452),(203,434),(222,462),(203,500),(150,560))])],255); t=g.copy(); t[...,3]=(t[...,3]*(cv2.GaussianBlur(k,(0,0),1.2)/255.)).astype(np.uint8); Image.fromarray(t).save('assets/cut/s18/grip_thumb.png')
