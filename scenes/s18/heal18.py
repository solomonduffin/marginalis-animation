"""s18 version 3: the land gets well. In the empty frame the ruled, grey, ruined land comes back as a drawing; colour runs out from the seam like water, and one thing after the other gets well. Page units (= picture units; the middle of the frame is 0,0)"""
import math
from kit import *
from kit.motion import clamp,smooth
import numpy as np
from kit.acting import beats
from kit.outsider import outsider
from kit import tear as TR
from timing import *
import jokes18 as JK
VA=SW=None; CX=2560.; OLD=28.
def clock(t): return t-DUR+OLD          # the people of the land move in a loop of 4 seconds; the last picture is their second 28
TREE,BROOK,HOUSE,HATS,EYES,POET=CUE
def ok(p,t0,rows): return pick(p,[(-99,rows[0])]+[(t0+.125*i,v) for i,v in enumerate(rows[1:])])
# ================================================================ 1 the trees step out of their rows: place in the row -> place in the land, height there
TR0=[(-500+76*i,-34.,104.) for i in range(6)]+[(-480+76*i,44.,122.) for i in range(6)]
TR1=[(-545,-52,92),(-455,-88,84),(-352,-104,100),(-298,-22,140),(-232,-96,86),(-60,-58,118),(-585,34,128),(-498,8,96),(-402,46,150),(-342,24,92),(-196,-12,104),(-20,26,136)]
def trees(S,p):
    for i in sorted(range(12),key=lambda i:lerp(TR0[i][1],TR1[i][1],float(p>=TREE+.5))):
        j=(i*5)%12; t0=TREE+.03*j; t0=round(t0*8)/8.; k=round((p-t0)*8)
        a,b=TR0[i],TR1[i]
        if k<0: x,y,h,r,sq=(*a,0,1.)
        elif k<6: u=[.0,.22,.50,.78,1.,1.][k]; x,y,h=(lerp(m,n,u) for m,n in zip(a,b)); y-=[0,52,68,46,0,0][k]; r=[0,-14,-4,12,0,0][k]*(1 if i%2 else -1); sq=[.78,1.12,1.06,1.05,.80,1.05][k]
        else: x,y,h=b; r,sq=1.2*math.sin(p*1.571+i),1.
        S.points([(CX+x,y-2)],[(h*.62,h*.13)],(.06,.09,.05,.45)); S.sprite('assets/cut/s06/maytree.png',CX+x,y,h=h,anchor=(.5,.985),rot=r,sy=sq,sx=1/sq**.5,flip=bool(i%2),tint=(.98,1.02,.92))
# ================================================================ 2 the ditch, straight as a ruler, becomes a brook again
def brook(S,p):
    u=ok(p,BROOK,[0,-.12,.35,.80,1.12,1.04,.97,1.]); n=60; v=np.linspace(0,1,n); y=206+352*v; w=(17+34*v**1.2)*(1+.12*u*np.sin(v*9+1)); x=-520-30*v+u*(52*np.sin(v*6.6+.3)*(.35+.9*v)+26*v)
    P=np.stack([CX+x,y],1); T=np.gradient(P,axis=0); T/=np.hypot(*T.T)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); W=S.tex('assets/plates/s02/water2.png'); L=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]/900.
    white=S.tex(np.full((4,4,4),255,np.uint8),'s18white')
    for k,col in(((1.42,(.20,.27,.12)),(1.20,(.36,.34,.17))) if p>=CUT0 else ((1.16,(.30,.30,.15)),)): S.mesh(white,np.stack([P-N*(w*k)[:,None],P+N*(w*k)[:,None]],1),tint=col)
    uv=np.stack([np.stack([.30+.0*L,.34+L*.55],1),np.stack([.30+.16+0*L,.34+L*.55],1)],1); S.mesh(W,np.stack([P-N*w[:,None],P+N*w[:,None]],1),uv=uv[...,::-1]*[1,.6]+[0,.2],tint=(1.0,1.03,1.06))
    if u<.9:          # the ditch had stone edges, ruled off
        for sd in(-1,1): q=P+N*(w*1.1*sd)[:,None]; S.mesh(white,np.stack([q-N*4,q+N*4],1),tint=(.55,.55,.55),opacity=1-u if u>0 else 1.)
    if p<CUT0 and u>.05:
        R_=np.random.RandomState(4)
        for j in range(2,n-1,1):
            for sd in(-1,1): h_=(.16+.16*v[j])*(1+.3*R_.rand()); q=P[j]+N[j]*w[j]*1.08*sd; S.sprite(f'assets/plates/s02/tuft{R_.randint(0,3)}.png',q[0]+R_.uniform(-3,3),q[1]+6+5*v[j],scale=h_*min(1.,u*1.2),anchor=(.5,.86),flip=bool(R_.rand()<.5),rot=R_.uniform(-8,8),tint=(1.10,1.04,.86))
    k=.5+.5*math.sin(p*1.571); e=P[::7]; S.points(e+N[::7]*(w[::7]*(.3*k-.1))[:,None],np.stack([w[::7]*.9,np.full(len(e),3.)],1),(1.,1.,1.,.55))
# ================================================================ 3 the crooked house pops up
class Squash:
    def __init__(s,S,k,y0): s.S=S; s.k=k; s.y0=y0
    def __getattr__(s,n): return getattr(s.S,n)
    def sprite(s,img,x=0,y=0,sy=1,**k): s.S.sprite(img,x,s.y0+(y-s.y0)*s.k,sy=sy*max(s.k,.05),**k)
def houseup(p): return ok(p,HOUSE,[.13,.08,.08,.24,.42,.60,.82,1.16,.92,1.05,1.])
def house0(S,t): k=S.hk; S_=S if k==1 else Squash(S,k,318.); HOUSE0(S_,t)
HOUSE0=None
# ================================================================ 4 the red hats fly off, all together, like birds: place, width, lean, direction
HAT=[(372,-268,220,-14,1),(43,-236,190,3,-1),(-666,-428,120,0,-1),(-452,-292,130,4,-1),(-872,24,124,-8,-1),(392,40,150,4,1),(700,12,138,-4,1),(-222,-80,92,0,-1)]
def hats(S,p,far):
    for i,(x,y,w,r,d) in enumerate(HAT):
        if i==0 or far!=(i in(2,3)): continue          # (the one on the roof is gone: over the flat house it hung before the legs of the man with the beam)
        if i==5 and p<CUT0: x,y=S.v2.b2head[0],S.v2.b2head[1]+22.          # it sits on the head of the man with the beam
        k=round((p-HATS)*8)-2; y=318.+(y-318.)*S.hk if i==0 else y          # the one on the roof goes down and up with the roof
        if k>=11: continue
        if -2<=k<0: x,y,r,sq=x,y+7,r,(.84,.74)[k+2]          # all together they duck
        elif k>=0: q=[(0,8,0,.80),(6,-46,8,1.1),(26,-112,-10,1.),(58,-190,12,1.),(100,-262,-10,1.),(152,-340,12,1.),(214,-420,-8,1.),(284,-510,10,1.),(364,-600,-8,1.),(452,-700,10,1.),(540,-800,0,1.)][k]; x,y,r,sq=x+d*q[0],y+q[1],r+q[2]*d,q[3]
        else: sq=1.
        if k<-2: sq=1.
        S.sprite('assets/cut/cast/hat_of_order.png',CX+x,y,w=w,rot=r,sy=sq,anchor=(.5,.94),shadow=.40,shadow_off=(5,8 if k<1 else 26),shadow_blur=8,sat=1.15)
# ================================================================ 5 the eyes in the walls close and become windows
EYE=[(-694,-182,132),(-604,-96,96),(-458,-226,100)]
def window(c):
    import skia
    P=lambda *a,**k:skia.Paint(AntiAlias=True,Color=skia.Color(*a),**k); f=skia.Path(); f.moveTo(-26,48); f.lineTo(-26,-12); f.quadTo(-24,-42,0,-54); f.quadTo(24,-42,26,-12); f.lineTo(26,48); f.close(); c.drawPath(f,P(92,78,62)); g=skia.Path(); g.moveTo(-19,43); g.lineTo(-19,-10); g.quadTo(-17,-34,0,-44); g.quadTo(17,-34,19,-10); g.lineTo(19,43); g.close(); c.drawPath(g,P(250,196,92)); s=skia.Paint(AntiAlias=True,Color=skia.Color(92,78,62),Style=skia.Paint.kStroke_Style,StrokeWidth=5); c.drawLine(0,-44,0,43,s); c.drawLine(-19,-6,19,-6,s); c.drawLine(-19,18,19,18,s); c.drawRect(skia.Rect.MakeXYWH(-32,46,64,8),P(120,104,84))
def eyes(S,p):
    E='assets/cut/s08/'
    for i,(x,y,w) in enumerate(EYE):
        k=round((p-EYES-.125*i)*8); X=CX+x
        if k<5:
            if k<2: S.sprite(E+'eye_white.png',X,y,w=w); S.sprite(E+'eye_pup.png',X+.05*w*math.sin(step(p)*2.1),y,w=w); S.sprite(E+'eye_lid.png',X,y-(0 if k<0 else -.06*w),w=w)
            else: S.sprite(E+'eye_shut.png',X,y,w=w)
        else: g=[.55,1.18,.94,1.][min(k-5,3)]; S.draw2d(window,key='s18win',w=80,h=130,x=X,y=y,sx=w/112.*g,sy=w/112.*g,shadow=.3,shadow_off=(2,3),shadow_blur=3)
# ================================================================ 6 the golden poet
def poet(p):
    """k: 0 gold .. 1 flesh; u: how far he bends to his daisy; the spots of blue, picture units; o: how far he has turned to the Fool and holds the daisy out to him"""
    R=ok(p,POET,[0,26,64,118,186,262,350,470]); k=0. if p<OFFER else 1.; u=0.; o=pick(p,[(0,None),(OFFER,'hear_b'),(OFFER+.375,'lift2_b'),(OFFER+.5,'hold_b'),(BOTH+.125,'hold_s'),(BOTH+.375,'hold_t'),(SMELL+.25,'lift2_t'),(SMELL+.375,'hear_t'),(SMELL+1.125,'hear_n'),(SMELL+1.375,'hear_t')]); S_.v2.given=p>=SMELL;          # he hears that somebody is there and looks up from his flower; then he holds it out to him
    return k,u,[(-118.,52.,float(R))] if R else [],o
# ================================================================ the picture
S_=None
def acts(S,p,vt):
    global S_; S_=S
    k,u,S.blots,S.offer=poet(p); S.v2.frz=8. if p<CUT0 else None; S.v2.flockx=50. if p<CUT0 else 0.; VA.CARX=85. if p<CUT0 else 0.; a=VA.acts(S,k,u); st=a['stage']; S.hk=houseup(p)
    a['far']=lambda s,t:(JK.far(s,p,vt),eyes(s,p),hats(s,p,True)); a['field']=lambda s,t:trees(s,p)
    def stage(s,t): brook(s,p); JK.stage(s,p,vt); st(s,t); p>=CUE[0] and VA.at(s,lambda q,_:JK.sitter(q,_),t,1262,-800); hats(s,p,False)
    a['stage']=stage; return a
def picture(S,p,vt):
    N=S.v2; VA.draw(N,vt,acts(N,p,vt))
def well(S,vt):
    """the land when everything is well (the finished page)"""
    with S.group(keep=True) as g: picture(S,999.,vt)
    c=S.cc; S.camera(c[0],c[1],0,c[2]); S.layer_sprite(g,0,0,w=1920)
#      how far the drawing, how far the colour has run from the seam (units)
def drawn(t): return keys(t,[(PEN,0.),(PEN+1.375,1300.,lambda u:u**1.5)])
def ran(t): return keys(t,[(WET,0.),(WET+.375,130.,smooth),(CUE[0]-.0625,1130.,lambda u:.65*u+.35*u*u),(CUE[0],1131.),(CUE[0]+.5,1300.,smooth)])          # it has run over everything we see before the first thing gets well
HEALF='''
uniform sampler2D g; uniform float A,C,ss; 
float gr(vec2 u){ return dot(textureLod(g,u,0.).rgb,vec3(.3,.59,.11)); }
vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); vec2 u=p/vec2(R.x/R.y,1.)*.5+.5; vec2 s=vec2(q.x,q.y-clamp(q.y,-280.,460.)); float d=length(s*vec2(1.,1.15)); float w=(fbm(q*.0052+3.)-.5)*190.+(fbm(q*.022)-.5)*62.+(vnoise(q*.13)-.5)*9.; float e=d+w*smoothstep(0.,120.,d);
 vec3 c=texture(g,u).rgb; vec2 o=vec2(1.6)/vec2(1920.,1080.); float gx=gr(u+vec2(o.x,0.))-gr(u-vec2(o.x,0.)),gy=gr(u+vec2(0.,o.y))-gr(u-vec2(0.,o.y)); float ink=smoothstep(.055,.20,length(vec2(gx,gy))*(.85+.3*vnoise(q*.5)));
 vec3 m=vec3(0.); for(int i=0;i<9;i++) m+=texture(g,u+(vec2(float(i%3),float(i/3))-1.)*5./vec2(1920.,1080.)).rgb; float l=dot(m/9.,vec3(.3,.59,.11)); vec3 pap=vec3(.80,.77,.71)*(.96+.07*fbm(q*.03)); vec3 wash=pap*mix(.50,1.02,smoothstep(.10,.80,l)); vec3 dr=mix(wash,vec3(.21,.17,.15),ink*.92);
 float a=smoothstep(8.,-8.,e-A); float k=smoothstep(3.,-3.,e-C); float ed=e-C; float wet=exp(-pow((ed+16.)/16.,2.)); vec3 col=c*(1.-.30*wet)+vec3(.10,.13,.16)*exp(-pow((ed+44.)/22.,2.)); vec3 r=mix(dr,col,k*step(.5,C)); float pen=exp(-pow((e-A)/14.,2.)); return vec4(r,a); }'''
def land(S,t,vt):
    p=step(t); A,C=drawn(t),ran(t)
    if A<=0: return
    with S.group(keep=True) as g: picture(S,p,vt)
    if C<1290:
        with S.group(keep=True) as h: S.shader(HEALF,dict(g=g['tex'],A=float(A),C=float(C)))
        g=h
    c=S.cc; S.camera(c[0],c[1],0,c[2]); S.layer_sprite(g,0,0,w=1920)
# ================================================================ he stands in the middle of the picture; then he goes down to his friends
def initial(S,t):
    S.sprite(S.mg.ini,95.,692.,w=248,shadow=.35,shadow_off=(3,5),shadow_blur=8); outsider(S,clock(t),95.,692.+9*math.sin(t*1.7)*0,56,open=1.,opacity=1.-.5*smooth(prog(t,REACH,TAKEH+.25)))          # quieter while the two hands meet beside it
XF=130.          # where he stands
P0=dict(torso=0,head=0,armL=10,armR=-10,foreLo=8,foreRo=-8,legL=11,legR=-13)
UPY=536.          # where he stands: in the grass, just inside the frame
B=[dict(t=HEAL,pose=dict(P0,torso=-3,head=-4,armL=-4,foreLo=6,armR=-16,foreRo=-12),face='wonder',swap=dict(eyes='left')),
 dict(t=WET+.625,pose=dict(P0,torso=-7,head=-13,armL=62,foreLo=112,armR=-34,foreRo=-40),face='wonder',swap=dict(eyes='left',brows='up',mouth='smile')),          # it is colour, it does not hurt: he smiles
 dict(t=POET+.125,pose=dict(P0,torso=-2,head=2,armL=-4,foreLo=6,armR=-22,foreRo=-16),face='wonder',swap=dict(eyes='left')),
 dict(t=HANDC,pose=dict(P0,torso=-9,head=-6,armL=40,foreL=40,armR=-24,foreRo=-20,legL=12,legR=-13),face='wonder',swap=dict(eyes='left'),mv=2),          # somebody looks at him and gives him something: he takes the flower
 dict(t=SMELL+.25,pose=dict(P0,torso=-5,head=-12,armL=40,foreL=70,armR=-24,foreRo=-20,legL=12,legR=-13),face='happy',swap=dict(eyes='left'),mv=2),          # and smells it
 dict(t=SMELL+1.,pose=dict(P0,torso=-7,head=4,armL=40,foreL=70,armR=-24,foreRo=-20,legL=12,legR=-13),face='happy',swap=dict(eyes='left',brows='up',mouth='smile'),mv=2)]          # and looks up at the one who gave it
def fool(S,t):
    p=step(t); from pagecast import dm
    a=beats(t,B,seed=11); x,y,h,r,sq=XF,UPY,520.,0,1.; q,f,sw=a['pose'],a['face'],a['swap']
    w=(p-WALK)*8; fl=False
    if w<0: SW.fool(S,t,p); return          # the page changes under him; he has not moved
    if w<7.5:          # from where he stood and pulled, past the seam, to the other side of it; one step a pose
        i=int(round(w)); u=(i+1)/8.; x=[-500,-415,-325,-235,-145,-55,35,100][i]; h=lerp(640.,520.,u); gy=lerp(502.,UPY,u); y=gy+(0,-12)[i%2]+(58*h/520 if i<7 else 0); e=(1,-1)[i%2]; fl=i<7; q=dict(P0,torso=6,head=2,legL=30*e,legR=-30*e,shinL=-26*(e<0),shinR=-26*(e>0),armL=10-34*e,armR=-10-34*e)          # long steps, one a pose, his legs in full view
    else: gy=y
    VA.zonec.ground(S,x-4,gy-1,150 if w>=7.5 else 210,11,.42)          # it goes with him; his feet are on it
    if p>=HANDC: ST.takes(S,t,p,x,y,h,q,f,sw)
    else: S.mgfool.draw(x,y,h,t=t,pose=q,face=f,swap=sw,flip=fl,show=('openL','openR'),seed=11,rot=r,squash=sq,shadow=.42,shadow_off=(5,8),shadow_blur=10,rim=.35)
    if WET+.375<=p<GO:          # he stands IN the grass: blades before his shoes
        for i,(dx,k) in enumerate(((-44,.40),(-8,.46),(34,.40),(66,.34))): S.sprite(f'assets/plates/s02/tuft{i%3}.png',x+dx,y+9,scale=k,anchor=(.5,.86),flip=bool(i%2),tint=(1.06,1.02,.88))
HATD=(6.,-62.)          # from his neck to the brim of the cap
def setup(S):
    global HOUSE0
    if HOUSE0 is None:
        HOUSE0=VA.zonec.house; VA.zonec.house=house0; c0=VA.zonec.carrier; VA.CARX=0.; VA.zonec.carrier=lambda p:(c0(p)[0]+106.+VA.CARX,*c0(p)[1:])          # the man with the beam stands a little further to the right: the middle is the Fool's
    S.v2.hk=1.; N=S.v2; Z=VA.zonec; x,po,_=Z.carrier(8.); M=N.b2.solve(x,Z.BY,Z.BH,po,t=0.,seed=7,jitter=0); q=N.b2.parts['head']; a=N.b2.point(M,'head',q['pivot'][0],q['pivot'][1]); b=N.b2.point(M,'head',q['pivot'][0],q['pivot'][1]-100); N.b2head=(a[0]-2276.+85.+HATD[0],a[1]+HATD[1])
