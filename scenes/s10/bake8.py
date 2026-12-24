"""python scenes/s10/bake8.py   (run after bake_hell.py and bake_sil.py) closed puffs of smoke: one woodcut cloud laid round a middle in several turns, crisp all round; the lower jaw of the hellmouth gets a round chin"""
import numpy as np,os
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); O='assets/cut/s10/'
for i,n,turns in((1,'c',(200,110,-75,20)),(3,'c',(160,60,-120,-20)),(4,'a',(190,100,-90,0))):
    A=np.asarray(Image.open(f'assets/cut/s14/cl_{n}.png').convert('RGBA')).astype(np.float32)/255; li,g,al=A[...,0:1],np.clip(A[...,1:2]*1.1,0,1),A[...,3]; h=al.shape[0]
    y=np.linspace(0,1,h)[:,None,None]; g=np.clip(g*(.5+.5*y),0,1); k=np.array([34,20,30.])*(1-g)+np.array([176,58,26.])*g**1.5+np.array([40,24,20.])*g*(1-g)*2; k=k*(1-li*.85)+np.array([16,8,14.])*li*.85; im=Image.fromarray(np.dstack([k,al*255]).clip(0,255).astype(np.uint8)); s=520/im.width; im=im.resize((520,int(im.height*s)),Image.LANCZOS)
    C=Image.new('RGBA',(1000,1000),(0,0,0,0))
    for j,a in enumerate(turns):
        t=Image.new('RGBA',(1000,1000),(0,0,0,0)); z=(1.,.9,.95,.85)[j]; q=im.resize((int(im.width*z),int(im.height*z)),Image.LANCZOS); t.alpha_composite(q,(500-q.width//2,500+70-q.height)); C.alpha_composite(t.rotate(a,center=(500,500),resample=Image.BICUBIC))
    C.crop(C.getbbox()).save(O+f'smoke{i}.png')
src=O+'hell_low_cut.png'
if not os.path.exists(src): Image.open(O+'hell_low.png').save(src)
im=np.asarray(Image.open(src).convert('RGBA')).copy(); al=im[...,3]; xs=np.where((al>128).any(0))[0]; x0=xs.min(); R=190
for x in range(x0,x0+R):
    c=np.where(al[:,x]>128)[0]
    if not len(c): continue
    top=1000; f=np.sqrt(max(0.,1-((x0+R-x)/R)**2)); lim=top+(c.max()-top)*(.30+.70*f); im[int(lim)+1:,x,3]=0; im[max(0,int(lim)-5):int(lim)+1,x,:3]=(22,16,18)
Image.fromarray(im).save(O+'hell_low.png')
