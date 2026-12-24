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
# smoke of hell: woodcut clouds of the Nuremberg Chronicle (cut by scene 14: red = line, green = light), inked in soot and fire
for i,n in enumerate(('p2','c','p4','g','a')):
    A=np.asarray(Image.open(f'assets/cut/s14/cl_{n}.png').convert('RGBA')).astype(np.float32)/255; li,g,al=A[...,0:1],A[...,1:2],A[...,3]; g=np.clip(g*1.1,0,1); hh=al.shape[0]; rag=np.interp(np.arange(al.shape[1]),np.arange(0,al.shape[1]+30,30),np.random.default_rng(i).uniform(0,.10*hh,len(np.arange(0,al.shape[1]+30,30))))[None]; al=al*np.clip((hh-np.arange(hh)[:,None]-rag-.02*hh)/(.10*hh),0,1)*np.clip(np.minimum(np.arange(al.shape[1]),al.shape[1]-1-np.arange(al.shape[1]))/14.,0,1)[None]; k=np.array([34,20,30.])*(1-g)+np.array([176,58,26.])*g**1.5+np.array([40,24,20.])*g*(1-g)*2; k=k*(1-li*.85)+np.array([16,8,14.])*li*.85; Image.fromarray(np.dstack([k,al*255]).clip(0,255).astype(np.uint8)).save(O+f'smoke{i}.png')
# the face at the lens: the Sitter's own faces, eyes of one and mouth of another
S_='assets/cut/cast/sitter/'
for n,e,m in(('lens_wait','head_insulted','head_waiting'),('lens_grin','head_insulted','head_pleased')):
    a=np.asarray(Image.open(S_+e+'.png').convert('RGBA')).astype(np.float32); b=np.asarray(Image.open(S_+m+'.png').convert('RGBA')).astype(np.float32); u=np.clip((np.arange(a.shape[0])-498)/14,0,1)[:,None,None]; Image.fromarray((a*(1-u)+b*u).astype(np.uint8)).save(O+n+'.png')
# the horned one that rushes past: the same head with a ragged beard instead of the straight cut under the chin
from PIL import ImageDraw as _D
a=Image.open(O+'lens_wait.png').convert('RGBA'); w,h=a.size; b=Image.new('RGBA',(w,h+90),(0,0,0,0)); al=np.asarray(a)[...,3]; d=_D.Draw(b); g=np.random.default_rng(4); cx=.49*w; xs=np.arange(int(.10*w),int(.72*w),7)
for x in xs:
    c=np.nonzero(al[:,x]>128)[0]
    if len(c)<2 or c.max()<.62*h: continue
    y=c.max()-14; u=(x-.40*w)/(.30*w); L=34+34*g.random()+26*(1-min(1,abs(u))); k=int(46+34*g.random()); d.polygon([(x-9,y),(x+9,y),(x+u*22+g.uniform(-6,6),y+L)],fill=(k+22,k+20,k,255)); d.line([(x,y),(x+u*20,y+L*.8)],fill=(30,26,22,255),width=2)
b.alpha_composite(a); b.save(O+'sil_horned.png')
