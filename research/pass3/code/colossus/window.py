import cv2,numpy as np
def over(b,a,x,y):
    h,w=a.shape[:2]; x0,y0=max(x,0),max(y,0); x1,y1=min(x+w,b.shape[1]),min(y+h,b.shape[0]); s=a[y0-y:y1-y,x0-x:x1-x].astype('f4'); al=s[...,3:]/255; b[y0:y1,x0:x1]=b[y0:y1,x0:x1]*(1-al)+s[...,:3]*al
bg=cv2.imread('out/handover/s02_first.png')[0:590,40:690]; bg=cv2.resize(bg,(1400,1270),interpolation=cv2.INTER_LANCZOS4).astype('f4')
g=cv2.imread('assets/cut/s02/sheep_group.png',-1); g=g[:, ::-1]; g=cv2.resize(g,None,fx=2.1,fy=2.1,interpolation=cv2.INTER_CUBIC)
m=np.zeros(g.shape[:2],'u1'); P=np.array([(300,1190),(380,1080),(460,985),(530,970),(600,1033),(660,1066),(728,1106),(900,1108),(1080,1098),(1300,1072),(1400,1070),(1600,1090),(1800,1200),(1900,2100),(200,2100)])-(300,430); cv2.fillPoly(m,[P],255); al=np.minimum(g[...,3],cv2.erode(g[...,3],np.ones((15,15)))); g[...,3]=np.minimum(al,cv2.GaussianBlur(m,(0,0),1.2)); g=g[500:1100]; g=cv2.resize(g,None,fx=1.75,fy=1.75,interpolation=cv2.INTER_CUBIC)
sh=g.copy(); sh[...,:3]=0; sh[...,3]=cv2.GaussianBlur(sh[...,3],(0,0),18)*.45
over(bg,sh,520,512); over(bg,g,500,480); bg=np.clip((bg-20)*1.18+14,0,255).astype('u1'); cv2.imwrite('out/check/colossus/w/window.png',bg)
