"""s10, 15.75 to 21.5: the devils come. A closed snout pushes in through the tear, opens: fire. Out of its throat the black devil with his hook comes at us; he on his tower ducks. At once the great one: up to the lens, looks at us, at him, grins, goes off over his head to the left. The mouth turns and pushes on, out of the picture to the right, with its smoke: they are on their way into the land (s25)."""
from world import *
import skia
from act1 import ktear,TR,shake,mix_,foot_shadow,END
from far import tower_far
D0,D1=END,END+5.75
HX,HY,HS=478.,18.,.90; HC=(505.,30.); HR=345.          # hinge of the jaws on the stage, scale; the tear
OPEN=1.0; W1,FACE,UP_,PAST,GRIN,LUNGE,AWAY=1.5,3.0,3.375,3.875,4.375,5.0,5.125          # the great face: comes out of the throat | stands and looks at us | looks past us, at him | looks at us again and grins | off to the left, over his head | the mouth goes out to the right
RED='''uniform sampler2D g; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); float l=clamp(dot(c.rgb,vec3(.42,.42,.16))*1.15,0.,1.3); float h=smoothstep(.0,.5,c.b-c.r); vec3 k=mix(vec3(.09,.012,.02),vec3(.66,.055,.025),smoothstep(.02,.34,l)); k=mix(k,vec3(1.0,.30,.05),smoothstep(.30,.66,l)*(1.-.45*h)); k=mix(k,vec3(1.08,.72,.26),smoothstep(.68,1.0,l)); return vec4(k,c.a); }'''
def paths(S):
    if not hasattr(S,'hellp'): S.hellp=np.load(C+'hell_paths.npy',allow_pickle=True).item()
    return S.hellp
def rotp(q,a,o): r=math.radians(a); c,s=math.cos(r),math.sin(r); q=np.asarray(q,float)-np.array(HI); return np.stack([q[:,0]*c-q[:,1]*s,q[:,0]*s+q[:,1]*c],1)*HS+np.array(o)
HI=(1100.,640.)
def jaws(u):
    """offset of the head to the right (behind the torn edge), turn of the upper and of the lower jaw. It comes in with its mouth shut: one animal"""
    dx,dy=pick(u,[(0,(560,20)),(.125,(420,10)),(.25,(380,6)),(.5,(360,4)),(.625,(200,0)),(.75,(130,0)),(.875,(140,0)),(OPEN,(110,0)),(1.125,(60,0)),(1.25,(20,0)),(1.375,(-6,0)),(1.5,(0,0))]); a,b=pick(u,[(0,(-45,21)),(.5,(-43,19)),(.625,(-45,21)),(.875,(-46,22)),(OPEN,(-37,17)),(1.125,(-26,12)),(1.25,(-12,5)),(1.375,(3,-2)),(1.5,(0,0))])
    if u>1.55: a+=1.6*math.sin(u*5.2); b-=.8*math.sin(u*5.2+.4)
    return dx,dy,a,b
def burn(u): return pick(u,[(0,0.),(OPEN,.22),(1.125,.42),(1.25,.66),(1.375,.88),(1.5,1.)])
def throat(S,t,u,p):
    """the mouth: black, then the fire comes up in it. Tongues of flame with curved edges over the lower lip"""
    dx,dy,a,b=jaws(u); o=(HX+dx,HY+dy); P=paths(S); U_,L_=rotp(P['up'],a,o),rotp(P['lo'],b,o); k=burn(u)
    e0,e1=L_[-1]+np.array([60,-6]),U_[0]+np.array([40,10]); d=e1-e0; n=np.array([d[1],-d[0]])/np.hypot(*d); n=n if n[0]<0 else -n; N=7
    if getattr(S,'cpu',0):
        A,c=TR._aff(S); q=np.vstack([U_,L_]); S.layer(S.polymask(q@A.T+c),tint=(.2+.8*k,.1+.25*k,.05)); return
    def shape(tong):
        w=skia.Path(); w.moveTo(*U_[0]); [w.lineTo(*v) for v in U_[1:]]; [w.lineTo(*v) for v in L_[1:]]; w.lineTo(*e0)
        if not tong: w.lineTo(*e1); w.close(); return w
        for i in range(N):
            m=math.sin(math.pi*(i+.5)/N)**.7; ln=(90+130*rnd('fl',i))*(.75+.25*math.sin(p*7+i*2.3))*k*(.35+.65*m); b0,b1=e0+d*i/N,e0+d*(i+1)/N; tip=e0+d*(i+.62)/N+n*ln+np.array([-10.,-.55*ln]); c0=b0+n*ln*.55+d*(-.02); c1=e0+d*(i+.72)/N+n*ln*.42; w.quadTo(*c0,*tip); w.quadTo(*c1,*b1)
        w.close(); return w
    def white(c): c.drawPath(shape(k>.3),skia.Paint(AntiAlias=True,Color=skia.ColorWHITE))
    with S.group(keep=True) as M: S.draw2d(white,w=2400,h=1500)
    with S.group(mask=M['tex']):
        S.shader('vec4 image(vec2 p){ return vec4(.035,.012,.022,1.); }',{})
        if k>0:
            with S.group(keep=True) as F: TR.flames(S,HX+dx-190,HY+40,430,t*1.25,1.,0.,1.,26)
            with S.group(opacity=min(1.,k*1.05)): S.shader(RED,dict(g=F['tex']))
    if k>.3: S.draw2d(lambda c:c.drawPath(shape(True),skia.Paint(AntiAlias=True,Color=skia.Color(58,10,14),Style=skia.Paint.kStroke_Style,StrokeWidth=5,StrokeJoin=skia.Paint.kRound_Join)),w=2400,h=1500)
def jaw(S,n,a,o,**k): S.sprite(C+f'hell_{n}.png',o[0],o[1],scale=HS,rot=a,anchor=(HI[0]/1340,HI[1]/1240),edge=0,**k)
def head(S,u,L):
    dx,dy,a,b=jaws(u); o=(HX+dx,HY+dy)
    for n,r in(('low',b),('up',a)):
        with S.group(keep=True) as g: jaw(S,n,r,o)
        if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
        lit(S,g,L if u>=OPEN else (0,-100),rw=6,rim=.35 if u<OPEN else .0,dark=.10,hem=0,inhole=True,amb=(.86,.80,.96) if u<OPEN else (1.12,.86,.76))
        if u>=OPEN and not getattr(S,'cpu',0): firelit(S,g,L,.8)
FIRE='''uniform sampler2D g; uniform vec2 L; uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,-p.y*540.); vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; float a=texture(g,v).a; if(a<.01) return vec4(0.); vec2 d=L-q; float D=length(d); d/=D+1e-3; vec2 n=vec2(d.x,-d.y)/vec2(1920.,1080.); float s=0.; for(int i=1;i<=6;i++) s+=1.-texture(g,v+n*float(i)*2.4).a; s/=6.; float e=smoothstep(.1,.8,s)*exp(-D/900.); return vec4(vec3(1.25,.42,.10),a*e*k); }'''
def firelit(S,g,L,k):
    """a red edge on the side of the fire"""
    if not getattr(S,'cpu',0): S.shader(FIRE,dict(g=g['tex'],L=(float(L[0]),float(L[1])),k=float(k)))
# ---------------------------------------------------------------- the devils
def blackdevil(S,x,y,h,p,st=0.,lean=0.):
    """he is one drawing with a hook in his fist; the leg is used twice. (x,y): under his hip, on the ground. st -1..1: stride"""
    k=h/730.; hip=(492.,440.); r=math.radians(lean); X,Y=x,y-300*k; f=lambda n,a,dx=0,dy=0,**q: S.sprite(C+f'hell_devil_{n}.png',X+dx*k,Y+dy*k,scale=k,rot=a,anchor=(hip[0]/660,hip[1]/770),edge=0,**q)
    f('leg',-54-24*st+lean*.3,22,6,bright=.72); f('leg',-18+24*st+lean*.3); f('body',lean+3*st)
def group_dev(S,L,fn,amb,off=(22,36),drop=.4,mask=None,fk=.9):
    with S.group(keep=True) as g: fn()
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
    if drop>0: dropsh(S,g,off,drop,mask,3.2)
    lit(S,g,L,amb=amb,rw=6,rim=.0,dark=.22,hem=.3,inhole=True); firelit(S,g,L,fk)
def walkto(u,keys_):
    """steps: each key is held until the next one"""
    return pick(u,keys_)
#              u     x    y    h   stride lean
BD=[(W1,(330,352,330,.45,-6)),(1.625,(300,366,380,-.30,-4)),(1.75,(262,392,460,.65,-6)),(1.875,(222,425,560,-.30,-2)),(2.0,(190,462,680,.7,-6)),(2.125,(166,505,790,-.2,-2)),(2.25,(150,540,870,.35,0)),(2.375,(146,545,880,.35,3)),(2.625,(120,640,1080,-.2,-4)),(2.75,(70,800,1420,.6,-8)),(2.875,(-60,1080,1980,.2,-10))]; BDOUT=3.0
BAR=446.
def border(S):
    """the page's own border at the bottom of the picture"""
    S.sprite(P+'margin.jpg',0,BAR,w=3000,anchor=(.5,0)); S.viv.draw(1.,0,BAR-20,1.,glint=.6); S.sprite(C+'bar2.png',0,BAR,h=92,anchor=(.5,.5),shadow=.45,shadow_off=(4,12))
def smoke(S,u,t):
    """three closed puffs out of the corner of the mouth, straight up and away; they move without steps (they are not paper)"""
    for i in range(4):
        v=(u-OPEN-.15-i*.75)/2.6
        if not 0<v<1: continue
        x=lerp(HX-250,HX-560-60*(i%2),v**.8); y=lerp(-190,-640,v); S.sprite(C+f'smoke{(1,4,3,1)[i]}.png',x,y,scale=lerp(.25,1.0,v**.7)*(1.,.75,1.,.95)[i],rot=-16*v+(i*47)%40-20,anchor=(.5,.5),opacity=min(1.,v*9),edge=0,tint=(1.,.92,.95),flip=bool(i%2))
def away(S,u,p,L):
    """the mouth has turned: it pushes on over the page and out of the picture to the right, its smoke behind it"""
    if u<AWAY: return
    d=pick(u,[(AWAY,480),(AWAY+.125,820),(AWAY+.25,1220),(AWAY+.375,1660),(AWAY+.5,2150)]); a,b=pick(u,[(AWAY,(-34,16)),(AWAY+.125,(-42,20)),(AWAY+.25,(-45,21))])
    with S.group(keep=True) as h: [jaw(S,n,r,(HX+110,HY)) for n,r in(('low',b),('up',a))]
    with S.group(keep=True) as g:
        S.sprite_m(h['tex'],np.array([[-1920/h['tex'].size[0],0,960.+d],[0,-1920/h['tex'].size[0],540.],[0,0,1.]]),screen=True) if not getattr(S,'cpu',0) else S.sprite_m(h['tex'],np.array([[-1920/h['tex'].size[0],0,960.+d],[0,1920/h['tex'].size[0],-540.],[0,0,1.]]),screen=True)
        for i,(x,y,k,f) in enumerate(((-690,-430,.70,3),(-700,400,.72,1),(-640,-200,.74,4),(-660,190,.76,3),(-800,0,.80,1),(-900,-230,.48,4),(-920,210,.46,3))): S.sprite(C+f'smoke{f}.png',x+d,y+HY-20*i*(u-AWAY),scale=k,rot=i*47%50-25+12*(u-AWAY)*(1 if i%2 else -1),anchor=(.5,.5),edge=0,tint=(1.,.92,.95),flip=bool(i%2))
    if not getattr(S,'cpu',0): g['tex'].build_mipmaps()
    dropsh(S,g,(30,46),.5,None,3.2); lit(S,g,L,rw=6,rim=.35,dark=.10,hem=0,inhole=True,amb=(.92,.84,.94))
def hell(S,t):
    p=step(t); u=p-D0; tu=t-D0; S.hm=None; zz=keys(tu,[(0,1.),(OPEN,1.),(1.5,1.03),(FACE,1.03),(UP_,1.06),(LUNGE,1.07),(5.75,1.04)]); S.camera(keys(tu,[(0,0),(5.75,-16)]),keys(tu,[(0,0),(5.75,-6)]),0,zz); [shake(S,t,D0+a,b) for a,b in((.125,6),(.625,8),(1.125,13),(2.0,4),(2.25,6),(2.75,9),(LUNGE+.125,11),(AWAY+.25,7))]
    S.sprite(S.sky3,40,0,w=2500,bright=.72,glint=.5); k=smooth(prog(tu,OPEN,OPEN+.6))*(1-smooth(prog(tu,AWAY-.05,AWAY+.3))); amb=(lerp(1.,1.05,k),lerp(.94,.74,k),lerp(.92,.68,k)); L=S.project(HX-300,HY+60)
    bd=lambda:blackdevil(S,*pick(u,BD)[:3],p,*pick(u,BD)[3:]); red=lambda t0:tuple(lerp(a,b,min(1.,max(0.,(u-t0)/.5))) for a,b in((.62,.96),(.34,.72),(.32,.68)))        # they come out of the fire dark red and get their own colours step by step
    def inside():
        if u>=AWAY: return
        if u>=OPEN: smoke(S,tu,t)
        throat(S,t,u,p)
        if W1<=u<1.875: group_dev(S,L,bd,red(W1),drop=0)
        if FACE<=u<FACE+.25: lens(S,u,p,L)
        head(S,u,L)
    T=ktear(S,HC[0]-505,HC[1],HR,t,grow=1.,ring=1.,snap=1.,between=inside,amb=amb,spill=1.); S.hm=T.group
    if not getattr(S,'cpu',0) and k>0: S.points([(HX-330,HY+60)],[(1500*k,1300*k)],(1.0,.16,.03,.30*k),blend='add')
    tower_far(S,p,-585,214,.66,L,act=pick(u,[(0,'hands'),(OPEN+.125,'flinch'),(1.875,'duck'),(3.25,'rise'),(3.5,'hands'),(PAST+.125,'shrink')]),amb=(1.0,.86,.82))          # the fire: he starts back | the hook comes by: he ducks | the great one looks at him: he shrinks
    border(S)
    if 1.875<=u<BDOUT: q=pick(u,BD); foot_shadow(S,q[0]-40,q[1]-6,q[2]*.24); group_dev(S,L,bd,red(W1),off=(34,48))
    away(S,u,p,L)
    if FACE+.25<=u<LUNGE+.5: lens(S,u,p,L)
    S.post.update(vig=.30,vcol=(.26,.12,.16),bloom=.36,paper=.26,sat=1.06)
def lens(S,u,p,L):
    """one of them puts his face to the glass and grins"""
    x,y,h,ro=pick(u,[(FACE,(300,150,330,-8)),(FACE+.125,(270,140,520,5)),(FACE+.25,(236,112,860,-3)),(UP_,(214,86,1100,1)),(UP_+.125,(215,84,1080,0)),(PAST,(205,76,1080,-4)),(PAST+.125,(199,84,1080,-7)),(GRIN,(215,100,1080,-2)),(GRIN+.125,(215,90,1080,4)),(GRIN+.25,(215,84,1080,3)),(LUNGE,(150,30,1300,-5)),(LUNGE+.125,(-60,-60,2000,-10)),(LUNGE+.25,(-520,-330,2900,-16)),(LUNGE+.375,(-1300,-900,3900,-22))]); n='lens_us' if u<PAST else 'lens_past' if u<GRIN else 'lens_us_grin'
    def fn():
        S.sprite('assets/cut/cast/sitter/torso.png',x-10,y+h*.18,w=h*1.0,anchor=(.5,.06),edge=0,bright=.8)
        S.sprite(C+n+'.png',x,y,h=h,rot=ro,anchor=(.5,.62),edge=.6)
    group_dev(S,L,fn,tuple(lerp(a,b,min(1.,max(0.,(u-FACE)*2.6))) for a,b in((.62,.98),(.30,.80),(.26,.76))),off=(40,50),drop=.5 if u>=FACE+.25 else 0)
