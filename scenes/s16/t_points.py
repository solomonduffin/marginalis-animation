"""CPU check of the paint points, no GPU: python scenes/s16/t_points.py out.png t1 t2 .."""
import sys,types; sys.path[:0]=['.','scenes/s16']; import numpy as np,cv2; cv2.setNumThreads(4); import scene,solid,tl
class D:
    def __getattr__(s,k): return lambda *a,**q: None
src=open('scenes/s16/scene.py').read(); 
class S(D): pass
s=S(); Pu=scene.Puppet; scene.Puppet=lambda *a: types.SimpleNamespace(parts={'h_compass':{'img':'x'}}); scene.setup(s); I=[]
for t in map(float,sys.argv[2:]):
    im=np.full((1080,1920,3),7.,'f4'); p=cv2.imread(f'out/frames3d/s16/hi/{round(t*24):05d}.png',-1)
    if p is not None: p=p.astype('f4'); al=p[...,3:]/255; im=im*(1-al)+p[...,:3]*al
    def pts(xy,sz,col,**k):
        global im
        for (x,y),z,c in zip(xy,sz,col):
            if c[3]<=.01 or abs(x)>950 or abs(y)>530: continue
            r=max(1,int(np.ceil(z/2))); X,Y=x+960,y+540; x0,y0=int(X)-r,int(Y)-r; g=np.mgrid[0:2*r+1,0:2*r+1]; d2=((g[1]+x0-X)**2+(g[0]+y0-Y)**2)/(z/2)**2; a=(np.exp(-3*d2)*c[3])[...,None]; q=im[y0:y0+2*r+1,x0:x0+2*r+1]; q[:]=q*(1-a[:q.shape[0],:q.shape[1]])+np.array(c[2::-1])*255*a[:q.shape[0],:q.shape[1]]
    s.points=pts; scene.paint_points(s,t); I.append(cv2.resize(im[140:940,460:1460].clip(0,255).astype('u1'),(800,640),interpolation=cv2.INTER_AREA))
while len(I)%3: I.append(I[0]*0)
cv2.imwrite(sys.argv[1],np.vstack([np.hstack(I[k:k+3]) for k in range(0,len(I),3)]))
