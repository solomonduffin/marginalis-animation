"""Run after bake_town.py. All from the same woodcut (town.png, Nuremberg Chronicle 1493):
town2.png: the panel with a wall tower on each edge, so that no panel ends in a bare cut; neighbours share the tower.
castle.png: its gate, mirrored on its axis, between its two bell towers: a symmetrical front."""
import numpy as np, cv2; from PIL import Image, ImageDraw, ImageFilter
O='assets/cut/s06/'; T=Image.open(O+'town.png').convert('RGBA'); INK=(34,26,24,255)
def poly(size,P,b=.8): m=Image.new('L',(size[0]*4,size[1]*4),0); ImageDraw.Draw(m).polygon([(x*4,y*4) for x,y in P],fill=255); return m.resize(size,Image.LANCZOS).filter(ImageFilter.GaussianBlur(b))
def cut(box,P): c=T.crop(box); m=poly(c.size,[(x-box[0],y-box[1]) for x,y in P]); a=np.asarray(c).astype(np.float32).copy(); a[...,3]=np.asarray(m); return Image.fromarray(a.astype(np.uint8))
def outline(im,w=5):
    a=np.asarray(im).astype(np.float32).copy(); s=a[...,3]/255; e=cv2.erode(s,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(w,w))); k=np.clip(cv2.GaussianBlur(s-e,(0,0),.8)*1.25,0,1)[...,None]*.9; a[...,:3]=a[...,:3]*(1-k)+np.array(INK[:3])*k; return Image.fromarray(a.clip(0,255).astype(np.uint8))
def tall(im,y0,y1,H):          # makes a shaft longer by repeating its rows y0..y1
    n=im.height; need=H-n; out=Image.new('RGBA',(im.width,H)); out.paste(im.crop((0,0,im.width,y1)),(0,0)); y=y1
    while need>0: h=min(need,y1-y0); out.paste(im.crop((0,y0,im.width,y0+h)),(0,y)); y+=h; need-=h
    out.paste(im.crop((0,y1,im.width,n)),(0,y)); return out
# --- the round wall tower
bx=(1184,1034,1344,1306); tw=cut(bx,[(1190,1100),(1190,1058),(1214,1046),(1250,1038),(1290,1038),(1322,1044),(1337,1056),(1338,1098),(1338,1306),(1203,1306),(1203,1100)]); a=np.asarray(tw).astype(np.float32).copy()
g=(a[...,1]>a[...,0]+6)|((a[...,0]>190)&(a[...,2]<110)); a[...,:3]=np.where(cv2.dilate(g.astype(np.uint8),np.ones((3,3)))[...,None]>0,np.array([238,220,182]),a[...,:3]); tw=Image.fromarray(a.astype(np.uint8))      # leaves and the yellow house behind it
H=760; tw=tall(tw,84,236,H); d=ImageDraw.Draw(tw)
for y in (190,420,600): d.rectangle((78,y,94,y+40),fill=INK,outline=INK); d.rectangle((73,y-6,99,y+46),outline=INK,width=2)
R=T.crop((1010,520,1230,600)).convert('RGB'); red=np.asarray(R.resize((200,190),Image.LANCZOS)).astype(np.float32); red=red*0+np.array([206,72,40])+(red.mean(-1,keepdims=True)-red.mean())*.55
tower=Image.new('RGBA',(180,H+160)); tower.paste(tw,(10,160),tw); c=Image.new('RGBA',(180,200)); c.paste(Image.fromarray(red.clip(0,255).astype(np.uint8)).crop((0,0,180,190)).convert('RGBA'),(0,0)); c.putalpha(poly((180,200),[(2,182),(50,120),(80,52),(88,4),(94,4),(104,52),(134,120),(178,182),(130,192),(50,192)])); d=ImageDraw.Draw(c)
for x in (30,56,84,112,142): d.line([(90,20),(90+(x-90)*.42,110),(x,186)],fill=INK,width=2)
c=outline(c); tower.alpha_composite(c,(0,0)); tower=outline(tower); tower=tower.resize((int(180*1.12),int(tower.height*1.12)),Image.LANCZOS); tower.save(O+'walltower.png')
PAD=110; Wn,Hn=T.size; N=Image.new('RGBA',(Wn+2*PAD,Hn)); _t=np.asarray(T).copy(); _t[:520,1609:,3]=0; _t[:640,:12,3]=0; N.paste(Image.fromarray(_t),(PAD,0),Image.fromarray(_t))
for x in (PAD,PAD+1607): N.alpha_composite(tower,(x-tower.width//2,Hn-tower.height))
N.save(O+'town2.png'); print('town2',N.size,'w x',round(N.width/Wn,4))
# --- the castle
X=lambda x,y:(400+x/2.1,660+y/2.1); ax=581
P=[X(380,0),X(400,12),X(409,30),X(411,80),X(440,170),X(482,290),X(536,385),X(543,425),X(560,417),X(640,428),X(657,440),X(657,506),X(735,512),X(752,518),X(752,1030),X(738,1060),X(738,1335),X(380,1335)]
h=cut((ax,660,762,1296),[(max(ax,x),min(1296,y)) for x,y in P]); w=h.width; gate=Image.new('RGBA',(2*w,h.height)); gate.paste(h,(w,0)); gate.paste(h.transpose(Image.FLIP_LEFT_RIGHT),(0,0)); gate=outline(gate)
b=T.crop((438,2,522,250)); q=np.asarray(b).astype(np.float32).copy(); q[236:,:,3]*=0; b=Image.fromarray(q.astype(np.uint8)).crop((0,0,84,236)); bell=tall(b,150,234,520); k=1.42; bell=outline(bell.resize((int(84*k),int(520*k)),Image.LANCZOS))
CW,CH=2*w+150,750; C=Image.new('RGBA',(CW,CH)); 
C.alpha_composite(bell,(6,CH-bell.height)); C.alpha_composite(bell.transpose(Image.FLIP_LEFT_RIGHT),(CW-6-bell.width,CH-bell.height)); C.alpha_composite(gate,(75,CH-gate.height)); C.save(O+'castle.png'); print('castle',C.size)
SP='C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s06/'; W=Image.new('RGB',(1900,800),(120,160,205)); i=N.resize((int(N.width*.58),int(N.height*.58)),Image.LANCZOS); W.paste(i,(5,10),i); W.paste(C,(1180,30),C); W.paste(tower,(1690,0),tower); W.save(SP+'city.jpg',quality=90)
