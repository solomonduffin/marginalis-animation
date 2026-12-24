"""no readable words on the wheels: lettered sectors are covered with turned copies of clean sectors of the same wheel, single labels are painted out. Run once after prep.py: python scenes/s09/words.py [sheet.jpg]"""
import cv2,numpy as np,sys,os
O='assets/cut/s09/'; K='assets/cut/s09/lettered/'; os.makedirs(K,exist_ok=True)
def rd(n):
    if not os.path.exists(K+n+'.png'): cv2.imwrite(K+n+'.png',cv2.imread(O+n+'.png',-1))
    return cv2.imread(K+n+'.png',-1)
def polar(im): n=im.shape[0]; y,x=np.mgrid[0:n,0:n].astype(np.float32); c=(n-1)/2; x-=c; y-=c; return np.hypot(x,y),np.degrees(np.arctan2(y,x)),c
def turn(im,R,A,c,a0,a1,r0,r1,off,soft=.35):
    """cover angles a0..a1 (degrees, clockwise from the right) and radii r0..r1 with what lies `off` degrees further on"""
    A2=(A-a0)%360; w=np.clip(A2/soft,0,1)*np.clip(((a1-a0)-A2)/soft,0,1)*np.clip((R-r0)/3,0,1)*np.clip((r1-R)/3,0,1); q=np.radians(A+off); m=cv2.remap(im,(c+R*np.cos(q)).astype('f4'),(c+R*np.sin(q)).astype('f4'),cv2.INTER_CUBIC); w=w[...,None]; im[...,:3]=(im[...,:3]*(1-w)+m[...,:3]*w).clip(0,255).astype(np.uint8)
def clean(im,m,rad=5): m=(m>0).astype(np.uint8); im[...,:3]=cv2.inpaint(im[...,:3].copy(),m,rad,cv2.INPAINT_TELEA)
if __name__=='__main__':
    im=rd('d_band'); R,A,c=polar(im); s=im.shape[0]/950
    turn(im,R,A,c,-101,-82,323*s,476*s,26); turn(im,R,A,c,-8.5,10,323*s,476*s,30); turn(im,R,A,c,76,127,323*s,476*s,-51); turn(im,R,A,c,122,178,323*s,476*s,-98); turn(im,R,A,c,177,230,323*s,476*s,-147); cv2.imwrite(O+'d_band.png',im)
    im=rd('d_black'); R,A,c=polar(im); q=np.where((R>393)&(R<566),R+176,R); t=np.radians(A); m=cv2.remap(im,(c+q*np.cos(t)).astype('f4'),(c+q*np.sin(t)).astype('f4'),cv2.INTER_CUBIC); im[...,:3]=m[...,:3]; cv2.imwrite(O+'d_black.png',im)
    im=rd('d_face'); R,A,c=polar(im); r=im.shape[0]/2-12; [turn(im,R,A,c,a-7,a+7,r*.80,r+2,16) for a in(-90,90)]; cv2.imwrite(O+'d_face.png',im)
    im=rd('d_hours'); R,A,c=polar(im); s=im.shape[0]/950; g=cv2.cvtColor(im[...,:3],cv2.COLOR_BGR2GRAY).astype(int); X=(np.mgrid[0:im.shape[0],0:im.shape[0]][1]/s+950); Y=np.mgrid[0:im.shape[0],0:im.shape[0]][0]/s; loc=cv2.medianBlur(im[...,1],61).astype(int); ink=(loc-im[...,1].astype(int)>22)
    band=(R>446*s)&(R<474*s)&(((A%360)>158)&((A%360)<240)); bx=lambda x0,y0,x1,y1:(X>x0)&(X<x1)&(Y>y0)&(Y<y1); z=band|bx(1208,90,1232,124)|bx(1324,82,1348,122)|bx(1430,104,1444,140)|bx(1064,706,1156,718.5)|bx(1064,712,1156,732)&(Y>718)|bx(1555,70,1574,90)
    clean(im,cv2.dilate((ink&z).astype(np.uint8),np.ones((9,9),np.uint8))); cv2.imwrite(O+'d_hours.png',im)
    im=rd('d_floor'); R,A,c=polar(im); s=im.shape[0]/950; turn(im,R,A,c,-103,-77,368*s,476*s,4*360/28,.2); cv2.imwrite(O+'d_floor.png',im)
    im=rd('d_stars'); R,A,c=polar(im); s=im.shape[0]/950; b=im[...,:3].astype(int); lum=b.mean(2); loc=cv2.blur(cv2.morphologyEx(lum.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((25,25),np.uint8)),(41,41)); ink=((loc-lum>38)&(loc>188)).astype(np.uint8); n,l,st,_=cv2.connectedComponentsWithStats(ink,connectivity=8); ok=(st[:,4]>4)&(st[:,2]<48)&(st[:,3]<48); ok[0]=False; m=cv2.dilate(ok[l].astype(np.uint8),np.ones((7,7),np.uint8)); clean(im,m,4)
    w=cv2.imread(O+'d_wheel.png',-1); k=int(81*s)*2; w=cv2.resize(w,(k,k),interpolation=cv2.INTER_AREA); cx,cy=int(473*s),int(64*s); y0=cy-k//2; x0=cx-k//2; v=max(0,-y0); w=w[v:]; y0=max(0,y0); a=w[...,3:].astype(float)/255; T=im[y0:y0+w.shape[0],x0:x0+k,:3]; T[:]=(w[...,:3]*a+T*(1-a)).astype(np.uint8); cv2.imwrite(O+'d_stars.png',im)
    for n,r0,r1 in(('p_red',298,347),('p_gear',104,229)):                 # month names on the small wheels: painted out, the coloured cells stay
        im=rd(n); R,A,c=polar(im); s=im.shape[0]/900; lum=im[...,:3].astype(int).mean(2); k=int(17*s)|1; loc=cv2.morphologyEx(lum.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((k,k),np.uint8)).astype(int); m=((loc-lum>26)&(R>r0*s)&(R<r1*s)).astype(np.uint8); clean(im,cv2.dilate(m,np.ones((3,3),np.uint8)),3); cv2.imwrite(O+n+'.png',im)
    if len(sys.argv)>1:
        L=[]
        for n in('d_black','d_band','d_hours','d_stars','d_floor','d_wheel','p_gear','p_red','p_sun','p_moon','p_half','d_face'): q=cv2.imread(O+n+'.png',-1); q=cv2.resize(q,(900,900),interpolation=cv2.INTER_AREA).astype(float); a=q[...,3:]/255; L.append((q[...,:3]*a+90*(1-a)).astype(np.uint8))
        for i in range(4): cv2.imwrite(sys.argv[1]%i,np.hstack(L[3*i:3*i+3]))
