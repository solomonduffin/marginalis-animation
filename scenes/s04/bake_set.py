from bakelib import *
a=lum(rd(P+'vault.png')); H,W=a.shape
# --- clone stamps over the AI patches, from the print's own hatching: (dst x0,y0,x1,y1, src dx,dy)
def clone(x0,y0,x1,y1,dx,dy,f=26):
    global a
    w,h=x1-x0,y1-y0; m=np.zeros((h,w),np.float32); m[f:-f,f:-f]=1; m=blur(m,f*.45); n=noise(h,w,30,x0)*.5+.5; m=np.clip(m*1.5*n,0,1); s=a[y0+dy:y1+dy,x0+dx:x1+dx]; a[y0:y1,x0:x1]=a[y0:y1,x0:x1]*(1-m)+s*m
clone(520,1650,770,1810,190,0); clone(520,1530,770,1680,-0,-95); clone(930,1600,1150,1740,-140,40); clone(920,1700,1160,1950,-60,-0) if 0 else None
clone(930,1710,1160,1950,215,40); clone(1520,1650,1690,1880,-330,20); clone(1970,1670,2440,1885,-560,20); clone(2110,1570,2220,1715,70,0)
lo=float(np.percentile(a[400:1900,300:2700],2)); hi=float(np.percentile(a[400:1900,300:2700],99.6)); a=np.clip((a-lo)/(hi-lo),0,1)
X0,Y0,X1,Y1=184,186,2794,1988
b=a[Y0:Y1,X0:X1]; pad=230; b=cv2.copyMakeBorder(b,0,190,pad,pad,cv2.BORDER_REFLECT_101)   # canvas: origin at full px (X0-pad, Y0)
OX,OY=X0-pad,Y0; h,w=b.shape; print('canvas',w,h,'origin',OX,OY)
yy,xx=np.mgrid[0:h,0:w].astype(np.float32); XX,YY=xx+OX,yy+OY      # full print px
wx,wy=(XX-1490)*.66,(YY-1085)*.66-60                               # world units
def glow(cx,cy,rx,ry,p=2.): return np.exp(-(((wx-cx)/rx)**2+((wy-cy)/ry)**2)**(p/2))
# planes: opening of the great arch, in full print px
op=[(440,1830),(438,1190),(425,1000),(420,860),(440,700),(465,560),(500,430),(560,310),(640,185),(1050,150),(1160,250),(1290,380),(1420,500),(1520,610),(1590,740),(1640,900),(1668,1060),(1672,1165),(1610,1165),(1612,1195),(1662,1235),(1660,1500),(1662,1840),(1500,1900),(700,1900)]
rng=np.random.RandomState(4)
def rough(pts,amp,step=14):
    o=[]
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]+pts[:1]):
        n=max(1,int(math.hypot(x1-x0,y1-y0)/step))
        for i in range(n): u=i/n; o.append((x0+(x1-x0)*u+rng.normal(0,amp),y0+(y1-y0)*u+rng.normal(0,amp)))
    return o
opr=[(x-OX,y-OY) for x,y in rough(op,2.2)]; M=polymask(h,w,opr,1.3)
tex=blur(b,1.1)
# inner wall: calm the hatching a little where the painted ones stand
band=ss(-190,-120,wy)*(1-ss(190,240,wy))*ss(-690,-600,wx)*(1-ss(40,140,wx)); mean=blur(b,46); inner=b*(1-.42*band)+(.40+.55*mean)*.42*band
inner=np.clip(inner+.10*band,0,1)
# what is left of a limewashed plaster panel: the old paintings stand on it
pl=[(-540,-120),(-520,-200),(-440,-226),(-330,-214),(-220,-226),(-120,-206),(-70,-150),(-52,-40),(-70,60),(-110,112),(-170,96),(-215,104),(-262,122),(-330,150),(-402,140),(-430,84),(-480,66),(-515,40),(-548,-20)]
pq=[((x/.66+1490-OX),((y+60)/.66+1085-OY)) for x,y in pl]; pm=blur(polymask(h,w,pq,1.),16)+(noise(h,w,70,12,5)-.5)*.95; chips=ss(.40,.30,noise(h,w,34,77,4)); pm=ss(.44,.54,pm)*(1-.85*chips); edge_=np.clip(pm-blur(np.roll(np.roll(pm,3,0),4,1),1.5),-1,1)
plaster=np.clip(.70+.34*(b-mean)+.10*(noise(h,w,150,15,4)-.5),0,1); inner=inner*(1-pm)+plaster*pm; inner=np.clip(inner+.22*np.clip(edge_,0,1)-.55*np.clip(-edge_,0,1),0,1)
d=cv2.distanceTransform((M>.5).astype(np.uint8),cv2.DIST_L2,5); ao=ss(-10,150,d)
hole=[(860,690),(985,640),(1000,560),(1090,535),(1280,545),(1420,585),(1490,680),(1520,760),(1300,790),(1140,810),(1110,790)]; hm=polymask(h,w,[(x-OX,y-OY) for x,y in hole],7)
Lc=.13+.60*glow(-300,-20,330,250)+.55*glow(-230,-300,260,130)+.30*glow(-560,120,170,220); Lc*=(.45+.55*ao)
lc=np.clip(inner*Lc*1.35+hm*(.16+.42*inner),0,1.); g=ramp(np.clip(lc,0,1)**.92,COLD); g=g*(1+.25*hm[...,None]*np.array([.7,1.,1.1]))
n=noise(h,w,260,3,4); g*=np.dstack([.86+.34*n,.94+.12*n,1.10-.2*n])
wr(P+'inner_c.png',g); wr(P+'inner_a.png',np.clip(inner*(.35+.65*ao)*(1-.7*hm),0,1)**1.05)
# right plane
right=(1-M)*ss(-190,-150,wx+ (wy+650)*.0); rL=.10+.55*glow(520,-60,300,230)+.34*glow(300,-380,260,220)+.18*glow(430,300,190,120)
arch=polymask(h,w,[(x-OX,y-OY) for x,y in [(1960,1660),(1965,1600),(2010,1500),(2080,1430),(2170,1400),(2270,1410),(2330,1470),(2400,1560),(2440,1700),(2000,1720)]],6)
rl=np.clip(b*rL*1.25+arch*b*.32,0,1); gr=ramp(rl**.95,COLD); gr*=np.dstack([.80+.4*n,.94+.14*n,1.06-.16*n]); base=1-ss(432,446,wy+7*(noise(h,w,40,8,3)-.5)*2)
wr(P+'right_c.png',gr,right*base); wr(P+'right_a.png',b**1.05*(1-.5*arch),right*base)
# left pier (near)
left=(1-M)*(1-ss(-300,-240,wx)); lL=.10+.42*glow(-700,150,120,300)+.12*glow(-520,-520,200,200); ll=np.clip(b*lL*1.3,0,1); gl=ramp(ll**.95,COLD); gl*=np.dstack([.80+.4*n,.94+.14*n,1.06-.16*n]); baseL=1-ss(505,522,wy+8*(noise(h,w,46,9,3)-.5)*2)
wr(P+'left_c.png',gl,left*baseL); wr(P+'left_a.png',b,left*baseL)
# ground: rows from world y 340 down to 640; right half mirrored from the left, caption gone
gy0=int((340+60)/.66+1085-OY); G=b[gy0:,:].copy(); mx=1650-OX; ww=w-mx; src=G[:,:mx][:,::-1]; src=np.concatenate([src,src[:,::-1]],1)[:,:ww]; u=ss(-70,70,np.arange(w)-mx)[None]; R2=G.copy(); R2[:,mx:]=src; k=np.clip((np.arange(w)-mx+60)/120,0,1)[None]; m2=np.zeros_like(G); m2[:,mx:]=1; G=G*(1-m2)+R2*m2
# below the printed border: rubble again (mirror upwards was done by padding, border line removed)
yb=int(1978-OY-gy0); hh=G.shape[0]; G[yb-6:]=np.flipud(G[yb-6-(hh-yb+6):yb-6])[:hh-yb+6]
gw=wx[gy0:]; gwy=wy[gy0:]; gg=lambda cx,cy,rx,ry:np.exp(-((gw-cx)/rx)**2-((gwy-cy)/ry)**2)
gL=.09+.70*gg(-330,440,330,70)+.42*gg(120,400,360,60)+.12*gg(500,420,300,60); G=np.clip(G,0,1); gc=ramp(np.clip(G*gL*1.15,0,1)**.95,COLD); nn=noise(*G.shape,200,5,4); gc*=np.dstack([.80+.4*nn,.94+.14*nn,1.06-.16*nn]); ag=ss(0,16,gwy-342+10*(noise(*G.shape,50,2,3)-.5))
wr(P+'ground_c.png',gc,ag); wr(P+'ground_a.png',G,ag); print('ground rows world',gwy[0,0],gwy[-1,0])
