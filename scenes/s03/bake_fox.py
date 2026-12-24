"""the fox (Hours of Charles the Noble, Cleveland, CC0) as two parts, body and head with three eyes and the lantern berries.   python scenes/s03/bake_fox.py"""
import cv2,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
OUT='assets/cut/s03/'; X0,Y0=400,5250
G=lambda a,s: cv2.GaussianBlur(a,(0,0),s)
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def poly(sh,p): m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[(np.array(p,np.float32)*8).astype(np.int32)],255,cv2.LINE_AA,3); return m.astype(np.float32)/255
def put(n,c,a): Image.fromarray((np.dstack([np.clip(c,0,1),np.clip(a,0,1)])*255+.5).astype('uint8')).save(OUT+n+'.png',compress_level=3); print(n,a.shape[::-1])
def fox():
    a=np.asarray(Image.open('research/raw/drolleries/charles_f112r_fox_ribbon.jpg').convert('RGB').crop((X0,Y0,X0+1560,Y0+930)),np.float32)/255
    k=((a[...,0]-a[...,2]>.34)&(a[...,0]>.55)&(a[...,0]-a[...,1]>.20)).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)))
    gap=poly(k.shape,[(1424,352),(1464,352),(1462,430),(1452,486),(1424,512),(1392,538),(1350,546),(1350,494),(1380,482),(1404,446),(1420,404)]); k[(gap>.5)]=1      # the ribbon round the neck is taken off
    n,lab,st,_=cv2.connectedComponentsWithStats(k); i=1+st[1:,4].argmax(); k=(lab==i).astype(np.uint8); h,lb,s2,_=cv2.connectedComponentsWithStats(1-k,connectivity=4)
    for j in range(1,h):
        if s2[j,4]<900: k[lb==j]=1
    bad=((a[...,2]>a[...,0]*.62)|(a.sum(2)<.8)).astype(np.uint8)*k; bad=np.maximum(cv2.dilate(bad,np.ones((5,5),np.uint8)),(cv2.dilate(gap,np.ones((15,15),np.uint8))>.1).astype(np.uint8)); c=cv2.inpaint((a*255).astype(np.uint8),((bad>0)|(k==0)&(cv2.dilate(k,np.ones((9,9),np.uint8))>0)).astype(np.uint8),9,cv2.INPAINT_TELEA).astype(np.float32)/255
    gd=((a[...,0]-a[...,2]>.42)&(a[...,0]>.6)&(k>0)).astype(np.float32); near=(G(a*gd[...,None],26)+1e-6)/(G(gd,26)[...,None]+1e-6); w=np.clip(G(cv2.dilate(gap,np.ones((21,21),np.uint8)),4),0,1)[...,None]; w=np.maximum(w*(1-gd[...,None]),(gap[...,None]>.1)*w); c=c*(1-w)+near*w
    m=ss(.3,.7,G(k.astype(np.float32),2.2)); H,W=m.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32)
    # one quiet light from above and an ink contour, so that the flat vermilion belongs to the same page as the owl
    d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); gy=cv2.Sobel(G(np.minimum(d,46),9),cv2.CV_32F,0,1)/8; gy/=np.abs(gy).max()+1e-6; sh=np.clip(.80+.42*gy-.10*(Y/H),.42,1.15); r=np.random.default_rng(3); fur=G(r.normal(size=(H,W)).astype(np.float32),1.2); fur=cv2.GaussianBlur(fur,(0,0),sigmaX=6,sigmaY=1.); fur/=fur.std(); sh*=1+.07*fur
    ink=1-ss(2.5,7.5,d+1.2*G(r.normal(size=(H,W)).astype(np.float32),4)*8); col=c*sh[...,None]*np.array([.86,.80,.72],np.float32); col=col*(1-.86*ink[...,None])+np.array([.10,.045,.04],np.float32)*.86*ink[...,None]
    pale=ss(0,1,G(poly((H,W),[(1230,445),(1300,400),(1372,330),(1392,352),(1310,418),(1246,452)]),7)); col=col*(1-.45*pale[...,None])+np.array([.80,.62,.42],np.float32)*sh[...,None]*.45*pale[...,None]
    hd=poly((H,W),[(1130,0),(1560,0),(1560,470),(1470,500),(1400,470),(1385,440),(1240,455),(1150,425)]); bd=1-poly((H,W),[(1130,0),(1560,0),(1560,430),(1385,430),(1130,452)])
    put('p_fox_body',col,m*bd); put('p_fox_body_g',np.repeat((.35+.7*ss(-.3,1,gy))[...,None],3,2),m*bd)
    bx=(1130,40,1500,510); f=lambda q:q[bx[1]:bx[3],bx[0]:bx[2]]; put('p_fox_head_g',f(np.repeat((.35+.7*ss(-.3,1,gy))[...,None],3,2)),f(m*hd))
    for nm,kind in(('p_fox_open',1),('p_fox_wide',2),('p_fox_shut',0)):
        S=4; e=(np.clip(col,0,1)*255).astype(np.uint8).copy(); ex,ey=1304,268; P=lambda x,y:(int((x)*16),int((y)*16)); I=(22,16,20); L=cv2.LINE_AA
        nose=poly((H,W),[(1152,392),(1150,376),(1166,368),(1184,380),(1176,396)]); e=(e*(1-nose[...,None])+np.array(I)*nose[...,None]).astype(np.uint8)
        if kind:
            R=(40,33) if kind==1 else (50,47); cv2.ellipse(e,P(ex,ey),(R[0]*16,R[1]*16),-14,0,360,(238,226,186),-1,L,4); cv2.ellipse(e,P(ex,ey),(R[0]*16,R[1]*16),-14,0,360,I,8,L,4); px=ex-14; r0=24 if kind==1 else 22
            cv2.circle(e,P(px,ey-2),r0*16,(214,146,34),-1,L,4); cv2.circle(e,P(px,ey-2),r0*16,(96,54,18),3,L,4); cv2.circle(e,P(px-2,ey-2),(13 if kind==1 else 10)*16,I,-1,L,4); cv2.circle(e,P(px-8,ey-9),5*16,(255,252,236),-1,L,4)
            cv2.ellipse(e,P(ex+4,ey-6),((R[0]+16)*16,(R[1]+20)*16),-14,215,318,I,9,L,4)
        else: cv2.ellipse(e,P(ex,ey-6),(46*16,26*16),-10,14,166,I,10,L,4); [cv2.line(e,P(ex+x,ey+y),P(ex+x*1.32,ey+y+15),I,6,L,4) for x,y in((-28,10),(-8,18),(14,18),(34,8))]; cv2.ellipse(e,P(ex+2,ey-14),(50*16,34*16),-12,200,330,(120,42,22),6,L,4)
        put(nm,f(e.astype(np.float32)/255),f(m*hd))
def lamp():
    """lantern berries (physalis) from a leaf of the 1520s Hours Workshop, Cleveland, CC0: the one warm thing in the undergrowth"""
    a=np.asarray(Image.open('research/raw/book/border_vegetable_gold.jpg').convert('RGB').crop((100,120,1900,440)),np.float32)/255; a=cv2.bilateralFilter(a,0,.05,2.); R,g,B=[a[...,i] for i in range(3)]; H,W=R.shape
    area=poly((H,W),[(690,262),(690,225),(840,150),(850,60),(930,12),(980,40),(975,130),(1000,60),(1080,36),(1130,46),(1200,40),(1260,70),(1320,110),(1312,24),(1400,28),(1500,130),(1520,80),(1600,22),(1668,20),(1668,90),(1560,190),(1640,260),(1630,300),(1520,280),(1400,205),(1310,215),(1290,262),(1230,268),(1140,276),(1140,205),(1010,205),(1072,272),(960,268),(860,225),(720,268)])
    k=((((g-R)>-.03)|((R-g)>.30))&(area>.5)).astype(np.uint8); k=cv2.morphologyEx(k,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(5,5))); k=cv2.morphologyEx(k,cv2.MORPH_CLOSE,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9))); n,lab,st,_=cv2.connectedComponentsWithStats(k); keep=np.zeros(n,bool); keep[1:]=st[1:,4]>1500; k=keep[lab].astype(np.uint8); h,lb,s2,_=cv2.connectedComponentsWithStats(1-k,connectivity=4)
    for j in range(1,h):
        if s2[j,4]<1200: k[lb==j]=1
    m=ss(.3,.7,G(k.astype(np.float32),1.4)); warm=ss(.12,.28,G(R-g,1.5))[...,None]; L=a@np.array([.3,.59,.11],np.float32); leaf=np.stack([L*.42,L*.66,L*.50],-1); c=leaf*(1-warm)+a*np.array([1.0,.86,.7],np.float32)*warm; d=cv2.distanceTransform((m>.5).astype(np.uint8),cv2.DIST_L2,5); ink=1-ss(.5,3.,d); c=c*(1-.7*ink[...,None]); x0,x1=690,1670; put('p_lamp',c[:,x0:x1],m[:,x0:x1]); put('p_lamp_g',np.repeat((np.clip(L*1.2,0,1))[...,None],3,2)[:,x0:x1],m[:,x0:x1])
if __name__=='__main__':
    fox(); lamp(); S=Image.new('RGB',(1600,1000),(70,96,92))
    b=Image.open(OUT+'p_fox_body.png')
    for i,n in enumerate(('p_fox_open','p_fox_wide','p_fox_shut')): h=Image.open(OUT+n+'.png'); f=Image.new('RGBA',b.size); f.alpha_composite(b); h=h.transpose(Image.FLIP_LEFT_RIGHT); f=Image.new('RGBA',(1760,930)); f.alpha_composite(b); f.alpha_composite(h,(1440-60,40)); f.thumbnail((790,480)); S.paste(f,((i%2)*800,(i//2)*490),f)
    q=Image.open(OUT+'p_lamp.png'); q=q.resize((q.width*3//4,q.height*3//4)); S.paste(q,(820,600),q); S.save('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/s03n/fox_bake.png')
