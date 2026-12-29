"""s21 May, the river. The lower picture of the May page of the Spinola Hours, taken apart and put back in the same place; see NOTES.md.
Every piece keeps its position in 'P' pixels (assets/cut/s21/NAME.json); K turns them into stage units."""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
from kit import gags
import json,math,numpy as np,skia,scene0
DUR=8.5; C='assets/cut/s21/'; L='assets/plates/s21/'; K=.74; CX,CY=1413.,735.; sin,cos=math.sin,math.cos
# ---- clock (poses, seconds): version 3. Everybody works in a round of his own and nobody ends in a hold; one thing at a time leads ----
PUSH=(.375,2.0,3.625,5.25,6.875); STEP=66.; RIDE=.5; SHIFT=.25; HAIL=4.25; ANS=4.5; ONWARD=5.25; FLY=(5.25,7.125); HATS=4.125; LUTE=((.5,1.5),(6.875,99.)); SWAN=6.75
# the goose: she comes, lands on the bow, all are thrown forward and hold on, the boat throws them back, she honks, they laugh; the falcon sends her off
GIN=.75; HIT=1.5; BACK=2.5; HONK=3.0; LAUGH=3.25; CALM=4.375; OFF=6.125; GOUT=6.875
TILT=[(1.375,0),(1.5,5),(1.625,10.5),(1.75,12),(1.875,11),(2.375,11),(2.5,7),(2.625,-2),(2.75,-7),(2.875,-8),(3.0,-7),(3.125,-3),(3.25,3),(3.375,5),(3.5,4.5),(3.625,2),(3.75,-1.5),(3.875,-2.5),(4.0,-1.5),(4.125,0),(6.125,0),(6.25,-2.5),(6.375,-3.2),(6.5,-1.5),(6.625,1),(6.75,1.5),(6.875,.6),(7.0,0)]
LEAN=[(1.375,0),(1.5,6),(1.625,15),(1.75,17),(1.875,15),(2.375,15),(2.5,11),(2.625,0),(2.75,-10),(2.875,-13),(3.0,-12),(3.125,-6),(3.25,2),(3.375,5),(3.5,4),(3.625,0),(3.75,-2),(3.875,-2),(4.0,0)]      # how far they lean, against the boat, degrees; plus = to the bow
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
    S.fal={n:S.tex(C+f'fal2/{n}.png') for n in('sit','throw','up','half','mid','down','stoop','bank','flare')}
    gags.setup(S,'goose'); scene0.setup(S); S.I['water8']=S.tex(L+'water8.png'); r=np.random.RandomState(8); S.gl8=[]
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
    if p>0: S.sprite_m(S.I['cloud'],ROOT@T(-900+410*p,470)@np.diag([3.6,2.7,1.]),z=600,opacity=.30*ramp(p,0,1.5))
    pc(S,'landfix',z=790,opacity=wake_up(p))
    # the stork picks in the grass now and then
    k=0. if p<2.25 else (0,28,70,98,90,98,72,24)[min(7,int(round((p-2.25)*8)))] if p<3.25 else (0,28,70,98,88,98,90,70,24)[min(8,int(round((p-6.875)*8)))] if 6.875<=p<8. else 0.
    if k: pc(S,'stork_bg',z=ZL(840)); pc(S,'stork',about(2536,860,k),z=ZL(840))
def leaves(S,p,side,z):
    """handfuls of leaves lift one after the other as the air passes; between two breaths they hang still"""
    pc(S,'crown'+side,z=z)
    for i in range(11):
        j=S.J[f'clump{side}{i}']; cx,cy=j['x']+j['w']/2,j['y']+j['h']/2; q=math.floor((p+rnd(i,side)*.5)*4)/4; u=q*.95-cx/900.+(0 if side=='L' else 1.1); g=max(0.,sin(u*2.1)); k=g*g if q>.3 else 0.
        pc(S,f'clump{side}{i}',about(cx,cy+j['h']*.4,(1.7*k+.35*sin(q*3.1+i)*(q>.3))*(1 if i%2 else .8),3.4*k,1.8*k*(1 if i%3 else -1)),z=z)
def dashes(S,p):
    """the bright dashes of frame 0 stay on the water: they open and close, slowly, and only a little paler than at first"""
    with S.group(opacity=1-.62*ramp(p,0,3.)): scene0.glints(S,step(p*.4))
def wake_up(p): return ramp(p,0.,2.)
def old(S,fn,till=.5):
    """the bright dashes of frame 0 do not vanish at once: they fade while the boat still lies at rest"""
    o=1-ramp(S.now,0.,till)
    if o>0:
        with S.group(opacity=o): fn()
def water(S,p):
    ys=np.concatenate([np.linspace(770,1290,44),np.linspace(1300,1490,18)]); a=np.interp(ys,[770,900,1300,1490],[0,.9,2.6,3.6])*(1. if p>.3 else 1.); dx=a*(np.sin(ys*.071-p*2.3)+.6*np.sin(ys*.163+p*3.7+1.)); [plane(S,S.I[n],ys,[depth(y) for y in ys],0,0,2840,1490,dx=dx,opacity=o,tint=c) for n,o,c in(('water',1.,(1,1,1)),('water8',wake_up(p),(1.03,1.075,1.11))) if o>0]
def glints(S,p,far):
    """soft strokes of silver grey, the painter's: each patch comes in three poses, stays two seconds, goes. Nothing flickers"""
    n=int(round(p*8))
    for f,x,y,sc,ph,per,fl in S.gl8:
        k=(n+ph)%per; o=min(1.,(k+1)/4.,max(0.,(per-6-k)/4.)); j=S.J[f]
        if o>0 and (f=='ripD')==far: S.sprite_m(S.I[f],ROOT@T(x+k*2.4,y)@Rt(0,sc,-1 if fl else 1)@T(-j['w']/2,-j['h']/2),z=depth(y),opacity=.42*o*wake_up(p),emit=.06)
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
def glide(p):
    """how far the boat has come (P pixels) and how fast: every push of the pole swells and runs out, and the next comes before it has"""
    x=v=0.
    for t in PUSH:
        a=p-t
        if a>0: q=a/.40; x+=STEP*(1-(1+q)*math.exp(-q)); v+=STEP*q*math.exp(-q)/.40
    return x,v
def since(p): return max([p-t for t in PUSH if p>=t-1e-6],default=-1.)
def boat_at(p,tilt=True):
    """(dx,dy,scale,rot) in P pixels: from under the bridge, and still under way at the cut"""
    x,v=glide(p); u=min(1.,x/250.); r=sum(1.35*math.exp(-(p-t)*.9)*sin((p-t)*3.6) for t in PUSH if p>t); k=keys(p,TILT) if tilt else 0.; return -262+x,-17*(1-u)+2.4*sin(p*2.5-1.)*ramp(p,.4,1.2)+max(0.,k)*.9,.945+.055*u,r+k
def boat_M(p): dx,dy,s,r=boat_at(p); return about(1560,1330,r,dx,dy,s)
def lean_at(p): return keys(p,LEAN) if 1.375<p<4. else 0.
def shear(k,y0=1150.): return np.array([[1,-k,k*y0],[0,1,0],[0,0,1.]])
def boat_mesh(S,p,M,k):
    """hull and seated bodies are one painting: above the seats it bends to one side, below them it stays as it is"""
    j=S.J['boat10']; w,h=j['w'],j['h']; X=np.linspace(0,w,45); Y=np.unique(np.concatenate([np.linspace(0,1150-j['y'],10),np.linspace(1150-j['y'],h,5)])); gx,gy=np.meshgrid(X,Y); px,py=gx+j['x'],gy+j['y']; m=np.interp(px,[930,1040,2010,2140],[0,1,1,0]); q=np.stack([px+m*k*np.maximum(0,1150-py),py,np.ones_like(px)],-1)@(ROOT@M).T; S.mesh(S.I['boat10'],q[...,:2],uv=np.stack([gx/w,gy/h],-1))
def wake(S,p):
    """what the hull does to the water: a soft fan behind the stern, the painter's bow wave in front"""
    at=lambda x,y,m:(lambda q:((q[0]-CX)*K,(q[1]-CY)*K))(m@np.array([x,y,1.])); go_=min(1.,glide(p)[1]/34.)
    def dr(cv):
        for i in range(15):
            b=.6+i*.55; a=p-b
            if 0<=a<2.6:
                x,y=at(948,1318,about(1560,1330,0.,*boat_at(b,False)[:2])); g=math.floor(a*4)/4/2.6; al=int(105*(1-g)*min(1.,.35+a*1.6))
                for sg in(1,-1): stroke(cv,[(x-30-60*g,y+sg*(3+15*g)+2),(x+4-34*g,y+sg*(6+18*g)*(.6 if sg<0 else 1)),(x+40+8*g,y+sg*(4+9*g)*(.6 if sg<0 else 1)+3)],1.7-.5*g,(206,212,198,al))
    vec(S,'wake',dr)
    if go_>0:
        for q,(dx,dy) in enumerate(((0,0),(30,-7))): k=(int(p*8)+q*3)%6; o=(.5,.85,1,1,.85,.5)[k]*go_*(1. if q==0 else .5); pc(S,'bowwave',boat_M(p)@T(dx+k*2.,dy),opacity=o*.62)
def boat(S,p):
    M=boat_M(p); on=ramp(p,.4,1.); w=wake_up(p); lag=-.055*glide(p-.125)[1]; MR=M@about(1560,1330,-1.8*keys(p,TILT)); pc(S,'refl',MR,wave=(3.2,46,math.floor(p*4)*1.3,0),opacity=.50*(1-w)); pc(S,'refl8',MR,wave=(2.6,52,math.floor(p*4)*1.1*(p>.3),0),opacity=.94*w,sat=.5,tint=(.80,.82,.88))
    glints(S,p,False); old(S,lambda: scene0.wake(S,0.)); wake(S,p); wash(S,p); sway=lambda f,ph=0.: sin(p*f+ph); n8=int(round(p*8))
    pc(S,'stern',M@about(700,1035,(1.0*sway(1.9)+.6*sway(3.1,1))*on+lag))
    # the ferryman: five poses to lean into the pole, eight to come up again; the pole runs through his hands
    k=since(p); c=int(round(k*8)); pu,sl=((0,0),(1,-10),(4,-24))[min(2,n8)] if k<0 else ((4,-22),(-2,2),(-7,24),(-10,40),(-11,46),(-10,44),(-7,30),(-2,8),(2,-12),(5,-26),(6,-32),(6,-32),(5,-30))[c%13]
    le=lean_at(p); K_=math.tan(math.radians(le)); H=M@shear(K_); ev=HIT<=p<CALM; ha=2.2*(1 if n8%4<2 else -1) if LAUGH<=p<CALM else 0.      # they laugh: the heads go to and fro
    at=lambda x,y: T(K_*(1150-y),0)      # a neck, a hand: carried along by the leaning body
    if ev: pu=le*1.15; sl=(8,0)[p<BACK]
    elif CALM<=p<5.25: pu,sl=0,0
    B=M@about(2130,1092,pu); q=.45*max(0.,-pu)
    pc(S,'hoops8',H,opacity=w); shake=3.2*math.exp(-(p-6.125)*2.6)*sin((p-6.125)*13+.9) if p>=6.125 else 0.; pc(S,'hedge',H@about(1720,1080,.35*lag+shake),opacity=w); pc(S,'orange_sh',H,opacity=w); pc(S,'pole',B@about(2050,945,q,-.085*sl,sl))
    nod=4*(n8%8 in(1,2,3))-2.*(n8%8 in(5,6,7)) if n8>=8 else 0.; pc(S,'third_head',M@at(1432,948)@about(1432,948,le*.8+ha*2 if ev else nod if not 6.0<=p<6.875 else -8)); pc(S,'boat10',M) if not le else boat_mesh(S,p,M,K_); pc(S,'hullshade',M,opacity=.8*w); pc(S,'oar',M@about(1182,1206,(5.5*sway(1.9,.4)+.09*glide(p)[1])*on))
    up=keys(p,[(0,0),(5.625,0),(5.875,15),(6.75,15),(7.125,0),(9,0)]); h=S.J['new_head']; pc(S,'fer_legs',M); pc(S,'fer_top',B); S.sprite_m(S.I['new_head'],ROOT@B@T(2168,892)@Rt(-pu*.6+up,.80,-1. if FACE<=p<4.5 else 1.)@T(-88,-(h['h']-52)))
    # the flute player sways with his tune: one side, hold, the other side, hold
    fl=0. if n8<6 else (-2.6,-1,1.2,2.6,2.8,2.6,2.6,2.6,2.6,1,-1.2,-2.6,-2.8,-2.6,-2.6,-2.6)[(n8-4)%16]
    if ev: fl=le*.95+ha*.8
    pc(S,'flut',M@about(1540,1290,fl),opacity=1-w) if w<1 else None; pc(S,'flut2',M@about(1540,1290,fl))
    # he drinks: head, jug and arm go back together, the spout at his lips; then the jug sinks from his mouth, he breathes, and it comes up again
    c=int(round((p-1.)*8))%18 if 1.<=p<HIT or p>=5.5 else -1; g,low=((-2,0),(-6,0),(-9,0),(-9,0),(-9,0),(-9,0),(-5,3),(-1,12),(2,22),(3,27),(3,27),(3,27),(3,27),(3,27),(3,20),(1,9),(0,0),(0,0),(0,0))[c]
    if ev: g,low=le*.75+ha*1.6,26
    elif CALM<=p<5.5: g,low=0,27
    A_=M@at(1150,1015); D=A_@about(1150,1015,g); J=M@at(1196,1046)@about(1150,1015,g)@about(1196,1046,low+(16 if HIT<=p<BACK else 0),0,-14 if HIT<=p<HIT+.25 else 0); pc(S,'blue_chest',D) if low else None; pc(S,'blue_'+('shock' if HIT<=p<LAUGH else 'laugh' if LAUGH<=p<CALM else 'head'),D); pc(S,'sleeve',J); pc(S,'jug',J)
    lady(S,p,M,le,at,ha)
    pc(S,'bow',M@about(2500,1050,(1.2*sway(1.7,.8)+.7*sway(2.9))*on+.8*lag)); goose(S,p); splash(S,p,M); bottle(S,p,M); old(S,lambda: scene0.bottle(S,0.,M))
def lady(S,p,M,le,at,ha):
    """she plays; when the hand up there is seen she stops, lifts her head a little and her own hand from the strings. Her head is the painter's, only tilted"""
    play=any(a<=p<b for a,b in LUTE); n=int(round((p-LUTE[p>=LUTE[1][0]][0])*8)); hn=(13,-7,0,0,10,-4,0,0)[n%8] if play else 0; dy=(4,-6,0,0,3,-3,0,0)[n%8] if play else 0
    # her hand: from the strings and up, two waves; it sinks a little when the bird is thrown, and goes up again to meet it; then back to the strings. a = how far it leans to the right, degrees
    n4=int(round((p-ANS)*8)); a=(74,40,8,-6,4,-10,2,8,16,16,10,0,-8,-12,-9,-5,4,22,52)[n4] if 0<=n4<19 else None; grab=HIT<=p<HONK+.125; ev=HIT<=p<CALM
    if a is None and not grab: pc(S,'lady_hand',M@at(1762,1088)@about(1762,1088,hn,0,dy))
    look=4.375<=p<7.0; hr=keys(p,[(0,0),(4.25,0),(4.375,8),(5.625,8),(5.875,3),(6.25,3),(6.5,9),(6.875,9),(7.0,0),(20,0)]) if look else (2.8*(n%8 in(0,1,2,3)) if play and n>3 else 0)
    if ev: hr=le*.75+ha*1.6
    pc(S,'lady_shock' if HIT<=p<LAUGH else 'lady_laugh' if ev else 'lady_up2' if look else 'lady_head',M@at(1832,960)@about(1832,960,hr))
    if grab: S.sprite_m(S.I['lady_fore2'],ROOT@M@at(1752,1062)@T(1752,1062)@Rt(8+.75*le,1.12)@T(-92,-215))      # she holds on to her hat
    if a is not None: S.sprite_m(S.I['lady_fore2' if a>30 or 8<=n4<11 else 'lady_fore'],ROOT@M@T(1743,1096)@Rt(a)@T(-92,-215))
FACE=1.875
def bow_at(p): M=boat_M(p); q=ROOT@M@np.array([2392.,1022.,1.]); return q[0],q[1]
GH=205.
def goose(S,p):
    """kit/gags.goose with open wings of our own (bake13.py). The way of her flight moves on every picture, her wings 8 a second"""
    t=S.now
    if not GIN<=t<GOUT: return
    n=int(round(p*8)); r=boat_at(p)[3]; x,y=bow_at(p); flip=False; st='stand'; w=None; rot=r*.8; fly=t<HIT or t>=OFF
    if t<HIT:
        u=(math.floor(t*24+1e-6)/24-GIN)/(HIT-GIN); x1,y1=bow_at(HIT); x=x1+470*(1-u)**1.25; y=y1-560*(1-u)-60*sin(u*math.pi); st='run' if p<1.25 else 'hiss'; w=('up','back','mid','down')[n%4] if p<1.25 else ('up','back')[n%2]; rot=-14 if p<1.25 else 20
    elif t>=OFF:
        u=(math.floor(t*24+1e-6)/24-OFF)/(GOUT-OFF); x0,y0=bow_at(OFF); x=x0+560*u**1.3; y=y0-520*u; flip=True; st='run'; w=('up','back','mid','down')[n%4]; rot=-24
    elif p<HIT+.375: w=('up','mid','up')[int(round((p-HIT)*8))]; st='hiss'
    elif BACK<=p<HONK: w=('back','up')[n%2]; st='hiss'
    elif HONK<=p<HONK+.5: st='hiss'
    elif p>=OFF-.125: st='hiss'; w='up'
    s=GH/520.; f=1. if flip else -1.; sh=T(x,y)@Rt(rot)@T(f*GH*.12,-GH*.50)
    def wing(k,dx,dy,z=1.,tint=(1,1,1)): S.sprite_m(S.I['gwing_'+k],sh@T(f*dx,dy)@np.diag([f*s*z,s*z,1.])@T(-320,-320),tint=tint,edge=.3)
    if w: wing(w,20,-6,.9,(.80,.82,.86))
    gags.goose(S,x,y,GH,t,st,flip=not flip,rot=rot,shadow=0 if fly else .25)
    if w: wing(w,0,0)
def wash(S,p):
    """the hull slaps the river: behind it the water jumps up in white tongues, and rings run out"""
    def dr(cv):
        for t0,xx,sg,yy in((HIT+.125,2560,1,1226),(BACK+.125,800,-1,1300)):
            a=p-t0; q=about(0,0,0,*boat_at(t0,False)[:2])@np.array([xx,yy,1.]); x0,y0=(q[0]-CX)*K,(q[1]-CY)*K
            if 0<=a<.9:
                for i in range(90):
                    e=rnd(i,7)-.5; vx=e*430+sg*60; vy=-(190+270*rnd(i,t0,2))*(1-abs(e)); b=a+.09; g=lambda b:(x0+e*170+vx*b,y0+vy*b+520*b*b); u,v=g(b),g(b-.035)
                    if u[1]>y0+16: continue
                    c=(238,242,232,235) if i%3 else (168,184,180,225); stroke(cv,[v,((u[0]+v[0])/2+1,(u[1]+v[1])/2),u],1.8+3.6*rnd(i,5)**2,c)
            if 0<=a<2.2:
                for q in range(4):
                    k=a/2.2-q*.12
                    if k>0:
                        R=70+380*k
                        for sg2 in(1,-1): stroke(cv,[(x0+sg2*R*.30,y0+20+R*.16),(x0+sg2*R*.8,y0+20+R*.10),(x0+sg2*R,y0+18)],3.2-2.*k,(226,232,220,int(210*(1-k)**1.2)))
    if HIT<=p<5.: vec(S,'wash',dr)
def splash(S,p,M):
    """the water out of the jug, twice; the water at the bow and at the stern; a few down feathers"""
    P=lambda m,x,y:(lambda q:((q[0]-CX)*K,(q[1]-CY)*K))(m@np.array([x,y,1.]))
    def dr(cv):
        for t0,sg,nn in((HIT,1,64),(BACK+.125,-1,44)):
            a=p-t0+.09
            if .05<a<1.05:
                x0,y0=P(boat_M(t0+.125),1240+sg*8+(24 if sg>0 else 0),978)
                for i in range(nn):
                    e=rnd(i,t0)**.7; vx=sg*(30+300*e); vy=-(380+190*rnd(i,t0,2))*(1-.35*e); b=max(.02,a-.16*rnd(i,3)); x,y=x0+vx*b,y0+vy*b+560*b*b; dx,dy=vx,vy+1120*b; l=math.hypot(dx,dy); q=1.5+3.6*rnd(i,5)**2; k=(q*1.5+2.5)/l
                    if y>y0+170: continue
                    e0=(x-dx*k,y-dy*k)
                    [stroke(cv,[(e0[0],e0[1]),((e0[0]+x)/2,(e0[1]+y)/2),(x,y)],w_,c) for w_,c in((2*q+1.8,(60,72,84,120)),(2*q,(214,228,230,245) if i%4 else (150,182,196,245)))]
        for i in range(5):
            a=p-HIT-.08*i
            if 0<a<1.15:
                x0,y0=bow_at(HIT); x=x0-50+(rnd(i,1)-.5)*190+34*sin(a*3.+i*2); y=y0-150-60*rnd(i,2)+62*a*(1+rnd(i,3)); th=.9*sin(a*3.4+i); o=int(235*min(1.,(1.15-a)*3)); d=(6*cos(th),6*sin(th)); stroke(cv,[(x-d[0],y-d[1]),(x,y+3),(x+d[0],y+d[1])],7.4,(120,116,108,o//2)); stroke(cv,[(x-d[0],y-d[1]),(x,y+3),(x+d[0],y+d[1])],6.,(246,243,232,o))
    if HIT<=p<5.6: vec(S,'splash',dr)
def bottle(S,p,M):
    """on its string from the gunwale, its foot in the water; the start of the boat sets it swinging"""
    a=sum(9*math.exp(-(p-t)*.7)*sin((p-t)*3.5) for t in PUSH if p>t); LX,LY=1711,1213; D=30; Q=M@about(LX,LY,a); at=lambda m,x,y:(lambda q:((q[0]-CX)*K,(q[1]-CY)*K))(m@np.array([x,y,1.])); s0,s1=at(M,LX-1,LY-4),at(Q,LX+3,LY+D+6)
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
KA=[(0,176),(.5,176),(.75,166),(4.25,50),(5.25,50),(5.5,42),(7.0,-22),(7.25,-61.5),(8.5,-236)]      # the white horse's place: in, stands for the greeting, on, out on the left
def ride(p,k,late=0.): return float(np.interp(p-late,[a for a,_ in k],[b for _,b in k]))
def riders(S,p):
    z=265; road=lambda x: float(np.interp(x,[0,200,330,430,560,2000],[58,30,8,0,-4,-6]))
    def go(x0,X,ph,on): f=(176-max(X,-20))/27.+max(0.,-20-X)/54.+ph; return X,road(x0+X)+(-11.*abs(sin(f*math.pi)) if on else 0),(1 if on else 0),f*math.pi      # one step every 27 pixels of road, 54 when they trot off at the end, so the hoofs stop when the horse does
    mv=lambda k,l=0.: abs(ride(p,k,l)-ride(p-.125,k,l))>.4
    KB=[(t,x-6 if t else 170) for t,x in KA]; KD=[(0,142),(.75,142),(4.5,54),(5.25,38),(7.0,-14),(7.5,-67.7),(8.5,-150)]
    A,B,D=go(430,ride(p,KA),0.,mv(KA)),go(690,ride(p,KB,.125),.45,mv(KB,.125)),go(990,ride(p,KD),.2,mv(KD))
    def hoof(n,M,px,py,q,on):
        up=max(0.,sin(q))*on; pc(S,n,M@about(px,py,-26*up,-13*up+7*on*sin(q+1.5),-24*up),z=z)
    duck=keys(p,[(0,0),(5.24,0),(5.375,-7),(5.75,-7),(6.0,0),(9,0)]) if 5.25<=p<6.0 else 0      # the man on foot leans back as the bird goes over
    M=T(D[0],D[1]*.8+3)@about(990,625,2.8*sin(D[3])*D[2]-duck); pc(S,'footman8',M,z=z)
    MA=T(A[0],A[1]+3); MB=T(B[0],B[1]+3)
    b2=MB@about(690,625,2.3*sin(B[3])*B[2]); nod=(8.*sin(B[3]+.5) if B[2] else (0,-6,-9,-4,3,5,2,0)[int(p*8)%8]); a1=MA@about(430,625,2.4*sin(A[3])*A[2])
    if p<RIDE+.125: hoof('hoof1',MA,346,612,A[3]+.6,A[2])
    pc(S,'horse1d',a1,z=z)
    hoof('hoof2',MB,596,612,B[3]+.6,B[2]); pc(S,'rider2b',b2,z=z); pc(S,'horse2_head',b2@about(568,428,nod),z=z)
    nod=(8.*sin(A[3]+.4) if A[2] else ((-9,-14,-8,0,4,2,0,0)[int(round((p-HAIL)*8))%8] if HAIL<=p<ONWARD else 0)); pc(S,'horse1_head',a1@about(290,446,nod),z=z)
    b=a1@about(450,560,-1.8*sin(A[3]+.6)*A[2]+keys(p,[(0,0),(HAIL-.125,0),(HAIL+.125,7),(4.875,7),(5.0,0),(5.125,-3),(5.5,0),(9,0)]))
    # the greeting: the hand goes from the reins to the hat, the hat comes off and up, he leans over the wall towards the boat; it goes round once, back on his head, the hand to the reins
    c=int(round((p-HATS)*8)); g=(('r',62),('t',-14),('o',0,1.18),('o',8,1.3),('o',8,1.3),('o',8,1.3),('o',0,1.18),('t',-14),('r',26))[c] if 0<=c<9 else ('r',0); off=g[0]=='o'
    if g[0]!='r':
        G=b@T(478,420)@Rt(g[1],g[2] if off else 1.); S.sprite_m(S.I['greet'],ROOT@G@T(-GX,-GY),z=z)
        if off: j=S.J['r1_hatoff']; S.sprite_m(S.I['r1_hatoff'],ROOT@G@T(-12,-133)@Rt(8-g[1])@T(-j['w']/2,-j['h']/2),z=z); S.sprite_m(S.I['grip'],ROOT@G@T(1,-109)@Rt(2,.85)@T(-20,-20),z=z)
    pc(S,'rider1b',b,z=z)
    if g[0]=='r': pc(S,'r1_rein',b@about(472,480,g[1]),z=z)
    fa=b@about(376,404,(2.2*sin(A[3]+1.) if A[2] else 0)+keys(p,[(0,0),(5.0,0),(5.125,-13),(5.25,20),(5.375,17),(5.75,5),(6.625,5),(6.75,12),(6.875,14),(7.0,-8),(7.125,-4),(7.375,0),(9,0)]))
    S.glove=(fa@np.array([309,374,1.]))[:2]
    if not FLY[0]<=p<FLY[1]:        # the painter's own small bird gives way to the same bird, sitting, that will fly
        fw=(1.12,.92,1.08,1.)[int(p*8)%4] if FLY[1]<=p<FLY[1]+.5 or p<1. else 1.+.05*(int(p*8)%11==0); open_=RIDE<=p<RIDE+.25 or 5.125<=p<5.25 or FLY[1]<=p<7.25
        if p<RIDE: pc(S,'falcon',fa,z=z)      # as the horse starts, it opens its wings to keep its balance and folds them again: from here on it is our bird, without a dissolve
        else: S.sprite_m(S.fal['throw' if open_ else 'sit'],ROOT@fa@T(309,374)@np.diag([.40 if not open_ else .34,(.40 if not open_ else .34)*fw,1.])@(T(-280,-376) if not open_ else T(-280,-336)),z=z)
    pc(S,'r1_arm',fa,z=z); pc(S,'r1_bare' if off else 'r1_head',b@about(436,388,keys(p,[(0,0),(4.0,0),(4.25,9),(4.875,9),(5.0,0),(5.25,0),(5.5,-6),(6.75,-6),(7.125,3),(7.75,0),(20,0)])),z=z)
# ---- the falcon: off the glove, over the river, behind the boughs of the boat, up beside the lady, home ----
ROAD=[(5.0,None,(6,-30),.30),(5.125,(285,138),0,.36),(5.25,(440,84),0,.42),(5.375,(612,94),0,.45),(5.5,(770,186),0,.46),(5.625,(872,338),0,.47),(5.75,(930,496),0,.48),(5.875,(990,594),0,.48),(6.0,(1084,588),0,.47),(6.125,(1122,490),0,.46),(6.25,(1012,366),0,.45),(6.375,(836,226),0,.43),(6.5,(622,134),0,.40),(6.625,(376,132),0,.35),(6.75,None,(2,-12),.30),(6.875,None,(2,-12),.28)]
WING=[(5.0,'throw'),(5.0833,'down'),(5.1667,'up'),(5.25,'mid'),(5.3333,'down'),(5.4167,'half'),(5.5,'stoop'),(5.7917,'mid'),(5.9583,'bank'),(6.2083,'down'),(6.2917,'up'),(6.375,'mid'),(6.4583,'down'),(6.5417,'half'),(6.625,'flare')]
ROAD=[(a+SHIFT,*r) for a,*r in ROAD]; WING=[(a+SHIFT,b) for a,b in WING]
def falcon(S,t):
    q=math.floor(t*24+1e-6)/24      # a bird this fast moves on every picture, its wings on every second one
    if not FLY[0]-1e-6<=q or t>=FLY[1]-1e-3: return
    Q=[np.array(((a[0]-960)/K+CX,(a[1]-540)/K+CY)) if a else S.glove+np.array(b) for _,a,b,_ in ROAD]; ts=[r[0] for r in ROAD]
    def at(q):
        i=min(len(Q)-2,max(0,int((q-FLY[0])*8+1e-6))); u=(q-ts[i])*8; a,b,c,d=Q[max(0,i-1)],Q[i],Q[i+1],Q[min(len(Q)-1,i+2)]; return b+.5*u*(c-a+u*(2*a-5*b+4*c-d+u*(3*(b-c)+d-a)))
    v=at(min(q+.04,6.70+SHIFT))-at(min(6.62+SHIFT,max(q-.04,FLY[0]))); n=pick(math.floor(q*12+1e-6)/12+1e-4,WING); s=float(np.interp(q,ts,[r[3] for r in ROAD])); h=math.degrees(math.atan2(v[1],v[0])); left=v[0]<0; x,y=at(q)
    k=38 if n=='bank' else 34; rot=0. if n in('throw','flare') else max(-k,min(k,h if not left else -(((h-180)+180)%360-180))); M=T(x,y)@(np.diag([-1.,1.,1.]) if left else np.eye(3))@Rt(rot,s/K)@T(-280,-280)
    S.sprite_m(S.fal[n],ROOT@M,z=265)
def swan(S,p):
    """across the front, one stroke of the feet after the other, and gone on when we cut"""
    a=p-SWAN
    if a<0: return
    at=lambda a: 38+290*a+9*sin(a*7.5); x=at(a); y=1386+7*a; sk=.92; n='swanA'; bob=1.4*sin(a*7.5)
    X=lambda M,**k: S.sprite_m(S.I[n],ROOT@M@T(-72,-149),z=0,**k)
    X(T(x,y-2)@Rt(0,sk,-1)@np.diag([1,-.72,1.]),opacity=.34,wave=(3.,34,math.floor(p*4)*1.7,0),tint=(.86,.92,.90)); X(T(x,y+bob)@Rt(1.6*sin(a*7.5+.8),sk,-1),tint=(1.,1.01,1.02))
    def dr(cv):
        cx,cy=(x-CX)*K,(y-CY)*K
        for i in range(12):                 # the wake: two lines that open behind the bird and go pale
            b=i*.125; 
            if a-b<0: break
            xb=(at(a-b)-CX)*K-34; g=b/1.5; l=19+13*g
            for sg in(1,-1): yy=cy+3+sg*(5+30*g); stroke(cv,[(xb-l,yy+sg*4),(xb-4,yy+1),(xb+l,yy-sg*4)],2.2-1.1*g,(212,218,206,int(170*(1-g)**1.2)))
        stroke(cv,[(cx+30,cy+5),(cx+47,cy+3),(cx+56,cy-4)],2.2,(222,228,216,170)); stroke(cv,[(cx-42,cy+1),(cx-4,cy+6),(cx+36,cy+3)],2.2,(206,212,200,130))
    vec(S,'swan',dr)
def front(S,p):
    pc(S,'meadow',z=-60)
    for n,x,y,s,f,i in NEAR:
        j=S.J[n]; a=2.6*max(0,sin(p*1.9-x/420.+i*.4))**2+.7*sin(math.floor(p*4)/4*2.7+i)*(p>.3); S.sprite_m(S.I[n],ROOT@T(x,y+4)@Rt(a,s,-1 if f else 1)@T(-j['w']/2,-j['h']+4),z=-60)
def draw(S,t):
    """frame 0 is the page of the book, exactly as s01 dives into it. What had to be repaired in water and bower comes up slowly in the first two seconds, while the boat begins to move"""
    p=step(t); u=ramp(t,.4,8.0); S.camera(4*u,3*u,40*u); S.post.update(vig=.16,bloom=.45,paper=.28,gain=(1.20,1.155,1.12),sat=1.07,contrast=1.03)
    S.now=t
    if t<1/48.: scene0.paint(S); return
    w=wake_up(p); water(S,p); dashes(S,p); glints(S,p,True); land(S,p); leaves(S,p,'L',560); pc(S,'crownfix',z=560); pc(S,'crownfix2',z=560,opacity=w); riders(S,p)
    pc(S,'bridge',z=250); pc(S,'bridge8',z=250,opacity=w); falcon(S,t)
    leaves(S,p,'R',240); boat(S,p); swan(S,p); front(S,p)
