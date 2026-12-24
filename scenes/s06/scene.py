import os,sys; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__)),'scenes/s02','scenes/t_villagers']
from kit import *; from kit.puppet import mat
import numpy as np, skia, math, valley
from moves import *; from crowd import Crowd,TOWN as FOLK
from kit.motion import step   # moves.py must not shadow it
DUR=20.; B=.625; C='assets/cut/s06/'; K2='assets/cut/s02/'; P2='assets/plates/s02/'; P6='assets/plates/s06/'; K='assets/cut/cast/'
YH,H0,TS,TD=-150.,690.,236.,.262; VZ=700
sin=math.sin
def gp(X,k): Z=1+k*TD; return X/Z,YH+H0/Z,1/Z            # a place on the valley floor: stage x, y and size there
CUTM,CUT1,CUTP,CUT2=10.25,11.5,15.,15.625
VP=dict(sky2='sky',far3='far',castle='castle',patmos='patmos')
def goldline():      # same light as in scene 7
    x=np.arange(64)-31.5; a=np.clip(np.exp(-(x/2.6)**2)+.30*np.exp(-(x/11.)**2),0,1); o=np.zeros((8,64,4),np.uint8); o[...,:3]=(255,196,84); o[...,3]=(a*255).astype(np.uint8)[None]; return o
def setup(S):
    S.goldline=S.tex(goldline(),'s06gold')
    for n in ('ploughman','poet','builder1','builder2','painter'): setattr(S,n,Puppet(S,K+n+'_rig'))
    S.comp=Puppet(S,'assets/cut/fool/compass'); S.crowd=Crowd(S,FOLK,seed=5)
    S.V={v:S.tex(P6+'v_'+k+'.png') for k,v in VP.items()}; S.mar=Puppet(S,'assets/cut/fool/marotte_short'); S.fool=Puppet(S,'assets/cut/fool/motley'); S.G={n:S.tex(P6+n+'.png') for n in ('g0','g0a','g1a','g1','g2a','g2','g3a','g3','order')}
def ground(S,x,y,w,h=22,k=.40,z=0): S.points([[x,y],[x,y-1]],[[w,h],[w*.62,h*.55]],[(.07,.05,.05,k*.75),(.06,.04,.04,k)],z=z)
def gold(S,a,b,wa,wb,z=VZ,glow=1.5,**k):
    """a ruled gold line from a to b, wa and wb thick"""
    a,b=np.array(a,float),np.array(b,float); d=b-a; L=np.hypot(*d)
    if L<1: return
    n=np.array([-d[1],d[0]])/L; S.mesh(C+'gold.png',[[a-n*wa/2,b-n*wb/2],[a+n*wa/2,b+n*wb/2]],uv=[[[0,0],[min(1,L/900),0]],[[0,1],[min(1,L/900),1]]],z=z,tint=(glow*1.04,glow*.84,glow*.62),**k)
def hop(u,H=60):
    """u: seconds from the landing. Returns (travel 0..1, lift, squash)"""
    i=int(math.floor(u*8+1e-4))
    if i<-3: return 0.,0.,1.
    if i>=3: return 1.,0.,1.
    return {-3:(0.,0.,.80),-2:(.35,-.8*H,1.14),-1:(.8,-H,1.06),0:(1.,0.,.78),1:(1.,-.10*H,1.08),2:(1.,0.,.97)}[i]
# ---- the valley before ----
WT=[('tree_flora',K2+'tree_flora.png',-236,300,330,0,-5),('may_r',K2+'tree_may_r.png',330,176,250,0,3),('round',K2+'tree_round.png',478,214,170,0,-3),('rl',K2+'tree_round.png',-300,66,96,1,4),('b',P6+'v_clump_b.png',-420,130,210,0,0),
    ('pat',K2+'tree_patmos.png',150,-26,78,0,5),('r2',K2+'tree_round.png',640,40,92,0,-6),('m2',K2+'tree_may_r.png',900,96,170,1,-4),('r3',K2+'tree_round.png',-40,-66,44,0,3)]
PH='abcdefgh'; TPOP=[3.75+.3125*i for i in range(9)]; AVX=TS/2+26+56
def wild_tree(i): n,f,x,y,h,fl,r=WT[i]; return f,x,y,h,fl,r
def tree_after(X,k,seed): x,y,s=gp(X,k); return C+f'ph_{PH[int(rnd(seed,"tr")*8)]}.png',x,y,344*s,rnd(seed,'fl')<.5
WH=[('barn',K2+'barn_may.png',880,176,118,0,4),('moat',K2+'moathouse.png',560,52,150,0,-4),('cott',C+'cottage.png',300,40,84,0,-5),('cott2',C+'cottage.png',-330,24,74,1,5)]
HX=[2*TS,3*TS,5*TS,6*TS]; HK=[3.5,5.5,7.5,9.5]; HB=[8.125,8.75,9.375,10.0]
def houses(S,t,p,L):
    for r,(k,tb) in enumerate(zip(HK,HB)):
        for j,X in enumerate([s*q for q in HX for s in(1,-1)]):
            x1,y1,s=gp(X,k); h=236*s; w=None; d=.0
            if (r==0 and X==HX[1]): w=WH[0]
            if (r==1 and X==HX[1]): w=WH[1]
            if (r==1 and X==HX[0]): w=WH[2]
            if (r==1 and X==-HX[0]): w=WH[3]
            if r==0 and X==HX[1]: pass
            u=p-tb; tr,li,sq=hop(u,70*s+20)
            if w:
                n,f,x0,y0,h0,fl,rot=w
                if tr<.5: L.append((y0,lambda S,f=f,x=lerp(x0,x1,tr),y=lerp(y0,y1,tr)+li,h=h0*sq,fl=fl,rot=rot:(ground(S,x,y-2,h*1.3,12,.3,VZ),S.sprite(f,x,y,h=h,flip=bool(fl),rot=rot,anchor=(.5,1),z=VZ,shadow=.3,shadow_blur=6,shadow_off=(4,5))))); continue
            elif u<-.13: continue
            L.append((y1,lambda S,x=lerp(x1,x1,tr),y=y1+li,h=h*sq,s=s,y1=y1:(ground(S,x,y1-1,250*s,20*s,.4,VZ),S.sprite(C+'house.png',x,y,h=h,anchor=(.5,1),z=VZ,shadow=.35,shadow_blur=8*s,shadow_off=(7*s,6*s)))))
AK=[.55,1.75,2.95,4.15,5.35,6.55]
def trees(S,t,p,L):
    for i,tb in enumerate(TPOP):
        u=p-tb if abs((tb*8)%1)<.01 else p-tb+1/16; tr,li,sq=hop(u,90); f0,x0,y0,h0,fl,rot=wild_tree(i); left=i in (0,3,4)
        if tr<.6:
            k=AK[min(i,5)]; f1,x1,y1,h1,f=tree_after((-1 if left else 1)*AVX,k if i<6 else 9.,(i,1,0)); x,y=lerp(x0,x1,tr),lerp(y0,y1,tr)
            L.append((max(y0,y),lambda S,a=(f0,x,y+li,h0*sq,fl,rot),y=y:(ground(S,a[1],y-1,a[3]*.6,a[3]*.07,.34,VZ),S.sprite(a[0],a[1],a[2],h=a[3],flip=bool(a[4]),rot=a[5],anchor=(.6 if 'flora' in a[0] else .5,1),z=VZ,shadow=.3,shadow_blur=7,shadow_off=(4,6)))))
        if u<-.2: continue
        if i>=6:
            n,k,w=(('row_a',9.2,1500),('row_b',11.8,1240),('row_c',15.,1040))[i-6]; y=gp(0,k)[1]+li*.35
            for sg in (1,-1):
                x=sg*(TS/2+30)/(1+k*TD); L.append((gp(0,k)[1],lambda S,n=n,x=x,y=y,w=w,sg=sg,sq=sq:S.sprite(P6+n+'.png',x,y+12,scale=w/1900,sy=sq,anchor=(0 if sg>0 else 0,1) if sg>0 else (0,1),flip=sg<0,z=VZ,shadow=.3,shadow_blur=7,shadow_off=(0,5),flat=.05*(i-5),flatcol=valley.HAZE)))
            continue
        for sg in (1,-1):
            for q,XX in enumerate((AVX,AVX+3*TS,AVX+6*TS)):
                f1,x1,y1,h1,f=tree_after(sg*XX,AK[i],(i,sg,q)); own=q==0 and (sg<0)==left
                if own and tr<.6: continue
                L.append((y1,lambda S,a=(f1,x1,y1+li,h1*sq,f),y1=y1,w=h1:(ground(S,a[1],y1-1,w*.42,w*.07,.4,VZ),S.sprite(a[0],a[1],a[2],h=a[3],flip=a[4],anchor=(.5,1),z=VZ,shadow=.3,shadow_blur=6,shadow_off=(4,5)))))
CK0=(560,392,345); CK1=(508,352); CKW=182.
_g=np.linspace(0,1,9)
def ckmesh(x,y,w,h,lean,bow,flatb,squ=0.,wob=0.):
    """the crooked house as a sheet of paper: lean pushes the roof over, bow swells the walls, flatb straightens the bottom edge"""
    V,U=np.meshgrid(_g,_g,indexing='ij'); bot=np.interp(U[0],[0,.05,.32,.47,.78,1.],[.80,.82,.93,1.,.99,.955]); Y=V/bot; Y=V*(1-flatb)+np.clip(Y,0,1.03)*flatb; X=(U-.5)*w*(1-squ*.10*np.sin(V*np.pi))+lean*(1-V)*h+bow*np.sin(V*np.pi*1.05)*(U-.5)*2+wob*np.sin(V*9)
    return np.stack([x+X,y-(1-Y)*h],-1)
def crooked(S,t,p,L):
    f=P6+'v_house_done.png'; x,y,w=CK0; h=w*838/1098; z=dict(z=VZ)
    if p<9.375: q=dict(x=x,y=y,w=w,h=h,lean=.16+.012*sin(p*2.2),bow=9,flatb=0.)
    elif p<10.625:
        i=int(round((p-9.375)*8)); u=[.10,.24,.18,.40,.34,.58,.54,.80,.92,1.][min(i,9)]; tr=.8*(-1)**i*(i>1)*(1+i*.45)
        q=dict(x=lerp(x,CK1[0],u)+tr,y=lerp(y,CK1[1]+12,u),w=lerp(w,CKW,u),h=h*(1+.30*u),lean=.16*(1-u)**1.0+(.05*(-1)**i if i<8 else 0),bow=lerp(9,-3,u)+7*(i in(2,4,6)),flatb=u)
    else: q=None
    if q:
        def d(S): ground(S,q['x']-8,q['y']-16,q['w']*1.0,40,.45,VZ); P=ckmesh(**q); S.mesh(f,P+np.array([9,9]),np.full(P.shape[:2],0.),opacity=.26,z=VZ); S.mesh(f,P,z=VZ)
        L.append((y-10 if p<9.6 else CK1[1]+6,d))
        if p>=9.375:
            hw=q['w']/2+8
            for sg in(-1,1): X=q['x']+sg*(hw+(26 if p<9.5 else 4)); L.append((CK1[1]+8,lambda S,X=X:gold(S,(X,q['y']+14),(X,-560),9,6,glow=1.45)))
    else:
        i=int(round((p-10.625)*8)); kx=.94 if i else 1.14; ka,kb=.42,1.96; a,b=1/(1+ka*TD),1/(1+kb*TD); X0,X1=(3-.60*kx)*TS,(3+.60*kx)*TS; y0,y1=YH+H0*a,YH+H0*b
        def d(S):
            P=np.array([[[X0*b,y1],[X1*b,y1]],[[X0*a,y0],[X1*a,y0]]]); n=9; P=np.array([[P[0,0]*(1-v)*(1-u)+P[0,1]*(1-v)*u+P[1,0]*v*(1-u)+P[1,1]*v*u for u in np.linspace(0,1,n)] for v in np.linspace(0,1,n)]); bot=np.interp(np.linspace(0,1,n),[0,.05,.32,.47,.78,1.],[.80,.82,.93,1.,.99,.955]); uv=np.stack(np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n)),-1); uv[...,1]=.055+uv[...,1]*(bot[None]-.055)
            S.mesh(f,P+np.array([3,5]),np.zeros((n,n)),uv=uv,opacity=.4,z=VZ); S.mesh(f,P-np.array([0,2 if i else 9]),np.full((n,n),1.16),uv=uv,z=VZ,tint=(1.06,1.0,.86))
        L.append((CK1[1]-30,d)); L.append((CK1[1]+50,lambda S:lodger(S,t,p,(X0*b,X1*b,y1),(X0*a,X1*a,y0))))
        v=p-10.625
        if v<.7:       # dust and straw jump out all round
            r=np.random.RandomState(6); n=90; an=r.uniform(0,2*np.pi,n); R=lerp(60,190,ease_out(min(1,v/.4)))*r.uniform(.6,1.25,n); xy=np.stack([CK1[0]+np.cos(an)*R,CK1[1]-34+np.sin(an)*R*.42-140*v*r.rand(n)+260*v*v],1); col=np.array([(.93,.83,.62,1),(.85,.52,.26,1),(.96,.90,.76,1)])[r.randint(0,3,n)]; col[:,3]=np.clip(1.6-v*2.2,0,1); L.append((900,lambda S:S.points(xy,np.stack([r.uniform(5,15,n),r.uniform(3,7,n)],1),col,rot=an*57+v*300,z=VZ)))
def lodger(S,t,p,back,frnt):
    """the door of the flat house opens like a hatch; whoever lives there looks out, and gets the first hat"""
    i=int(round((p-10.875)*8))
    if i<0: return
    def at(px,py): u=px/1098; bt=float(np.interp(u,[0,.05,.32,.47,.78,1.],[.80,.82,.93,1.,.99,.955])); v=(py/838-.055)/(bt-.055); return np.array([lerp(lerp(back[0],back[1],u),lerp(frnt[0],frnt[1],u),v),lerp(back[2],frnt[2],v)])
    f=P6+'v_house_done.png'; q=np.array([[at(150,470),at(455,470)],[at(150,672),at(455,752)]]); S.mesh(f,q,np.full((2,2),.10),uv=[[[.5,.3],[.6,.3]],[[.5,.4],[.6,.4]]],z=VZ)
    lift=(.6,1.,.92,1.)[min(i,3)]; h0,h1=q[0,0],q[1,0]; up=np.array([-16.,-58.])*lift; S.mesh(f,np.array([[h0,h0+up],[h1,h1+up]]),np.full((2,2),.8),uv=[[[.178,.50],[.236,.50]],[[.178,.81],[.236,.83]]],z=VZ)
    k=S.crowd; n='vil_green'; H=520; h=236; tb=11.25; u=p-tb; on=u>=0; fc='blink' if i==0 or u==0 else 'order' if u>=.12 else ('scared' if i==1 else 'shock'); T,ax,ay=k.bake(n,'look_up' if i>=2 and not on else 'stand',(0,2,4,5,6,7)[min(i,5)],fc,on,H); s=h/H; dy=(34,-7,0)[min(i,2)]+((15,-4)[int(u*8)] if 0<=u<.25 else 0); fl=-1 if i==1 else 1
    c=q.mean((0,1)); x,y=c[0]+11,c[1]+15+dy; v=(ay-.58*H-dy/s)/T.size[1]; S.sprite_m(T,np.array([[s*fl,0,x-s*fl*ax],[0,s,y+.58*h-s*ay],[0,0,1.]]),z=VZ,crop=(0,0,1,v),shadow=.3,shadow_blur=6,shadow_off=(4,5),rim=.25)
    hp,(kx,ky)=hatpos(u,130)
    if hp is not None and not on: g=mat(x+2,y-.40*h,-4,.20*kx,.20*ky,174,180); g[1,2]+=hp; S.sprite_m(K+'hat_of_order.png',g,z=VZ,shadow=.35,shadow_blur=5,rim=.3)
SHEEP=[('sheep1',300,500,64,(2,0)),('sheep2',735,452,60,(5,2)),('lamb1',350,512,42,(2,2)),('sheep3',455,540,62,(4,1)),('sheep1',760,300,46,(3,2)),('sheep2',-60,400,50,(-1,1)),('lamb2',-20,414,34,(-2,0))]
NEIGH=[('vil_orange',352,300,(2,1),True,11),('vil_rosegown',800,452,(5,1),True,12)]
def neighbours(S,t,p,L):
    """two people of the valley: they see it coming, are put on their tiles, and stand there"""
    for n,x0,y0,(c,k),fl,i in NEIGH:
        x1,y1,s1=gp(c*TS,k+.42); tb=6.25+.125*k+.125; u=p-tb; tr,li,sq=hop(u,60); x,y=lerp(x0,x1,tr),lerp(y0,y1,tr); h=172*lerp((y0+150)/690,s1,tr)*sq; q=int(round(p*8))
        if tr<.5: a,fc=('walk','calm') if p<1.25 else ('point','happy') if p<1.875 else ('look_up','shock') if p<3.125+.125*(i-11) else ('tremble','scared') if p<5.6 else ('look_up','shock')
        else: a,fc=('stand','scared' if u<.6 else 'shock' if 9.4<p<10.9 else 'blink' if q%13==i-11 else 'calm')
        L.append((y,lambda S,n=n,x=x,y=y,h=h,li=li,a=a,fc=fc,fl=fl,i=i,tr=tr:(ground(S,x,y-1,h*.5,9,.36,VZ),S.crowd.draw([(x,y+li,h,a,fc,fl if tr<.5 else (i==11)==False,0,dict(who=n,id=i))],t if tr<.5 else 0.,z=VZ))))
def flock(S,t,p,L):
    for i,(n,x,y,h,(c,k)) in enumerate(SHEEP):
        x1,y1,s=gp(c*TS,k+.42); tb=6.25+.15625*k+.08; u=math.floor((p-tb)*8+.999)/8; tr,li,sq=hop(u,46); x,y=lerp(x,x1,tr),lerp(y,y1,tr); h=lerp(h,84*s*(.7 if 'lamb' in n else 1),tr)
        L.append((y,lambda S,n=n,x=x,y=y,h=h*sq,i=i,li=li,tr=tr:(ground(S,x,y-1,h*1.2,10,.34,VZ),S.sprite(K2+n+'.png',x,y+li,h=h,flip=(i%2==0) if tr<.6 else False,anchor=(.5,1),rot=(rnd(i,int(p*.9))-.5)*5 if tr<.6 else 0,tint=(1.14,1.11,1.04),z=VZ,shadow=.3,shadow_blur=5,shadow_off=(3,4)))))
    for i,(n,x,y,h,k) in enumerate((('swan1',24,316,62,2.1),('swan2',205,372,56,3.3))):
        x1,y1,s=gp(0,k); tr,li,sq=hop(p-1.875,20); x,y=lerp(x+5*p*(1-2*i),x1,tr),lerp(y,y1,tr); L.append((y-60,lambda S,n=n,x=x,y=y+li+1.2*sin(p*2+i)*(tr<1),h=lerp(h,72*s,tr)*sq:(ground(S,x,y-2,h*1.1,9,.25,VZ),S.sprite(K2+n+'.png',x,y,h=h,anchor=(.5,1),flip=False if tr>.5 else i==0,z=VZ,shadow=.25,shadow_blur=5,shadow_off=(0,5)))))
TOWN=[(8.125,330),(8.125,-330),(8.75,668),(8.75,-668),(9.375,1006),(9.375,-1006)]
def hills(S,t,p):
    drop=0 if p<8. else [40,150,420,900][min(3,int((p-8.)*8))]
    V=S.V
    if drop<900: 
        f,x,y,s,z,h,fl=valley.PLANES['patmos']; S.sprite(V['patmos'],270,-440+drop,scale=s,anchor=(0,0),z=2200,flat=.03,flatcol=valley.HAZE)
        S.sprite(V['castle'],-452,-500+drop,scale=.60,anchor=(0,0),z=2200,flat=.03,flatcol=valley.HAZE)
def skyline(S,t,p):
    for tb,x in TOWN:
        u=p-tb; 
        if u<-.13: continue
        dy={-1:-46,0:0,1:-7}.get(int(math.floor(u*8+1e-4)),0); S.sprite(C+'town.png',x,-70+dy,w=346,anchor=(.5,1),z=2200,flat=.24,flatcol=valley.HAZE,shadow=.3,shadow_blur=8,shadow_off=(5,5))
    u=p-10.
    if p>=8.125:
        dy=0; x=0 if u>=0 else (-150 if u<-.25 else -60); dy=-40 if -.25<=u<0 else 0; S.sprite(C+'keep.png',x,-66+dy,h=(318 if u!=0 else 288),anchor=(.5,1),z=2200,flat=.05,flatcol=valley.HAZE,shadow=.3,shadow_blur=8,shadow_off=(5,5))
def gstate(p):
    for t0,n in ((3.25,'g3'),(3.125,'g3a'),(2.625,'g2'),(2.5,'g2a'),(2.0,'g1'),(1.875,'g1a'),(1.75,'g0a')):
        if p>=t0-1e-6: return n
    return 'g0'
PB=(-1500,-147,1500,560)
def floor(S,t,p):
    n=gstate(p); w,h=3000,707; S.sprite(S.G[n],PB[0],PB[1],w=w,anchor=(0,0),z=VZ)
    if t<6.0: return
    r=(t-6.25)/.15625; full=int(math.floor(r+1e-4)); O=S.G['order']; yk=lambda k:YH+H0/(1+k*TD)
    def quad(x0,x1,k0,k1,mid=1.,sh=1.):
        a,b=1/(1+k0*TD),1/(1+k1*TD); y0,y1=yk(k0),yk(k1); P=np.array([[[x0*b,y1],[x1*b,y1]],[[x0*a,y0],[x1*a,y0]]]); uv=(P-np.array(PB[:2]))/np.array([w,h]); 
        if mid!=1.: c=(P[0]+P[1])/2; P=np.stack([c+(P[0]-c)*mid,c+(P[1]-c)*mid])
        S.mesh(O,P,np.full((2,2),sh),z=VZ,uv=uv)
    if full>=12:
        S.sprite(O,PB[0],PB[1],w=w,anchor=(0,0),z=VZ)
        if t>=CUTM: S.sprite(P6+'order2.png',-40,-70,w=1120,anchor=(0,0),z=VZ)
        return
    if full>=1:
        v=(yk(full)-PB[1])/h; S.sprite(O,PB[0],PB[1],w=w,anchor=(0,0),z=VZ,crop=(0,v,1,1))
    for k in range(max(0,full),min(12,full+2)):
        for c in range(-9,10):
            if c==0: continue
            if k==0 and False: continue
            q=(r-k)*2-((c+k)%2)      # wheat first, then green: tick, tock
            if q<-1: continue
            m=.22 if q<-.5 else -.3 if q<0 else 1.12 if q<.5 else 1.
            X=c*TS; quad(X-TS/2,X+TS/2,k,k+1,abs(m) if m<0 else m,.55 if m<0 or m==.22 else 1.12 if q<.5 else 1.)
BACK='right'; MARX=(-790,196)
# One silhouette for each command, struck on the beat and held hard; every one a little stiffer and prouder, until he is a ruler himself. (pose number at 8 a second, pose, compass angle, face, eyes)
HIP=dict(armR=-50,foreR=95); ACT0=dict(HIP,legL=8,legR=-6)
ACT=[(7,dict(armL=80,foreL=10,head=2,torso=5),-20,'power','gold'),
 (8,dict(armL=30,foreL=70,head=9,torso=12,legL=-4,legR=-8),150,'delight','gold'),
 (10,dict(armL=80,foreL=2,head=-5,torso=-19,legL=27,shinL=-6,legR=-20),-62,'power','gold'),(11,dict(armL=78,foreL=4,head=-3,torso=-16,legL=24,shinL=-6,legR=-18),-62,'power','gold'),      # 1.25 points with his whole body
 (15,dict(armL=26,foreL=30,head=10,torso=-7,legL=14,legR=-10),-4,'delight','gold'),(16,dict(armL=24,foreL=34,head=-6,torso=-2,legL=12,legR=-8),-2,'happy','gold'),      # 1.875 stamps; the river jumps
 (18,dict(armL=34,foreL=62,head=13,torso=14,legL=12,legR=-6),160,'smug','half'),      # leans back and judges it
 (20,dict(armL=20,foreL=36,head=11,torso=-8,legL=16,legR=-10),0,'delight','gold'),(21,dict(armL=20,foreL=40,head=-7,torso=0,legL=12,legR=-8),4,'delight','gold'),      # 2.5 stamps
 (23,dict(armL=30,foreL=60,head=6,torso=9,legL=46,shinL=-60,legR=-4),120,'power','gold'),
 (25,dict(armL=74,foreL=4,armR=-134,foreR=-62,head=-4,torso=-15,legL=29,shinL=-10,legR=-24),-62,'power','gold'),(26,dict(armL=72,foreL=6,armR=-130,foreR=-60,head=-2,torso=-12,legL=26,shinL=-10,legR=-22),-62,'power','gold'),      # 3.125 the fencer
 (30,dict(armL=46,foreL=10,head=11,torso=-6),-30,'happy','gold'),(32,dict(armL=118,foreL=34,head=-8,torso=4),170,'delight','gold'),(33,dict(armL=46,foreL=10,head=11,torso=-6),-30,'happy','gold'),(34,dict(armL=118,foreL=34,head=-8,torso=5),172,'delight','gold'),      # 3.75 conducts the trees
 (35,dict(armL=58,foreL=6,head=9,torso=-2,legL=5,legR=-5),-40,'happy','gold'),(37,dict(armL=136,foreL=24,head=-9,torso=6,legL=5,legR=-5),176,'delight','gold'),(38,dict(armL=58,foreL=6,head=9,torso=-1,legL=5,legR=-5),-40,'happy','gold'),(39,dict(armL=136,foreL=24,head=-9,torso=6,legL=5,legR=-5),178,'delight','gold'),
 (40,dict(armL=66,foreL=2,head=6,torso=0,legL=3,legR=-3),-50,'smug','gold'),(42,dict(armL=30,foreL=66,head=6,torso=13,legL=40,shinL=-52,legR=-4),150,'power','gold'),
 (45,dict(armL=64,foreL=-4,head=-4,torso=-23,legL=33,shinL=-26,legR=-22),-40,'power','gold'),(46,dict(armL=62,foreL=-4,head=-2,torso=-20,legL=30,shinL=-24,legR=-20),-40,'power','gold'),      # 5.625 deep, down at the fields
 (50,dict(armL=26,foreL=104,head=6,torso=1,legL=4,legR=-4),200,'smug','gold'),(51,dict(armL=26,foreL=100,head=-7,torso=6,legL=4,legR=-4),196,'smug','gold'),      # 6.25 compass on the shoulder, chest out
 (55,dict(armL=26,foreL=104,head=8,torso=3,legL=3,legR=-3),200,'smug','gold'),(56,dict(armL=26,foreL=100,head=-10,torso=7,legL=3,legR=-3),196,'smug','closed'),
 (58,dict(armL=172,foreL=0,armR=24,foreR=8,head=0,torso=0,legL=0,legR=0),180,'power','gold'),
 (60,dict(armL=84,foreL=0,armR=24,foreR=8,head=2,torso=-3,legL=-1,legR=1),-70,'power','gold'),(61,dict(armL=82,foreL=0,armR=24,foreR=8,head=0,torso=0,legL=-1,legR=1),-68,'power','gold'),      # 7.5 a signpost
 (65,dict(armL=6,foreL=-4,armR=24,foreR=8,head=5,torso=0,legL=-2,legR=2),-8,'smug','gold'),(66,dict(armL=6,foreL=-4,armR=24,foreR=8,head=-6,torso=2,legL=-2,legR=2),-8,'smug','gold'),      # 8.125 heels together
 (67,dict(armL=6,foreL=-4,armR=24,foreR=8,head=-3,torso=2,legL=-2,legR=2),-8,'smug',BACK),(68,dict(armL=6,foreL=-4,armR=24,foreR=8,head=13,torso=2,legL=-2,legR=2),-8,'smug',BACK),(69,dict(armL=6,foreL=-4,armR=24,foreR=8,head=-5,torso=2,legL=-2,legR=2),-8,'smug',BACK),      # a small smug nod to the Marotte behind him
 (70,dict(armL=18,foreL=112,armR=24,foreR=8,head=3,torso=0,legL=-2,legR=2),180,'power','gold'),(71,dict(armL=18,foreL=110,armR=24,foreR=8,head=-6,torso=2,legL=-2,legR=2),180,'power','gold'),      # 8.75 presents the compass
 (75,dict(armL=142,foreL=0,armR=-142,foreR=0,head=0,torso=0,legL=-2,legR=2),180,'concentrate','tight')]
def marotte_hill(S,t,p):
    """stands in the grass behind him, as it stood at the end of scene 5, and does not nod back"""
    i=int(round(p*8)); f=[q for q in((0,'curious'),(15,'shock'),(18,'worry'),(30,'curious'),(45,'worry'),(67,'curious'),(70,'sad'),(75,'worry'),(79,'shock')) if q[0]<=i][-1][1]
    x,y=MARX; b=1.5*sin(p*2.1); lean=-10 if 67<=i<75 else 6 if i in(10,25,45,60) else 9; k=3 if i in(15,20,25,65,70) else 0; ground(S,x+4,y+2,90,12,.4)
    S.mar.draw(x,y,205,t=t,pose=dict(root=(lean+b,0,-k),head=-lean*.7+(6 if 70<=i<75 else 0),earL=-10+4*b,earR=10-4*b,crest=-14 if 70<=i<75 else 5*b),face=f,seed=12,shadow=.42,shadow_blur=8,shadow_off=(4,7))
def fool_wide(S,t,p):
    x,y,h=-560,180,520; i=int(round(p*8)); d=dangle(t); FX=dict(flip=True,seed=4,rim=.15,shadow=.42,shadow_blur=9,shadow_off=(5,8)); s=.235; HC='assets/cut/fool/motley/h_compass.png'
    if i>5: ground(S,x-6,y+2,210,20,.45)
    def comp(M,ang): hx,hy=S.fool.point(M,'foreL',326,408); S.sprite_m(HC,mat(hx,hy,ang,s,s,386,62),shadow=.35,shadow_blur=8,shadow_off=(5,7),bright=1.1)
    if i<4:         # exactly as scene 5 left him; then a wink of preparation
        br=1.2*sin((16.+p)*1.6); ground(S,x,y+2,130,18,.5)
        a=dict(armL=30,foreL=34,armR=-10,foreR=-14,h_compass=60,legL=-2,legR=3,head=3+br*.5,torso=-2+br,crest=6) if i<2 else dict(armL=14,foreL=26,armR=-20,foreR=-40,h_compass=60,legL=-2,legR=3,head=8,torso=4,crest=12)
        M=S.fool.draw(x,y,h,t=t,pose=add(a,dangle(16.+p,.7)),face='smug',swap={'eyes':'gold'},show=('crown',),parts_fx={'eyes':dict(emit=.2)},**FX); comp(M,-8 if i<2 else 4); return None
    if i<7:         # he throws it up, one whole turn, and catches it without looking
        a=(dict(armL=98,foreL=8,head=-10,torso=-6),dict(armL=76,foreL=12,head=-14,torso=-3),dict(armL=70,foreL=16,head=-9,torso=2))[i-4]; S.fool.draw(x,y,h,t=t,pose=add({**HIP,**a},d),face='delight',swap={'eyes':'up'},show=('crown',),**FX)
        qx,qy,r=((214,-560,-100),(232,-612,-205),(226,-520,-310))[i-4]; S.sprite(HC,x+qx,y+qy-20,scale=s,rot=r,shadow=.35,shadow_blur=10,shadow_off=(6,10),bright=1.1); return None
    rul=any(a<=p<b for a,b in((1.25,1.875),(3.125,3.75),(5.625,6.25),(7.5,8.125))); dy=0
    n=max(j for j,q in enumerate(ACT) if q[0]<=i); i_,a,ang,fc,ey=ACT[n]; a={**ACT0,**a}
    if i>=75: u=clamp((i-75)/6); a={**a,'armL':lerp(142,176,u),'armR':lerp(-142,-176,u),'root':(0,0,-14*u)}; ang=180+(2 if i%2 else -2)*(1-u)      # he grows as narrow and as straight as the house
    M=S.fool.draw(x,y,h,t=t,pose=add(a,d),face=fc,swap={'eyes':ey},show=('crown',),parts_fx={'eyes':dict(emit=.2)},**FX)
    hx,hy=S.fool.point(M,'foreL',326,408); m=mat(hx,hy,ang,s,s,386,62); S.sprite_m(HC,m,shadow=.35,shadow_blur=8,shadow_off=(5,7),bright=1.1,emit=.12 if rul else 0)
    tip=m@np.array([870,1165,1.]); return tip[:2]
def front(p,t0,t1): return clamp((p-t0)/(t1-t0))
def rules(S,t,p):
    """the gold lines the compass draws; each runs for one beat and arrives on the snap"""
    k0,k1=-.02,60.; pt=lambda X,k:np.array(gp(X,k)[:2]); out=None
    def run(X,t0,w=9.,fade=.30,far=3):
        nonlocal out
        if t0<=t<t0+B+fade: u=front(t,t0,t0+B)**.8; a=1-ramp(t,t0+B,t0+B+fade); y=lerp(545,YH+far,u); a0=np.array([X/690*(545-YH),545.]); b0=np.array([X/690*(y-YH),y]); gold(S,a0,b0,w,max(2.2,w*(y-YH)/690),glow=1.7 if u<1 else 2.2,opacity=a); out=b0 if u<1 else out
    run(0,1.25,12)
    for sg in(1,-1): run(sg*AVX,3.125,9)
    for c in range(-7,9): run((c-.5)*TS,5.625,6,far=30)
    if 5.625<=t<6.55:
        for j,k in enumerate((0,1,2,3,4,5,6,8,10)):
            u=front(t,5.7+.05*j,6.0+.05*j); a=1-ramp(t,6.25,6.55)
            if u>0: x,y,s=gp(0,k); gold(S,(-1100,y),(lerp(-1100,1100,u),y),6*s,6*s,glow=1.6,opacity=a)
    if 7.5<=t<8.5:
        u=front(t,7.5,8.125); a=1-ramp(t,8.125,8.5); gold(S,(-1100,-74),(lerp(-1100,1100,u),-74),6,6,glow=1.8,opacity=a); out=np.array([lerp(-1100,1100,u),-74.]) if u<1 and lerp(-1100,1100,u)>-240 else out
    return out
RISE={5:760,6:420,7:170,8:36,9:-20}
def flatdrop(p,front):
    i=int(round(p*8)); return (0,0,-10,14,150,430,1300)[min(6,i)] if front else (0,-8,26,150,390,760,1300)[min(6,i)]
def wide(S,t):
    p=step(t); cx=keys(t,[(.5,-560),(1.25,-60),(1.6,0),(11.25,0)]); zm=1+.0035*max(0,t-1.6); i8=int(round(p*8)); up=0 if i8>=10 else RISE.get(i8,2000); V=S.V
    med=t>=CUTM; cy=0.
    if med: u=(t-CUTM)/(CUT1-CUTM); cx,cy,zm=lerp(724,690,smooth(u*1.4-.2)),lerp(318,468,smooth(u*1.5-.25)),lerp(2.02,2.62,smooth(u*1.4-.2)); cy+=(-9 if p==10.625 else 4 if p==10.75 else 0)      # closer: only the crooked house
    cam=lambda z=0,d=0:S.camera(x=cx,y=cy-d*(1600+z)/1600,zoom=zm); cam()
    S.sprite(V['sky'],-1090,-560,scale=.80,anchor=(0,0),z=9000); S.sprite(V['far'],-1185,-372,scale=.74,anchor=(0,0),z=5200,flat=.05,flatcol=valley.HAZE)
    if t<1.7: S.sprite(V['far'],-1183,-372,scale=.74,anchor=(0,0),z=5200,flip=True,flat=.05,flatcol=valley.HAZE)
    cam(2200,up); hills(S,t,p); cam(VZ,up); floor(S,t,p); cam(2200,up); skyline(S,t,p); cam(VZ,up); L=[]
    trees(S,t,p,L); houses(S,t,p,L); crooked(S,t,p,L); flock(S,t,p,L); neighbours(S,t,p,L)
    tip2=None; done=False
    for y,f in sorted(L,key=lambda q:q[0]):
        if not done and y>-60: tip2=rules(S,t,p); done=True
        f(S)
    if med: return
    # the hill he stands on
    cam()
    S.sprite(P6+'hill2.png',330,142,scale=.62,anchor=(1,0),z=0,shadow=.4,shadow_blur=24,shadow_off=(10,-2))
    if t<1.7: S.sprite(P6+'hill2.png',-1094,142,scale=.62,anchor=(0,0),flip=True)
    r=np.random.RandomState(3)
    for i in range(34):
        x=-960+r.rand()*820; top=190+max(0,(x+400))*.75; y=top+16+r.rand()*300; S.sprite(P2+valley.FL[int(r.randint(20))]+'.png',x,y,scale=.24+.0008*(y-180),anchor=(.5,1),flip=r.rand()<.5,rot=r.uniform(-8,8))
    if i8<6:      # the village was only painted cloth
        d=flatdrop(p,0); r=(0,0,-.8,1.4,2.2,3.)[i8]; fw=(1920,1956)[i8] if i8<2 else 2010; fh=fw*9/32; S.sprite(P6+'flat_back.png',-560,d,w=fw,rot=r,shadow=.6,shadow_blur=30,shadow_off=(0,-14)); bx,by=-560+math.radians(r)*fh*1.01,d-fh; S.draw2d(lambda c:(c.drawRect(skia.Rect.MakeXYWH(-1010,-15,2020,30),skia.Paint(Color=0xFF8A5A2E)),c.drawRect(skia.Rect.MakeXYWH(-1010,5,2020,10),skia.Paint(Color=0xFF5A3518)),c.drawRect(skia.Rect.MakeXYWH(-1010,-15,2020,3),skia.Paint(Color=0xFFD09A5A))),key='batten',w=2040,h=40,x=bx,y=by,rot=r,shadow=.5) if i8>=2 else None
        S.sprite(P6+'flat_tub.png',-560,flatdrop(p,1),w=1920)
    if p>=.75: marotte_hill(S,t,p)
    tip=fool_wide(S,t,p)
    if i8<6: S.sprite(P6+'flat_front.png',-560,flatdrop(p,1),w=1920)
    if tip2 is not None and tip is not None:
        q=S.cammat(0)[:2]; k=S.cammat(VZ)@np.array([tip2[0],tip2[1],1.]); e=np.linalg.inv(S.cammat(0))@k; gold(S,tip,e[:2],3.2,1.6,z=0,glow=1.8,opacity=.8)
# ---------------------------------------------------------------- the parade
def gq(X,k): Z=1+k*.34; return X/Z,-120+700/Z,1/Z
PT=330.
SEAT=dict(painter=(402,150,1.12,4),poet=(196,86,.98,20),ploughman=(158,58,.70,8),builder1=(84,66,.46,6),builder2=(128,58,.60,6))
FRONT=[('ploughman',-3,11.25),('poet',-2,11.875),('builder1',-1,12.5),('builder2',1,12.5),('painter',2,13.125)]
FY=470; FH=520
def hatpos(u,h=300):
    """u seconds from the beat: falls for three poses, lands on it"""
    i=int(math.floor(u*8+1e-4)); return None if i<-3 else {-3:-h*1.5,-2:-h*.75,-1:-h*.22}.get(i,0),(1.05,.82) if i==0 else (1.,1.)
def person(S,n,x,tb,t,p):
    P=getattr(S,n); u=p-tb; on=u>=0; i=int(math.floor(u*8+1e-4)); sm=u-.3125; hop1=(.86,1.05,.985)[i] if 0<=i<3 else 1.
    H=dict(ploughman=505,poet=FH+4,builder1=500,builder2=505,painter=FH+10)[n]; y=FY; fl=False; hide=()
    q=sin((p+ {'ploughman':.0,'poet':1.1,'builder1':2.2,'builder2':3.1,'painter':.4}[n])*3)
    if not on:
        wake=i>=-3                       # sees something coming
        if n=='ploughman': fl=True; pose=dict(torso=7+2*q,head=(9+3*q) if not wake else -13,legL=9,legR=-7); x+=46; y+=16
        elif n=='poet': pose=dict(head=6+3*q if not wake else -12,torso=2*q-3,armL=3*q,legL=-5); x-=34; y+=26
        elif n=='builder1': pose=dict(torso=3*sin(p*7),shovel=6*sin(p*7+.9),head=3*q if not wake else -9); x+=30; y-=14
        elif n=='builder2': pose=dict(torso=-4+2*q,head=-8+3*q if not wake else -14,legL=-9,legR=8,hands=2*q); x-=30; y+=22; fl=True
        else: pose=dict(foreR=-9+13*sin(p*5.2),torso=2*q,head=3*q if not wake else -9,pot=1.5*q)
    else:
        b=int(round(((p-11.25)%B)*8))%5; tt=1 if int((p-11.25+1e-6)/B)%2 else -1; still=p>=15.; nod=0 if still else tt*(5.5 if b else 2); up=0 if still or b!=0 else -7; pose=dict(torso={'poet':-2,'builder1':-2}.get(n,0),head=nod+{'ploughman':-6,'poet':-9,'builder1':-4,'builder2':-2}.get(n,0),legL=0,legR=0)
        if n=='painter': pose=dict(foreR=-9+(13 if int((p-tb)*8/2.5)%2 else -6)*(not still),head=nod*.8)
        pose['root']=(0,0,up)      # tick, tock: all heads together
    if n=='builder1': hide=('cap',)+(('shovel',) if on else ())
    if n=='builder2': hide=('beam',)
    ground(S,x,y+3,210,22,.5); M=P.draw(x,y,H,t=t,pose=pose,flip=fl,hide=hide,squash=hop1,seed=3,jitter=0 if on else 1,shadow=.42,shadow_blur=10,shadow_off=(6,9))
    if on:
        if sm>=-.01: S.sprite_m(C+f'smile_{n}_rig.png',M['head']@np.diag([1/3,1/3,1.]))
        elif sm>=-.13: S.sprite_m(C+f'mouth0_{n}_rig.png',M['head']@np.diag([1/3,1/3,1.]))
    if n=='painter' and p>=14.5:      # the smile is painted on. This is not
        v=clamp((p-14.875)/.625); S.sprite_m(C+'tear.png',M['head']@mat(lerp(440,424,v),lerp(384,474,v**1.3),6,.62*min(1,.5+4*(p-14.5)),.62*min(1,.5+4*(p-14.5)),30,45),shadow=.25,shadow_blur=3,shadow_off=(2,3))
    hp,(kx,ky)=hatpos(u)
    if hp is not None:
        hx,hy,sc,rot=SEAT[n]; g=M['head']@mat(hx,hy,rot,sc*kx,sc*ky,174,180); g=g.copy(); g[1,2]+=hp; S.sprite_m(K+'hat_of_order.png',g,shadow=.4,shadow_blur=8,rim=.3)
    return M
TF=[13.125+.13*(1-.95**i)/.05 for i in range(28)]
def easel(S,t,p,x):
    s=.2436; ex,ey=x+10,FY-2096*s; ground(S,x+165,FY+6,220,18,.45); S.sprite(C+'easel.png',ex,ey,scale=s,anchor=(0,0),shadow=.42,shadow_blur=10,shadow_off=(6,8))
    if p>=13.: 
        q=np.array([[[622,146],[1254,150]],[[56,1030],[652,1362]]],float)*s+[ex,ey]; m=.22 if p<13.125 else 1.; c=q.mean((0,1)); q=c+(q-c)*[m,1]; q=q if m<1 or p>=13.25 else c+(q-c)*1.07; S.mesh(C+('port0.png' if p<15.25 else 'portl.png'),q,np.full((2,2),.6 if m<1 else 1.02))
def canvases(S,t,p):
    w=190; h=w*680/528; 
    for j in range(40):
        col,row=9-j//4,j%4; row=row if col%2 else 3-row; tj=math.floor(TF[int(j*28/40)]*8*.87+.13*13.125*8+1e-3)/8; i=int(round((p-tj)*8)); x,y=-868+193*col,-414+248*row; r=rnds(-.7,.7,j,'r')
        if i<-2: continue
        if i<0: x+=(820,330)[i+2]; r=(13,7)[i+2]
        if i==0: r=-3; x-=7
        if j==21 and i>=0: r=6.5 if p<14.625 else -1.5 if p<14.75 else 0       # one hangs crooked. Not for long
        S.sprite(C+('port0.png' if p<15.25 else 'portr.png' if x<540 else 'portl.png'),x,y,w=w,rot=r,shadow=.5,shadow_blur=9,shadow_off=(5,8),bright=rnds(.93,1.05,j,'b'),sat=rnds(.9,1.05,j,'s'))
def citizens(S,t,p):
    L=[]; tb=12.5; u=p-tb; i=int(math.floor(u*8+1e-4))
    for k in (3.5,2.5,1.5):
        n=0
        for c in range(1,8):
            for sg in(-1,1):
                x,y,s=gq(sg*c*PT,k); sd=(c,sg,k)
                if abs(x)>1010: continue
                H=round(FH*1.187*s/10)*10
                if i<0: L.append((x+rnds(-.32,.32,sd,1)*PT*s,y+rnds(-20,26,sd,2)*s,H,'stand' if rnd(sd,3)<.6 or i>=-2 else 'point',('calm','happy','calm','sad')[int(rnd(sd,4)*4)] if i<-2 else 'shock',rnd(sd,5)<.5,0,dict(id=int(k*20+c*2+sg))))
                else: L.append((x,y-(10 if i==1 else 0),H,'march' if i>=2 else 'stand','order' if u>=.3 else 'blink',False,12.75,dict(id=int(k*20+c*2+sg),order=True,rate=.5333)))
    S.crowd.draw(L,step(t),shadow=.35)
def bgrow(S,z=700):
    V=S.V; S.sprite(V['sky'],0,-560,w=2900,anchor=(.5,0),z=z,bright=.9); 
    for x in(430,-430,960,-960): S.sprite(C+'town.png',x,-52,w=540,anchor=(.5,1),z=z,flat=.14,flatcol=valley.HAZE)
    S.sprite(C+'keep.png',0,-46,h=400,anchor=(.5,1),z=z,flat=.08,flatcol=valley.HAZE)
    S.sprite(P6+'parade.png',-1100,-118,w=2200,anchor=(0,0))
    for n,k in(('row_c',13.5),('row_b',9.5),('row_a',6.5)):
        x,y,s=gq(PT/2+42,k); q=344*330/236*s/dict(row_a=210,row_b=180,row_c=150)[n]
        for sg in(1,-1): S.sprite(P6+n+'.png',sg*x,y+12*q,scale=q,anchor=(0,1),flip=sg<0,shadow=.3,shadow_blur=7,shadow_off=(0,5))
def parade(S,t):
    p=step(t)
    if t<CUTP: S.camera(zoom=1.+.012*(t-CUT1))
    else: u=(t-CUTP)/(CUT2-CUTP); S.camera(x=588,y=92,zoom=2.55+.10*u)      # silence. Only her, and him, and him, and him
    bgrow(S); citizens(S,t,p); canvases(S,t,p)
    for n,c,tb in FRONT:
        x=gq(c*PT,.55)[0]
        if n=='painter': easel(S,t,p,x-6)
        person(S,n,x,tb,t,p)
    for n,x,y,h,tb,hx,hy,hs in(('swan1',4,512,124,13.75,-26,-118,.33),('lamb1',-452,536,104,14.375,-44,-88,.30)):
        u=p-tb; on=u>=0; i=int(math.floor(u*8+1e-4)); sq=(.82,1.06,.98)[i] if 0<=i<3 else 1.; ground(S,x,y,h*1.3,16,.4); S.sprite(K2+n+'.png',x,y,h=h*sq,anchor=(.5,1),flip=(int(p*1.1)%2==1) if not on else False,rot=2.5*sin(p*4) if not on else 0,shadow=.35,shadow_blur=8,shadow_off=(5,7)); hp,(kx,ky)=hatpos(u,200)
        if hp is not None: g=mat(x+hx,y+hy*sq,-4,hs*kx,hs*ky,174,180); g[1,2]+=hp; S.sprite_m(K+'hat_of_order.png',g,shadow=.4,shadow_blur=6,rim=.3)
# ---------------------------------------------------------------- the flower
def lens(P,part,px,py,tx,ty,h,**k):
    """draw position that puts pixel (px,py) of a part at stage (tx,ty)"""
    x,y=P.point(P.solve(0,0,h,**k),part,px,py); return tx-x,ty-y
FB=404
def stem(L,bend,n=26,a0=0.,x=0.,y=FB):
    """points of the stem from the ground up. bend 1: thoroughly crooked, 0: a ruled line"""
    s=np.linspace(0,1,n); th=bend*(1.22*np.sin(6.0*s**.86)+.42*s**3)+a0; d=L/(n-1); xs=x+np.concatenate([[0],np.cumsum(np.sin((th[1:]+th[:-1])/2))])*d; ys=y-np.concatenate([[0],np.cumsum(np.cos((th[1:]+th[:-1])/2))])*d; return np.stack([xs,ys],1),th
def drawstem(S,P,th,w=17,v0=0.,v1=1.,sh=0.):
    n=np.stack([np.cos(th),np.sin(th)],1); q=np.stack([P-n*w/2,P+n*w/2],1)[::-1]; v=np.linspace(v0,v1,len(P)); uv=np.stack([np.stack([np.zeros(len(P)),np.ones(len(P))],1),np.stack([v,v],1)],-1)
    S.mesh(C+'poppy_stem.png',q+np.array([14,10]),np.zeros((len(P),2)),uv=uv,opacity=.28); S.mesh(C+'poppy_stem.png',q,uv=uv)
def close(S,t):
    p=step(t); S.camera(zoom=1.+.02*smooth((t-CUT2)/3.)); V=S.V; dusk=(.62,.56,.62)
    S.sprite(V['sky'],0,-640,w=2600,anchor=(.5,0),tint=(.50,.46,.60),z=2000)
    for x in(-1200,-600,0,600,1200): S.sprite(C+'town.png',x,-6,w=620,anchor=(.5,1),z=1200,tint=dusk,flat=.30,flatcol=(.34,.30,.38))
    S.sprite(P6+'flower.png',-1100,-58,w=2200,anchor=(0,0),tint=(.80,.74,.66)); 
    for sg in(1,-1): S.sprite(P6+'row_a.png',0,42,scale=1.05,anchor=(0,1),flip=sg<0,tint=(.60,.58,.56),flat=.12,flatcol=(.3,.26,.32))
    glowp=np.array([[0,20.],[0,FB]]); S.points(glowp,[[1500,1150],[1100,300]],[(.30,.22,.10,0.),(.34,.26,.12,0.)],blend='add')
    # how crooked
    BEND=[(15.375,1.),(16.75,1.),(16.875,.72),(17.,.80),(17.125,.45),(17.25,.52),(17.375,.10),(17.4375,0.)]
    g=[0,0,0,0,.16,.38,.64,.88,1.04,1.][min(9,max(0,int(math.floor((p-15.125)*8))))]; bend=1.
    for a,b in BEND:
        if p>=a: bend=b
    sway=0 if p>=16.7 or g<1 else .07*sin((p-16.1)*7); snap=p>=17.5; LEN=620
    fb=min(1,g*1.5); ground(S,8,FB+2,430*fb,36,.55)
    head=lambda x,y,r,k=1.,sy=1.:S.sprite(C+'poppy_head2.png',x,y,h=292*k,rot=r,sy=sy,anchor=(.47,.5),shadow=.45,shadow_blur=16,shadow_off=(14,16),bright=1.06)
    W=22; HK=112     # stem width; distance from the stem's end to the heart of the flower
    leaf=lambda Pt,a,k:S.sprite(C+'leaf2.png',Pt[0]+3,Pt[1],scale=.46*k,rot=math.degrees(a)-6,anchor=(.09,.97),shadow=.3,shadow_blur=8,shadow_off=(8,9))
    top=lambda Pt,a,k=1.,sy=1.:head(Pt[0]+HK*.55*k*math.sin(a),Pt[1]-HK*.55*k*math.cos(a),math.degrees(a),k,sy)
    fool=lambda:None; hand=None; i=int(round((p-16.125)*8)); HS_=1.75
    if p>=16.125:       # the Fool, very large
        off=[1150,740,300,-30,12][i] if i<5 else 0; hh=4300; fc=pick(p,[(0,'curious'),(16.625,'concentrate'),(17.375,'delight'),(17.75,'stare'),(18.25,'blink'),(18.375,'stare')]); sw={'eyes':'left'} if fc in('curious','stare') else {'eyes':'gold'} if fc=='delight' else None
        pose=dict(head=[14,12,8,-3,1][min(i,4)]+(3 if 16.625<=p<17.4 else 0)-(5 if 17.375<=p<17.5 else 0)+(4 if p>=17.75 else 0),torso=-6,crest=-14 if p<17.375 else 12 if p<17.75 else -16,earL=6*(i<5)-(10 if p>=17.75 else 0),earR=10 if p>=17.75 else 0,armR=-30,armL=-20,tasL=4*sin(p*3)*(p<17.5),tasR=3*sin(p*3+1)*(p<17.5))
        ox,oy=lens(S.fool,'head',573,900,650+off,-70-off*.16,hh,pose=dict(torso=-6),rot=-8,jitter=0); S.fool.draw(ox,oy,hh,t=t,pose=pose,rot=-8,jitter=0 if p>=17.375 else .5,face=fc,swap=sw,show=('crown',),hide=('armL','foreL','tasA'),shadow=.6,shadow_blur=60,shadow_off=(-46,40),tint=(.95,.88,.82),parts_fx={'eyes':dict(emit=.15)})
    def hold(px,py,a=90,dx=0,front=False): S.sprite_m(C+('fingers.png' if front else 'arm.png'),mat(px+dx,py,a,-HS_,HS_,338,414),shadow=.3 if front else .45,shadow_blur=6 if front else 18,shadow_off=(-3,4) if front else (-10,18),tint=(1.0,.94,.88),bright=1.05)
    if g>0:
        if not snap:
            P,th=stem(LEN*g,bend+sway); G_=P[-5]; ha=(G_[0],G_[1],90-(6 if p in(16.875,17.125) else 0),{0:900,1:420}.get(int(round((p-16.375)*8)),0))
            if p>=16.375: hold(*ha)
            drawstem(S,P,th,W*(.6+.4*g)); k=(.30+.70*clamp((g-.35)/.65)) if g<1 else 1.
            if g>.6: leaf(P[8],th[8],g)
            top(P[-1],th[-1],k,.8 if g<.7 else 1.); S.sprite(C+'poppy_foot.png',4,FB+16,scale=.46*fb,sy=.5+.5*fb,anchor=(.462,.965),shadow=.4,shadow_blur=10,shadow_off=(8,8))
            if p>=16.375: hold(*ha,front=True)
        else:
            i=int(round((p-17.5)*8)); P,th=stem(LEN,0.); m=12; drawstem(S,P[:m],th[:m],W,1-(m/26),1.); leaf(P[8],th[8],1.); bx,by=P[m-1]
            S.draw2d(lambda c:[c.drawPath(skia.Path.Polygon([skia.Point(a*22-13,2),skia.Point(a*22-7+e,-h_),skia.Point(a*22-1,2)],True),skia.Paint(AntiAlias=True,Color=q)) for a,e,h_,q in((0,2,20,0xFFA9AE62),(.45,-3,30,0xFF7F8A45),(.8,4,15,0xFFC6C98A))],key='frayed',w=80,h=80,x=bx,y=by+7)
            jx,jy,a=[(60,-60,13),(150,-96,22),(132,-84,17),(140,-88,19),(139,-87,18.5)][min(i,4)]; a=math.radians(a); lp=[0,.10,.4,1.0,1.9,2.75,2.5,2.62][min(i,7)]; n=12; s_=np.linspace(0,1,n); tr=a+lp*np.clip((s_-.45)/.55,0,1)**1.3; tr=a-lp*np.clip((s_-.42)/.45,0,1)**1.2; L_=LEN*(26-m)/25; d=L_/(n-1); x0,y0=bx+jx,by+jy
            R_=np.stack([x0+np.concatenate([[0],np.cumsum(np.sin((tr[1:]+tr[:-1])/2))])*d,y0-np.concatenate([[0],np.cumsum(np.cos((tr[1:]+tr[:-1])/2))])*d],1); ha=(R_[4][0],R_[4][1],90+math.degrees(a)*.5); hold(*ha); drawstem(S,R_,tr,W,0.,1-(m/26)); top(R_[-1],tr[-1])
            S.sprite(C+'poppy_foot.png',4,FB+16,scale=.46,anchor=(.462,.965),shadow=.4,shadow_blur=10,shadow_off=(8,8)); hold(*ha,front=True)
            for j,(t0,x_,y_) in enumerate(((17.5,-150,FB+44),(17.75,-300,FB+16),(18.25,-60,FB+66))):     # petals, one after the other
                v=p-t0
                if v<0: continue
                e=min(1,v/(.75+.25*j)); hx,hy=R_[-1][0]-60,R_[-1][1]-20; X_=lerp(hx,x_,e)+46*sin(v*6+j)*(1-e); Y_=lerp(hy,y_,e**1.6); ground(S,X_,y_+8,70*e,10,.35*e); S.sprite(C+'petal2.png',X_,Y_,scale=.36,rot=50*j+160*e,shadow=.35,shadow_blur=8,shadow_off=(6+10*(1-e),8+30*(1-e)))
    # night comes down on everything but the line
    dk=smooth((t-18.3)/1.35); 
    if dk>0: S.draw2d(lambda c:c.drawRect(skia.Rect.MakeXYWH(-980,-560,1960,1120),skia.Paint(Color=0xFF060407)),key='night',screen=True,opacity=dk)
    if t>=18.125:
        u=ease_io((t-18.125)/1.35,2.2); d=ease_io((t-18.4)/.9,2); y0=stem(LEN,0.)[0][11][1]-10; ya,yb=lerp(y0,600,d),lerp(y0,-600,u); q=smooth((t-19.1)/.75); gold(S,(0,ya),(0,yb),9,9,z=0,glow=1.5,opacity=1-q)
        if ya-yb>2: S.sprite(S.goldline,0,(ya+yb)/2,w=63,sy=(ya-yb)/(8*63/64),anchor=(.5,.5),opacity=.55+.45*q,emit=.8*q,blend='add')      # the line as scene 7 begins with it
def draw(S,t):
    k=smooth((t-2)/9); j=smooth((t-.2)/1.4)      # j: from scene 5's print to this one
    S.post.update(paper=lerp(.34,.28,j),vig=lerp(.32,.26,j),sat=lerp(1.06,1.07,j),contrast=lerp(1.11,1.05,j),expo=lerp(1.,1.05,j),bloom=lerp(.35,.55,j),gain=(1+.035*k,1.,1-.10*k))
    if t<CUT1: wide(S,t)
    elif t<CUT2: S.post.update(gain=(1.045,1.,.90),vig=.28,expo=1.07); parade(S,t)
    else: S.post.update(gain=(1.04,.98,.90),expo=1.05,vig=.50*(1-smooth((t-18.4)/1.3))+.05,paper=.30*(1-.8*smooth((t-18.4)/1.3))); close(S,t)
