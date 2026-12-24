"""Round 2 of the repairs (24 December, 15:00). .venv/Scripts/python.exe -m kit.gpuq cpu "s08 c2" -- .venv/Scripts/python.exe scenes/s08/bake_c2.py city,roof,legs
city: the whole ring city at the size of the scan (cityR.png, raw pixels), for the close shots: city2.png is the same picture at 0.8 and was enlarged twice
roof: the red roof of bake_r2 (city2.png) into cityR.png, in place of the gold dome. Once, after city
legs: hold/legA_c2.png, the leg of the Compass without its loose bow: now that the legs open and close as he draws, the bow would hang in the air"""
import sys; sys.path[:0]=['.','scenes/s08']
def city():
    src=open('scenes/s08/bake_city.py',encoding='utf-8').read().replace("if __name__=='__main__':","if True:"); a=src.index("low=c[1180:2790"); src=src[:a]+"out(C+'cityR.png',c,m); print(c.shape)\n"; exec(compile(src,'bake_city','exec'),{'__name__':'x'})
def roof():
    import cv2,numpy as np
    R=lambda f:cv2.imread('assets/cut/s08/'+f,cv2.IMREAD_UNCHANGED); a,b,r=R('city.png'),R('city2.png'),R('cityR.png'); b=b[170:170+a.shape[0]]; d=(np.abs(a[...,:3].astype(int)-b[...,:3]).max(-1)>26)&(a[...,3]>40)&(b[...,3]>40)
    m=cv2.morphologyEx(d.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); m=cv2.dilate(cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)),np.ones((9,9),np.uint8)); ys,xs=np.where(m>0); print('changed',xs.min(),xs.max(),ys.min(),ys.max(),m.mean())
    S=(r.shape[1],r.shape[0]); m=cv2.GaussianBlur(cv2.resize(m.astype(np.float32),S),(0,0),2)[...,None]; b=cv2.resize(b,S,interpolation=cv2.INTER_CUBIC).astype(np.float32); o=r.astype(np.float32); o[...,:3]=o[...,:3]*(1-m)+b[...,:3]*m; cv2.imwrite('assets/cut/s08/cityR.png',o.clip(0,255).round().astype(np.uint8),[16,3])
def legs():
    import cv2; a=cv2.imread('assets/cut/s08/hold/legA.png',cv2.IMREAD_UNCHANGED)
    for y in range(500,640): a[y,int(300-(y-440)*.305):,3]=0
    cv2.imwrite('assets/cut/s08/hold/legA_c2.png',a)
for j in sys.argv[1].split(','): globals()[j]()
