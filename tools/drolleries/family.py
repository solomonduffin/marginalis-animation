"""The labelled family sheet: out/frames/cast_drolleries.jpg (CPU, no queue)."""
import prev,math,numpy as np,cv2
from prev import *
from PIL import ImageDraw,ImageFont
Image.MAX_IMAGE_PIXELS=None
v=Image.open('research/raw/book/vellum_ljs225_endleaf.jpg').convert('RGB').rotate(90,expand=True); W,H=3400,2184; v=v.crop((400,260,5380,3459)).resize((W,H),Image.LANCZOS); S=np.asarray(v).astype(np.float32)
def put(nm,x,y,h,pose={},face='calm',flip=False,dry=False):
    p=Puppet(D,'assets/cut/cast/'+nm); M=p.solve(x,y,h,pose,flip,jitter=0); box=[1e9,1e9,-1e9,-1e9]
    for q in sorted(p.parts,key=lambda n:p.parts[n].get('z',0)):
        f=p.parts[q].get('faces',{}); im=f.get(face,p.parts[q]['img']) if f else p.parts[q]['img']; a=rd(p.dir+'/'+im); m=M[q].copy(); hh,ww=a.shape[:2]; c=(m@np.array([[0,ww,0,ww],[0,0,hh,hh],[1,1,1,1]],float))[:2]
        x0,y0,x1,y1=[int(t) for t in(c[0].min()-14,c[1].min()-14,c[0].max()+16,c[1].max()+16)]; bx=[min(box[0],x0),min(box[1],y0),max(box[2],x1),max(box[3],y1)]; box=bx; x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
        if dry or x1<=x0 or y1<=y0: continue
        sc=math.sqrt(abs(np.linalg.det(m[:2,:2]))); pre=a.astype(np.float32); pre[...,:3]*=pre[...,3:]/255
        if sc<.7: k=max(.04,sc*1.4); pre=cv2.resize(pre,None,fx=k,fy=k,interpolation=cv2.INTER_AREA); m=m@np.diag([ww/pre.shape[1],hh/pre.shape[0],1])
        m[0,2]-=x0; m[1,2]-=y0; b=cv2.warpAffine(pre,m[:2],(x1-x0,y1-y0),flags=cv2.INTER_LINEAR); al=b[...,3:]/255; T=S[y0:y1,x0:x1]; sh=cv2.GaussianBlur(np.roll(al[...,0],(5,4),(0,1)),(0,0),5)[...,None]; T*=1-.34*sh*(1-al); T[:]=T*(1-al)+b[...,:3]
    return box
L=[]
rows=[(690,[('snail','the snail',420),('hellmouth','hellmouth',560),('snail_knight','snail_knight',560),('centaur','centaur',400),('snailman','snailman',330)]),
 (1310,[('rabbit','rabbit',410),('rabbit','rabbit, face=front',410),('rabbit_horn','rabbit_horn',410),('rabbit_spear','rabbit_spear',390),('dog','dog',440),('pig','pig',440),('cat','cat',440),('sheep','sheep',440)]),
 (1930,[('bull','bull',430),('wolf','wolf',440),('elephant','elephant',420),('cock','cock',330),('neck','neck',400),('hood','hood',380),('boar','boar',235),('knight','knight',290)])]
for y,r in rows:
    bx=[put(n,0,y,h,face='front' if 'front' in lb else 'calm',dry=True) for n,lb,h in r]; g=(W-240-sum(b[2]-b[0] for b in bx))/(len(r)-1); x=120; print(y,'gap',g)
    for (n,lb,h),b in zip(r,bx): put(n,x-b[0],y,h,face='front' if 'front' in lb else 'calm'); L.append((lb,x+(b[2]-b[0])/2,y)); x+=b[2]-b[0]+g
im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); F=lambda s,n='georgiai.ttf':ImageFont.truetype('C:/Windows/Fonts/'+n,s)
for lb,x,y in L: d.text((x,y+30),lb,font=F(34),fill=(74,48,34),anchor='mt')
d.text((W/2,H-88),'The drolleries  /  refugees of the margin',font=F(48),fill=(74,48,34),anchor='mm'); im.save('out/frames/cast_drolleries.jpg',quality=92)
