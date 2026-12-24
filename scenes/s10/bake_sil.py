"""python scenes/s10/bake_sil.py    two dark shapes that no scan of ours has free: a stepped pyramid and a scorpion's tail -> assets/cut/s10/sil_pyramid.png, sil_sting.png (own drawing, engraved lines)"""
import numpy as np,cv2,math,os
from PIL import Image
os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); O='assets/cut/s10/'
def fill(sh,q): m=np.zeros((sh[0]*4,sh[1]*4),np.uint8); cv2.fillPoly(m,[np.round(np.array(q,float)*4).astype(np.int32)],255); return cv2.resize(m,(sh[1],sh[0]),interpolation=cv2.INTER_AREA).astype(np.float32)/255
sh=(560,860); a=np.zeros(sh,np.float32); c=np.full(sh+(3,),150.,np.float32); rg=np.random.default_rng(2)
for i in range(6):
    y0=470-i*76; w=400-i*62; m=fill(sh,[(430-w+rg.uniform(-3,3),y0+78),(430-w+12,y0),(430+w-12,y0+rg.uniform(-2,2)),(430+w,y0+78)]); a=np.maximum(a,m)
    c=np.where(m[...,None]>.5,np.array([170,150,140.])-i*4,c); 
    for x in np.arange(430-w,430+w,30+i*2): c=np.where((fill(sh,[(x,y0+4),(x+3,y0+4),(x+3,y0+76),(x,y0+76)])*m)[...,None]>.4,70.,c)
    c=np.where((fill(sh,[(0,y0),(860,y0),(860,y0+5),(0,y0+5)])*m)[...,None]>.4,60.,c)
st=fill(sh,[(392,60),(468,60),(500,548),(360,548)]); a=np.maximum(a,st*(np.arange(sh[0])[:,None]>88)); c=np.where(((st>.5)&((np.arange(sh[0])[:,None]//11)%2==0))[...,None],95.,c)
Image.fromarray(np.dstack([c,a*255]).clip(0,255).astype(np.uint8)).save(O+'sil_pyramid.png')
sh=(760,760); a=np.zeros(sh,np.float32); c=np.full(sh+(3,),140.,np.float32); B=[]
for i in range(11): u=i/10; g=math.radians(-160+285*u); q=270-95*u; B.append((360+q*math.cos(g)*.92,395+q*math.sin(g),74-40*u,g+math.pi/2))
for x,y,w,g in B:
    e=np.array([math.cos(g),math.sin(g)]); n=np.array([-e[1],e[0]]); q=[np.array([x,y])+e*52*math.copysign(abs(math.cos(k))**.7,math.cos(k))+n*w*math.copysign(abs(math.sin(k))**.8,math.sin(k)) for k in np.linspace(0,2*np.pi,40)]; m=fill(sh,q); inn=cv2.erode(m,np.ones((9,9),np.uint8)); a=np.maximum(a,m); c=np.where(m[...,None]>.5,50.,c); c=np.where(inn[...,None]>.5,150.,c)
    for k in(-.5,-.1,.3): c=np.where((fill(sh,[np.array([x,y])+e*(k*52)+n*w*.9,np.array([x,y])+e*(k*52+4)+n*w*.9,np.array([x,y])+e*(k*52+8)-n*w*.5,np.array([x,y])+e*(k*52+4)-n*w*.5])*inn)[...,None]>.5,75.,c)
x,y,w,g=B[-1]; e=np.array([math.cos(g),math.sin(g)]); n=np.array([-e[1],e[0]]); P=lambda u,v:np.array([x,y])+e*u+n*v
b0,b1=[P(20,-46),P(90,-58),P(150,-20),P(205,58)],[P(140,34),P(84,50),P(20,44)]; m=fill(sh,b0+b1); a=np.maximum(a,m); c=np.where(m[...,None]>.5,120.,c)
Image.fromarray(np.dstack([c,a*255]).clip(0,255).astype(np.uint8)).save(O+'sil_sting.png')
