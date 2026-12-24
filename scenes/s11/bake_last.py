"""Pieces of the last round (24 December, 04:40), all made from pictures already in the film:
tower_plain.png  the tower of s09 with the numbers and letters on its floor painted out (colours, rings and rays stay)
wall_front.png   the town wall alone, cut from middle.png, so that people can stand behind it
port_w1..2.png   the portrait of s06, weathered by sun and rain"""
import cv2,numpy as np,os,sys
cv2.setNumThreads(4); R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); os.chdir(R); O='assets/cut/s11/'
def tower():
    im=cv2.imread('assets/cut/s09/tower.png',-1); rgb=im[...,:3].copy(); H,W=im.shape[:2]; cx,cy,rx,ry=567,272,508,146
    n_a,n_r=4096,512; r0,r1=.2,1.02; a=np.linspace(0,2*np.pi,n_a,endpoint=False); A,Q=np.meshgrid(a,np.linspace(r0,r1,n_r))
    P=cv2.remap(rgb,(cx+rx*Q*np.cos(A)).astype(np.float32),(cy+ry*Q*np.sin(A)).astype(np.float32),cv2.INTER_CUBIC); P=np.concatenate([P[:,-300:],P,P[:,:300]],1)
    g=cv2.cvtColor(P,cv2.COLOR_BGR2GRAY); loc=cv2.medianBlur(g,61); th=np.full((n_r,1),16); th[396:]=8; d=((loc.astype(int)-g)>th).astype(np.uint8); d[loc<96]=0; K=lambda w,h:np.ones((h,w),np.uint8)
    hor=cv2.morphologyEx(cv2.morphologyEx(d,cv2.MORPH_CLOSE,K(9,1)),cv2.MORPH_OPEN,K(100,1)); dv=cv2.morphologyEx(d,cv2.MORPH_CLOSE,K(5,7)); ver=cv2.morphologyEx(dv,cv2.MORPH_OPEN,K(1,44)); v2=cv2.morphologyEx(dv[372:486],cv2.MORPH_OPEN,K(1,78)); ver[372:]=0; ver[372:486]|=v2; ver=cv2.dilate(ver,K(3,9))
    line=cv2.dilate(hor,K(1,3))|cv2.dilate(ver,K(5,1)); m=d&(1-line); m[:112]=0; m[330:400]&=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,K(3,2)); m=cv2.dilate(m,K(13,9)); m[396:]=cv2.dilate(m[396:],K(9,5)); m&=(1-line); m[loc<96]=0
    m2=m.copy(); m2[(loc<96)|(np.arange(n_r)[:,None]>488)]=1; F=cv2.inpaint(P,m2,7,cv2.INPAINT_TELEA); F=F+np.random.RandomState(3).normal(0,3.,F.shape[:2]+(1,)); F=np.clip(F,0,255).astype(np.uint8); m=m[:,300:-300]; F=F[:,300:-300]
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); u=(xx-cx)/rx; v=(yy-cy)/ry; r=np.hypot(u,v); an=np.arctan2(v,u)%(2*np.pi); mx=(an/(2*np.pi)*n_a).astype(np.float32); my=((r-r0)/(r1-r0)*(n_r-1)).astype(np.float32)
    f=cv2.remap(F,mx,my,cv2.INTER_AREA,borderMode=cv2.BORDER_WRAP); w=cv2.remap(m.astype(np.float32),mx,my,cv2.INTER_LINEAR,borderMode=cv2.BORDER_CONSTANT)
    ok=(r<.992)&(r>.3)&~((xx>434)&(xx<762)&(yy>376))&~((xx<216)&(yy>278+(xx-60)*.60))&~((xx>940)&(yy>385-(xx-945)*.62)); w=cv2.GaussianBlur(np.where(ok,np.clip(w*1.6,0,1),0).astype(np.float32),(0,0),.7)[...,None]
    im[...,:3]=(rgb*(1-w)+f*w).astype(np.uint8); q=im[...,:3].copy(); b=np.zeros((H,W),np.uint8)      # the last few, by hand
    for x0,y0,x1,y1 in((362,466,412,498),(538,484,608,516),(1112,470,1188,512),(1278,463,1342,492),(232,424,292,452),(160,326,216,352),(618,110,647,130),(728,98,757,115),(848,98,877,118),(353,184,377,200),(280,152,327,177),(1232,438,1292,472),(1418,433,1472,458),(168,393,194,412),(1296,112,1334,142),(958,350,1002,369),(640,378,672,394)):
        k=1050/1700; X0,Y0,X1,Y1=[int(v) for v in(40+x0*k,100+y0*k,40+x1*k,100+y1*k)]; g_=cv2.cvtColor(q[Y0:Y1,X0:X1],cv2.COLOR_BGR2GRAY).astype(int); b[Y0:Y1,X0:X1]=(g_<np.percentile(g_,72)-9)
    b=cv2.dilate(b,np.ones((3,3),np.uint8)); im[...,:3]=cv2.inpaint(q,b,4,cv2.INPAINT_TELEA); cv2.imwrite(O+'tower_plain.png',im); return m
def wall():
    m=cv2.imread('assets/plates/s11/middle.png',-1); H,W=m.shape[:2]; x=np.arange(W); y0=np.where(x<836,np.interp(x,[137,836],[541,558]),np.interp(x,[836,1288],[537,530])); yy=np.arange(H)[:,None]; m[...,3]=(m[...,3]*np.clip(yy-y0[None]+.5,0,1)).astype(np.uint8); cv2.imwrite(O+'wall_front.png',m)
def ports():
    p=cv2.imread('assets/cut/s06/port0.png',-1); H,W=p.shape[:2]; r=np.random.RandomState(5); yy,xx=np.mgrid[0:H,0:W].astype(np.float32)
    def noise(s,k): q=r.rand(H//s+2,W//s+2).astype(np.float32); return cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC)*k
    for i,(fade,corner) in enumerate(((.42,0),(.60,1))):
        q=p.astype(np.float32); c=q[...,:3]; gray=c.mean(-1,keepdims=True); c=c*(1-fade*.55)+gray*fade*.55; c=c*(1-fade*.35)+np.array([150,178,196],np.float32)*fade*.35
        n=noise(60,.6)+noise(17,.3)+noise(5,.1); st=np.clip((n-.55)*5,0,1)[...,None]*(.25+.25*i); c=c*(1-st)+np.array([96,124,150],np.float32)*st       # rain stains
        run=np.clip((cv2.resize(r.rand(1,W//7+1).astype(np.float32),(W,H))-.62)*4,0,1)*np.clip(yy/H*1.5-.2,0,1); c*=1-.22*run[...,None]
        al=q[...,3]
        if corner: e=(W-xx)*.9+yy*1.0+noise(23,60)+noise(7,18); al=al*(e>190); rim=(e<204)&(al>0); c[rim]=np.array([170,205,222],np.float32)      # a corner torn off, the bare paper shows at the tear
        q[...,:3]=np.clip(c,0,255); q[...,3]=al; cv2.imwrite(O+f'port_w{i+1}.png',q.astype(np.uint8))
if __name__=='__main__': m=tower(); wall(); ports(); print('ok')
