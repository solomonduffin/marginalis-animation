"""python view.py out.jpg H name[:x0,y0,x1,y1] ...   crops with a source-pixel grid and mask edge"""
import sys; sys.path.insert(0,__file__.rsplit('view.py',1)[0] or '.')
from masks import *
def crop(n,H):
    n,_,q=n.partition(':'); f,b=F[n][:2]; b=[int(v) for v in q.split(',')] if q else [b[0]-10,b[1]-10,b[2]+10,b[3]+10]; im=Image.open(W+f+'.jpg').convert('RGB'); b=[max(0,b[0]),max(0,b[1]),min(im.width,b[2]),min(im.height,b[3])]
    a=np.asarray(im)[b[1]:b[3],b[0]:b[2]].copy(); m=np.zeros(a.shape[:2],np.uint8); j=json.load(open(T+n+'_m.json')); al=np.asarray(Image.open(T+n+'_m.png'))[...,3]; ox,oy=j['origin']; full=np.zeros((im.height,im.width),np.uint8); full[max(0,oy):oy+al.shape[0],max(0,ox):ox+al.shape[1]]=al[max(0,-oy):,max(0,-ox):][:im.height-max(0,oy),:im.width-max(0,ox)]; m=full[b[1]:b[3],b[0]:b[2]]
    k=H/a.shape[0]; w=int(a.shape[1]*k); a=cv2.resize(a,(w,H),interpolation=cv2.INTER_AREA); c,_=cv2.findContours((cv2.resize(m,(w,H))>127).astype(np.uint8),cv2.RETR_LIST,cv2.CHAIN_APPROX_NONE); cv2.drawContours(a,c,-1,(255,0,255),2); I=Image.fromarray(a); d=ImageDraw.Draw(I); st=100 if (b[3]-b[1])>500 else 50
    for x in range((b[0]//st+1)*st,b[2],st): X=(x-b[0])*k; d.line([X,0,X,H],fill=(0,255,255) if x%(st*2)==0 else (0,150,160),width=1); d.text((X+2,1),str(x),fill=(255,255,0)); d.text((X+2,H//2),str(x),fill=(255,255,0))
    for y in range((b[1]//st+1)*st,b[3],st): Y=(y-b[1])*k; d.line([0,Y,w,Y],fill=(0,255,255) if y%(st*2)==0 else (0,150,160),width=1); d.text((1,Y+1),str(y),fill=(255,255,0)); d.text((w//2,Y+1),str(y),fill=(255,255,0))
    d.text((40,14),n,fill=(255,60,60)); return I
if __name__=='__main__':
    H=int(sys.argv[2]); I=[crop(n,H) for n in sys.argv[3:]]; S=Image.new('RGB',(sum(i.width+8 for i in I),H)); x=0
    for i in I: S.paste(i,(x,0)); x+=i.width+8
    S.save(sys.argv[1],quality=90); print(S.size)
