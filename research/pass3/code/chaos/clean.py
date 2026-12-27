import numpy as np,cv2
from PIL import Image
p='out/check/chaos/a_bosch.png'; im=np.asarray(Image.open(p).convert('RGBA')).copy(); m=np.zeros(im.shape[:2],'u1')
B=[(1898,552,1934,594),(1940,538,1974,582),(1816,714,1844,762),(1866,706,1888,760),(1886,706,1908,730),(1926,732,1956,770),(1960,726,2024,778),(2048,752,2096,806),(2050,714,2102,756),(2106,722,2146,772),(2124,756,2154,780),(2226,618,2252,662),(2188,436,2228,482),(2266,472,2308,526),(2738,834,2772,892),(2982,750,3018,792),(1850,618,1872,656)]
for a,b,c,d in B: cv2.ellipse(m,((a+c)//2,(b+d)//2),((c-a)//2+4,(d-b)//2+4),0,0,360,255,-1)
o=cv2.inpaint(im[...,:3],m,7,cv2.INPAINT_TELEA).astype(float); r=np.random.RandomState(1); n=cv2.GaussianBlur(r.normal(0,1,m.shape).astype('f4'),(0,0),.9); w=cv2.GaussianBlur(m,(0,0),2)[...,None]/255.
im[...,:3]=np.clip(im[...,:3]*(1-w)+(o+n[...,None]*9)*w,0,255); Image.fromarray(im).save(p)
