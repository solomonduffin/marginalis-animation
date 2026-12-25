"""s21 May, the river. The lower picture of the May page of the Spinola Hours, taken apart and put back in the same place; see NOTES.md.
Every piece keeps its position in 'P' pixels (assets/cut/s21/NAME.json); K turns them into stage units."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import json,math,numpy as np,skia,scene0
DUR=8.5; C='assets/cut/s21/'; L='assets/plates/s21/'; K=.74; CX,CY=1413.,735.; sin,cos=math.sin,math.cos
# ---- clock (poses, seconds) ----
PUSH=.625; GLIDE=(.5,3.9); WALK=1.5; TURN=3.75; WAVE=4.25; LOOK=5.0; ANS=5.125; DOWN=6.375; SWAN=(6.5,8.05)      # one thing after the other; frame 0 is the page of the book
NEAR=scene0.NEAR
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
def plane(S,img,ys,zs,x0,y0,w,h,dx=None,cols=2,**fx):
    """a painted ground seen in depth: every row has its own distance"""
    xs=np.linspace(0,w,cols); P=np.zeros((len(ys),cols,2)); uv=np.zeros((len(ys),cols,2))
    for i,(y,z) in enumerate(zip(ys,zs)):
        M=S.cammat(z)@ROOT; q=M@np.stack([xs+x0+(dx[i] if dx is not None else 0),np.full(cols,y),np.ones(cols)]); P[i]=np.stack([(q[0]-S.RW/2)/S.ss,(q[1]-S.RH/2)/S.ss],-1); uv[i]=np.stack([xs/w,np.full(cols,(y-y0)/h)],-1)
    S.mesh(img,P,uv=uv,screen=True,**fx)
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
def wake_up(p): return ramp(p,0.,2.)
def old(S,fn):
    """the bright dashes of frame 0 do not vanish at once: they fade while the boat still lies at rest"""
    o=1-ramp(S.now,0.,.5)
    if o>0:
        with S.group(opacity=o): fn()
def water(S,p):
    ys=np.concatenate([np.linspace(770,1290,44),np.linspace(1300,1490,18)]); a=np.interp(ys,[770,900,1300,1490],[0,.9,2.6,3.6])*(1. if p>.3 else 1.); dx=a*(np.sin(ys*.071-p*2.3)+.6*np.sin(ys*.163+p*3.7+1.)); [plane(S,S.I[n],ys,[depth(y) for y in ys],0,0,2840,1490,dx=dx,opacity=o) for n,o in(('water',1.),('water8',wake_up(p))) if o>0]
def glints(S,p,far):
    """soft strokes of silver grey, the painter's: each patch comes in three poses, stays two seconds, goes. Nothing flickers"""
    n=int(round(p*8))
    for f,x,y,sc,ph,per,fl in S.gl8:
        k=(n+ph)%per; o=min(1.,(k+1)/4.,max(0.,(per-6-k)/4.)); j=S.J[f]
        if o>0 and (f=='ripD')==far: S.sprite_m(S.I[f],ROOT@T(x+k*.9,y)@Rt(0,sc,-1 if fl else 1)@T(-j['w']/2,-j['h']/2),z=depth(y),opacity=.62*o*wake_up(p),emit=.12)
def vec(S,name,fn,**fx):
    """S.draw2d with half-transparent colours that stay what they are (draw2d hands them over unmultiplied: grey at half strength comes out pure white).
    Each drawing is made once per pose and kept until the next pose; only the part of the canvas that holds strokes is converted"""
    if not hasattr(S,'_gl'): return S.draw2d(fn,**fx)
    key=('s21',name,step(S.now))
    for k in [k for k in S._d2 if isinstance(k[1],tuple) and k[1][:2]==key[:2] and k[1]!=key]: S._d2.pop(k).release()
    S.draw2d(lambda cv: straight(cv,fn),key=key,**fx)
def straight(cv,fn):
    z=cv.getBaseLayerSize(); w,h=z.width(),z.height(); sf=skia.Surface(w,h); c=sf.getCanvas(); c.clear(0); c.setMatrix(cv.getTotalMatrix()); fn(c); a=sf.makeImageSnapshot().toarray(colorType=skia.kN32_ColorType)
    ys=np.flatnonzero(a[...,3].any(1)); xs=np.flatnonzero(a[...,3].any(0))
    if not len(ys): return
    x0,x1,y0,y1=int(xs[0]),int(xs[-1])+1,int(ys[0]),int(ys[-1])+1; a=a[y0:y1,x0:x1].astype(np.uint16); a[...,:3]=(a[...,:3]*a[...,3:]+127)//255; a=np.ascontiguousarray(a.astype(np.uint8))
    cv.writePixels(skia.ImageInfo.Make(x1-x0,y1-y0,skia.kN32_ColorType,skia.kUnpremul_AlphaType),a.tobytes(),(x1-x0)*4,x0,y0)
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
    vec(S,'wake',dr)
    if go_>0:
        for q,(dx,dy) in enumerate(((0,0),(30,-7))): k=(int(p*8)+q*3)%6; o=(.5,.85,1,1,.85,.5)[k]*go_*(1. if q==0 else .5); pc(S,'bowwave',boat_M(p)@T(dx+k*2.,dy),opacity=o*.95)
def boat(S,p):
    M=boat_M(p); on=ramp(p,.75,1.4); w=wake_up(p); pc(S,'refl',M,wave=(3.2,46,math.floor(p*4)*1.3,0),opacity=.50*(1-w)); pc(S,'refl8',M,wave=(2.6,52,math.floor(p*4)*1.1*(p>.3),0),opacity=.94*w)
    glints(S,p,False); old(S,lambda: scene0.wake(S,0.)); wake(S,p); sway=lambda f,ph=0.: sin(p*f+ph); quiet=1-ramp(p,3.6,4.4)
    pc(S,'stern',M@about(700,1035,(1.0*sway(1.9)+.6*sway(3.1,1))*on))
    pu=keys(p,[(0,0),(PUSH,0),(PUSH+.375,-5),(1.75,-5),(2.5,0),(9,0)]); B=M@about(2120,1165,pu)
    pc(S,'hoops8',M,opacity=w); pc(S,'hedge',M,opacity=w); pc(S,'orange_sh',M,opacity=w); pc(S,'boat',M); pc(S,'oar',M@about(1182,1206,3.2*sway(1.25,.4)*on*quiet))
    pc(S,'boatman8',B); h=S.J['new_head']; S.sprite_m(S.I['new_head'],ROOT@B@T(2168,892)@Rt(-pu*.5,.80)@T(-88,-(h['h']-52)))
    # the flute player sways with his tune: one side, hold, the other side, hold
    fl=keys(p,[(0,0),(.75,0),(1.25,2.4),(1.875,2.4),(2.5,-1.8),(3.125,-1.8),(3.75,0),(9,0)]); pc(S,'flut',M@about(1540,1290,fl))
    # he drinks: head, jug and arm go back together, as painted, the spout at his lips; one long pull
    D=M@about(1150,1015,keys(p,[(0,0),(1.0,0),(1.375,-5),(2.375,-5),(2.875,0),(9,0)])); pc(S,'sleeve',D); pc(S,'blue_head',D); pc(S,'jug',D)
    lady(S,p,M)
    pc(S,'bow',M@about(2500,1050,(1.2*sway(1.7,.8)+.7*sway(2.9))*on)); bottle(S,p,M); old(S,lambda: scene0.bottle(S,0.,M))
def lady(S,p,M):
    """she plays; when the hand up there is seen she stops, lifts her head a little and her own hand from the strings. Her head is the painter's, only tilted"""
    n=int(round((p-.5)*8)); play=.5<=p<LOOK-.25; ha=((12,-6,0,0,9,-3,0,0)[n%8]) if play else 0; dy=((4,-5,0,0,3,-2,0,0)[n%8]) if play else 0
    a=keys(p,[(0,-1),(ANS-.001,-1),(ANS,-.35),(ANS+.125,0),(ANS+.25,.45),(ANS+.375,.85),(ANS+.5,1.04),(ANS+.625,1),(DOWN+.125,1),(DOWN+.25,.6),(DOWN+.375,.15),(DOWN+.5,-1),(20,-1)]) if ANS<=p<DOWN+.5 else -1
    if a<=-1: pc(S,'lady_hand',M@about(1762,1088,ha,0,dy))
    elif a<0: pc(S,'lady_hand',M@about(1762,1088,-26,-4,-22))
    hr=keys(p,[(0,0),(1.,0),(1.25,3.),(LOOK-.25,3.),(LOOK,0),(LOOK+.375,-6.5),(20,-6.5)])
    if hr<-2: pc(S,'lady_sh',M)
    pc(S,'lady_head',M@about(1832,960,hr,min(0,hr)*.4,min(0,hr)*.4))
    if a>=0: pc(S,'lady_cuff',M); pc(S,'lady_arm',M@about(1722,1118,62*(1-a)-7))
def bottle(S,p,M):
    """on its string from the gunwale, its foot in the water; the start of the boat sets it swinging"""
    a=0. if p<.75 else 13*math.exp(-(p-.75)*.42)*sin((p-.75)*3.5); LX,LY=1711,1213; D=30; Q=M@about(LX,LY,a); at=lambda m,x,y:(lambda q:((q[0]-CX)*K,(q[1]-CY)*K))(m@np.array([x,y,1.])); s0,s1=at(M,LX-1,LY-4),at(Q,LX+3,LY+D+6)
    vec(S,'string',lambda cv:(stroke(cv,[s0,((s0[0]+s1[0])/2,(s0[1]+s1[1])/2),s1],3.2,(38,30,26,255)),stroke(cv,[s0,((s0[0]+s1[0])/2,(s0[1]+s1[1])/2),s1],1.3,(196,160,88,255))))
    j=S.J['bottle']; S.sprite_m(S.I['bottle'],ROOT@Q@T(j['x'],j['y']+D),crop=(0,0,1,.86),shadow=.35,shadow_off=(4,3),shadow_blur=4)
    c=at(M,1712-1.3*a,1352)
    def ring(cv):
        cv.save(); cv.translate(*c); wt=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap,MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,.55))
        wt.setColor(skia.Color(58,60,58,130)); wt.setStrokeWidth(3.); cv.drawArc(skia.Rect.MakeXYWH(-29,-5,58,11),12,150,False,wt)
        for i in range(2):
            g=math.floor((((p-1.)*.62+i/2.)%1.)*8)/8 if p>=1. else (.0 if i else .15); al=int(135*(1-g)*(1 if p>=1 else .7)); wt.setColor(skia.Color(208,214,200,al)); wt.setStrokeWidth(1.7-.5*g); r=32+30*g; q=skia.Rect.MakeXYWH(-r,-r*.2+1,2*r,r*.40); cv.drawArc(q,14+20*i,52,False,wt); cv.drawArc(q,86+12*i,64,False,wt); cv.drawArc(q,200,30*(1-g)+6,False,wt)
        cv.restore()
    vec(S,'ring',ring)
RAIL=([0,45,100,200,330,430,500,600,690,845,1080,1210],[735,722,702,677,652,640,636,644,628,615,622,630])      # top of the near parapet; riders sink and rise with it
def riders(S,p):
    z=265; road=lambda x: float(np.interp(x,[0,200,330,430,560,2000],[58,30,8,0,-4,-6]))
    def go(x0,t0,t1,d,beat=None):
        """offset, lift, on, step: a walk of d px that ends on a standing pose; the horse goes down on one leg and up on the next"""
        u=float(np.clip((p-t0)/(t1-t0),0,1)); w=0<u<1; u=u*u*(3-2*u)*.4+u*.6; X=d[1]+(d[0]-d[1])*u; f=(p-(beat or t0))*1.5; return X,road(x0+X)+(-6.5*abs(sin(f*math.pi)) if w else 0),(1 if w else 0),f*math.pi
    # the two horses keep the painter's distance (the brown one covers the hind part of the white one, which was never painted) and all three end where he painted them
    A,B,D=go(430,WALK,3.625,(6,176)),go(690,WALK+.125,3.75,(0,170),beat=WALK+.375),go(990,WALK+.25,3.625,(34,142))
    def hoof(n,M,px,py,q,on):
        up=max(0.,sin(q))*on; pc(S,n,M@about(px,py,-26*up,-13*up+7*on*sin(q+1.5),-24*up),z=z)
    M=T(D[0],D[1]*.8+3)@about(990,625,2.4*sin(D[3])*D[2]); pc(S,'footman8',M,z=z)
    MA=T(A[0],A[1]+3); MB=T(B[0],B[1]+3)
    b2=MB@about(690,625,1.3*sin(B[3])*B[2]); nod=(6.*sin(B[3]+.5) if B[2] else 1.5*(sin(p*1.3)>.55)); a1=MA@about(430,625,1.4*sin(A[3])*A[2])
    hoof('hoof1',MA,346,612,A[3]+.6,A[2]); pc(S,'horse1c',a1,z=z)
    hoof('hoof2',MB,596,612,B[3]+.6,B[2]); pc(S,'rider2b',b2,z=z); pc(S,'horse2_head',b2@about(568,428,nod),z=z)
    nod=(6.5*sin(A[3]+.4) if A[2] else 4.*(sin(p*1.1+.9)>.80)); pc(S,'horse1_head',a1@about(290,446,nod),z=z)
    b=a1@about(450,560,-1.8*sin(A[3]+.6)*A[2]+(2. if p>=TURN+.25 else 0))
    # the greeting: the hand leaves the reins, passes before the chest and goes up; held; back to the reins
    g=keys(p,[(0,0),(WAVE-.001,0),(WAVE,1),(WAVE+.125,2),(WAVE+.25,3),(WAVE+.375,4),(WAVE+.5,5),(WAVE+.625,6),(DOWN,6),(DOWN+.125,4),(DOWN+.25,2),(DOWN+.375,1),(DOWN+.5,0),(20,0)]); g=int(round(g))
    if g>=3:
        ang={3:58,4:46,5:32,6:39}[g]; 
        if g==6 and WAVE+.875<=p<WAVE+1.375: ang+=(9 if p<WAVE+1.125 else -5)
        S.sprite_m(S.I['greet'],ROOT@b@T(478,420)@Rt(ang,1.)@T(-GX,-GY),z=z)
    pc(S,'rider1b',b,z=z)
    if g<3: pc(S,'r1_rein',b@about(472,480,(0,26,62)[g]),z=z)
    fa=b@about(376,404,(2.2*sin(A[3]+1.) if A[2] else 0)); fw=(1,1.3,.85,1.25,.95)[int(p*8)%5] if WAVE+.125<=p<WAVE+.75 else 1.; pc(S,'falcon',fa@np.array([[1,0,0],[0,fw,368*(1-fw)],[0,0,1.]]),z=z); pc(S,'r1_arm',fa,z=z)
    pc(S,'r1_head',b@about(436,388,keys(p,[(0,0),(TURN,0),(TURN+.375,6),(20,6)])),z=z)
def swan_x(p): return 92+350*ramp(p,*SWAN)
def swan(S,p):
    if p<SWAN[0]: return
    u=ramp(p,*SWAN); x=swan_x(p); y=1304+16*u; sk=.72; n='swanA'
    X=lambda M,**k: S.sprite_m(S.I[n],ROOT@M@T(-72,-149),z=40,**k)
    X(T(x,y-2)@Rt(0,sk,-1)@np.diag([1,-.72,1.]),opacity=.34,wave=(3.,34,math.floor(p*4)*1.7,0),tint=(.86,.92,.90)); X(T(x,y)@Rt(0,sk,-1),tint=(1.,1.01,1.02))
    def dr(cv):
        cx,cy=(x-CX)*K,(y-CY)*K; m=1-ramp(p,7.7,8.4)*.7
        for a_,b_,c_,w,o in(((-40,-1),(-4,4),(40,-1),2.2,120),((-74,3),(-48,7),(-20,6),1.6,95),((-96,-2),(-70,2),(-44,1),1.4,70)): stroke(cv,[(cx+a_[0],cy+a_[1]),(cx+b_[0],cy+b_[1]),(cx+c_[0],cy+c_[1])],w,(206,212,200,int(o*m)))
    vec(S,'swan',dr,z=40)
def front(S,p):
    pc(S,'meadow',z=-60)
    for n,x,y,s,f,i in NEAR:
        j=S.J[n]; a=2.6*max(0,sin(p*1.9-x/420.+i*.4))**2+.7*sin(math.floor(p*4)/4*2.7+i)*(p>.3); S.sprite_m(S.I[n],ROOT@T(x,y+4)@Rt(a,s,-1 if f else 1)@T(-j['w']/2,-j['h']+4),z=-60)
def draw(S,t):
    """frame 0 is the page of the book, exactly as s01 dives into it. What had to be repaired in water and bower comes up slowly in the first two seconds, while the boat begins to move"""
    p=step(t); u=ramp(t,.4,8.0); S.camera(22*u,3*u,40*u); S.post.update(vig=.16,bloom=.45,paper=.28,gain=(1.20,1.155,1.12),sat=1.07,contrast=1.03)
    S.now=t
    if t<1/48.: scene0.paint(S); return
    w=wake_up(p); water(S,p); old(S,lambda: scene0.glints(S,0.)); glints(S,p,True); land(S,p); leaves(S,p,'L',560); pc(S,'crownfix',z=560); pc(S,'crownfix2',z=560,opacity=w); riders(S,p); br=S.J['bridge8']; strip=dict(z=250,crop=(0,0,(191-br['x'])/br['w'],1)); o=S.J['bridge']
    pc(S,'bridge',z=250); pc(S,'bridge8',z=250,opacity=w); swan(S,p); S.sprite_m(S.I['bridge'],ROOT@T(o['x'],o['y']),z=250,crop=(0,0,(191-o['x'])/o['w'],1)); S.sprite_m(S.I['bridge8'],ROOT@T(br['x'],br['y']),opacity=w,**strip)
    leaves(S,p,'R',240); boat(S,p); front(S,p)
