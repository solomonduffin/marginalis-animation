"""THE ABDUCTION, 9.0 to 10.95 (flight time; film time is .25 less). The winged one comes down from above, 9.5 it has the woman in rose by both wrists, its arms stretched down, she hangs upright far below its body, face to us; 9.75 to 10.0 held near; then up and off into hell over the heads.
Its body never touches hers: nothing but its two fists on her two wrists (order of 29 December). Parts: scenes/s30/bake_take.py"""
import math,os,numpy as np
from kit import step,Puppet
from kit.puppet import mat
import flight as F
D='assets/cut/s30/take/'; T0,T1=9.0,10.95; SEIZE=9.5; HER=9.25      # until HER she runs as a card (places.fear)
# flight time, right of the lens, height of her hem above the ground, away (men), devil's fists above her wrists, and beside them
K=((8.9,-2.1,0,4.5,3.2,-1.7),(9.125,-1.85,0,4.4,1.5,-.95),(9.25,-1.8,0,4.4,.75,-.5),(9.375,-1.75,0,4.4,.22,-.12),(9.5,-1.72,.10,4.4,0,0),(9.625,-1.70,.60,4.4,0,0),(9.75,-1.68,.90,4.4,0,0),(10.,-1.72,1.25,4.45,0,0),(10.25,-1.95,1.85,5.7,0,0),(10.5,-1.75,3.4,9.2,0,0),(10.75,-2.2,7.2,18.,0,0),(10.875,-2.6,11.,30.,0,0))
I=lambda t,j:float(np.interp(t,[k[0] for k in K],[k[j] for k in K]))
def setup(S):
    S.rose=Puppet(S,'assets/cut/cast/vil_rosegown')
    for n in 'body arm legN legF tail wing shinA shinB'.split(): S.tex(D+n+'.png')
def place(W,t):
    """her feet: X,Y,Z and depth"""
    x,d=I(t,1),I(t,3); P=np.array(W.C)+np.array(W.f0)*d+np.array(W.r0)*x; Y=float(F.ground(np.array(P[0]),np.array(P[2]))[0])+I(t,2); return P[0],Y,P[2]
def her(S,x,y,k,t,p):
    """-> puppet matrices, where her two wrists are. The arms go up beside her head; before it has her they go up in fright"""
    j=int(round(p*8)); w=j//2%2; caught=p>=SEIZE; up=1. if p>=9.375 else .55
    q=dict(armR=((-38 if up==1 else -22)+(0 if caught else 5*w),0,0,1.7,1.4),armL=(160 if up==1 else 118),foreL=(-285 if up==1 else -250)+(0 if caught else 6*w),hips=(4 if w else -4) if caught else (3 if w else -3),head=-4 if caught else (3 if w else -2)); h=1.5*k; r=(3 if w else -3) if caught else (5 if w else -4)
    return q,h,r,w
def devil(S,L,R,k,p,part,fx):
    """L, R: the two wrists (stage). The near fist takes L, the far one R. Everything in pixels of the scan / 2"""
    s=.00175*k; j=int(round(p*8)); w=j//2%2; ro=54+(2 if w else -2)
    near=np.array([800.,716.]); B=mat(0,0,ro,s,s,0,0); f=(B@np.array([*near,1.]))[:2]; B[0,2]+=L[0]-f[0]; B[1,2]+=L[1]-f[1]; at=lambda x,y:(B@np.array([x,y,1.]))[:2]
    flap=(-6,6,14,4)[j%4]
    if part=='back':
        sh=at(470,335); S.sprite(D+'wing.png',*sh,scale=s*.80,rot=-26-flap,anchor=(.07,.62),**{**fx,'tint':tuple(c*.62 for c in fx['tint'])})      # far wing, to the right
        hp=(545,850); S.sprite_m(D+'legF.png',B@mat(hp[0]-40,hp[1]-20,30+(8 if w else -6),1,1,575,850),**{**fx,'tint':tuple(c*.72 for c in fx['tint'])}); S.sprite_m(D+'tail.png',B@mat(225,860,20+(9 if w else -9),1,1,225,870),**fx)
        S.sprite_m(D+'legN.png',B@mat(350,840,22+(-6 if w else 9),1,1,350,850),**fx)
    else:
        a=at(500,320); d=np.array(R)-a; ln=math.hypot(*d); base=math.hypot(800-400,716-370); S.sprite_m(D+'arm.png',mat(a[0],a[1],math.degrees(math.atan2(d[1],d[0]))-math.degrees(math.atan2(716-370,400)),ln/base,ln/base,400,370),**{**fx,'tint':tuple(c*.74 for c in fx['tint'])})      # far arm: its fist lies on her right wrist
        S.sprite_m(D+'body.png',B,**fx); sh=at(365,385); S.sprite(D+'wing.png',*sh,scale=s*.95,rot=22+flap,flip=True,anchor=(.07,.62),**fx)      # near wing, to the left
    return at(467,110),s
def alone(S,W,t,q):
    """the winged ones of the crowd stretch their arms out before them, and the runner with the wooden leg bends over whoever is before him: in this time none of them on the left, behind nobody's back"""
    if T0<=t<T1+.25:
        x=(q['pos']-W.C)@W.R/np.maximum((q['pos']-W.C)@W.F,.3)*W.foc
        for n in('beast_red','beast_blue','pegleg_dancer'): e=S.J[n]; q['col'][(q['arr']==e['arr'])&(np.round(q['ex'][:,0])==e['layer'])&(x<120),3]=0.
    return q
SHADE='''uniform sampler2D g; uniform vec2 L; uniform float k; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); if(c.a<.004) return vec4(0.); vec3 r=c.rgb/c.a; float e=0.,b=0.; for(int i=1;i<=6;i++){ e+=1.-texture(g,v+L*float(i)).a; b+=1.-texture(g,v-L*float(i)*3.).a; } e/=6.; b/=6.; r*=1.-.55*b; r+=vec3(1.25,.62,.16)*pow(e,1.2)*k; return vec4(r*c.a,c.a); }'''
def actors(S,W,t,scr,go):
    if not T0<=t<T1: return []
    p=step(t); X,Y,Z=place(W,t); a=math.radians(-W.roll)
    def turn(P): x,y,z=W.project(P); return x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),z
    x,y,z=turn((X,Y,Z)); k=W.foc/z; fog=1-math.exp(-(z/34.)**1.5); st=F.statue(t); sx,sy,_=scr(st[0],st[1],st[2]+1.); n=max(1.,math.hypot(sx-x,sy-y+k)); lx,ly=(sx-x)/n,(sy-y+k)/n
    def f():
        q,h,r,w=her(S,x,y,k,t,p); M=S.rose.solve(x,y,h,q,rot=r,jitter=.4,seed=4,t=t); R=S.rose.point(M,'armR',232,72); L=S.rose.point(M,'foreL',262,108); dy,dx=I(t,4)*k,I(t,5)*k
        fl=dict(flat=fog*.75,flatcol=(.16,.05,.04)); dv=dict(tint=(.92,.40,.33),contrast=1.15,**fl); ro=dict(tint=(1.30,.90,.88),**fl); L2,R2=(L[0]+dx,L[1]-dy),(R[0]+dx,R[1]-dy)
        if I(t,2)<.7 and t>=HER: gx,gy,_=turn((X,Y-I(t,2),Z)); S.points([(gx,gy)],[(1.3*k,.22*k)],(0,0,0,.40))
        with S.group(keep=True) as g:
            if p>=9.375:      # two feet kick under the hem
                for i,(n_,px) in enumerate((('shinA',215),('shinB',345))): hx,hy=S.rose.point(M,'hips',px,640); S.sprite(D+n_+'.png',hx,hy,h=.36*k,anchor=(.5,.12),rot=(58 if (w+i)%2 else 26)+r,**ro)
            devil(S,L2,R2,k,p,'back',dv); S.rose.draw(x,y,h,t=t,pose=q,face='shock',rot=r,jitter=.4,seed=4,**ro) if t>=HER else None; e,s=devil(S,L2,R2,k,p,'front',dv)
        cr=math.radians(W.roll); l=(lx*math.cos(cr)-ly*math.sin(cr),lx*math.sin(cr)+ly*math.cos(cr)); S.shader(SHADE,dict(g=g['tex'],L=(l[0]*.0010,-l[1]*.0018),k=.55)); S.points([e],[170*s],(1.5,.42,.04,.30),blend='add'); S.points([e],[50*s],(2.4,1.3,.20,.9),blend='add')      # his eye glows
    return [(z*(1. if t<9.8 else .55),go(f))]      # nobody of the crowd in front of her
