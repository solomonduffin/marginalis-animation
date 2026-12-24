from bakelib import *
im=cv2.imread(C+'_hand.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255; A=im[...,3]; rgb=im[...,2::-1]; h,w=A.shape; L=lum(rgb); OXY=np.array([279,164]); K=1.2245
Lf=L*(A>.5)+(A<=.5)*float(L[A>.9].mean())
yy,xx=np.mgrid[0:h,0:w].astype(np.float32)
# fingers as swept tubes: ((x,y,r)...) in the 1568-wide view of the scan. gives normals and the way the burin runs
T=dict(palm=[(1190,1230,100),(1170,1500,190),(1000,1850,360),(900,2100,360)],index=[(888,240,108),(941,500,126),(985,740,142),(1027,950,150),(1080,1250,160)],
 pinky=[(330,1470,102),(400,1600,118),(470,1760,112),(515,1880,92)],ring=[(540,1270,118),(570,1380,135),(640,1600,135),(735,1800,112),(760,1850,95)],
 middle=[(765,985,128),(765,1080,148),(815,1300,112),(880,1500,110),(915,1650,98)],thumb=[(1035,1070,95),(1025,1130,128),(1075,1310,165),(1080,1480,118)])
def spline(p,n=9):
    """one smooth bone instead of straight pieces, so the burin lines never break at a seam"""
    q=np.array([2*np.array(p[0])-np.array(p[1])]+[np.array(v,float) for v in p]+[2*np.array(p[-1])-np.array(p[-2])],float); o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1],q[i],q[i+1],q[i+2]
        for u in np.arange(n)/n: o.append(tuple(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3)))
    return o+[tuple(q[-2])]
Z=np.full((h,w),-1e3,np.float32); NX=np.zeros((h,w),np.float32); NY=NX.copy(); NZ=NX.copy()+1; PH=NX.copy(); PV=NX.copy(); ID=np.zeros((h,w),np.int32)
base=dict(palm=-160,index=-60,pinky=40,ring=60,middle=80,thumb=130)
for i,(n,p) in enumerate(T.items()):
    p=spline([((x*K-OXY[0]),(y*K-OXY[1]),r*K) for x,y,r in p]); best=np.full((h,w),1e9,np.float32); sacc=0; V=np.zeros((h,w),np.float32); S=V.copy(); RR=V.copy()+1; DX=V.copy(); DY=V.copy()
    for q0,((x0,y0,r0),(x1,y1,r1)) in enumerate(zip(p,p[1:])):
        dx,dy=x1-x0,y1-y0; l=math.hypot(dx,dy); u=((xx-x0)*dx+(yy-y0)*dy)/l**2; uc=np.clip(u,0,1); ue=np.clip(u,-9 if q0==0 else 0,9 if q0==len(p)-2 else 1); px,py=x0+dx*uc,y0+dy*uc; r=r0+(r1-r0)*uc; ex,ey=xx-px,yy-py; d=np.hypot(ex,ey)/r; m=d<best-1e-4; best[m]=d[m]; DX[m]=(ex/r)[m]; DY[m]=(ey/r)[m]; RR[m]=r[m]; S[m]=(sacc+ue*l)[m]; V[m]=((ex*-dy+ey*dx)/l/r)[m]; sacc+=l
    S,V,RR,DX,DY=blur(S,20),blur(V,12),blur(RR,20),blur(DX,6),blur(DY,6); best=blur(best,3)
    f=np.clip(1-best**2,0,None); z=base[n]+np.sqrt(f)*RR; m=(best<1.04)&(z>Z) if n!='palm' else np.ones((h,w),bool)
    q=np.sqrt(np.clip(1-np.clip(best,0,1)**2,.02,1)); Z[m]=z[m]; NX[m]=np.clip(DX,-1.1,1.1)[m]; NY[m]=np.clip(DY,-1.1,1.1)[m]; NZ[m]=q[m]; PH[m]=(S+.55*RR*np.sqrt(np.clip(1-V**2,0,1)))[m]; PV[m]=(V*RR)[m]; ID[m]=i
nl=np.sqrt(NX**2+NY**2+NZ**2); NX/=nl; NY/=nl; NZ/=nl
PH=PH*1.; NXs,NYs,NZs=blur(NX,7),blur(NY,7),blur(NZ,7)
# tone from the photograph: broad modelling + its own cracks and veins
broad=blur(Lf,14); fine=Lf-blur(Lf,22); lo,hi=np.percentile(broad[A>.9],[2,99]); tone=np.clip((broad-lo)/(hi-lo),0,1)
detail=np.clip(fine*5.5,-1,.6)
wob=(noise(h,w,120,3,3)-.5)*26+(noise(h,w,26,5,2)-.5)*5
def engrave(t,pitch=10.5):
    d=1-np.clip(t,0,1); i1=lines((PH+wob)/pitch,np.clip(d*1.02-.04,0,.93)); i2=lines((PH*.62+PV*.85+wob*1.2)/(pitch*1.08),np.clip((d-.44)*1.25,0,.8)); i3=lines((PH*.55-PV*.9+wob)/(pitch*1.05),np.clip((d-.70)*1.5,0,.75)); return 1-(1-i1)*(1-i2)*(1-i3)
nz=noise(h,w,300,9,4)
def light(lx,ly,lz,amb=.05,rng=900.):
    dx,dy,dz=lx-xx,ly-yy,lz-Z*.6; d=np.sqrt(dx*dx+dy*dy+dz*dz); return amb+np.clip((NXs*dx+NYs*dy+NZs*dz)/d,0,1)*(rng/(rng+d))**1.6*2.3
# cold: dim daylight from the hole, upper left, behind the shoulder of the vault
cold=np.clip(.27+.90*np.clip(-.42*NXs-.62*NYs+.52*NZs,0,1),0,1)*(.35+.65*tone); fall=ss(2500,300,yy); cold*=.52+.52*fall
tc=np.clip(cold+detail*.26,0,1); ink=engrave(tc**.8); wash=ramp(np.clip(tc*1.02,0,1),COLD); wash*=np.dstack([.84+.3*nz,.96+.08*nz,1.06-.12*nz]); moss=ss(.50,.80,noise(h,w,260,21,6)*.8+.28*noise(h,w,9,31,2)+.12*ss(1200,2400,yy))[...,None]; wash=wash*(1-.6*moss)+wash*np.array([.74,.98,.62],np.float32)*.6*moss
cc=wash*(1-.72*ink[...,None])*1.25; edge=blur((A>.5).astype(np.float32),5); cc*=(.35+.65*ss(.5,.95,edge))[...,None]
# gold: from the compass and the ring, left of the pointing finger. World ring centre (-135,-60); hand scale .28, scan origin (-271,-260)
gx,gy=(-135+271)/.28-OXY[0],(-60+260)/.28-OXY[1]
tg=np.clip(light(gx+120,gy,330)*(.45+.55*tone)+detail*.22,0,1.3); ig=engrave(np.clip(tg,0,1)**.8); ga=np.clip(tg,0,1)*(1-.74*ig); ga*=(.4+.6*ss(.5,.95,edge))
wr(P+'hand_c.png',cc,A); wr(P+'hand_a.png',ga,A)
# the front fingers alone: the compass is wedged behind them
F=blur(((ID==2)|(ID==3)|(ID==4)|(ID==5)).astype(np.float32),1.6)*A
wr(P+'handf_c.png',cc,F); wr(P+'handf_a.png',ga,F)
S=np.zeros((h,2*w+20,3),np.float32)+.25; S[:,:w]=S[:,:w]*(1-A[...,None])+cc*A[...,None]; S[:,w+20:]=S[:,w+20:]*(1-A[...,None])+(ga[...,None]*np.array([1.,.70,.30]))*A[...,None]
cv2.imwrite('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/hand.jpg',(np.clip(S,0,1)[...,::-1]*255).astype(np.uint8)); cv2.imwrite('C:/Users/Solomon/AppData/Local/Temp/claude/s/666295237854/scratchpad/hand_crop.jpg',(np.clip(S,0,1)[600:1500,200:1100,::-1]*255).astype(np.uint8))
