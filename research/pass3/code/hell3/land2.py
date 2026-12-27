import sys,os; sys.path.insert(0,sys.argv[1]); import numpy as np,cv2; from PIL import Image; import C,mend
cv2.setNumThreads(4); T='out/check/hell3_tmp/'; O='assets/plates/hell3/'; A=cv2.imread(T+'master0.jpg'); A=(255*(np.arange(256)/255.)**(1/1.3)).astype(np.uint8)[A]; b=(2700,1850,3400,2350); cv2.imwrite(T+'_p.png',A[b[1]:b[3],b[0]:b[2]]); mend.patch(T+'_p.png',T+'_p2.png',[[[232,118],[400,118],[425,170],[490,215],[495,335],[520,350],[515,392],[420,408],[330,390],[290,335],[290,240],[232,170]]]); A[b[1]:b[3],b[0]:b[2]]=cv2.imread(T+'_p2.png'); H,W=A.shape[:2]; X0,X1,Y0,Y1=296,7690,306,3650
b=(6200,2700,7700,3500); cv2.imwrite(T+'_p.png',A[b[1]:b[3],b[0]:b[2]]); mend.patch(T+'_p.png',T+'_p3.png',[[[985,380],[1040,275],[1130,270],[1190,330],[1192,560],[985,560]],[[286,450],[400,450],[400,556],[286,556]]]); A[b[1]:b[3],b[0]:b[2]]=cv2.imread(T+'_p3.png')
G=lambda n:cv2.imread(T+f'land_{n}.png',0)>128
def P(*q): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.int32(np.array(q)*4)],1); return m>0
def solid(m,r=9):
    m=m.astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(41,41))); c,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=[q for q in c if cv2.contourArea(q)>60000]; m[:]=0; cv2.drawContours(m,c,-1,1,-1); return cv2.GaussianBlur(m.astype(np.float32),(0,0),r)>.5
L=C.lifted(T+'master0.jpg',2.0)
def sam(n,box,pos,neg=[]):
    f=T+f'land_{n}.png'
    if not os.path.exists(f):
        r=C.call(dict(src=L,out=f,border=0,keep=3,box=box,pos=pos,neg=neg)); a=np.asarray(Image.open(f))[...,3]; m=np.zeros((H,W),np.uint8); x,y=r['origin']; m[y:y+a.shape[0],x:x+a.shape[1]]=a; cv2.imwrite(f,m); print(n,r['score'])
    return G(n)
beast=sam('beast',[5880,2680,6700,3130],[[6300,2850],[6050,2780],[6450,2950]]); owl=sam('owl',[6350,1650,6700,2080],[[6530,1800],[6550,1950]]); tower=sam('tower',[1380,1050,1760,1660],[[1550,1250],[1550,1500]])
pair=sam('pair',[2850,1930,3150,2230],[[2920,2060],[3060,2080]])|sam('pair2',[3310,2180,3600,2450],[[3400,2300],[3520,2300]]); gA=sam('gA',[3760,2310,4160,2780],[[3850,2550],[4030,2600],[3920,2450]]); gB=sam('gB',[4110,2480,4500,2980],[[4200,2720],[4320,2700],[4430,2700]]); hill=sam('hill',[3950,1150,5400,1760],[[4550,1440],[4800,1370],[4400,1480]],[[4300,1200],[5300,1300]])
hor=solid(G('horizon')|P((66,320),(160,290),(200,345),(350,365),(355,300),(430,300),(430,320),(1830,420),(1941,330),(1941,920),(66,920)))
near_right=solid(G('cliff')|G('groundr')|beast|P((1640,720),(1690,650),(1760,500),(1810,400),(1850,300),(1941,240),(1941,920),(1112,920),(1371,838),(1560,780)))
near_wall=solid(G('wall')|gA|gB|P((600,560),(700,548),(880,545),(1005,560),(1026,572),(1070,583),(1104,603),(1072,621),(1072,637),(1122,634),(1150,650),(1190,650),(1226,740),(1226,860),(1110,925),(537,920),(595,720)))
near_left=solid(G('groundl')|P((66,605),(200,600),(300,605),(400,645),(480,712),(335,737),(400,775),(465,820),(495,860),(490,920),(66,920)))
house=solid(G('house')|hill|P((790,470),(850,466),(905,452),(985,440),(1000,465),(1215,478),(1245,428),(1300,418),(1335,440),(1385,470),(1388,488),(1200,484),(1140,492),(1060,505),(960,518),(880,505)))
rock=solid(G('rock')); mid=house|rock; near=near_left|near_right|near_wall
def save(n,rgb,m,grow=0):
    al=cv2.GaussianBlur((cv2.erode(m.astype(np.uint8),np.ones((5,5)))*255).astype(np.float32),(0,0),1.6); al[:Y0]=0; al[Y1:]=0; al[:,:X0]=0; al[:,X1:]=0
    a=np.dstack([rgb,al.clip(0,255).astype(np.uint8)]); ys,xs=np.where(al>4); b=[xs.min(),ys.min(),xs.max()+1,ys.max()+1]; cv2.imwrite(O+n+'.png',a[b[1]:b[3],b[0]:b[2]]); print(n,b); return dict(file=n+'.png',at=[int(b[0]-X0),int(b[1]-Y0)],size=[int(b[2]-b[0]),int(b[3]-b[1])])
rng=np.random.default_rng(3); g=cv2.GaussianBlur(rng.normal(0,1,(H,W)).astype(np.float32),(0,0),1.6); g/=g.std()
def fill(img,m,n):
    """low-resolution fill of a very large hole, then painted grain on top"""
    k=.25; s=cv2.resize(img[Y0:Y1,X0:X1],None,fx=k,fy=k,interpolation=cv2.INTER_AREA); q=cv2.dilate(m.astype(np.uint8),np.ones((25,25)))[Y0:Y1,X0:X1]; q2=cv2.resize(q,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_NEAREST); cv2.imwrite(T+'_f.png',s); c,_=cv2.findContours(q2,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE)
    mend.patch(T+'_f.png',T+f'_{n}.png',[u.reshape(-1,2).tolist() for u in c if len(u)>2]); r=cv2.imread(T+f'_{n}.png'); r=cv2.resize(r,(X1-X0,Y1-Y0),interpolation=cv2.INTER_CUBIC).astype(np.float32); r*=1+.045*g[Y0:Y1,X0:X1,None]; w=cv2.GaussianBlur(cv2.dilate(q,np.ones((9,9))).astype(np.float32),(0,0),5)[...,None]
    o=img.copy(); o[Y0:Y1,X0:X1]=(img[Y0:Y1,X0:X1]*(1-w)+r*w).clip(0,255).astype(np.uint8); return o
import json
sky=fill(A,hor,'sky'); cv2.imwrite(O+'sky.jpg',sky[Y0:Y1,X0:X1],[cv2.IMWRITE_JPEG_QUALITY,94])
far=fill(A,mid|near|P((985,560),(1110,600),(1110,650),(985,650)),'far'); R=[dict(file='sky.jpg',at=[0,0],size=[X1-X0,Y1-Y0])]
R+=[save('far',far,hor),save('mid_rock',A,rock&~near_wall),save('mid_house',A,house),save('near_left',A,near_left),save('near_wall',A,near_wall&~near_right),save('near_right',A,near_right)]
json.dump(R,open(O+'layers.json','w'),indent=1)
for n in ('sky','far'): cv2.imwrite(sys.argv[1]+f'/L_{n}.jpg',cv2.resize(dict(sky=sky,far=far)[n][Y0:Y1,X0:X1],(1500,678),interpolation=cv2.INTER_AREA))
