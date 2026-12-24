"""his eyes for the wish (wish.py): the 'left' eyes of the shared rig with the lids of the 'half' ones, a little higher: they rest on somebody. -> assets/cut/s15/eyes_fond.png"""
import numpy as np
from PIL import Image
D='assets/cut/fool/motley/'; L=np.asarray(Image.open(D+'eyes_left.png').convert('RGBA')).copy(); H=np.asarray(Image.open(D+'eyes_half.png').convert('RGBA')); R=np.random.default_rng(3); lid=H[118:150,400:470,:3].reshape(-1,3); lid=H[128:150,428:492,:3]; ink=H[158:168,420:500,:3]
for x0,x1,y in ((62,232,146),(350,570,148)):
    for x in range(x0,x1):
        c=np.where(L[:,x,3]>120)[0]
        if len(c)<30: continue
        t=c[0]; u=(x-x0)/(x1-x0); e=int(round(y-9*np.sin(np.pi*u)+2.0*np.sin(x*.21)+1.3*np.sin(x*.47))); a=t+15
        for yy in range(a,min(e,c[-1]-6)): L[yy,x,:3]=lid[(yy*1)%lid.shape[0],x%lid.shape[1]]
        for yy in range(max(e,t),min(e+11,c[-1])): L[yy,x,:3]=ink[(yy-e)%ink.shape[0],x%ink.shape[1]]
Image.fromarray(L).save('assets/cut/s15/eyes_fond.png')
