"""his free arm with a hand of five fingers for the farewells (the shared open hand is a mitten in close shots): the sleeve of assets/cut/s17/emb_col/foreRo.png, the hands of s04 (rh_open: palm to us) and s03 (p_palm8: seen from the back). -> assets/cut/s18/fore5_wave.png, fore5_lie.png, same size and joints"""
from PIL import Image; import numpy as np
A=Image.open('assets/cut/s17/emb_col/foreRo.png').convert('RGBA'); W,H=A.size; CUFF=398; ref=np.asarray(A)[430:600].reshape(-1,4); ref=ref[ref[:,3]>200][:,:3].mean(0)
def arm(s):
    """the sleeve is no sausage: thick below the elbow, narrow at the wrist, one side in shadow, three folds"""
    import cv2; yy,xx=np.mgrid[:H,:W].astype(np.float32); u=np.clip((yy-120)/250.,0,1); u=u*u*(3-2*u); k=1.06-.36*u; cx=232.+10*np.sin(yy/398.*3.1); q=cv2.remap(s.astype(np.float32),(232+(xx-cx)/k).astype(np.float32),yy,cv2.INTER_LINEAR,borderValue=(0,0,0,0)); v=(xx-cx)/(80*k); d=np.clip((v+.05)/.95,0,1); m=1-.46*d**1.3+.10*np.clip(-v,0,1)
    for y0,b,w in((52,34,9),(96,26,7),(330,-14,6)): m*=1-.34*np.exp(-((yy-y0-b*(1-v*v))/w)**2)*np.clip(1.1-abs(v+.1),0,1)
    q[...,:3]*=(m[...,None]*np.array([1.,.97+.0,.95])); return np.clip(q,0,255).astype(np.uint8)
def make(f,rot,box,L,at,out,flip=False):
    h=Image.open(f).convert('RGBA'); h=h.crop(h.getbbox()); h=h.transpose(Image.FLIP_LEFT_RIGHT) if flip else h; h=h.rotate(rot,expand=True,resample=3); h=h.crop(h.getbbox()); k=L/h.size[1]; h=h.resize((int(h.size[0]*k),int(L)),3); a=np.asarray(h).astype(float); m=a[a[...,3]>200][:,:3].mean(0); a[...,:3]=np.clip(a[...,:3]*(ref/m*.6+.4),0,255); h=Image.fromarray(a.astype(np.uint8))
    P=Image.new('RGBA',(W,H+60),(0,0,0,0)); P.alpha_composite(h,(int(at[0]-h.size[0]*box),at[1])); s=np.asarray(A).copy(); y=np.arange(H)[:,None]; s[...,3]=(s[...,3]*np.clip((CUFF-y)/2.,0,1)).astype(np.uint8); P.alpha_composite(Image.fromarray(arm(s)),(0,0)); P.save(out); print(out,P.size,h.size)
make('assets/cut/s04/rh_open.png',90,.52,300,(236,CUFF-34),'assets/cut/s18/fore5_wave.png',True)
make('assets/cut/s03/p_palm8.png',0,.50,300,(232,CUFF-50),'assets/cut/s18/fore5_lie.png')
# the small loose leaves at the far end of the row, alone: they hang behind the arm of the learned hand (great18.tail)
a=np.asarray(Image.open('assets/cut/s18/reader/leaf09.png').convert('RGBA')).copy(); y,x=np.mgrid[:a.shape[0],:a.shape[1]]; a[x<700+(400-((y-240)*3-240)*.246)/3-1]=0; Image.fromarray(a).save('assets/cut/s18/reader/tail.png')
