import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
O='out/check/chaos/a_'
A=Image.open('research/raw/heavenhell/bosch_descent_hell.jpg').convert('RGB').crop((130,180,3880,1840)); k=3750/1900
b=np.asarray(A)[...,::-1].copy(); m=np.zeros(b.shape[:2],'u1')
for x0,y0,x1,y1 in [(676,400,756,486),(770,452,842,534),(622,494,735,582),(884,490,980,614),(976,570,1076,665),(1112,600,1146,668),(1098,412,1114,484),(384,570,448,628),(1680,660,1860,790),(450,650,512,686),(1420,735,1420,760),(262,335,330,385)]: cv2.rectangle(m,(int(x0*k),int(y0*k)),(int(x1*k),int(y1*k)),255,-1)
s=cv2.resize(b,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA); ms=cv2.resize(m,(s.shape[1],s.shape[0]),interpolation=cv2.INTER_NEAREST); f=cv2.inpaint(s,ms,6,cv2.INPAINT_TELEA); f=cv2.resize(f,(b.shape[1],b.shape[0]),interpolation=cv2.INTER_CUBIC); n=np.random.RandomState(1).normal(0,7,b.shape[:2])[...,None]; w=cv2.GaussianBlur(m,(0,0),9)[...,None]/255.; b=b*(1-w)+np.clip(f+n,0,255)*w
r=np.clip(b[...,::-1]/255*1.9,0,1)**.82; Image.fromarray((r*255).astype('u1')).save(O+'bosch.png')
q=np.clip(np.asarray(A)/255*1.9,0,1)**.82; Q=Image.fromarray((q*255).astype('u1'))
def cut(im,poly,sc,name,ox=0,oy=0,fe=1.6):
    P=[((x)*sc+ox,(y)*sc+oy) for x,y in poly]; M=Image.new('L',im.size); ImageDraw.Draw(M).polygon(P,fill=255); M=M.filter(ImageFilter.GaussianBlur(fe)); X=[p[0] for p in P];Y=[p[1] for p in P]; bx=(int(max(0,min(X)-4)),int(max(0,min(Y)-4)),int(min(im.width,max(X)+4)),int(min(im.height,max(Y)+4))); c=im.convert('RGBA'); c.putalpha(M); c.crop(bx).save(O+name+'.png'); print(name,c.crop(bx).size)
cut(Q,[(925,360),(935,345),(990,318),(1010,280),(1060,255),(1110,243),(1170,240),(1215,262),(1245,285),(1272,325),(1283,372),(1262,350),(1240,330),(1215,335),(1190,360),(1172,395),(1120,388),(1070,383),(1010,385),(960,383)],k,'hollow')
cut(Q,[(1505,830),(1525,775),(1590,710),(1640,600),(1650,540),(1700,470),(1735,360),(1770,290),(1800,240),(1805,185),(1850,160),(1899,135),(1899,830)],k,'rock')
cut(Q,[(1425,640),(1432,612),(1450,600),(1500,612),(1520,625),(1560,605),(1610,615),(1608,640),(1560,680),(1520,688),(1470,672),(1440,655)],k,'fish')
L=Image.open('research/raw/landscapes/bles_temptation_anthony_met.jpg').convert('RGB'); kk=3790/1900; l=np.clip(np.asarray(L)/255*1.22,0,1)**.92; L=Image.fromarray((l*255).astype('u1'))
C=lambda n,p,fe=1.6: cut(L,p,kk,n,60,60,fe)
C('head',[(948,850),(955,800),(985,785),(1040,800),(1062,770),(1070,740),(1110,730),(1160,733),(1182,745),(1190,790),(1205,815),(1235,805),(1258,825),(1258,870),(1235,890),(1250,930),(1235,985),(1200,1020),(1120,1040),(1040,1035),(985,1005),(965,960),(975,930),(950,900)])
C('tower',[(1495,1165),(1520,1060),(1535,935),(1525,915),(1545,900),(1540,760),(1560,700),(1580,560),(1585,460),(1565,410),(1575,365),(1625,340),(1620,290),(1610,255),(1650,245),(1622,210),(1618,150),(1650,105),(1705,88),(1695,50),(1715,20),(1720,3),(1780,3),(1785,30),(1793,60),(1780,90),(1830,120),(1850,170),(1835,225),(1810,250),(1868,262),(1850,300),(1848,350),(1890,380),(1893,430),(1870,470),(1870,560),(1898,700),(1898,1195),(1860,1180),(1835,1070),(1815,1050),(1790,1130),(1775,1160),(1745,1080),(1720,1060),(1690,1140),(1660,1185),(1655,1060),(1640,1050),(1600,1110),(1580,1170),(1580,1060),(1560,1070),(1525,1165)])
C('egg',[(675,740),(672,715),(695,690),(730,680),(762,695),(774,720),(770,755),(745,778),(710,785),(685,768)])
L2=Image.open('research/raw/landscapes/bles_temptation_anthony_met.jpg').convert('RGB')
# fire as a soft patch
f=np.asarray(L2.crop((60+int(110*kk),60+int(10*kk),60+int(1130*kk),60+int(440*kk)))).astype(float)/255; h,w=f.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; a=np.clip(1.15-np.hypot((xx/w-.5)*2.0,(yy/h-.62)*2.0*(yy/h<.62)+(yy/h-.62)*2.6*(yy/h>=.62)),0,1); a=np.clip(a*1.6,0,1)
Image.fromarray((np.dstack([np.clip(f*1.25,0,1),a])*255).astype('u1'),'RGBA').save(O+'fire.png')
