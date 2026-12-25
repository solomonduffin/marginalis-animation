"""Step 9, after bake8 (round 2 of repairs): the ring of straw between and behind the men is laid again. The painter's strokes run out from the middle, so the ring is unrolled (along the ring x across it), the places that a man or a tool covered are filled with strokes from the clean parts beside them, and it is rolled up again: strokes stay radial, no straight sides, no square patch. The floor inside gets one even ground with the painter's grain.
Reads work/mid8.png, work/back8.png (copies of what bake8 made).   python scenes/s23/bake9.py [fresh] [look.jpg]"""
import cv2,numpy as np,os,sys,shutil
from scipy.interpolate import LinearNDInterpolator
sys.path.insert(0,'scenes/s23'); A_=sys.argv[1:]; sys.argv=sys.argv[:1]; from men import P,H,Wd,raw
PL='assets/plates/s23/'; W=PL+'work/'
for n in('mid','back'):
    if not os.path.exists(W+n+'8.png') or 'fresh' in A_: shutil.copy(PL+n+'.png',W+n+'8.png')
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s); RAW=cv2.imread(W+'canvas.png').astype(np.float32); Mi=cv2.imread(W+'mid8.png',-1).astype(np.float32); Ba=cv2.imread(W+'back8.png').astype(np.float32); R=np.random.RandomState(4); Y,X=np.mgrid[0:H,0:Wd].astype(np.float32)
# inner point, outer point, all round: the direction of his strokes (from the right, over the back, to the left, along the front)
PR=[(1656,1540,1888,1550),(1645,1480,1860,1470),(1610,1450,1780,1400),(1560,1434,1670,1346),(1480,1427,1540,1314),(1400,1426,1430,1309),(1300,1428,1310,1309),(1240,1431,1235,1312),(1150,1437,1120,1322),(1080,1447,1000,1345),(1025,1468,880,1393),(993,1500,795,1455),(985,1530,760,1535),(1000,1562,772,1620),(1040,1588,830,1705),(1100,1605,940,1766),(1180,1613,1090,1790),(1300,1616,1280,1796),(1420,1617,1450,1794),(1530,1611,1640,1772),(1600,1597,1770,1720),(1640,1570,1855,1650)]
def closed(Q,n=40):
    Q=np.array(Q,float); m=len(Q); o=[]
    for i in range(m):
        a,b,c,d=Q[i-1],Q[i],Q[(i+1)%m],Q[(i+2)%m]
        for k in range(n): u=k/n; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(o)
L=closed(PR); mid=(L[:,:2]+L[:,2:])/2; seg=np.hypot(*(np.roll(mid,-1,0)-mid).T); S=np.r_[0,np.cumsum(seg)]; N=int(S[-1]); Lc=np.vstack([L,L[:1]]); LN=np.stack([np.interp(np.arange(N)*S[-1]/N,S,Lc[:,k]) for k in range(4)],-1)
RH=np.linspace(-.42,1.16,240); at=lambda k:int(np.interp(k*40,np.arange(len(S)),S)*N/S[-1])          # at(3.5) = place along the ring half way between pair 3 and 4
gx=LN[:,0][None]*(1-RH[:,None])+LN[:,2][None]*RH[:,None]; gy=LN[:,1][None]*(1-RH[:,None])+LN[:,3][None]*RH[:,None]
un=lambda im:cv2.remap(im,gx.astype(np.float32),gy.astype(np.float32),cv2.INTER_CUBIC)
T=un(RAW); fig=np.zeros((H,Wd),np.float32)
for n in('red','rflail','blue','bflail'): fig=np.maximum(fig,raw(n)[...,3])
fig=np.maximum(fig,np.maximum(P([(1230,1590),(1330,1590),(1425,1650),(1425,1735),(1300,1740),(1225,1690)],0),P([(1500,1585),(1600,1585),(1700,1590),(1710,1650),(1640,1680),(1510,1670)],0))); fig=np.maximum(fig,(Y>1762)); fig=np.maximum(fig,P([(1255,1360),(1330,1580),(1345,1580),(1290,1430)],0))
bad=un(cv2.dilate(fig,np.ones((15,15))))>.3
if __name__=='__main__':
    v=T.copy(); v[bad]=v[bad]*.5+[0,0,128]; v=v.clip(0,255).astype(np.uint8).copy()
    for k in range(22): cv2.putText(v,str(k),(at(k),20),0,.6,(255,255,0),2)
    n=N//3+1; cv2.imwrite('out/tmp_s23/unroll.png',np.vstack([np.pad(v[:,i*n:(i+1)*n],((0,6),(0,n-v[:,i*n:(i+1)*n].shape[1]),(0,0))) for i in range(3)])); print(N,[at(k) for k in range(22)])
    # ---- fill the unrolled ring
    n_=RH.size; col=np.arange(N); w=(~bad).astype(np.float32); Z=np.tile(T,(1,3,1)); wz=np.tile(w,(1,3)); lo=lambda a:cv2.GaussianBlur(a,(0,0),sigmaX=55,sigmaY=26,borderType=cv2.BORDER_REPLICATE)
    LO=(lo(Z*wz[...,None])/np.maximum(lo(wz),1e-3)[...,None])[:,N:2*N]; HI=T-LO; bs=G(bad.astype(np.float32),14.)[...,None]*.85; LO=LO*(1-bs)+(LO[:,:225].mean(1,keepdims=True)*.99)*bs; O=np.zeros_like(T); ow=np.zeros((n_,N),np.float32); wsoft=np.clip(1-G(cv2.dilate(bad.astype(np.float32),np.ones((9,9))),2.)*1.6,0,1)
    def lay(a,b,src,f=10):
        """columns a..b of the ring get the strokes of the columns src(s); soft over f columns at both ends"""
        s=np.arange(a-f,b+f); k=np.clip(np.minimum(s-(a-f),(b+f)-s)/(2.*f),0,1); j=np.mod(src(s).astype(int),N); u=np.mod(s,N); k=k[None]*wsoft[:,j]; O[:,u]+=HI[:,j]*k[...,None]; ow[:,u]+=k
    lay(232,505,lambda s:476-s); lay(505,522,lambda s:s-505+1625); lay(522,592,lambda s:s-522+140); lay(592,672,lambda s:1690-(s-592)); lay(672,745,lambda s:s-672+1206); lay(745,960,lambda s:s-745+25); lay(960,1105,lambda s:s-960+60); lay(1105,1195,lambda s:2390-s); lay(1195,1282,lambda s:s); lay(1282,1375,lambda s:2564-s)
    lay(1375,1510,lambda s:s-1375+2070); lay(1510,1602,lambda s:3204-s); lay(1602,1690,lambda s:s); lay(1690,1775,lambda s:3380-s); lay(1775,2035,lambda s:4070-s); lay(2035,2331,lambda s:s)
    tri=np.abs(np.mod(col+140,2*270)-270)-55; tri=np.mod(tri,N); fb=HI[:,tri]*wsoft[:,tri][...,None]          # what is still open: the clean right side, to and fro
    O=O/np.maximum(ow,1.)[...,None]+fb*(1-np.clip(ow,0,1))[...,None]+LO
    m=cv2.GaussianBlur(cv2.dilate(bad.astype(np.float32),np.ones((5,5))),(0,0),3.); m[:,225:592]=np.maximum(m[:,225:592],np.clip((np.arange(225,592)-225)/18.,0,1)[None]); m[:,592:940]=1; O=T*(1-m[...,None])+O*m[...,None]
    cv2.imwrite('out/tmp_s23/unroll2.png',np.vstack([np.pad(O[:,i*n:(i+1)*n].clip(0,255).astype(np.uint8),((0,6),(0,n-O[:,i*n:(i+1)*n].shape[1]),(0,0))) for i in range(3)]))
    # ---- roll it up again
    jr=np.arange(0,n_,8); cs=np.arange(0,N,6); jj,cc=np.meshgrid(jr,cs,indexing='ij'); an=2*np.pi*cc/N; box=(slice(1240,1840),slice(690,1960)); pt=np.stack([gx[jj,cc].ravel(),gy[jj,cc].ravel()],-1); f=LinearNDInterpolator(pt,np.stack([jj.ravel(),np.cos(an).ravel(),np.sin(an).ravel()],-1)); r=f(np.stack([X[box].ravel(),Y[box].ravel()],-1)).reshape(X[box].shape+(3,)); ok=~np.isnan(r[...,0]); r=np.nan_to_num(r); mj=r[...,0].astype(np.float32); mc=(np.mod(np.arctan2(r[...,2],r[...,1]),2*np.pi)*N/(2*np.pi)).astype(np.float32); O3=np.hstack([O,O[:,:40]]); ring=cv2.remap(O3.astype(np.float32),mc,mj,cv2.INTER_CUBIC); rho=np.interp(mj,np.arange(n_),RH)
    # ---- the floor inside: even ground, his grain
    fig2=cv2.dilate(fig,np.ones((13,13)))[box]; g=RAW[box].copy(); inn=np.zeros((H,Wd),np.uint8); cv2.fillPoly(inn,[np.round(LN[:,:2]).astype(np.int32)],1); inn=inn[box].astype(np.float32); val=inn*(1-np.clip(fig2,0,1))*(cv2.erode(inn,np.ones((25,25)))); lg=lambda a:cv2.GaussianBlur(a,(0,0),70); low=lg(g*val[...,None])/np.maximum(lg(val),1e-4)[...,None]
    hp=RAW-G(RAW,8); pz=[hp[1460:1580,1300:1385],hp[1470:1570,1075:1112],hp[1290:1400,720:850]]; ac=np.zeros_like(g); aw=np.zeros(g.shape[:2],np.float32)
    for y in range(0,g.shape[0]-60,26):
        for x in range(0,g.shape[1]-60,26):
            q=pz[(0,0,2)[R.randint(3)]]; a,b=R.randint(0,q.shape[0]-52),R.randint(0,q.shape[1]-52); q=q[a:a+52,b:b+52]; q=q[:,::-1] if R.rand()<.5 else q; q=q[::-1] if R.rand()<.5 else q; k=np.outer(*(np.sin(np.pi*(np.arange(52)+.5)/52),)*2); ac[y:y+52,x:x+52]+=q*k[...,None]; aw[y:y+52,x:x+52]+=k**2
    floor=low+ac/np.sqrt(np.maximum(aw,1e-3))[...,None]
    # ---- put together: ring over floor over plate
    c=Mi[box][...,:3].copy(); fm=G(cv2.dilate(inn,np.ones((3,3))),2.)[...,None]; keep=G((val>0).astype(np.float32),3.)[...,None]*0; c=c*(1-fm)+floor*fm
    rm=np.where(ok,np.clip((rho+.30)/.16,0,1)*np.clip((1.12-rho)/.05,0,1),0.); gone=np.clip(cv2.remap(np.hstack([m,m[:,:40]]).astype(np.float32),mc,mj,cv2.INTER_LINEAR),0,1); inside=np.clip((.10-rho)/.05,0,1)*ok; a=(rm*np.maximum(gone,inside)).astype(np.float32); a=np.where(np.hypot((X[box]-1840)/60,(Y[box]-1500)/90)<0,0,a)[...,None]; c=c*(1-a)+ring*a
    Mi[box][...,:3]=c
    # ---- outside the ring: the old shadow of the pig (it stands further right now), the seam under the old frame
    def ground(poly_,soft,sg=60):
        z=P(poly_,0); x0,x1,y0,y1=[int(v) for v in(np.where(z.any(0))[0][0]-40,np.where(z.any(0))[0][-1]+40,np.where(z.any(1))[0][0]-40,np.where(z.any(1))[0][-1]+40)]; b_=(slice(y0,y1),slice(x0,x1)); zz=z[b_]; v=1-cv2.dilate(zz,np.ones((5,5))); q=Mi[b_][...,:3]; l=cv2.GaussianBlur(q*v[...,None],(0,0),sg)/np.maximum(cv2.GaussianBlur(v,(0,0),sg),1e-4)[...,None]; ac=np.zeros_like(q); aw=np.zeros(q.shape[:2],np.float32)
        for y in range(0,q.shape[0],26):
            for x in range(0,q.shape[1],26):
                t=pz[2]; a_,b2=R.randint(0,t.shape[0]-52),R.randint(0,t.shape[1]-52); t=t[a_:a_+52,b2:b2+52]; k=np.outer(*(np.sin(np.pi*(np.arange(52)+.5)/52),)*2); h2,w2=min(52,q.shape[0]-y),min(52,q.shape[1]-x); ac[y:y+h2,x:x+w2]+=(t*k[...,None])[:h2,:w2]; aw[y:y+h2,x:x+w2]+=(k**2)[:h2,:w2]
        k=G(zz,soft)[...,None]; Mi[b_][...,:3]=q*(1-k)+(l+ac/np.sqrt(np.maximum(aw,1e-3))[...,None])*k
    ground([(1955,1500),(2000,1478),(2085,1490),(2095,1560),(2010,1585),(1950,1560)],7.)
    rr=np.zeros((H,Wd),np.float32); rr[box]=np.where(ok&(rho<1.1),1,0); my=np.where(Y>1750,Y-47,Y).astype(np.float32); mr=cv2.remap(Mi[...,:3],X,my,cv2.INTER_NEAREST); k=(np.clip((Y-1752)/7.,0,1)*np.clip((1790-Y)/8.,0,1)*(1-G(rr,2.)))[...,None]; Mi[...,:3]=Mi[...,:3]*(1-k)+mr*k
    # ---- the tree: the branch that hung on nothing, the scrawl of a nest and a ring in the sky are taken out (the sky is that of bake7), three twigs go on
    B7=cv2.imread(W+'back7.png').astype(np.float32); t_=lambda q:[(x/1.6+960,y/1.6+150) for x,y in q]; k=np.maximum(P(t_([(80,270),(222,262),(262,330),(312,345),(312,388),(250,425),(196,455),(180,505),(202,560),(202,628),(80,628)]),2.),P(t_([(492,204),(612,204),(616,262),(492,264)]),2.))[...,None]; h7=min(len(Ba),len(B7)); Ba[:h7]=Ba[:h7]*(1-k[:h7])+B7[:h7]*k[:h7]
    z=np.zeros((H,Wd),np.float32)
    for q,wd in(([(541,270),(549,235),(556,196)],2),([(566,268),(588,236),(600,198)],1),([(478,290),(492,240),(500,198)],2),([(549,235),(530,212),(520,196)],1)):
        q=np.array(t_(q)); cv2.polylines(z,[np.round(q*16).astype(np.int32)],False,.8 if wd>1 else .55,wd,cv2.LINE_AA,4)
    z=G(z,.6)[...,None]; Ba=Ba*(1-z[:len(Ba)])+np.array([104,94,90],np.float32)*z[:len(Ba)]
    s0=Ba[525:590,1420:1485].copy(); k=np.clip((30-np.hypot(X-1363,Y-556))/7.,0,1)[523:588,1331:1396][...,None]; q=Ba[523:588,1331:1396]; Ba[523:588,1331:1396]=q*(1-k)+(G(q,14.)+s0-G(s0,14.))*k; cv2.imwrite(PL+'back.png',np.clip(Ba,0,255).astype(np.uint8))
    # the gold strokes that catch the light: taken again from the new ring (formula of bake6)
    go=cv2.imread(PL+'gold.png',-1); e=Mi[box][...,:3]; g_=np.clip((np.minimum(e[...,2],e[...,1]*1.06)-e[...,0]-44)/50,0,1)*np.clip((e[...,2]-118)/50,0,1); el=(ok&(rho>.02)&(rho<1.05)).astype(np.float32); old=go[box][...,3]; go[box][...,3]=np.clip(old*(1-(ok&(rho>-.4)&(rho<1.1)))+G(g_*el,.7)*255,0,255).astype(np.uint8); cv2.imwrite(PL+'gold.png',go)
    cv2.imwrite(PL+'mid.png',np.clip(Mi,0,255).astype(np.uint8)); cv2.imwrite('out/tmp_s23/mid9.jpg',Mi[1150:1880,780:2080,:3].clip(0,255).astype(np.uint8)); cv2.imwrite('out/tmp_s23/tree.png',cv2.resize(Ba[150:760,960:1520].clip(0,255).astype(np.uint8),None,fx=1.6,fy=1.6))
