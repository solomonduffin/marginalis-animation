"""s21 May, the river. The lower picture of the May page of the Spinola Hours, taken apart and put back in the same place; see NOTES.md.
Every piece keeps its position in 'P' pixels (assets/cut/s21/NAME.json); K turns them into stage units."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import json,math,numpy as np,skia,scene0
DUR=8.5; C='assets/cut/s21/'; L='assets/plates/s21/'; K=.74; CX,CY=1413.,735.; sin,cos=math.sin,math.cos
# ---- clock (poses, seconds) ----
PUSH=.5; GLIDE=(.5,3.9); SIP=(.75,1.375); WALK=1.5; TURN=3.75; WAVE=4.25; LOOK=5.0; ANS=5.125; DOWN=6.375; SWAN=(6.5,8.05)      # critique 1: one thing after the other
NEAR=[('rushC',1640,1452,.9,0,6),('rushB',1742,1436,.8,1,7),('flagA',1846,1414,1.,0,0),('rushB',1948,1398,.8,0,1),('flagB',2046,1384,.98,0,2),('rushA',2150,1368,.82,0,3),('rushC',2226,1360,.9,1,4),('rushA',2300,1346,1.,1,5),('reedA',2700,1272,1.,0,0),('reedB',2430,1288,1.,0,1),('rushB',2560,1280,.9,1,2)]
def T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1.]])
def Rt(d,s=1.,sx=1.): r=math.radians(d); return np.array([[cos(r)*s*sx,-sin(r)*s,0],[sin(r)*s*sx,cos(r)*s,0],[0,0,1.]])
ROOT=np.array([[K,0,-CX*K],[0,K,-CY*K],[0,0,1.]])
def about(px,py,d=0.,dx=0.,dy=0.,s=1.,sx=1.): return T(px+dx,py+dy)@Rt(d,s,sx)@T(-px,-py)
def setup(S):
    S.J={}; S.I={}
    for d in(C,L):
        for f in os.listdir(d):
            if f.endswith('.json'): n=f[:-5]; S.J[n]=json.load(open(d+f)); S.I[n]=S.tex(d+n+'.png')
    scene0.setup(S); S.I['water8']=S.tex(L+'water8.png'); r=np.random.RandomState(8); S.gl8=[]
    # the painter's own hair-fine ripples, cut from his water: where, how large, when they come and go
    for i in range(34):
        k=r.rand(); n,x,y,sc=(('ripD',r.uniform(1300,2150),r.uniform(806,880),r.uniform(.8,1.3)) if k<.30 else ('ripD',r.uniform(2380,2640),r.uniform(930,1190),r.uniform(.9,1.4)) if k<.50 else ('ripC',r.uniform(370,900),r.uniform(1270,1400),r.uniform(.8,1.1)) if k<.66 else ('ripA',r.uniform(560,1500),r.uniform(1385,1440),r.uniform(.8,1.1)))
        S.gl8.append((n,x,y,sc,r.randint(0,24),r.randint(24,33),r.rand()<.5))
def pc(S,n,M=None,z=0,**fx): j=S.J[n]; S.sprite_m(S.I[n],ROOT@(M if M is not None else np.eye(3))@T(j['x'],j['y']),z=z,**fx)
def plane(S,img,ys,zs,x0,y0,w,h,dx=None,cols=2):
    """a painted ground seen in depth: every row has its own distance"""
    xs=np.linspace(0,w,cols); P=np.zeros((len(ys),cols,2)); uv=np.zeros((len(ys),cols,2))
    for i,(y,z) in enumerate(zip(ys,zs)):
        M=S.cammat(z)@ROOT; q=M@np.stack([xs+x0+(dx[i] if dx is not None else 0),np.full(cols,y),np.ones(cols)]); P[i]=np.stack([(q[0]-S.RW/2)/S.ss,(q[1]-S.RH/2)/S.ss],-1); uv[i]=np.stack([xs/w,np.full(cols,(y-y0)/h)],-1)
    S.mesh(img,P,uv=uv,screen=True)
ZL=lambda y: float(np.interp(y,[330,570,790,910],[1500,820,300,190]))
def depth(y): return float(np.interp(y,[790,1290,1490],[300,0,-60]))
# ---- pieces ----
def land(S,p):
    j=S.J['land']; ys=np.unique(np.concatenate([[j['y'],200,330],np.linspace(330,j['y']+j['h'],14)])); plane(S,S.I['land'],ys,[ZL(y) for y in ys],j['x'],j['y'],j['w'],j['h'])
    pc(S,'castle',z=760); pc(S,'barn',z=820)
def leaves(S,p,side,z):
    """handfuls of leaves lift one after the other as the air passes; between two breaths they hang still"""
    pc(S,'crown'+side,z=z)
    for i in range(11):
        j=S.J[f'clump{side}{i}']; cx,cy=j['x']+j['w']/2,j['y']+j['h']/2; q=math.floor((p+rnd(i,side)*.5)*4)/4; u=q*.95-cx/900.+(0 if side=='L' else 1.1); g=max(0.,sin(u*2.1)); k=g*g if q>.3 else 0.
        pc(S,f'clump{side}{i}',about(cx,cy+j['h']*.4,(1.7*k+.35*sin(q*3.1+i)*(q>.3))*(1 if i%2 else .8),3.4*k,1.8*k*(1 if i%3 else -1)),z=z)
def water(S,p):
    ys=np.concatenate([np.linspace(770,1290,44),np.linspace(1300,1490,18)]); a=np.interp(ys,[770,900,1300,1490],[0,.9,2.6,3.6])*(1. if p>.3 else 1.); dx=a*(np.sin(ys*.071-p*2.3)+.6*np.sin(ys*.163+p*3.7+1.)); plane(S,S.I['water8'],ys,[depth(y) for y in ys],0,0,2840,1490,dx=dx)
def glints(S,p,far):
    """soft strokes of silver grey, the painter's: each patch comes in three poses, stays two seconds, goes. Nothing flickers"""
    n=int(round(p*8))
    for f,x,y,sc,ph,per,fl in S.gl8:
        k=(n+ph)%per; o=min(1.,(k+1)/4.,max(0.,(per-6-k)/4.)); j=S.J[f]
        if o>0 and (f=='ripD')==far: S.sprite_m(S.I[f],ROOT@T(x+k*.9,y)@Rt(0,sc,-1 if fl else 1)@T(-j['w']/2,-j['h']/2),z=depth(y),opacity=.62*o,emit=.12)
def vec(S,fn,**fx):
    """S.draw2d with half-transparent colours that stay what they are (draw2d hands them over unmultiplied: grey at half strength comes out pure white)"""
    if not hasattr(S,'_gl'): return S.draw2d(fn,**fx)
    def g(cv):
        z=cv.getBaseLayerSize(); w,h=z.width(),z.height(); sf=skia.Surface(w,h); c=sf.getCanvas(); c.clear(0); c.setMatrix(cv.getTotalMatrix()); fn(c); a=sf.makeImageSnapshot().toarray(colorType=skia.kN32_ColorType).astype(np.uint16); a[...,:3]=(a[...,:3]*a[...,3:]+127)//255; a=np.ascontiguousarray(a.astype(np.uint8))
        cv.writePixels(skia.ImageInfo.Make(w,h,skia.kN32_ColorType,skia.kUnpremul_AlphaType),a.tobytes(),w*4,0,0)
    S.draw2d(g,**fx)
def stroke(cv,pts,w,col):
    q=skia.Path(); q.moveTo(*pts[0])
    for a,b in zip(pts[1:-1],pts[2:]): q.quadTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2)
    q.lineTo(*pts[-1]); cv.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.Color(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
GX,GY=35.,122.
def boat_at(p):
    """(dx,dy,scale,rot) in P pixels: from under the bridge to the painted place"""
    u=ramp(p,*GLIDE); u=1-(1-u)**1.55*(1+.0*u); on=ramp(p,.6,1.3)*(1-.62*ramp(p,3.6,4.6)); r=.75*sin((p-.9)*2.5)*on; return -262+236*u,-17*(1-u)+2.2*sin((p-.9)*2.5+1.2)*on,.945+.055*u,r
def boat_M(p): dx,dy,s,r=boat_at(p); return about(1560,1330,r,dx,dy,s)
def wake(S,p):
    """what the hull does to the water: a soft fan behind the stern, the painter's bow wave in front"""
    at=lambda x,y,m:(lambda q:((q[0]-CX)*K,(q[1]-CY)*K))(m@np.array([x,y,1.])); go_=ramp(p,.75,1.6)*(1-ramp(p,3.6,5.4))
    def dr(cv):
        for i in range(6):
            b=1.0+i*.55; a=p-b
            if 0<=a<2.6 and b<4.0:
                x,y=at(948,1318,boat_M(b)); g=math.floor(a*4)/4/2.6; al=int(105*(1-g)*min(1.,.35+a*1.6))
                for sg in(1,-1): stroke(cv,[(x-30-60*g,y+sg*(3+15*g)+2),(x+4-34*g,y+sg*(6+18*g)*(.6 if sg<0 else 1)),(x+40+8*g,y+sg*(4+9*g)*(.6 if sg<0 else 1)+3)],1.7-.5*g,(206,212,198,al))
    vec(S,dr)
    if go_>0:
        for q,(dx,dy) in enumerate(((0,0),(30,-7))): k=(int(p*8)+q*3)%6; o=(.5,.85,1,1,.85,.5)[k]*go_*(1. if q==0 else .5); pc(S,'bowwave',boat_M(p)@T(dx+k*2.,dy),opacity=o*.95)
def boat(S,p):
    M=boat_M(p); on=ramp(p,.75,1.4); pc(S,'refl8',M,wave=(2.6,52,math.floor(p*4)*1.1*(p>.3),0),opacity=.94)
    glints(S,p,False); wake(S,p); sway=lambda f,ph=0.: sin(p*f+ph); quiet=1-ramp(p,3.6,4.4)
    pc(S,'stern',M@about(700,1035,(1.0*sway(1.9)+.6*sway(3.1,1))*on))
    pu=keys(p,[(0,0),(PUSH,0),(PUSH+.375,-8),(1.5,-8),(2.125,3),(2.5,3),(3.0,-6),(3.375,-6),(3.875,0),(9,0)]); B=M@about(2120,1165,pu)
    pc(S,'hoops8',M); pc(S,'hedge',M@about(1720,1100,.35*sway(1.7,.5)*on)); pc(S,'orange_sh',M); pc(S,'boat',M); pc(S,'oar',M@about(1182,1206,3.2*sway(1.25,.4)*on*quiet))
    pc(S,'boatman8',B); pc(S,'bm_head',B@about(2150,896,-pu*.6+(-5 if p>=LOOK+.5 else 0)))
    # the flute player sways with his tune: one side, hold, the other side, hold
    fl=keys(p,[(0,0),(.75,0),(1.125,3.4),(1.75,3.4),(2.25,-2.6),(2.875,-2.6),(3.375,3.0),(4.,3.0),(4.5,0),(9,0)]); pc(S,'flut',M@about(1540,1290,fl,0,0))
    # he has drunk: a last pull with his head back, then the jug comes down to his knee, and he is pleased
    d=keys(p,[(0,0),(.5,0),(.75,1),(SIP[0]+.375,1),(SIP[1],0),(9,0)]); lo=keys(p,[(0,0),(SIP[1],0),(SIP[1]+.125,.12),(SIP[1]+.25,.42),(SIP[1]+.375,.78),(SIP[1]+.5,1.05),(SIP[1]+.625,1),(9,1)])
    if lo>0: pc(S,'blue_chest',M)
    sl=M@about(1222,1034,-13*d+46*lo); pc(S,'sleeve',sl); hx,hy=1300,1000; W=np.linalg.inv(M)@sl@np.array([hx,hy,1.])
    J_=M@T(W[0]-hx,W[1]-hy)@about(hx,hy,-9*d+44*lo) if lo>0 else M@about(1190,945,-9*d,-6*d,-7*d)
    pc(S,'blue_smile' if lo>.4 else 'blue_head',M@about(1120,985,-9*d+2.0*lo)); pc(S,'jug',J_)
    lady(S,p,M)
    pc(S,'bow',M@about(2500,1050,(1.2*sway(1.7,.8)+.7*sway(2.9))*on)); bottle(S,p,M)
def lady(S,p,M):
    """she plays; when the hand up there is seen she stops, turns her face up to it and lifts her own hand from the strings"""
    n=int(round((p-.5)*8)); play=.5<=p<LOOK-.25; ha=((16,-8,0,0,12,-4,0,0)[n%8]) if play else 0; dy=((6,-7,0,0,5,-3,0,0)[n%8]) if play else 0
    a=keys(p,[(0,-1),(ANS-.001,-1),(ANS,-.35),(ANS+.125,0),(ANS+.25,.45),(ANS+.375,.85),(ANS+.5,1.06),(ANS+.625,1),(DOWN+.375,1),(DOWN+.5,.6),(DOWN+.625,.15),(DOWN+.75,-1),(20,-1)]) if ANS<=p<DOWN+.75 else -1
    if a<=-1: pc(S,'lady_hand',M@about(1762,1088,ha,0,dy))
    elif a<0: pc(S,'lady_hand',M@about(1762,1088,-26,-4,-22))
    k=LOOK
    if p<1.0: f,hr,hx,hy='lady_head',0,0,0
    elif p<k-.125: f,hr,hx,hy='lady_dn',4.0 if p>=1.125 else 2.,0,2.5
    elif p<k: f,hr,hx,hy='lady_head',1.,0,0
    elif p<k+.125: f,hr,hx,hy='lady_t1',-3.,-1,-1
    elif p<k+.25: f,hr,hx,hy='lady_t2',-7.,-3,-3
    else: f,hr,hx,hy='lady_t2',-10.5,-5,-5
    if p>=k: pc(S,'lady_sh',M)
    pc(S,f,M@about(1832,960,hr,hx,hy))
    if a>=0:
        w=5*(int(round((p-ANS)*8))//2%2*2-1) if ANS+.875<=p<ANS+1.4 else 0; pc(S,'lady_cuff',M); pc(S,'lady_arm',M@about(1722,1118,62*(1-a)-7+w,0,0))
def bottle(S,p,M):
    """on its string from the gunwale, its foot in the water; the start of the boat sets it swinging"""
    a=0. if p<.75 else 13*math.exp(-(p-.75)*.42)*sin((p-.75)*3.5); LX,LY=1711,1213; D=30; Q=M@about(LX,LY,a); at=lambda m,x,y:(lambda q:((q[0]-CX)*K,(q[1]-CY)*K))(m@np.array([x,y,1.])); s0,s1=at(M,LX-1,LY-4),at(Q,LX+3,LY+D+6)
    vec(S,lambda cv:(stroke(cv,[s0,((s0[0]+s1[0])/2,(s0[1]+s1[1])/2),s1],3.2,(38,30,26,255)),stroke(cv,[s0,((s0[0]+s1[0])/2,(s0[1]+s1[1])/2),s1],1.3,(196,160,88,255))))
    j=S.J['bottle']; S.sprite_m(S.I['bottle'],ROOT@Q@T(j['x'],j['y']+D),crop=(0,0,1,.86),shadow=.35,shadow_off=(4,3),shadow_blur=4)
    c=at(M,1712-1.3*a,1352)
    def ring(cv):
        cv.save(); cv.translate(*c); wt=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.55))
        wt.setColor(skia.Color(58,60,58,130)); wt.setStrokeWidth(3.); cv.drawArc(skia.Rect.MakeXYWH(-29,-5,58,11),12,150,False,wt)
        for i in range(2):
            g=math.floor((((p-1.)*.62+i/2.)%1.)*8)/8 if p>=1. else (.0 if i else .15); al=int(135*(1-g)*(1 if p>=1 else .7)); wt.setColor(skia.Color(208,214,200,al)); wt.setStrokeWidth(1.7-.5*g); r=32+30*g; q=skia.Rect.MakeXYWH(-r,-r*.2+1,2*r,r*.40); cv.drawArc(q,14+20*i,52,False,wt); cv.drawArc(q,86+12*i,64,False,wt); cv.drawArc(q,200,30*(1-g)+6,False,wt)
        cv.restore()
    vec(S,ring)
RAIL=([0,45,100,200,330,430,500,600,690,845,1080,1210],[735,722,702,677,652,640,636,644,628,615,622,630])      # top of the near parapet; riders sink and rise with it
def riders(S,p):
    z=265; road=lambda x: float(np.interp(x,[0,200,330,430,560,2000],[58,30,8,0,-4,-6]))
    def go(x0,t0,t1,d):
        """offset, lift, on, step: a walk of d px that ends on a standing pose; the horse goes down on one leg and up on the next"""
        u=float(np.clip((p-t0)/(t1-t0),0,1)); w=0<u<1; u=u*u*(3-2*u)*.4+u*.6; X=d[1]+(d[0]-d[1])*u; f=(p-t0)*1.5; return X,road(x0+X)+(-6.5*abs(sin(f*math.pi)) if w else 0),(1 if w else 0),f*math.pi
    A,B,D=go(430,WALK,3.625,(6,176)),go(690,WALK+.375,3.25,(122,170)),go(990,WALK+.75,3.375,(74,142))
    def hoof(n,M,px,py,q,on):
        up=max(0.,sin(q))*on; pc(S,n,M@about(px,py,-26*up,-13*up+7*on*sin(q+1.5),-24*up),z=z)
    M=T(D[0],D[1]*.8+3)@about(990,625,2.4*sin(D[3])*D[2]); pc(S,'footman8',M,z=z)
    MA=T(A[0],A[1]+3); MB=T(B[0],B[1]+3)
    b2=MB@about(690,625,1.3*sin(B[3])*B[2]); nod=(6.*sin(B[3]+.5) if B[2] else 1.5*(sin(p*1.3)>.55)); a1=MA@about(430,625,1.4*sin(A[3])*A[2])
    hoof('hoof1',MA,346,612,A[3]+.6,A[2]); pc(S,'horse1b',a1,z=z)
    hoof('hoof2',MB,596,612,B[3]+.6,B[2]); pc(S,'rider2b',b2,z=z); pc(S,'horse2_head',b2@about(568,428,nod),z=z)
    nod=(6.5*sin(A[3]+.4) if A[2] else 4.*(sin(p*1.1+.9)>.80)); pc(S,'horse1_head',a1@about(290,446,nod),z=z)
    b=a1@about(450,560,-1.8*sin(A[3]+.6)*A[2]+(2.5 if p>=TURN+.25 else 0))
    # the greeting: the hand leaves the reins, passes before the chest and goes up; held; back to the reins
    g=keys(p,[(0,0),(WAVE-.001,0),(WAVE,1),(WAVE+.125,2),(WAVE+.25,3),(WAVE+.375,4),(WAVE+.5,5),(WAVE+.625,6),(DOWN,6),(DOWN+.125,4),(DOWN+.25,2),(DOWN+.375,1),(DOWN+.5,0),(20,0)]); g=int(round(g))
    if g>=3:
        ang={3:74,4:54,5:32,6:39}[g]; 
        if g==6 and WAVE+.75<=p<DOWN-.75: ang+=(8 if int(round((p-WAVE)*8))//2%2 else -7)
        S.sprite_m(S.I['greet'],ROOT@b@T(478,420)@Rt(ang,1.)@T(-GX,-GY),z=z)
    pc(S,'rider1b',b,z=z)
    if g<3: pc(S,'r1_rein',b@about(472,480,(0,26,62)[g]),z=z)
    fa=b@about(376,404,(2.2*sin(A[3]+1.) if A[2] else 0)); fw=(1,1.3,.85,1.25,.95)[int(p*8)%5] if WAVE+.125<=p<WAVE+.75 else 1.; pc(S,'falcon',fa@np.array([[1,0,0],[0,fw,368*(1-fw)],[0,0,1.]]),z=z,tint=(1.22,1.2,1.2)); pc(S,'r1_arm',fa,z=z)
    k=int(round((p-TURN)*8)); n,ro=(('r1_head',0.) if k<0 else ('r1_h1',0.) if k==0 else ('r1_h2',1.) if k==1 else ('r1_h3',3.) if k==2 else ('r1_h4',5.)); pc(S,n,b@about(436,388,ro),z=z)
def swan_x(p): return 92+350*ramp(p,*SWAN)
def swan(S,p):
    if p<SWAN[0]: return
    u=ramp(p,*SWAN); x=swan_x(p); y=1304+16*u; sk=.72; n=('swanB','swanC','swanB','swanA')[int((p-SWAN[0])/.375)%4] if p<SWAN[1] else 'swanA'
    X=lambda M,**k: S.sprite_m(S.I[n],ROOT@M@T(-72,-149),z=40,**k)
    X(T(x,y-2)@Rt(0,sk,-1)@np.diag([1,-.72,1.]),opacity=.34,wave=(3.,34,math.floor(p*4)*1.7,0),tint=(.86,.92,.90)); X(T(x,y)@Rt(0,sk,-1),tint=(1.,1.01,1.02))
    def dr(cv):
        cx,cy=(x-CX)*K,(y-CY)*K; m=1-ramp(p,7.7,8.4)*.7
        for a_,b_,c_,w,o in(((-40,-1),(-4,4),(40,-1),2.2,120),((-74,3),(-48,7),(-20,6),1.6,95),((-96,-2),(-70,2),(-44,1),1.4,70)): stroke(cv,[(cx+a_[0],cy+a_[1]),(cx+b_[0],cy+b_[1]),(cx+c_[0],cy+c_[1])],w,(206,212,200,int(o*m)))
    vec(S,dr,z=40)
def front(S,p):
    pc(S,'meadow',z=-60); pc(S,'bank',z=-60)
    for n,x,y,s,f,i in NEAR:
        j=S.J[n]; a=2.6*max(0,sin(p*1.9-x/420.+i*.4))**2+.7*sin(math.floor(p*4)/4*2.7+i)*(p>.3); S.sprite_m(S.I[n],ROOT@T(x,y+4)@Rt(a,s,-1 if f else 1)@T(-j['w']/2,-j['h']+4),z=-60)
def draw(S,t):
    """frame 0 is the page of the book, exactly (s01 dives into it); in the first half second, before anything moves, the painted page wakes: the water takes light, the bower fills, the flags stand on the bank"""
    p=step(t); u=ramp(t,.5,8.0); w=ramp(t,1/24.,.5); mix=lambda a,b: a+(b-a)*w; S.camera(22*u,3*u,40*u); S.post.update(vig=.16,bloom=.45,paper=mix(.28,.22),gain=(mix(1.20,1.19),1.155,mix(1.12,1.125)),sat=mix(1.07,1.09),contrast=mix(1.03,1.04))
    if w<=0: scene0.paint(S); return
    water(S,p); glints(S,p,True); land(S,p); leaves(S,p,'L',560); pc(S,'crownfix',z=560); pc(S,'crownfix2',z=560); riders(S,p); pc(S,'bridge8',z=250); swan(S,p); j=S.J['bridge8']; S.sprite_m(S.I['bridge8'],ROOT@T(j['x'],j['y']),z=250,crop=(0,0,(191-j['x'])/j['w'],1))
    leaves(S,p,'R',240); boat(S,p); front(S,p)
    if w<1:
        with S.group(opacity=1-w): scene0.paint(S)
