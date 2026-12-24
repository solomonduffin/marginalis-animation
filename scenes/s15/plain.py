"""s15: the painted ground of the empty plain, 6144 px square = 40 units. Only paint from the sheets of scene 02 (ploughed fields, earth), bleached to bone.
   python scenes/s15/plain.py  -> assets/plates/s15/plain.jpg"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2; cv2.setNumThreads(4)
from ground import quilt,load,noise,P
S=6144
def low(a,s): h=a.shape[0]; k=max(8,int(h/s)); return cv2.resize(cv2.resize(a,(k,k),interpolation=cv2.INTER_AREA),(h,h),interpolation=cv2.INTER_CUBIC)
def strokes(a):
    """the brushwork alone: light and dark of every stroke, without the colour of the field"""
    g=a@np.array([.35,.5,.15],'f4'); return (g-low(g,150))/float(np.std(g[::7,::7].astype('f8'))+1e-3)
def hue(a): c=a/(a.mean(-1,keepdims=True)+1e-3); return c/c.mean((0,1))
fld=load(P+'field2.png')[90:540,40:1800]; rk=load('assets/cut/s02/rock_near.png'); 
q=[quilt(fld,18,1.15,3,patch=500)[:S,:S],quilt(fld,-38,1.,4,patch=450)[:S,:S],quilt(fld,74,1.,5,patch=450)[:S,:S]]; s=[strokes(a) for a in q]
s=[np.clip(a,-2.6,2.6) for a in s]
n1,n2,n3=noise(S,4,31),noise(S,6,32),noise(S,3,33); w1=np.clip((n1+.02)/.10+.5,0,1); w2=np.clip((n2-.10)/.08+.5,0,1)
st=s[0]*(1-w1)+s[2]*w1*.55+s[0]*w1*.3; st=st*(1-w2)+s[1]*w2*.8; am=np.clip(.75+1.6*n3,.25,1.3)       # broad passages of the brush, some thin, some loaded
big=cv2.resize(st[:S//5,:S//5],(S,S),interpolation=cv2.INTER_CUBIC); big=cv2.GaussianBlur(big,(0,0),2)
v=1+.085*st*am+.05*big+.16*n1+.10*n3
base=np.array([.90,.865,.79],'f4'); warm=np.array([.80,.665,.53],'f4'); cool=np.array([.66,.70,.71],'f4')
m=np.clip(.30+.9*n2+.10*big,0,1)[...,None]*.42; c=np.clip(.22-1.0*n1-.08*st,0,1)[...,None]*.38; img=base*(1-m)+warm*m; img=img*(1-c)+cool*c
img=img*v[...,None]; img*=(np.array([.862,.83,.76])/img[::5,::5].astype('f8').mean((0,1))).astype('f4'); img=np.where(img>.86,.86+(img-.86)/(1+(img-.86)/.14),img)
cv2.imwrite('assets/plates/s15/plain.jpg',(img*255).astype('u1')[...,::-1],[cv2.IMWRITE_JPEG_QUALITY,93]); print('mean',img[::5,::5].astype('f8').mean((0,1)))
o=(img*255).astype('u1'); cv2.imwrite(sys.argv[1],np.hstack([o[:1000,:1000],cv2.resize(o,(1000,1000),interpolation=cv2.INTER_AREA)])[...,::-1])
