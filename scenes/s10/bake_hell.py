"""python scenes/s10/bake_hell.py    THE HELLMOUTH of version 2, cut from Bodleian MS. Douce 134 (Livre de la Vigne), fol. 50v: the same painter as our devils.
-> assets/cut/s10/hell_up.png, hell_low.png (two jaws that turn on one hinge, teeth free, the figures in the mouth left out), hell_hook.png, hell_fork.png. Crop origin in the scan: (1350,2560); all numbers below are pixels of that crop."""
import os,sys,numpy as np,cv2
from PIL import Image
cv2.setNumThreads(4); os.chdir(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
Image.MAX_IMAGE_PIXELS=None; W,H=1200,1240; O='assets/cut/s10/'
A=np.asarray(Image.open('research/raw/heavenhell/vigne_050v_trumpets.jpg').convert('RGB').crop((1350,2560,2550,3800))).astype(np.float32)
def pm(q):
    m=np.zeros((H*4,W*4),np.uint8); cv2.fillPoly(m,[np.round(np.array(q,float)*4).astype(np.int32)],255); return cv2.resize(m,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255
def curve(q,n=12):
    q=np.array(q,float); p=np.vstack([2*q[0]-q[1],q,2*q[-1]-q[-2]]); o=[]
    for i in range(1,len(p)-2):
        for u in np.linspace(0,1,n,endpoint=False): a,b,c,d=p[i-1:i+3]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    return [tuple(v) for v in o]+[tuple(q[-1])]
UPIN=curve([(600,388),(590,362),(581,320),(585,268),(594,228),(606,196),(620,190),(634,193),(648,210),(668,235),(695,252),(720,269),(748,285),(778,300),(808,315),(838,331),(866,350),(892,368),(917,389),(942,412),(966,440),(986,467),(1003,497),(1019,531),(1033,566),(1046,606),(1054,650),(1058,690)])
LOIN=curve([(1058,690),(1056,745),(1049,798),(1036,840),(1019,880),(1000,911),(976,945),(946,980),(916,1003),(880,1021),(840,1038),(800,1052),(760,1064),(710,1074),(660,1078),(610,1078),(560,1072),(510,1064),(460,1057),(410,1051),(360,1048),(310,1048),(276,1053),(262,1040),(256,1012)])
UPOUT=curve([(1000,152),(966,161),(946,176),(920,163),(890,153),(860,152),(836,160),(815,145),(790,132),(760,126),(737,127),(727,99),(711,74),(685,54),(650,45),(615,48),(590,56),(573,78),(567,102),(571,128),(577,146),(561,172),(541,214),(535,250),(539,268),(521,272),(506,293),(503,320),(514,349),(526,358),(522,334),(531,308),(546,296),(562,336),(580,368),(600,388)])
hair=pm([(985,152),(990,80),(1015,55),(1131,50),(1131,175),(1000,175)]); Y=A@np.array([.3,.6,.1]); dk=1-np.clip((cv2.GaussianBlur(Y,(0,0),.8)-112)/26,0,1); dk[150:,:]=1
up=np.maximum(pm(UPIN+[(1131,690),(1131,150)]+UPOUT),hair*dk)
lo=pm([(256,1012)]+[(248,1040),(247,1064),(234,1096),(224,1130),(222,1152),(204,1168),(197,1184),(1131,1186),(1131,560),(1026,560)]+LOIN)
# extra skin round the hinge so that nothing opens there when the jaws turn
up=np.maximum(up,pm([(1026,560),(1131,560),(1131,800),(1056,760),(1058,690)])); 
# teeth: pale and grey, near the lip, and not part of the figures
mx,mn=A.max(2),A.min(2); pale=np.clip((Y-128)/30,0,1)*np.clip((74-(mx-mn))/18,0,1)
def band(path,w): m=np.zeros((H,W),np.uint8); cv2.polylines(m,[np.round(np.array(path)).astype(np.int32)],False,255,w*2); return m/255.
no=np.maximum.reduce([pm(q) for q in([(612,352),(640,338),(690,338),(712,352),(748,380),(790,392),(790,620),(560,620),(560,470),(600,430)],[(942,455),(974,462),(970,500),(990,535),(996,610),(930,610)],[(800,440),(935,440),(935,620),(800,620)],[(815,830),(885,830),(925,930),(948,978),(938,992),(905,985),(860,930),(815,905)],[(590,800),(630,800),(628,985),(600,1000),(588,985)],[(665,800),(710,800),(700,1010),(690,1072),(672,1072),(672,1000)],[(400,860),(475,860),(478,960),(440,985),(426,1040),(400,1000)],[(480,900),(600,900),(600,955),(480,955)])]) 
tu=pale*np.maximum(band(UPIN[60:],78),pm([(560,205),(660,215),(712,240),(712,300),(752,366),(745,378),(712,368),(690,344),(640,300),(615,360),(560,378),(545,366),(585,345),(590,300),(570,262)]))*(1-no); tl=pale*np.maximum(band(LOIN[:-12],62),pm([(256,940),(560,955),(660,960),(660,1078),(256,1050)]))*(1-no)
tl*=1-pm([(150,900),(249,900),(249,1240),(150,1240)]); tl*=1-pm([(535,940),(676,940),(676,1090),(560,1090),(531,1070)]); tu*=1-np.maximum.reduce([pm([(540,90),(580,90),(580,150),(540,150)]),pm([(828,398),(870,398),(870,424),(828,424)]),pm([(655,225),(760,225),(760,395),(655,395)])])
tl[:,:]*=(np.arange(H)[:,None]>620); tu[:,:]*=(np.arange(H)[:,None]<640)
def clean(t,mina=26):
    b=(t>.35).astype(np.uint8); b=cv2.morphologyEx(b,cv2.MORPH_CLOSE,np.ones((3,3),np.uint8)); n,l,s,_=cv2.connectedComponentsWithStats(b); k=np.zeros_like(b)
    for i in range(1,n):
        if s[i,4]>=mina and max(s[i,2],s[i,3])>=12: k[l==i]=1
    return cv2.GaussianBlur(k.astype(np.float32),(0,0),.7)
def teeth(c,t,L):
    """teeth painted where a figure stood in front of them: base, tip, half width at the base, bend"""
    for (bx,by),(tx,ty),w,bd in L:
        b,e=np.array([bx,by],float),np.array([tx,ty],float); d=e-b; n=np.array([-d[1],d[0]])/np.hypot(*d); u=np.linspace(0,1,24)[:,None]; mid=b+d*u+n*bd*np.sin(np.pi*u); wd=w*(1-u**1.7)+.6; q=np.vstack([mid+n*wd,(mid-n*wd)[::-1]]); m=pm(q); sh=pm(np.vstack([mid+n*wd*.1,(mid-n*wd)[::-1]])); col=np.array([226,220,206.])-sh[...,None]*np.array([58,56,34.])+(cv2.GaussianBlur(np.random.default_rng(int(bx)).normal(0,1,(H,W)),(0,0),1.2)*26)[...,None]; c[:]=c*(1-m[...,None])+col*m[...,None]; t[:]=np.maximum(t,m)
TU=[((684,250),(741,374),9,-20),((664,241),(660,282),5,0)]; TL=[((556,1070),(552,1022),5,2),((580,1074),(578,1030),5,2),((608,1076),(646,972),9,14),((640,1077),(628,1028),5,3),((664,1077),(650,1024),5,3)]
def part(body,t,name):
    t=clean(t); A=globals()['A'].copy(); teeth(A,t,TU if 'up' in name else TL)
    if 'up' in name: g=np.clip((A[...,1]-A[...,0])/20,0,1)*(np.arange(H)[:,None]<140); A[...,:]=A*(1-g[...,None])+np.array([88,84,78.])*g[...,None]
    ink=np.clip(cv2.GaussianBlur(cv2.dilate(t,np.ones((7,7),np.uint8)),(0,0),1.1),0,1); a=np.maximum(body,ink); c=A.copy(); w=np.clip(body*1.0,0,1)[...,None]; dark=np.array([34,14,12.],np.float32); c=c*w+(1-w)*(A*t[...,None]+dark*(1-t[...,None])); Image.fromarray(np.dstack([np.clip(c,0,255),a*255]).astype(np.uint8)).save(O+name); return a
part(up,tu,'hell_up.png'); part(lo,tl,'hell_low.png')
# NECK: the scan ends at the frame of the miniature; the skin goes on to the right with fur of the same beast (mostly hidden behind the torn edge)
fur=A[1108:1182,470:1118].copy(); fur=np.concatenate([fur,fur[::-1]],0); fur=np.concatenate([fur,fur[::-1]],0)[:220]; col=np.rot90(fur); col=np.concatenate([col,col[::-1]],0)[:1140]
for n,y0,y1 in(('hell_up.png',66,800),('hell_low.png',560,1186)):
    I=np.asarray(Image.open(O+n)).astype(np.float32); J=np.zeros((H,1340,4),np.float32); J[:,:1200]=I; ys=np.arange(H)[:,None]; xs=np.arange(1340)[None]; a=((xs>1118)&(xs<1330)&(ys>=y0+(xs-1118)*.05)&(ys<y1)).astype(np.float32); X=np.zeros((H,1340,3),np.float32); X[46:46+1140,1112:1332]=col; X*=np.clip(1.02-(xs-1118)/420.,.5,1)[...,None]; m=np.clip((xs-1118)/12,0,1)*a; J[...,:3]=J[...,:3]*(1-m[...,None])+X*m[...,None]; J[...,3]=np.maximum(J[...,3]*(xs<1131),a*255*np.clip((xs-1116)/4,0,1)); Image.fromarray(J.clip(0,255).astype(np.uint8)).save(O+n)
np.save(O+'hell_paths.npy',dict(up=np.array(UPIN),lo=np.array(LOIN)),allow_pickle=True)
# the black devil with the hook, from the same mouth: body and one leg (used twice)
X0,Y0=1300,2990; W,H=660,770; D=np.asarray(Image.open('research/raw/heavenhell/vigne_050v_trumpets.jpg').convert('RGB').crop((X0,Y0,X0+W,Y0+H))).astype(np.float32); Yd=D@np.array([.3,.6,.1])
HOOK=[(25,58),(150,58),(150,125),(122,137),(103,335),(112,352),(94,400),(94,440),(110,470),(106,507),(86,524),(54,520),(38,500),(40,475),(62,450),(66,400),(30,385),(25,350),(28,330),(70,335),(88,135),(60,133),(25,117)]
BODY=[(152,124),(170,117),(190,113),(210,114),(219,113),(220,95),(227,74),(239,54),(254,39),(274,27),(295,20),(311,22),(319,30),(315,37),(300,39),(286,43),(273,53),(263,68),(259,85),(259,104),(270,104),(285,107),(300,115),(313,123),(319,133),(330,129),(344,121),(357,109),(367,94),(372,77),(376,61),(386,56),(397,60),(399,75),(395,96),(387,116),(375,133),(361,147),(346,155),(333,159),(341,165),(346,178),(356,183),(369,196),(355,201),(340,207),(331,206),(331,215),(343,226),(359,233),(373,244),(384,261),(393,279),(401,297),(411,313),(423,329),(438,346),(456,361),(476,377),(493,391),(506,394),(521,399),(531,411),(536,427),(541,444),(555,451),(575,457),(595,454),(606,440),(609,420),(604,403),(594,393),(578,391),(566,396),(557,406),(551,414),(548,402),(555,389),(569,381),(590,376),(611,380),(626,392),(634,410),(633,430),(626,451),(613,469),(596,481),(570,486),(548,484),(530,478),(520,500),(495,512),(460,512),(420,495),(385,470),(365,455),(352,436),(340,416),(322,401),(300,389),(283,379),(268,375),(258,386),(250,401),(236,426),(221,451),(206,476),(192,487),(174,479),(159,463),(144,446),(124,426),(104,406),(92,400),(112,352),(131,371),(151,389),(171,407),(185,411),(190,395),(197,371),(185,369),(165,371),(147,363),(142,345),(146,327),(159,311),(180,301),(205,299),(231,296),(228,286),(210,279),(189,266),(174,249),(162,233),(162,215),(169,200),(179,188),(194,178),(195,165),(197,150),(204,141),(190,140),(170,132)]
LEG=[(500,398),(440,372),(395,420),(365,455),(345,479),(320,499),(299,519),(277,544),(261,569),(244,594),(224,624),(204,654),(189,669),(170,676),(140,677),(115,677),(94,683),(81,699),(75,715),(72,730),(75,739),(82,727),(88,714),(100,706),(112,706),(98,717),(87,728),(81,745),(83,753),(94,751),(105,744),(120,739),(140,731),(165,716),(185,701),(210,686),(240,676),(262,669),(276,663),(272,653),(250,653),(236,657),(241,648),(263,628),(281,608),(296,592),(313,575),(331,560),(351,552),(381,545),(411,535),(441,528),(466,518),(486,508),(501,496),(521,471),(530,448)]
def cutout(polys,thr=(118,150)):
    m=np.maximum.reduce([pm(q) for q in polys]); core=cv2.erode(m,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(15,15))); d=1-np.clip((cv2.GaussianBlur(Yd,(0,0),.7)-thr[0])/(thr[1]-thr[0]),0,1); bg=np.clip((Yd-96)/18,0,1)*np.clip((D.max(2)-D.min(2)-38)/16,0,1)*GR; return np.clip(np.maximum(m*d,core)*(1-bg),0,1)
GR=pm([(0,0),(150,0),(150,340),(60,420),(150,460),(150,560),(0,560)]); GR=np.maximum(GR,pm([(60,680),(190,680),(190,770),(60,770)]))
fl=np.clip((Yd-150)/30,0,1)*np.clip(1-(np.hypot(*(np.mgrid[0:H,0:W][::-1]-np.array([510,410])[:,None,None]))-60)/10,0,1); fl=np.maximum(fl,np.clip((Yd-165)/30,0,1)*(np.mgrid[0:H,0:W][0]<290)*pm(BODY)*(1-pm([(162,195),(250,195),(250,265),(162,265)]))*.75); fl=np.clip(cv2.GaussianBlur(cv2.dilate(fl.astype(np.float32),np.ones((3,3),np.uint8)),(0,0),1.),0,1); D=D*(1-fl[...,None])+np.array([58,54,50.])*fl[...,None]           # the flaked paint
def save(c,a,n): Image.fromarray(np.dstack([np.clip(c,0,255),np.clip(a,0,1)*255]).astype(np.uint8)).save(O+n)
Yd=D@np.array([.3,.6,.1])
for (ex,ey),r in(((213,184),10),((258,204),8)):       # his eyes: the orange of the hellmouth
    q=np.hypot(*(np.mgrid[0:H,0:W][::-1]-np.array([ex,ey])[:,None,None]))
    for rr,col in((r+2.5,(20,14,14)),(r,(214,104,34)),(r*.62,(240,226,200)),(r*.40,(18,12,12))): m=np.clip(rr-q+.5,0,1)[...,None]; D=D*(1-m)+np.array(col,float)*m
aH=cutout([HOOK]); save(D,np.maximum(aH,cutout([BODY])),'hell_devil_body.png'); aL=cutout([LEG]); save(D,aL,'hell_devil_leg.png')
# his hook alone: the shaft goes on where his hand was
c=D.copy(); a=aH.copy(); 
for y in range(322,412): sy=322-(y-322)%70-1; dx=round(-(y-sy)*.12); r=np.arange(60,125); a[y,:]=0; a[y,r]=aH[sy,np.clip(r-dx,0,W-1)]*((r-dx)>70)*((r-dx)<118); c[y,r]=D[sy,np.clip(r-dx,0,W-1)]
save(c[56:526,20:156],a[56:526,20:156],'hell_hook.png')
# a fork of the same iron
F=np.zeros((620,150,3),np.float32); fa=np.zeros((620,150),np.float32); W,H=150,620; rg=np.random.default_rng(4)
P=[[(68,150),(82,150),(80,612),(70,612)],[(14,132),(136,132),(136,150),(14,150)],[(14,136),(14,40),(20,4),(28,40),(28,136)],[(67,136),(67,26),(75,-8+4),(83,26),(83,136)],[(122,136),(122,40),(130,4),(136,40),(136,136)]]; m=np.maximum.reduce([pm(q) for q in P]); inn=cv2.erode(m,np.ones((5,5),np.uint8)); n=cv2.GaussianBlur(rg.normal(0,1,(H,W)),(0,0),2)*60; hl=np.maximum.reduce([pm([(x0,y0),(x0+3,y0),(x0+3,y1),(x0,y1)]) for x0,y0,y1 in((71,160,600),(17,45,130),(70,30,130),(125,45,130))]+[pm([(18,135),(132,135),(132,138),(18,138)])])
F[:]=26+np.array([0,2,4.]); F=F*(1-inn[...,None])+(np.array([78,80,84.])+n[...,None])*inn[...,None]; F=F*(1-hl[...,None]*.7)+np.array([150,152,156.])*hl[...,None]*.7; save(F,m,'hell_fork.png'); W,H=1200,1240
if '--sheet' in sys.argv:
    o=Image.new('RGB',(1340*2,H),(120,30,20))
    for i,n in enumerate(('hell_up.png','hell_low.png')): im=Image.open(O+n); o.paste(im,(i*1340,0),im)
    o.save('out/frames/_h4.png'); o=Image.new('RGB',(1700,800),(150,60,40)); x=0
    for n in('hell_devil_body.png','hell_devil_leg.png','hell_hook.png','hell_fork.png'): im=Image.open(O+n); o.paste(im,(x,0),im); x+=im.width+10
    o.save('out/frames/_h5.png')
