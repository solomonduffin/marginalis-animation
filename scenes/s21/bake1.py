"""1: the picture without its frame, painted on by 50 px all round (E.png); 2: close looks for tracing."""
from lib21 import *
im=P(); o=im.copy(); X0,X1,Y0,Y1=54,2768,64,1412
m=np.ones((PH,PW),np.float32); m[Y0:Y1,X0:X1]=0
# seed: mirror the paint outward, then let the patcher repaint in strips of full resolution
yi=np.clip(np.where(np.arange(PH)<Y0,2*Y0-np.arange(PH),np.where(np.arange(PH)>=Y1,2*Y1-2-np.arange(PH),np.arange(PH))),0,PH-1); xi=np.where(np.arange(PW)<X0,2*X0-np.arange(PW),np.where(np.arange(PW)>=X1,2*X1-2-np.arange(PW),np.arange(PW))); seed=im[yi][:,xi]
o=seed.copy()
def strip(x0,y0,x1,y1,mm):
    c=o[y0:y1,x0:x1]; k=mm[y0:y1,x0:x1]; o[y0:y1,x0:x1]=lama(c,k)
M=m.copy()
for x in range(0,PW,900):
    a,b=max(0,x-150),min(PW,x+1050)
    for y0,y1 in((0,420),(PH-420,PH)):
        k=np.zeros_like(M); k[y0:y1,a:b]=M[y0:y1,a:b]; k[:,:X0]=0; k[:,X1:]=0; strip(a,y0,b,y1,k); M[y0:y1,a:min(PW,x+900)]*=(k[y0:y1,a:min(PW,x+900)]<.5)
for y in range(0,PH,700):
    a,b=max(0,y-150),min(PH,y+850)
    for x0,x1 in((0,420),(PW-420,PW)):
        k=np.zeros_like(M); k[a:b,x0:x1]=m[a:b,x0:x1]; k[:,X0:X1]=0; strip(x0,a,x1,b,k)
Image.fromarray(o.astype(np.uint8)).save(F+'E.png'); show('E_s.png',o,s=.68)
g=np.concatenate([o[1100:1490,:1420],o[1100:1490,1420:]],0); show('E_b.png',g)
show('hoop1.png',o,(1180,740,1860,1340),1.5); show('hoop2.png',o,(1680,740,2340,1300),1.5)
