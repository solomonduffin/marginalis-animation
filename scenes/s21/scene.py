"""s21 May, the river. The lower picture of the May page of the Spinola Hours, taken apart and put back in the same place; see NOTES.md.
Every piece keeps its position in 'P' pixels (assets/cut/s21/NAME.json); K turns them into stage units."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
import json,math,numpy as np,skia
DUR=7.5; C='assets/cut/s21/'; L='assets/plates/s21/'; K=.74; CX,CY=1413.,735.; sin,cos=math.sin,math.cos
# ---- clock (poses, seconds) ----
PUSH=.5; GLIDE=(.75,5.25); SIP=(1.5,2.625,3.0); WALK=2.0; TURN=4.0; WAVE=4.25; LOOK=4.75; DOWN=5.875; SWAN=(4.875,7.1)
NEAR=[('reedA',2700,1272,1.,0,0),('reedB',2430,1288,1.,0,1),('reedA',1862,1416,.86,1,2),('reedB',1985,1392,1.1,1,3),('reedA',2196,1366,.62,0,4),('reedB',2262,1354,.9,0,5)]
def T(x,y): return np.array([[1,0,x],[0,1,y],[0,0,1.]])
def Rt(d,s=1.,sx=1.): r=math.radians(d); return np.array([[cos(r)*s*sx,-sin(r)*s,0],[sin(r)*s*sx,cos(r)*s,0],[0,0,1.]])
ROOT=np.array([[K,0,-CX*K],[0,K,-CY*K],[0,0,1.]])
def about(px,py,d=0.,dx=0.,dy=0.,s=1.,sx=1.): return T(px+dx,py+dy)@Rt(d,s,sx)@T(-px,-py)
def setup(S):
    S.J={}; S.I={}
    for d in(C,L):
        for f in os.listdir(d):
            if f.endswith('.json'): n=f[:-5]; S.J[n]=json.load(open(d+f)); S.I[n]=S.tex(d+n+'.png')
    S.I['water']=S.tex(L+'water.png'); r=np.random.RandomState(8); S.gl=[]
    # where the water catches the light: long thin strokes like the painter's own
    for i in range(260):
        k=r.rand(); x,y=((r.uniform(1260,2330),r.uniform(800,890)) if k<.22 else (r.uniform(660,800),r.uniform(1180,1440)) if k<.42 else (r.uniform(196,280),r.uniform(1190,1440)) if k<.50 else (r.uniform(2200,2720),r.uniform(930,1250)) if k<.75 else (r.uniform(300,1700),r.uniform(1230,1450)))
        S.gl.append((x,y,r.uniform(26,74)*(.55+.6*(y-780)/600),r.randint(0,14),r.randint(12,19),r.uniform(-2.2,2.2),r.rand()))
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
    ys=np.concatenate([np.linspace(770,1290,44),np.linspace(1300,1490,18)]); a=np.interp(ys,[770,900,1300,1490],[0,.9,2.6,3.6])*(1. if p>.3 else 1.); dx=a*(np.sin(ys*.071-p*2.3)+.6*np.sin(ys*.163+p*3.7+1.)); plane(S,S.I['water'],ys,[depth(y) for y in ys],0,0,2840,1490,dx=dx)
def glints(S,p,near=False):
    """short bright strokes: drawn, each one opens in two poses, stays, closes. Nothing slides"""
    n=int(round(p*8)); out=[]
    for x,y,l,ph,per,b,c in S.gl:
        k=(n+ph)%per; o=(0,.45,.85,1.,1.,1.,.8,.4)[k] if k<8 else 0
        if p>=SWAN[0]+.6 and abs(x-swan_x(p)-20)<95 and 1190<y<1312: continue      # no stroke may touch the swan's neck or beak
        if o: M=S.cammat(depth(y))@ROOT; q=M@np.array([x+2.5*(k-3),y,1]); out.append(((q[0]-S.RW/2)/S.ss,(q[1]-S.RH/2)/S.ss,l*o*K,b*K,c))
    def dr(cv,hot):
        for x,y,l,b,c in out:
            if (c>.55)!=hot: continue
            q=skia.Path(); q.moveTo(x-l/2,y); q.quadTo(x-l*.1,y+b*1.6,x+l/2,y+b*.4); q.quadTo(x-l*.05,y+b*1.6+.8,x-l/2,y); q.close(); cv.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.Color(248,245,226,225 if hot else 125),Style=skia.Paint.kStrokeAndFill_Style,StrokeWidth=.25))
    S.draw2d(lambda cv: dr(cv,False),screen=True); S.draw2d(lambda cv: dr(cv,True),screen=True,emit=.55)
def stroke(cv,pts,w,col):
    q=skia.Path(); q.moveTo(*pts[0])
    for a,b in zip(pts[1:-1],pts[2:]): q.quadTo(a[0],a[1],(a[0]+b[0])/2,(a[1]+b[1])/2)
    q.lineTo(*pts[-1]); cv.drawPath(q,skia.Paint(AntiAlias=True,Color=skia.Color(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap))
def boat_at(p):
    """(dx,dy,scale,rot) in P pixels: from under the bridge to the painted place"""
    u=ramp(p,*GLIDE); u=1-(1-u)**1.55*(1+.0*u); on=ramp(p,.7,1.4)*(1-.55*ramp(p,4.8,6.6)); r=.55*sin((p-.9)*2.5)*on; return -262+236*u,-17*(1-u)+2.2*sin((p-.9)*2.5+1.2)*on,.945+.055*u,r
def boat_M(p): dx,dy,s,r=boat_at(p); return about(1560,1330,r,dx,dy,s)
def wake(S,p):
    """rings and strokes that stay behind on the water where the stern has been, and small ones along the planks"""
    M=boat_M(p); at=lambda x,y,m=M:(lambda q:((q[0]-CX)*K,(q[1]-CY)*K))(m@np.array([x,y,1.]))
    def dr(cv):
        for i in range(9):                                              # behind the stern: pairs of strokes that open like a fan
            b=1.0+i*.5; a=p-b
            if 0<=a<2.6 and b<5.1:
                m=boat_M(b); x,y=at(930,1300,m); g=a/2.6; al=int(150*(1-g)**.9); w=1.1*(1-.4*g)
                for sg in(1,-1): n=3 if a>1.2 else 1; [stroke(cv,[(x-26-64*g-34*k*g,y+sg*(4+21*g)*(.55 if sg<0 else 1)-3*k),(x+6-30*g,y+sg*(8+26*g)*(.55 if sg<0 else 1)),(x+44+30*g-20*k,y+sg*(5+13*g)*(.55 if sg<0 else 1)+4)],w,(236,238,224,al)) for k in range(1)]
        for i in range(16):                                              # along the waterline
            k=(int(p*8)+i*5)%11; x0=1010+i*82+7*k*(.3 if i%2 else -.3); 
            if k<7: o=(.5,.9,1,1,1,.8,.4)[k]; yb=float(np.interp(x0,[1000,1088,1323,1765,2059,2294],[1312,1341,1352,1347,1300,1200])); a=at(x0-34*o,yb+6+3*(i%3)); b=at(x0+34*o,yb+4+3*(i%3)); c=((a[0]+b[0])/2,(a[1]+b[1])/2+2.4); stroke(cv,[a,c,b],1.05,(228,228,216,170))
        n=ramp(p,.75,1.5)*(1-ramp(p,4.5,5.7))
        if n>0:                                                          # the bow pushes a few curls ahead
            for i in range(6):
                k=(int(p*8)+i*2)%8; o=(.4,.8,1,1,1,.9,.6,.3)[k]*n; x0,y0=2110+i*42,1300-i*17; a,b,c=at(x0-6,y0+4),at(x0+26*o,y0-9*o+6),at(x0+58*o,y0+9); stroke(cv,[a,b,c],1.15,(236,237,226,int(190*o)))
    S.draw2d(dr)
def boat(S,p):
    M=boat_M(p); on=ramp(p,.9,1.5); pc(S,'refl',M,wave=(3.2,46,math.floor(p*4)*1.3,0),opacity=.50)
    wake(S,p); sway=lambda f,ph=0.: sin(p*f+ph)
    pc(S,'stern',M@about(700,1035,(1.0*sway(1.9)+.6*sway(3.1,1))*on))
    if True: j=S.J['boatman']; pu=keys(p,[(0,0),(PUSH,0),(PUSH+.375,-6.5),(1.625,-6.5),(2.375,1.5),(2.875,0),(9,0)]); B=M@about(2120,1165,pu); 
    pc(S,'boat',M); pc(S,'oar',M@about(1182,1206,3.2*sway(1.25,.4)*on))
    pc(S,'boatman',B); h=S.J['new_head']; hs=.80; S.sprite_m(S.I['new_head'],ROOT@B@T(2168,892)@Rt(-pu*.5+(2 if LOOK+.375<=p else 0),hs)@T(-88,-(h['h']-52)))      # chin and cloth on his collar
    # the flute player sways, one side, hold, the other side, hold
    fl=keys(p,[(0,0),(.75,0),(1.25,1.9),(1.75,1.9),(2.5,-1.5),(3.,-1.5),(3.75,1.9),(4.125,1.9),(4.75,-.8),(9,-.8)]); pc(S,'flut',M@about(1540,1290,fl,0,0))
    # he drinks: head back, jug up; then the jug comes down
    d=keys(p,[(0,0),(SIP[0],0),(SIP[0]+.375,1),(SIP[1],1),(SIP[2],0),(9,0)]); lo=keys(p,[(0,0),(SIP[2],0),(SIP[2]+.5,1),(9,1)])
    pc(S,'sleeve',M@about(1222,1040,-19*d+9*lo,0,-2*d)); pc(S,'blue_head',M@about(1120,985,-10*d+2.5*lo)); pc(S,'jug',M@about(1180,945,-12*d,-9*d,-8*d)@about(1300,1010,9*lo,-2*lo,19*lo))
    # the lute: down, up, still; when the rider greets she stops and looks up
    n=int(round((p-.5)*8)); play=.5<=p<LOOK; ha=((8,-5,0,0,6,0,0,0)[n%8]) if play else 0; pc(S,'lady_hand',M@about(1762,1088,ha,0,1.4*(ha>0)))
    if p<1.0: f,hr,hx,hy='lady_head',0,0,0
    elif p<LOOK: b=(p-1.0)%2.5; f,hr,hx,hy='lady_dn',4.0 if p>=1.125 else 2.,0,2.5
    elif p<LOOK+.125: f,hr,hx,hy='lady_head',0,0,0
    else: f,hr,hx,hy='lady_up',-6.5,-2,-3
    pc(S,f,M@about(1832,960,hr,hx,hy))
    pc(S,'bow',M@about(2500,1050,(1.2*sway(1.7,.8)+.7*sway(2.9))*on)); bottle(S,p,M)
def bottle(S,p,M):
    """on its string from the gunwale, its foot in the water; the start of the boat sets it swinging"""
    a=0. if p<1. else 7.5*math.exp(-(p-1.)*.36)*sin((p-1.)*3.5); LX,LY=1711,1213; D=30; Q=M@about(LX,LY,a); at=lambda m,x,y:(lambda q:((q[0]-CX)*K,(q[1]-CY)*K))(m@np.array([x,y,1.])); s0,s1=at(M,LX-1,LY-4),at(Q,LX+3,LY+D+6)
    S.draw2d(lambda cv:(stroke(cv,[s0,((s0[0]+s1[0])/2,(s0[1]+s1[1])/2),s1],3.2,(38,30,26,255)),stroke(cv,[s0,((s0[0]+s1[0])/2,(s0[1]+s1[1])/2),s1],1.3,(196,160,88,255))))
    j=S.J['bottle']; S.sprite_m(S.I['bottle'],ROOT@Q@T(j['x'],j['y']+D),crop=(0,0,1,.86),shadow=.35,shadow_off=(4,3),shadow_blur=4)
    c=at(M,1712+(LY+140-LY)*math.radians(-a)*0+1.3*a*-1,1352)
    def ring(cv):
        cv.save(); cv.translate(*c); wt=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap)
        wt.setColor(skia.Color(62,60,60,150)); wt.setStrokeWidth(3.); cv.drawArc(skia.Rect.MakeXYWH(-30,-6,60,13),8,164,False,wt)
        for i in range(3):
            g=((p-1.)*.9+i/3.)%1. if p>=1. else (.0 if i else .15); al=int(190*(1-g)*(1 if p>=1 else .7)); wt.setColor(skia.Color(240,240,228,al)); wt.setStrokeWidth(1.15-.4*g); r=31+34*g; cv.drawArc(skia.Rect.MakeXYWH(-r,-r*.22+1,2*r,r*.44),4,172,False,wt)
            if i==0: cv.drawArc(skia.Rect.MakeXYWH(-r,-r*.22+1,2*r,r*.44),196,44,False,wt); cv.drawArc(skia.Rect.MakeXYWH(-r,-r*.22+1,2*r,r*.44),300,40,False,wt)
        cv.restore()
    S.draw2d(ring)
RAIL=([0,45,100,200,330,430,500,600,690,845,1080,1210],[735,722,702,677,652,640,636,644,628,615,622,630])      # top of the near parapet; riders sink and rise with it
def riders(S,p):
    z=265; road=lambda x: float(np.interp(x,[0,200,330,430,560,2000],[58,30,8,0,-4,-6]))
    def go(x0,t0,t1,d,seed):
        """offset, lift, on: a walk of d px that ends on a standing pose"""
        u=float(np.clip((p-t0)/(t1-t0),0,1)); w=0<u<1; u=u+.05*sin(u*math.pi*2)*-1; X=d[1]+(d[0]-d[1])*u; return X,road(x0+X)-road(x0)*0+(abs(sin((p-t0)*4.6))*-5. if w else 0),(1 if w else 0),(p-t0)*4.6
    A,B,D=go(430,WALK,TURN-.125,(34,176),1),go(690,WALK+.25,TURN+.25,(30,170),2),go(990,WALK+.375,TURN+.375,(16,142),3)
    M=T(D[0],D[1]*.8+3)@about(990,625,1.6*sin(D[3])*D[2]); pc(S,'footman',M,z=z)
    M=T(B[0],B[1]+3); nod=(4.*sin(B[3]*1+.5) if B[2] else 1.2*(sin(p*1.3)>.55)); pc(S,'rider2',M@about(690,625,.7*sin(B[3])*B[2]),z=z); pc(S,'horse2_head',M@about(690,625,.7*sin(B[3])*B[2])@about(568,428,nod),z=z)
    M=T(A[0],A[1]+3)@about(430,625,.8*sin(A[3])*A[2]); nod=(4.5*sin(A[3]+.4) if A[2] else 5.*(sin(p*1.1+.9)>.80)); pc(S,'horse1',M,z=z); pc(S,'horse1_head',M@about(290,446,nod),z=z)
    b=M@about(450,560,-1.0*sin(A[3]+.6)*A[2]+(1.5 if p>=TURN else 0)); pc(S,'rider1',b,z=z)
    fa=b@about(376,404,(1.5*sin(A[3]+1.) if A[2] else 0)); fj=S.J['falcon']; fw=(1,1.25,.9,1.2,.95)[int(p*8)%5] if WAVE<=p<WAVE+.625 else 1.; pc(S,'falcon',fa@about(320,368,0,0,0,1.,1.)@np.array([[1,0,0],[0,fw,368*(1-fw)],[0,0,1.]]),z=z); pc(S,'r1_arm',fa,z=z)
    a=keys(p,[(0,0),(WAVE-.001,0),(WAVE,.35),(WAVE+.125,.8),(WAVE+.25,1.06),(WAVE+.375,1),(DOWN,1),(DOWN+.125,.6),(DOWN+.25,.2),(DOWN+.375,0),(9,0)])
    if a>0: S.sprite_m(S.I['wave_arm'],ROOT@b@T(474,414)@Rt(62-102*a+(9 if a>=1 and WAVE+.5<=p<WAVE+1.25 and int(round((p-WAVE)*8))//2%2 else 0),1.06)@T(-9,-44),z=z)
    t=0 if p<TURN else 1; hd=b@about(436,388,-1.5 if t else 0.,0,0,1.,1 if not t else (-.72 if p<TURN+.125 else -1.)); pc(S,'r1_head',hd,z=z)
def swan_x(p): return 92+350*ramp(p,*SWAN)
def swan(S,p):
    if p<SWAN[0]: return
    u=ramp(p,*SWAN); x=92+350*u; y=1304+16*u; sk=.72; bob=1.3*sin(p*2.6); X=lambda M,**k: S.sprite_m('assets/cut/s02/v2/swan1.png',ROOT@M@T(-72,-164),z=40,**k); q=dict(tint=(1.03,1.06,1.12),sat=.55)
    X(T(x,y+4)@Rt(0,sk,-1)@np.diag([1,-.8,1.]),opacity=.30,wave=(3.,40,math.floor(p*4)*1.7,0),tint=(.86,.9,.9)); X(T(x,y+bob)@Rt(1.2*sin(p*2.6),sk,-1),**q)
    def dr(cv):
        cx,cy=(x-CX)*K,(y-CY)*K
        for i in range(3): g=((p*1.1+i/3)%1); stroke(cv,[(cx-46-52*g,cy-2+8*g*(1 if i%2 else -.4)),(cx-30-30*g,cy+3+6*g),(cx+6-24*g,cy+4+7*g)],1.0,(240,241,230,int(170*(1-g))))
        stroke(cv,[(cx-38,cy+1),(cx,cy+5),(cx+38,cy+1)],1.2,(238,240,230,190))
    S.draw2d(dr,z=40)
def front(S,p):
    pc(S,'meadow',z=-60)
    for n,x,y,s,f,i in NEAR:
        j=S.J[n]; a=2.6*max(0,sin(p*1.9-x/420.+i*.4))**2+.7*sin(math.floor(p*4)/4*2.7+i)*(p>.3); S.sprite_m(S.I[n],ROOT@T(x,y+4)@Rt(a,s,-1 if f else 1)@T(-j['w']/2,-j['h']+4),z=-60)
def draw(S,t):
    p=step(t); u=ramp(t,.4,7.1); S.camera(22*u,3*u,40*u); S.post.update(vig=.16,bloom=.45,paper=.28,gain=(1.20,1.155,1.12),sat=1.07,contrast=1.03)
    water(S,p); glints(S,p); land(S,p); leaves(S,p,'L',560); riders(S,p); pc(S,'bridge',z=250); swan(S,p); j=S.J['bridge']; S.sprite_m(S.I['bridge'],ROOT@T(j['x'],j['y']),z=250,crop=(0,0,(191-j['x'])/j['w'],1))
    leaves(S,p,'R',240); boat(S,p); front(S,p)
