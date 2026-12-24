"""s22: paints the ground shut behind everybody (P_bg.png), the hay without man and bundle (hay.png), then widens the picture with its own paint (land.png)."""
import cv2,numpy as np,sys,json
from PIL import Image
sys.path.insert(0,'tools'); sys.path.insert(0,'scenes/s22'); from cut import call
from tools_mask import P,H,W,poly,line,PL,D
R=D+'raw/'
def mask(n):
    a=cv2.imread(R+n+'.png',cv2.IMREAD_UNCHANGED)[...,3]; o=json.load(open(R+n+'.json'))['origin']; z=np.zeros((H,W),np.uint8); x,y=o; h,w=a.shape; x0,y0=max(0,x),max(0,y); z[y0:y+h,x0:x+w]=a[y0-y:,x0-x:]; return z
HAY=[(178,470),(200,452),(250,440),(310,416),(340,420),(388,446),(434,464),(480,488),(516,518),(543,556),(560,604),(570,650),(578,700),(590,760),(601,812),(602,900),(560,990),(400,1000),(178,1000)]
WARM=[(1076,330),(1090,324),(1087,300),(1100,295),(1112,300),(1112,362),(1120,382),(1090,407),(1080,396)]
HOOK=[(1205,286),(1222,280),(1234,290),(1235,310),(1224,317),(1219,300),(1206,296)]
def go():
    ns=cv2.imread(PL+'P_ns.png'); el=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*n+1,2*n+1))
    # second go at the fork (drawn a little beside its painted line the first time) and a third at the rod on the tunic
    m=np.maximum.reduce([line([(556,500),(575,525),(590,556),(604,590),(622,625),(636,660)],24),line([(640,690),(664,728),(690,775),(712,815),(728,842)],22),line([(1628,742),(1585,800),(1545,880),(1500,935),(1450,1000),(1470,1020)],50)])
    for h in ([(1475,1012),(1500,1008),(1530,1000),(1562,1015),(1562,1045),(1530,1067),(1486,1066)],[(610,655),(622,645),(645,650),(652,690),(645,705),(625,700),(612,680)]): m[poly(h)>0]=0
    cv2.imwrite(PL+'_m3.png',m); print(call('patch',dict(src=PL+'P_ns.png',mask=PL+'_m3.png',out=PL+'P_ns2.png',maxs=3200)))
    # --- everything away
    A=np.maximum.reduce([mask(n) for n in('man','bundle','boy','white','brown','woman','red','right','raker')]+[poly(HAY),poly(WARM),poly(HOOK)])
    horses=poly([(178,880),(600,830),(870,840),(905,1190),(890,1430),(660,1400),(560,1290),(420,1200),(410,1480),(320,1515),(178,1440)]); A=np.maximum(A,horses)
    shoes=poly([(1105,695),(1200,695),(1200,745),(1105,745)]); A=np.maximum(A,shoes); stick=line([(880,868),(932,812)],16); A=np.maximum(A,stick)
    A=cv2.dilate(A,el(11)); A[:, :176]=0; cv2.imwrite(PL+'_ma.png',A)
    print(call('patch',dict(src=PL+'P_ns2.png',mask=PL+'_ma.png',out=PL+'P_bg.png',maxs=3200)))
    # --- hay alone: outside its outline lay hay, so the patch is painted with hay
    src=cv2.imread(PL+'P_ns2.png'); hay=poly(HAY); bad=cv2.dilate(np.maximum.reduce([mask('man'),mask('bundle'),mask('white'),mask('brown')]),el(9)); bad[620:,:]=np.where(np.arange(620,H)[:,None]>0,np.maximum(mask('white'),mask('brown'))[620:,:],0)
    good=(hay>200)&(bad<10); tile=src[560:860,205:375]; tile=np.vstack([tile,tile[::-1]]); tile=np.hstack([tile,tile[:,::-1]]); th,tw=tile.shape[:2]; T=np.tile(tile,(H//th+1,W//tw+1,1))[:H,:W]; fr=np.where((hay>200)[...,None],src,T); cv2.imwrite(PL+'_hs.png',fr); mm=((hay>200)&(bad>=10)&(np.arange(H)[:,None]<700)).astype(np.uint8)*255; mm=cv2.dilate(mm,el(5)); cv2.imwrite(PL+'_hm.png',mm)
    print(call('patch',dict(src=PL+'_hs.png',mask=PL+'_hm.png',out=PL+'_ho.png',maxs=3200))); ho=cv2.imread(PL+'_ho.png')
    x0,y0,x1,y1=176,400,620,1010; a=np.dstack([ho[y0:y1,x0:x1],cv2.GaussianBlur(hay,(0,0),1.)[y0:y1,x0:x1]]); cv2.imwrite(R+'hay.png',a); json.dump(dict(origin=[x0,y0]),open(R+'hay.json','w'))
if __name__=='__main__': go()
