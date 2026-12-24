"""labelled sheet of the whole family -> out/frames/cast_villagers.jpg (CPU only)"""
from prev import *; from moves import *; from PIL import ImageDraw,ImageFont
W,H=2700,2330; v=Image.open('research/raw/book/vellum_ljs225_endleaf.jpg').convert('RGB'); w,h=v.size; v=v.crop((int(w*.13),int(h*.14),int(w*.90),int(h*.72))).resize((W,H)); S=np.asarray(v).astype(np.float32).copy(); lab=[]
def put(n,x,y,h,pose=None,face=None,show=(),text=None):
    p=Puppet(D,'assets/cut/cast/'+n); q=pose(p,h) if callable(pose) else pose; x0,x1,y0,y1=max(0,int(x-h*.95)),min(W,int(x+h*1.0)),max(0,int(y-h*1.45)),min(H,int(y+h*.12)); c=S[y0:y1,x0:x1].copy(); paint(c,p,p.solve(x-x0,y-y0,h,q,jitter=0),face,show); S[y0:y1,x0:x1]=c
    if text: lab.append((x,y+16,text))
V=['vil_green','vil_redlady','vil_yellow','vil_pointer','vil_orange','vil_overseer','vil_redhood','vil_pilgrim','vil_pinkrobe','vil_astronomer']
F=['happy','happy','shock','scared','happy','angry','scared','happy','shock','order']; X=[150+i*262 for i in range(10)]; up=lambda p,h:CHEER(p,0,h,rate=0,ph=.9)
for x,n in zip(X,V): put(n,x,470,370,text=n)
for x,n,f in zip(X,V,F): put(n,x,960,350,up,f,text=f)
for x,n,t in zip([150,430,790,1080,1330,1590,1900,2210,2500],['wrk_hod','wrk_mason','wrk_crank','sol_red','sol_green','trm_pink','trm_red','crown_bearer_pink','crown_bearer_orange'],range(9)): put(n,x,1420 if t<7 else 1400,350 if t<7 else 330,text=n)
for i,n in enumerate(['kneel_blue','kneel_red','kneel_dark','kneel_green','kneel_beard']): put(n,150+i*225,1810,260,text=n)
K=['vil_green','vil_yellow','vil_redhood','vil_redlady','sol_red']
for i,n in enumerate(K): put(n,1340+i*285,1790,300,lambda p,h:KNEEL(p,h),'sad' if i%2 else 'blink',text=n+' KNEEL')
for i,n in enumerate(V+['wrk_hod','wrk_mason','sol_green']): put(n,120+i*205,2230,270,lambda p,h:p.rig.get('side',{}),'order',('order',),text='hat of Order' if i==0 else None)
im=Image.fromarray(np.clip(S,0,255).astype(np.uint8)); d=ImageDraw.Draw(im); f=ImageFont.truetype('C:/Windows/Fonts/georgia.ttf',21)
for x,y,t in lab: d.text((x,y),t,font=f,fill=(70,46,34),anchor='mt')
im.save('out/frames/cast_villagers.jpg',quality=92); print(im.size)
