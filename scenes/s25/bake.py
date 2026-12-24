"""python scenes/s25/bake.py : the pictures that are made for scene 25.
The devils d1..d10 and the many-headed one (luc) are cut by tools/cut.py with cuts.json from the Livre de la Vigne, Bodleian MS. Douce 134, fol. 99r and 98r. Here: a foot, the blowing face, the hellmouth's back, its looking eyes, its tongue, the chessboard field from above."""
import os,numpy as np,cv2
from PIL import Image
cv2.setNumThreads(4); os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))); O='assets/cut/s25/'; rg=np.random.default_rng(3)
L=lambda f:np.asarray(Image.open(f).convert('RGBA')).astype(np.float32)
def save(a,n): Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(O+n)
def pm(q,W,H,s=3): m=np.zeros((H*s,W*s),np.uint8); cv2.fillPoly(m,[np.round(np.array(q,float)*s).astype(np.int32)],255); return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def over(d,s,m): d[...,:3]=d[...,:3]*(1-m[...,None])+s*m[...,None]; return d
def noise(H,W,s): n=cv2.GaussianBlur(rg.normal(0,1,(H,W)).astype(np.float32),(0,0),s); return n/n.std()
# d1: his hind foot was behind a neighbour's horn; he gets the front one again
a=L(O+'d1_cut.png'); 
if True:
    H,W=a.shape[:2]; k=H/890.; f=a[int(800*k):int(890*k),int(290*k):int(470*k)]; f=cv2.resize(f,None,fx=.8,fy=.8,interpolation=cv2.INTER_AREA); b=np.zeros((H+110,W,4),np.float32); y,x=int(806*k),int(112*k)-int((348-290)*k*.8); h,w=f.shape[:2]; f=f*np.array([.82,.82,.82,1.]); b[y:y+h,max(0,x):max(0,x)+w]=f; A=a[...,3:]/255; c=b[:H]; C=c[...,3:]/255; oa=A+C*(1-A); b[:H]=np.concatenate([(a[...,:3]*A+c[...,:3]*C*(1-A))/np.maximum(oa,1e-4),oa*255],2); save(b,'d1.png')
# the many-headed one blows: cheeks round, a small round mouth. coordinates of luc.png
a=L(O+'luc.png'); H,W=a.shape[:2]; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); Y0=980
sk=a[Y0+450:Y0+600,540:940,:3]; tex=np.concatenate([sk,sk[:,::-1]],1); tex=np.concatenate([tex,tex[::-1]],0); tex=np.tile(tex,(9,3,1))[:H,:W]; tex=tex-cv2.GaussianBlur(tex,(0,0),30)      # only the grain of his forehead
base=np.array([166,137,76.],np.float32)
q=np.array([(345,1770),(318,1790),(262,1840),(232,1930),(250,2030),(330,2110),(470,2160),(560,2205),(930,2205),(1010,2150),(1120,2095),(1192,2010),(1206,1915),(1170,1820),(1140,1770),(1100,1755)],float); top=1775+105*np.exp(-((xx-715)/150)**4); m=pm(q,W,H)*np.clip((yy-top)/36,0,1)
shade=np.ones((H,W),np.float32)
for cx,s in((400,1),(1035,-1)):      # two round cheeks, lit from above, hatched below
    r=np.hypot((xx-cx)/175,(yy-1935)/170); shade*=1+.22*np.exp(-((xx-cx+20*s)**2+(yy-1880)**2)/90**2)-.42*np.clip((r-.62)/.5,0,1)*np.exp(-np.maximum(r-1.05,0)*6)
r=np.hypot((xx-722)/104,(yy-2010)/(88+9*np.sin(xx/40))); shade*=1-.30*np.exp(-((r-1.35)/.25)**2)
c=base*shade[...,None]+tex*1.0+noise(H,W,2.)[...,None]*3; ed=cv2.erode((pm(q,W,H)>.5).astype(np.uint8),np.ones((9,9),np.uint8)); c=c*(1-.55*(1-cv2.GaussianBlur(ed.astype(np.float32),(0,0),6))[...,None])
b=a.copy(); over(b,c,m); b[...,3]=np.maximum(b[...,3],pm(q,W,H)*255)
ang=np.arctan2(yy-2010,xx-722); hat=.5+.5*np.sin(ang*46+3*np.sin(ang*5)); lip=np.clip((1.02-r)/.03,0,1); hole=np.clip((.52-r)/.04,0,1); red=np.array([168,62,40.])*(.62+.5*hat[...,None])*(1.12-.45*np.abs(r-.78)[...,None]*3).clip(.45,1.2); over(b,red,lip); over(b,np.array([22,8,10.])*np.ones((H,W,1),np.float32),hole)
rim=np.exp(-((r-1.03)/.035)**2); over(b,np.array([46,22,14.])*np.ones((H,W,1),np.float32),rim*.9)
for k in range(150):      # hair-thin strokes round the lips
    t=rg.uniform(0,2*np.pi); r0=rg.uniform(1.08,1.2); r1=r0+rg.uniform(.12,.4); p0=(int(722+118*r0*np.cos(t)),int(2010+104*r0*np.sin(t))); p1=(int(722+118*r1*np.cos(t+.08)),int(2010+104*r1*np.sin(t+.08))); cv2.line(b,p0,p1,(120,72,34,255),2,cv2.LINE_AA)
b[...,3]=np.maximum(a[...,3],pm(q,W,H)*255)
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); b[...,3]=np.where((xx>1128)&(xx<1330)&(yy>1690)&(pm(q,W,H)<.5)&(yy>1690+.0*xx),0,b[...,3]); save(b,'luc_blow.png')      # nothing is left of the outer tusk
# the hellmouth: its eye looks ahead, at us, to the right
u=L('assets/cut/s10/hell_up.png'); UH,UW=u.shape[:2]; P=np.array([(958,292),(1050,318),(1120,334),(1165,365),(1206,402),(1204,548),(1120,560),(1040,535),(975,465),(938,390)],float); P=np.stack([(P[:,0]-600)/3+880,P[:,1]/3+150],1); em=cv2.GaussianBlur(pm(P,UW,UH),(0,0),.8); yy,xx=np.mgrid[0:UH,0:UW].astype(np.float32); rr=np.hypot(xx-1043,yy-292)
for n,(ex,ey) in dict(l=(1018,312),us=(1040,302),r=(1062,296)).items():
    v=u.copy(); iris=np.array([226,104,34.])*(1.06-.0065*rr[...,None])*(1+.10*np.sin(np.arctan2(yy-ey,xx-ex)*30))[...,None]; over(v,iris,em); d=np.hypot(xx-ex,yy-ey); over(v,np.array([120,34,14.])*np.ones((UH,UW,1),np.float32),em*np.clip(22.5-d,0,1)); over(v,np.array([14,8,8.])*np.ones((UH,UW,1),np.float32),em*np.clip(19.5-d,0,1)); over(v,np.array([250,226,190.])*np.ones((UH,UW,1),np.float32),em*np.clip(4.5-np.hypot(xx-ex+7,yy-ey+7),0,1)); save(v,f'hell_up_{n}.png')
# behind the ears the drawing of its head ends: it runs out into hair, and the body goes on in pen strokes (hell_back: crop x 1040..1680, same y as hell_up)
wv=1112+16*np.sin(yy/21)+9*np.sin(yy/7.3)
for n in('hell_up_l','hell_up_us','hell_up_r'): v=L(O+n+'.png'); v[...,3]*=np.clip((wv+34-xx)/34,0,1); save(v,n+'.png')
v=L('assets/cut/s10/hell_low.png'); v[...,3]*=np.clip((wv+34-xx)/34,0,1); save(v,'hell_low.png')
H,W=1240,640; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); prof=lambda x:104-66*np.clip(x/330,0,1)**.8+9*np.sin(x/38)+5*np.sin(x/13); top=prof(xx); dep=np.clip((yy-top)/900,0,1); m=np.clip(yy-top,0,1)*np.clip(1196-yy,0,1)
fal=lambda x,y:(1.05-.60*np.clip((x-60)/420,0,1))*(1-.30*np.clip((y-120)/900,0,1)); base=np.array([74,58,50.])*fal(xx,yy)[...,None]*(1+.10*noise(H,W,14))[...,None]+noise(H,W,1.6)[...,None]*4; g=np.dstack([base,m*255]).astype(np.float32).copy()
for i in range(5200):      # hair, combed backwards and down
    x=rg.uniform(-20,W+10); y=prof(x)+4+1150*rg.uniform(0,1)**1.15; q=rg.uniform(.6,1.5); an=.35+1.0*np.clip((y-60)/900,0,1)+.25*np.sin(x/90+y/140)+rg.normal(0,.10); l=rg.uniform(28,74); pts=[(x+l*u*np.cos(an+.5*u),y+l*u*np.sin(an+.5*u)) for u in np.linspace(0,1,6)]; c=np.array([150,112,86.] if i%3==0 else [30,22,22.] if i%3==1 else [104,80,66.])*q**.5*fal(x,y)
    if y+4<prof(np.clip(x,0,W)): continue
    [cv2.line(g,tuple(int(v) for v in pts[j]),tuple(int(v) for v in pts[j+1]),(*[float(v) for v in c],255.),2 if j<3 else 1,cv2.LINE_AA) for j in range(5)]
g[...,3]=np.minimum(g[...,3],np.clip(1196-yy,0,1)*255); g[...,3]*=(yy>prof(xx)-2)
for i in range(170):      # bristles along the back
    x=rg.uniform(6,W); l=rg.uniform(30,74); k_=rg.uniform(.4,1.); pts=[(x+l*.75*u**1.5,prof(x)+16-l*u) for u in np.linspace(0,1,8)]; c=np.array([92,72,58.])*k_*fal(x,100); [cv2.line(g,tuple(int(v) for v in pts[j]),tuple(int(v) for v in pts[j+1]),(*[float(v) for v in c],255.),max(1,int(8-j)),cv2.LINE_AA) for j in range(7)]
save(g,'hell_back.png')
# its tongue: 700 long, pointing right, the tip at the right end
H,W=170,760; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); v=(yy-H/2)/(H/2); u_=xx/W; hw=.92*np.clip((1-u_)/.26,0,1)**.5*(1-.10*np.sin(u_*7)); m=np.clip((hw-np.abs(v))*H/2,0,1); d=np.abs(v)/np.maximum(hw,.01); c=np.array([188,52,44.])*(1.12-.45*d**2)[...,None]*(1-.35*np.exp(-(v/.07)**2))[...,None]; hh=.5+.5*np.sin((xx+34*np.abs(v)**1.4*2.4)/5.2); c*=(1-.30*(hh>.72)*np.clip(d*1.4-.15,0,1))[...,None]; c+=noise(H,W,1.6)[...,None]*5; c=c*(1-.7*np.clip((d-.93)/.07,0,1)[...,None]); save(np.dstack([c,m*255]),'tongue.png')
# the chessboard field seen from above: X -7.5..-.5 fields, k 0..7; 150 px a field
o=L('assets/plates/s06/order.png'); oh,ow=o.shape[:2]; TS,TD,YH,H0=236.,.262,-150.,690.; n=150; KX,KK=7,7; W,H=KX*n,KK*n; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X=(-7.5+xx/n)*TS; k=KK-yy/n; Z=1+k*TD; sx=(X/Z+1500)/3000*ow; sy=(YH+H0/Z+147)/707*oh; t=cv2.remap(o,sx.astype(np.float32),sy.astype(np.float32),cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT); t[...,3]=255; save(t,'field_top.png')
# the root of the tree: a carrot
H,W=300,130; yy,xx=np.mgrid[0:H,0:W].astype(np.float32); cxx=65+7*np.sin(yy/45); hw=46*np.clip(1-yy/292,0,1)**.75*np.clip((yy+10)/22,0,1)+1.2; d=(xx-cxx)/hw; m=np.clip((1-np.abs(d))*hw,0,1)*np.clip((292-yy)/4,0,1); c=np.array([206,112,44.])*(1.08-.45*d**2-.16*d)[...,None]; ln=(np.sin(yy/5.2+2*np.sin(xx/17))>.86)*(np.sin(xx/9+yy/31)>-.2); c=c*(1-.38*ln[...,None])+noise(H,W,1.5)[...,None]*6; c*=(1-.65*np.clip((np.abs(d)-.86)/.14,0,1))[...,None]; g=np.dstack([c,m*255])
for i in range(16): y0=int(rg.uniform(40,280)); s_=1 if i%2 else -1; x0=65+7*np.sin(y0/45)+s_*46*max(0,1-y0/292)**.75*.9; pts=[(x0+s_*j*6,y0+j*j*.9*rg.uniform(.7,1.2)) for j in range(6)]; [cv2.line(g,tuple(int(v) for v in pts[j]),tuple(int(v) for v in pts[j+1]),(120,66,34,255),2,cv2.LINE_AA) for j in range(5)]
save(g,'root.png')
# the end of the rolled-up field: a spiral, green and wheat on one side, bare skin on the other
N=900; yy,xx=np.mgrid[0:N,0:N].astype(np.float32); x_,y_=(xx-N/2)/(N/2),(yy-N/2)/(N/2); r=np.hypot(x_,y_); a=np.arctan2(y_,x_)/(2*np.pi)%1; T_=5.; w=r*T_+a; f=w%1; turn=np.floor(w); arc=(turn-a)*(turn-a)*1.15; sq=(np.floor(arc*1.2)%2); fld=np.where(sq[...,None]>.5,np.array([204,118,48.]),np.array([34,98,62.])); skin=np.array([214,196,158.])*np.ones((N,N,1)); c=np.where((f>.42)[...,None],fld,skin); c=c*(.80+.20*np.sin(w*2*np.pi*7+np.sin(a*90)*.8))[...,None]; ink=np.minimum(np.abs(f-.42),np.minimum(f,1-f)); c=c*(1-.85*np.clip(1-ink/.05,0,1))[...,None]; c=c+noise(N,N,1.6)[...,None]*6; c*=(1-.25*np.clip(1-r/.35,0,1))[...,None]; m=np.clip((.985-r+.006*np.sin(a*60))*N/2,0,1); save(np.dstack([c,m*255]),'roll_end.png')
s=Image.new('RGB',(2300,1500),(90,60,90))
for n,(x,y,h) in {'d1':(0,0,700),'luc_blow':(420,0,900),'hell_up_us':(1100,0,700),'hell_back':(1650,0,600),'tongue':(1000,1200,120),'root':(1900,700,300),'roll_end':(1100,700,460),'field_top':(0,800,650)}.items(): im=Image.open(O+n+'.png'); im=im.resize((int(im.width*h/im.height),h)); s.paste(im,(x,y),im)
s.save('out/frames/s25/bake.jpg',quality=88)
