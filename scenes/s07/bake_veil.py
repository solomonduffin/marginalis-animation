"""a solid band of nebuly cloud, scalloped above and below, for the reveal"""
from bake_top import *
bank(ribbon(),2300,3,5,gold,PL+'_v.png')
a=cv2.imread(PL+'_v.png',-1); h=int(a.shape[0]*.40); top=a[:h].copy(); bot=a[:h][::-1,::-1].copy()
o=np.zeros((2*h-60,a.shape[1],4),np.float32); o[h-60:]=bot; al=top[...,3:]/255.; f=np.clip((h-np.arange(h))/50.,0,1)[:,None,None]; al=al*f
o[:h,:,:3]=top[...,:3]*al+o[:h,:,:3]*(1-al); o[:h,:,3:]=np.maximum(top[...,3:]*f,o[:h,:,3:]); cv2.imwrite(PL+'veil.png',np.clip(o,0,255).astype(np.uint8)); print(o.shape)
