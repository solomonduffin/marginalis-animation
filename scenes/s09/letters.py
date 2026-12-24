"""single letters, the XY tab and the last words off the wheels (numbers stay). Run once after words.py: python scenes/s09/letters.py [sheet.jpg]
originals are kept in assets/cut/s09/lettered2/"""
import cv2,numpy as np,sys,os
cv2.setNumThreads(4); O='assets/cut/s09/'; K=O+'lettered2/'; os.makedirs(K,exist_ok=True)
def rd(n):
    if not os.path.exists(K+n+'.png'): cv2.imwrite(K+n+'.png',cv2.imread(O+n+'.png',-1))
    return cv2.imread(K+n+'.png',-1)
def wr(n,i): cv2.imwrite(O+'_l.png',i,[cv2.IMWRITE_PNG_COMPRESSION,3]); os.replace(O+'_l.png',O+n+'.png')
def off(im,boxes,k,grow=5,thr=20,rad=4,kk=27,pale=False):
    """boxes in sheet pixels (x0,y0,x1,y1), k = picture size / sheet size: dark ink (or pale ink on black) inside is painted out with its surroundings"""
    for x0,y0,x1,y1 in boxes:
        p=int(26*k); X0,Y0,X1,Y1=max(0,int(x0*k)-p),max(0,int(y0*k)-p),int(x1*k)+p,int(y1*k)+p; q=im[Y0:Y1,X0:X1,:3].copy(); l=q.astype(int).mean(2).astype(np.uint8); n=int(kk*k)|1; e=np.ones((n,n),np.uint8); d=(cv2.morphologyEx(l,cv2.MORPH_CLOSE,e).astype(int)-l) if not pale else (l-cv2.morphologyEx(l,cv2.MORPH_OPEN,e).astype(int))
        m=(d>thr).astype(np.uint8); w=np.zeros_like(m); w[int(y0*k)-Y0:int(y1*k)-Y0,int(x0*k)-X0:int(x1*k)-X0]=1; m=cv2.dilate(m*w,np.ones((grow,grow),np.uint8)); im[Y0:Y1,X0:X1,:3]=cv2.inpaint(q,m,rad,cv2.INPAINT_TELEA)
def band(im,r0,r1,thr=16):
    """ring r0..r1 (parts of the radius), looked at unrolled: radial lines and the circles stay, everything else that is ink takes the colour of its cell"""
    n=im.shape[0]; c=(n-1)/2; A=5600; B=int((r1-r0)*n/2); P=200; y,x=np.mgrid[0:n,0:n].astype(np.float32); R=np.hypot(x-c,y-c)/(n/2); F=np.degrees(np.arctan2(y-c,x-c))%360
    a=np.radians((np.arange(A+2*P)-P)/A*360); r=(r0+(r1-r0)*np.arange(B)/B)[:,None]*n/2; q=cv2.remap(im[...,:3],(c+r*np.cos(a)).astype('f4'),(c+r*np.sin(a)).astype('f4'),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    f=cv2.morphologyEx(q,cv2.MORPH_CLOSE,np.ones((1,111),np.uint8)); f=cv2.blur(cv2.medianBlur(f,9),(9,9)); d=(f.astype(int).mean(2)-q.astype(int).mean(2))>thr; z=d.mean(0)[P:-P]; w=A//28; ph=np.argmax(np.convolve(np.tile(z.reshape(28,w).mean(0),3),np.ones(9),'same')[w:2*w]); near=np.abs((np.arange(A+2*P)-P-ph+w/2)%w-w/2)<26; ang=cv2.dilate(((d.mean(0)>.5)&near).astype(np.uint8)[None],np.ones((1,19),np.uint8))[0]>0
    m=cv2.dilate((d&~ang[None]).astype(np.uint8),np.ones((5,17),np.uint8)); m[:,ang]=0; m=cv2.GaussianBlur(m.astype(np.float32),(0,0),1.2); i=((R-r0)/(r1-r0)*B).astype('f4'); j=(F/360*A+P).astype('f4'); M=cv2.remap(m,j,i,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT,borderValue=0)*((R>r0)&(R<r1)); G=cv2.remap(f,j,i,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); g=np.random.default_rng(2).normal(1,.018,(n,n,1)); im[...,:3]=(im[...,:3]*(1-M[...,None])+G*g*M[...,None]).clip(0,255).astype(np.uint8)
if __name__=='__main__':
    im=rd('d_band'); k=im.shape[0]/1900.; off(im,[(1576,776,1634,822),(1226,1426,1272,1486)],k); wr('d_band',im)
    im=rd('d_hours'); k=im.shape[0]/1900.
    off(im,[(322,328,362,364),(1590,354,1624,388),(160,1034,184,1050),(282,1376,304,1396),(1676,1404,1706,1430),(262,1448,290,1470),(1604,1386,1626,1400)],k); off(im,[(1622,374,1646,408)],k,pale=True); wr('d_hours',im)
    im=rd('d_stars'); k=im.shape[0]/1900.
    off(im,[(596,64,662,90),(1088,72,1112,112),(1552,362,1604,392),(1580,408,1626,446),(142,904,166,946),(12,946,44,992),(500,1690,584,1738),(1300,1572,1382,1612),(1836,1176,1864,1222),(1416,1712,1456,1770),(836,1856,880,1882),(276,1590,312,1620),(420,590,444,628),(1612,944,1636,994),(410,1716,540,1790)],k,kk=21); wr('d_stars',im)
    im=rd('d_wheel'); k=im.shape[0]/784.; off(im,[(205,160,232,186),(216,508,242,532),(246,534,274,560),(652,422,682,442),(150,562,172,584),(52,424,70,442),(280,698,300,718),(562,620,584,642),(212,584,234,604),(294,630,314,650),(158,598,182,620),(308,680,328,700)],k,kk=15); wr('d_wheel',im)
    im=rd('p_red'); k=im.shape[0]/784.; off(im,[(340,364,408,432)],k,kk=31); wr('p_red',im)
    im=rd('p_gear'); k=im.shape[0]/784.; off(im,[(340,168,396,204),(494,218,524,248),(562,308,586,336),(560,446,586,480),(486,540,516,566)],k,kk=15); wr('p_gear',im)
    im=rd('d_floor'); band(im,.820,.925); wr('d_floor',im)
    if len(sys.argv)>1:
        L=[]
        for n in('d_band','d_hours','d_stars','d_wheel','p_red','d_floor'): q=cv2.imread(O+n+'.png',-1); q=cv2.resize(q,(1300,1300),interpolation=cv2.INTER_AREA).astype(float); a=q[...,3:]/255; L.append((q[...,:3]*a+90*(1-a)).astype(np.uint8))
        cv2.imwrite(sys.argv[1]%0,np.hstack(L[:3])); cv2.imwrite(sys.argv[1]%1,np.hstack(L[3:]))
