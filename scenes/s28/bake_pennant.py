"""version 4: the red pole of the flag goblin goes on above his shoulder and carries its red ribbon, as in the print (Kyosai, research/raw/demons3/met_kyosai_23.jpg); without it the pole read as a red cut down his body. Out: assets/cut/s28/lit/pennant.png, poletop.png"""
import cv2,numpy as np,skimage.measure as sm
a=cv2.imread('research/raw/demons3/met_kyosai_23.jpg').astype(np.float32)/255
def save(n,x0,y0,x1,y1,mask):
    c=a[y0:y1,x0:x1]; m=mask(c); m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.6); m=np.clip((m-.35)/.4,0,1); cv2.imwrite(f'assets/cut/s28/lit/{n}.png',(np.dstack([np.clip(c*1.06,0,1),m])*255).round().astype(np.uint8)); print(n,c.shape,(x0,y0))
def ribbon(c):
    r=(c[...,2]-c[...,1]>.24).astype(np.uint8); r=cv2.morphologyEx(r,cv2.MORPH_CLOSE,np.ones((9,9),np.uint8)); l=sm.label(r); k=np.argsort(np.bincount(l.ravel())[1:])[::-1][:3]+1; r=np.isin(l,[q for q in k if (l==q).sum()>4000]).astype(np.uint8); return cv2.dilate(r,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))
save('pennant',1255,430,1815,745,ribbon)
def top(c):
    m=np.zeros(c.shape[:2],np.uint8); X=lambda x:int(x-1140); Y=lambda y:int(y-485); cv2.rectangle(m,(X(1178),Y(640)),(X(1207),Y(1010)),1,-1); cv2.ellipse(m,(X(1194),Y(524)),(33,33),0,0,360,1,-1); cv2.ellipse(m,(X(1192),Y(585)),(37,37),0,0,360,1,-1); cv2.rectangle(m,(X(1176),Y(600)),(X(1210),Y(670)),1,-1); return m
save('poletop',1140,485,1250,1010,top)
