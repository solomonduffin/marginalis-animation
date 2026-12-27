import cv2,numpy as np,json
R='assets/plates/hell3/'; L=json.load(open(R+'layers.json'))
C=None
for l in L:
    a=cv2.imread(R+l['file'],-1); k=.25; a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); x,y=int(l['at'][0]*k),int(l['at'][1]*k)
    if C is None: C=a[...,:3].astype(float); continue
    h,w=a.shape[:2]; h=min(h,C.shape[0]-y); w=min(w,C.shape[1]-x); a=a[:h,:w]; m=a[...,3:]/255.; C[y:y+h,x:x+w]=C[y:y+h,x:x+w]*(1-m)+a[...,:3]*m
cv2.imwrite('out/check/crB_hell3.jpg',C)
T=[]
for n in ['sky2','far3','castle','patmos','cliff2','water2','hedge2','field3','field2','meadow2','clump_a','clump_b3','bank','verge','near_grass','fg_hedge']:
    a=cv2.imread('assets/plates/s02/'+n+'.png',-1); print(n,a.shape); k=min(600/a.shape[1],240/a.shape[0]); a=cv2.resize(a,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); c=np.full((250,610,3),(200,60,200),float); m=a[...,3:]/255. if a.shape[2]==4 else 1; h,w=a.shape[:2]; c[:h,:w]=c[:h,:w]*(1-m)+a[...,:3]*m; c=c.astype(np.uint8).copy(); cv2.putText(c,n,(5,245),0,.6,(255,255,255),2); T.append(c)
cv2.imwrite('out/check/crB_planes.jpg',np.vstack([np.hstack(T[i:i+3]) for i in range(0,15,3)]))
