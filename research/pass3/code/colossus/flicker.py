"""flicker.py DIR [blur px]: tone that goes up and straight down again between neighbouring frames, with the ruling blurred away. Writes DIR/_flicker.png with the worst places"""
import sys,glob,cv2,numpy as np
d=sys.argv[1]; s=float(sys.argv[2]) if len(sys.argv)>2 else 9; F=sorted(glob.glob(d+'/0*.png')); L=[]; R=[]; keep={}
def g(p): a=cv2.imread(p); a=cv2.GaussianBlur(a.astype('f4'),(0,0),s); return cv2.resize(a,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA).max(2)
a=g(F[0]); b=g(F[1])
for i in range(2,len(F)):
    c=g(F[i]); u,v=b-a,c-b; m=np.where(u*v<0,np.minimum(abs(u),abs(v)),0); R.append((int(F[i-1][-8:-4]),float(np.percentile(m,99)),float(m.max()),float((m>5).mean()*100),float(b.mean()-a.mean()))); keep[R[-1][0]]=m; a,b=b,c
for r in R[::max(1,len(R)//28)]: print('%d p99 %.1f max %.1f area>5: %.2f%% dmean %.1f'%r)
w=sorted(R,key=lambda r:-r[3])[:6]; print('worst',[(r[0],round(r[1],1),round(r[2],1),round(r[3],2)) for r in w]); print('biggest step of the mean',max(R,key=lambda r:abs(r[4])))
T=[]
for r in w[:4]: f=cv2.resize(cv2.imread(f'{d}/{r[0]:04d}.png'),(800,450)); m=cv2.resize(keep[r[0]],(800,450)); T.append(np.vstack([f,cv2.applyColorMap(np.clip(m*12,0,255).astype('u1'),cv2.COLORMAP_INFERNO)]))
cv2.imwrite(d+'/_flicker.png',np.hstack(T))
