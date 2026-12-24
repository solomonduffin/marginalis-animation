"""round 6, the wood: one hand for everything. Works on finished pictures in assets/cut/s03; the pictures as they were before lie in assets/cut/s03/before_r6 and are always read from there.
python scenes/s03/bake_r7.py [fox stump giant slope lamp ivy] [check.jpg]"""
import sys,os,shutil,cv2,numpy as np
sys.path.insert(0,'scenes/s03'); cv2.setNumThreads(4)
O='assets/cut/s03/'; B=O+'before_r6/'; os.makedirs(B,exist_ok=True)
def rd(n):
    if not os.path.exists(B+n+'.png'): shutil.copy2(O+n+'.png',B+n+'.png')
    a=cv2.imread(B+n+'.png',-1).astype(np.float32)/255; return a[...,:3].copy(),a[...,3].copy()      # BGR
def wr(n,c,a): cv2.imwrite(O+n+'.png',(np.dstack([c.clip(0,1),a.clip(0,1)])*255+.5).astype(np.uint8)); print(n,flush=True)
G=lambda a,s:cv2.GaussianBlur(a,(0,0),s); ss=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1)); LW=np.array([.11,.59,.30],np.float32)
def noise(sh,s,seed): n=G(np.random.default_rng(seed).normal(size=sh).astype(np.float32),s); return n/n.std()
def lic(L,seed,n=9,s=7.):
    from bake_r4 import lic as f; return f(L,seed,n,s)
FOX=['p_fox_'+k for k in('open_m4','open_2','wide_m16','wide_m14','wide_m11','wide_m10','wide_10','shut_24','shut_34','open_m4_w','open_2_w','wide_m11_w','wide_10_w')]
def pen(m,p0,p1,w,bend=0.,a=1.):
    """one stroke of a pen into a mask of twice the size: thin, full, thin"""
    n=9; t=np.linspace(0,1,n); d=np.subtract(p1,p0); P=np.array(p0)+t[:,None]*d+(4*t*(1-t)*bend)[:,None]*np.array([-d[1],d[0]]); ww=w*(.45+.75*np.sin(np.pi*(.12+.76*t))); q=np.round(P*2*8).astype(int)
    for k in range(n-1): cv2.line(m,tuple(q[k]),tuple(q[k+1]),int(255*a),max(1,int(round(2*ww[k]))),cv2.LINE_AA,3)
def fox():
    """no more felt: flat worn vermilion, a pen contour as strong as the jester's, and shade made only of pen strokes: slanted hatching that hangs on the shadow side, short hairs along the back, fur that follows the body. Strokes are as wide as his on the screen."""
    for i,n in enumerate(FOX):
        if n in SKIP: continue
        c,a=rd(n); H,W=a.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32); mx=c.max(2); inn=cv2.erode((a>.5).astype(np.uint8),np.ones((9,9)))
        if 'shut' in n:      # the lashes go; a heavy lid stays
            k=((mx<.17)&(inn>0)&(X>1380)).astype(np.uint8); m,l,st,ce=cv2.connectedComponentsWithStats(k); j=1+np.argmax([st[q,4] if st[q,2]>45 else 0 for q in range(1,m)]); e=(l==j).astype(np.uint8); arc=cv2.morphologyEx(e,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(11,11))); c=(cv2.inpaint((c*255).astype(np.uint8),cv2.dilate(e,np.ones((9,9))),7,cv2.INPAINT_TELEA)/255.).astype(np.float32); lid=G(arc.astype(np.float32),.9)[...,None].clip(0,1)
        keep=((c[...,1]>.42)|((mx<.17)&(inn>0))).astype(np.uint8); keep=cv2.morphologyEx(keep,cv2.MORPH_OPEN,np.ones((5,5))); near=cv2.dilate(keep,np.ones((25,25))); keep=G(cv2.dilate(keep,np.ones((7,7))).astype(np.float32),1.2)[...,None].clip(0,1)
        if 'shut' in n: near=np.maximum(near,cv2.dilate(arc,np.ones((31,31))))
        base=np.array([.135,.215,.600],np.float32)*(1+.07*noise((H,W),30,9)[...,None]); o=base*(1+.05*lic(np.where(a>.5,c@LW,.0),5,8,6.))[...,None]
        fl=ss(1.75,2.1,noise((H,W),4.5,4)+.55*noise((H,W),22,8))*.42; o=o*(1-fl[...,None])+np.array([.36,.50,.60],np.float32)*fl[...,None]
        sm=G((a>.5).astype(np.float32),3.); solid=(sm>.5).astype(np.uint8); dist,lab=cv2.distanceTransformWithLabels(solid,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL); dm=G(dist,2.); gx=cv2.Sobel(dm,cv2.CV_32F,1,0,ksize=5); gy=cv2.Sobel(dm,cv2.CV_32F,0,1,ksize=5); M=np.zeros((2*H,2*W),np.uint8); g=np.random.default_rng(40)
        at=lambda A,p:A[min(H-1,max(0,int(p[1]))),min(W-1,max(0,int(p[0])))]
        cs,_=cv2.findContours(solid,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE)
        for C in cs:
            if len(C)<300: continue
            C=C[:,0].astype(float); L=len(C); C=np.stack([cv2.GaussianBlur(np.concatenate([C[-40:,k],C[:,k],C[:40,k]])[None].astype(np.float32),(0,0),7)[0,40:-40] for k in(0,1)],1); T=np.roll(C,-6,0)-np.roll(C,6,0); T/=np.hypot(*T.T)[:,None]+1e-6; s=0.
            while s<L:
                p,t=C[int(s)],T[int(s)]; v=np.array([-t[1],t[0]]); v=v if at(solid,p+v*9) else -v; wd=0.
                for r in range(8,170,8):
                    if not at(solid,p+v*r): break
                    wd=r
                sh=float(np.dot(-v,(-.42,.91)))      # the light falls from the upper right: this side of the body lies in shade
                if sh>.05 and wd>14: l=min(wd*.62,16+74*sh*min(1.,wd/110))*g.uniform(.72,1.12); d=v*.80+np.array([.60,-.15]); d/=np.hypot(*d); pen(M,p+v*3,p+v*3+d*l,3.6+1.5*sh,g.normal()*.03+.05,.95); s+=11.5+g.uniform(-1.5,1.5)
                elif wd>46 and p[0]<1500:      # hairs along the back, lying towards the tail
                    d=v*.42+np.array([-.85,.10]); d/=np.hypot(*d); pen(M,p+v*5,p+v*5+d*g.uniform(18,34),3.2,.08,.80); s+=g.uniform(20,34)
                else: s+=9
        for y in np.arange(20,H-20,27.):      # fur: rows of short strokes that run along the body
            for x in np.arange(20,W-20,46.):
                q=np.array([x+(int(y/27)%2)*23+g.normal()*6,y+g.normal()*4]); 
                if at(dist,q)<24 or at(near,q): continue
                d=np.array([-at(gy,q),at(gx,q)]); nn=np.hypot(*d)
                if nn<1e-3: d=np.array([-1.,.12]); nn=1.01
                d=d/nn; d=d if d[0]<0 else -d; d=d*.8+np.array([-.45,.12]); d/=np.hypot(*d); pen(M,q,q+d*g.uniform(20,36),2.9,.07*g.normal()+.05,.62)
        M=cv2.resize(M,(W,H),interpolation=cv2.INTER_AREA).astype(np.float32)/255; M*=(1-G(near.astype(np.float32),4)).clip(0,1); INKC=np.array([.055,.045,.075],np.float32); o=o*(1-.90*M[...,None])+INKC*.90*M[...,None]
        w=8.2+1.9*noise((H,W),24,6); d2=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); ink=ss(w+1.5,w-1.5,d2)*(a>.02); o=o*(1-.93*ink[...,None])+INKC*.8*.93*ink[...,None]
        o=o*(1-keep)+c*np.array([.86,.88,.90],np.float32)*keep
        if 'shut' in n: o=o*(1-lid*.95)+np.array([.04,.03,.04],np.float32)*lid*.95
        wr(n,o,a)
SKIP=[]      # names already done
def stump():
    c,a=rd('p_stump2'); H,W=a.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32); m=ss(1.12,.92,np.hypot((X-610)/245,(Y-320)/185))[...,None]; L=(c@LW)[...,None]; k=1-.62*m*ss(.22,.5,L); wr('p_stump2',c*k*(1-m*np.array([.10,.05,.0],np.float32)),a)
def giant():
    """the near trunk: no straight cuts along its edge, no white patches; bark lines at the size of the other marks"""
    for n in('t_giant','t_giant_g'):
        c,a=rd(n); H,W=a.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32); low=ss(560,760,Y); dx=(noise((H,W),46,2)*7+noise((H,W),13,3)*3.2+noise((H,W),4,4)*1.0)*low; o=cv2.remap(np.dstack([c*a[...,None],a]),X+dx,Y,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE); a2=o[...,3]; c2=o[...,:3]/(a2[...,None]+1e-3); L=c2@LW
        cap=.17 if n=='t_giant' else .20; L2=np.where(L>cap*.6,cap*.6+cap*.6*(1-np.exp(-(L-cap*.6)/(cap*.6))),L); f=(L2+.004)/(L+.004); f=1+(f-1)*low
        if n=='t_giant': bark=cv2.GaussianBlur(np.random.default_rng(5).normal(size=(H,W)).astype(np.float32),(0,0),sigmaX=1.5,sigmaY=15); bark/=bark.std(); bk=cv2.remap(bark,X+noise((H,W),60,6)*14,Y,cv2.INTER_LINEAR)
        c2=c2*(f*np.clip(1+.26*bk*low,.4,1.7))[...,None]; wr(n,c2,a2)
def slope():
    """the ground: the woven smearing of the enlarged panel is taken out, dust is taken out, short brush strokes are put in"""
    for n in('g_slope','g_slope_g'):
        c,a=rd(n); H,W=a.shape; Y,X=np.mgrid[0:H,0:W].astype(np.float32); med=np.dstack([cv2.medianBlur((c[...,i]*255).astype(np.uint8),7) for i in range(3)]).astype(np.float32)/255; sp=G(cv2.dilate((((c-med)@LW)>.085).astype(np.uint8),np.ones((3,3))).astype(np.float32),1)[...,None]; c=c*(1-sp)+med*sp
        am=G(a,9)+1e-3; d=(c-G(c*a[...,None],9)/am[...,None])*a[...,None]; V=cv2.GaussianBlur(d,(0,0),sigmaX=.7,sigmaY=11); c=c-V*.95; d=d-V*.95; Hh=cv2.GaussianBlur(d,(0,0),sigmaX=11,sigmaY=.7); c=c-Hh*.75
        if n=='g_slope':      # strokes in three slants, chosen patch by patch
            r=np.random.default_rng(21); st=np.zeros((H,W),np.float32); q=np.stack([noise((H,W),22,31+i) for i in range(3)]); q=np.exp(2.2*q); q/=q.sum(0)
            for i,an in enumerate((-28,4,31)):
                N=60; k=np.zeros((N+1,N+1),np.float32); L_=9.; t=np.linspace(-L_,L_,60); ang=np.radians(an)
                for u in t: cv2.circle(k,(int(round((N/2+u*np.sin(ang))*8)),int(round((N/2-u*np.cos(ang))*8))),5,1.,-1,cv2.LINE_AA,3)
                k/=k.sum(); f=cv2.filter2D((r.uniform(size=(H,W))>.965).astype(np.float32),-1,k)-cv2.filter2D((r.uniform(size=(H,W))>.965).astype(np.float32),-1,k); st+=q[i]*f/f.std()
        gain=(.115 if n=='g_slope' else .10)*ss(.02,.12,Y/H); c=c*np.clip(1+gain*st,.6,1.55)[...,None]; wr(n,c,a)
def lamp():
    """the lantern plant: solid leaves, dark hearts, pale edges, hatched"""
    for n in('p_lamp2','p_lamp2_g'):
        c,a=rd(n); red=ss(.10,.24,G(c[...,2]-c[...,1],1.2))[...,None]
        if n=='p_lamp2': R=red
        L=c@LW; H,W=a.shape; a2=ss(.25,.6,a); d=cv2.distanceTransform((a>.5).astype(np.uint8),cv2.DIST_L2,5); lf=ss(-1.4,1.6,(L-G(L,22))/.05); v=.055+.20*lf*ss(1.5,7,d); v+=.16*ss(9,4,d)*ss(1.5,3.5,d)*ss(-.6,.8,noise((H,W),9,3)); leaf=np.stack([v*.62,v*1.0,v*.74],-1)
        if n=='p_lamp2': wr(n,leaf*(1-R)+c*np.array([.75,.80,.90],np.float32)*R,a2)
        else: wr(n,(leaf*.9)*(1-R)+c*R*.7,a2)
def ivy():
    """pale scraps of ivy that made chance letters on the bark: the small bright marks sink into the trunk"""
    for t in('t_dl2','t_left2','t_dl'):
        for s in('','_l','_r'):
            c,a=rd(t+s); L=c@LW; top=L-cv2.morphologyEx(L,cv2.MORPH_OPEN,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(17,17))); L2=L-.72*top*ss(.02,.07,top); wr(t+s,c*((L2+.003)/(L+.003))[...,None],a)
if __name__=='__main__':
    al=('fox','stump','giant','slope','lamp','ivy')
    for k in([q for q in sys.argv[1:] if q in al] or al): globals()[k]()
    if sys.argv[-1].endswith('.jpg'):
        R=[]
        for n,b in(('p_fox_shut_34',(1000,150,1900,850)),('p_fox_open_2',(1000,150,1900,850)),('t_giant',None),('g_slope',(1500,700,2200,1276)),('p_lamp2',None),('p_stump2',None)):
            a=cv2.imread(O+n+'.png',-1).astype(np.float32); al=a[...,3:]/255; x=255*(a[...,:3]/255)**.75*al+np.array([90,120,100],np.float32)*(1-al); x=x[b[1]:b[3],b[0]:b[2]] if b else x; k=min(850/x.shape[1],700/x.shape[0]); x=cv2.resize(x,None,fx=k,fy=k,interpolation=cv2.INTER_AREA).clip(0,255).astype(np.uint8); z=np.zeros((700,850,3),np.uint8); z[:x.shape[0],:x.shape[1]]=x; R.append(z)
        cv2.imwrite(sys.argv[-1],np.vstack([np.hstack(R[:3]),np.hstack(R[3:])]))
