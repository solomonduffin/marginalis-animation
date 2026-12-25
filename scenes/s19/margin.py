"""The little lives on the last page, in page units (frame centre = 0,0; y down; page 3300 x 2320). Scene 18 may import this to end on exactly the same picture:
    import sys; sys.path.insert(0,'scenes/s19'); from margin import Margin;  S.mg=Margin(S);  S.mg.draw(0.)   with the camera set to the page (scale .4655)"""
import math,sys,os
sys.path[:0]=[os.path.join('scenes','s01'),os.path.join('scenes','s19')]
import numpy as np
sys.path.insert(0,'scenes/t_drolleries')
from kit import *
from kit.page import page,hole,leaves,names,_ribbons,resample,A as PA
from kit.outsider import outsider
from kit.puppet import mat
from kit.acting import beats
from kit.hands import fists          # his new closed hands: put on once, here; scene 18 must not do it again to this puppet
import moves as dm, pull19 as QP
# version 2, round 1. Nothing here may change what is drawn at t <= 0: scene 18 ends on it.
GO=1.; LOOK=1.75; ONTO=2.25; LIFT=2.625; PRESS=3.; DARK=3.75          # the snail sets off; stops before the last hole and looks at it; crawls onto it; lifts its front; lowers its foot on the light; the light is out
OFF=4.125; TURN=4.5; CRAWL=4.75; REST=5.875          # it opens its eyes and turns round; has turned; crawls down the page; stands whole on the table (from pull19.W0 on it walks round to the candle's side)
IN=[(0,-205.),(GO,-205.),(1.125,-172.),(1.25,-116.),(1.375,-52.),(1.5,12.),(1.625,62.),(LOOK,86.),(ONTO,86.),(2.375,128.),(2.5,180.),(LIFT,205.)]          # where it is on the branch
PAINT=[dict(t=0,pose=dict(root=8,torso=0,head=6,armL=72,foreL=43)),dict(t=.125,pose=dict(root=4,torso=-3,head=7,armL=16,foreL=24),mv=5,ant=False),dict(t=4.875,pose=dict(root=4,torso=-3,head=13,armL=16,foreL=24),mv=3,ant=False)]          # he lets the brush sink into his lap while the picture comes nearer; then he sits and watches it go
PR=24.                       # radius of the last hole (page units), the same from scene 18 on. It is the tear itself: 36 drawings made from kit/tear.py (pinbake.py)
LIP=1240.          # the edge of the leaf
PATH=[(205,1018),(142,1029),(96,1060),(70,1112),(54,1178),(42,1248),(32,1318),(25,1376),(20,1424)]          # its way off the page (page units, as the big light picture sees them)
WAY=[(CRAWL+.125*i,w) for i,w in enumerate((0.,40.,90.,146.,204.,264.,324.,384.,442.,494.9))]          # how far it is when (steps of 1/8 s)
def path(ext=None,n=500):
    """points of the way, and how far (units) each is"""
    P=np.array(PATH if ext is None else [*PATH,*ext],float); q=[P[0]*2-P[1],*P,P[-1]*2-P[-2]]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=[np.array(v) for v in q[i:i+4]]; u=np.linspace(0,1,30,endpoint=i==len(P)-2)[:,None]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o=np.vstack(o); l=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; return l,o
KT=1.079779          # the table lies lower than the page: book units per page unit as the big light picture sees it
def tab(a): return (a[0]-.7112)*2320/KT,40.+(.0172414-a[1])*2320/KT          # place on the table (book units) -> page units
H1=2.15          # how much larger it is at the end of its walk than on the page: as large as the modelled snail that takes over there
HX,HY=385.,979.                                      # the last pinhole
IX,IY=95.,692.                                        # the initial
def by(x): return 1022-20*np.sin((np.asarray(x,float)+500)/330.)+.000045*(np.asarray(x,float))**2      # the branch
CLIP="""
uniform sampler2D SN; uniform vec3 C; uniform float LIP;
vec4 image(vec2 p){ float y=C.y-p.y*540./C.z-LIP; vec4 c=texture(SN,vec2(p.x*R.y/R.x,p.y)*.5+.5); return vec4(c.rgb/max(c.a,.001),c.a*(1.-smoothstep(-4.,2.,y))); }
"""
CROSS="""
uniform sampler2D SN; uniform vec3 C; uniform float LIP; uniform float LK; uniform vec3 GR;
vec2 toS(vec2 P){ vec2 q=(P-C.xy)*C.z/540.; return vec2(q.x*R.y/R.x,-q.y)*.5+.5; }
float hgt(vec2 s){ float a=0.; for(int i=0;i<4;i++){ a+=textureLod(SN,s,3.2+float(i)*1.05+log2(C.z*R.y/1080.*.75)).a; } a*=.25; vec4 c=textureLod(SN,s,2.2); float l=dot(c.rgb,vec3(.3,.6,.1)); return sqrt(clamp(a,0.,1.))+.10*l; }
vec4 image(vec2 p){ vec2 P=C.xy+vec2(p.x,-p.y)*540./C.z; float wob=3.*sin(P.x*.021)+2.*sin(P.x*.057+1.); float y=P.y-LIP-wob; if(y<-90.) return vec4(0.);
 vec2 Q=P; vec2 s=toS(Q); vec4 c=texture(SN,s); float a=c.a; vec3 col=c.rgb/max(a,.01); float flesh=smoothstep(-70.,18.,y);
 // roundness from the drawing's own outline
 float e=5.; float hx=hgt(toS(Q+vec2(e,0.)))-hgt(toS(Q-vec2(e,0.))), hy=hgt(toS(Q+vec2(0.,e)))-hgt(toS(Q-vec2(0.,e))); vec3 n=normalize(vec3(-hx*4.2,hy*4.2,1.)); float grain=fbm(Q*.09)-fbm(Q*.09+vec2(.35,.2)); n=normalize(n+vec3(grain*.35,grain*.25,0.));
 vec3 l=normalize(vec3(-.62,.52,.58)); vec3 h=normalize(l+vec3(0.,0.,1.)); float df=clamp(dot(n,l)*.85+.15,0.,1.); float sp=pow(max(dot(n,h),0.),46.); float sp2=pow(max(dot(n,normalize(vec3(-.25,.75,.6))),0.),14.); float rim=pow(1.-max(n.z,0.),2.5);
 vec3 base=pow(max(col,0.),vec3(2.2)); float g=dot(base,vec3(.3,.6,.1)); base=mix(vec3(g),base,1.25)*1.25;
 vec3 L=base*(vec3(1.,.70,.40)*df*1.75+vec3(.16,.13,.12))+vec3(1.,.82,.56)*(sp*1.0+sp2*.12)*mix(.06,1.,smoothstep(.03,.22,dot(col,vec3(.3,.6,.1))))+base*vec3(1.,.55,.28)*rim*.5; float mx=max(col.r,max(col.g,col.b)),st=(mx-min(col.r,min(col.g,col.b)))/max(mx,.01); L*=mix(.70,1.,smoothstep(.28,.60,st)); vec3 o=pow(1.-exp(-L*1.5*LK),vec3(1./2.2));
 float ae=textureLod(SN,s,1.5+log2(C.z*R.y/1080.*.75)).a; float edge=mix(smoothstep(.35,.9,a),smoothstep(.74,.95,ae)*smoothstep(.5,.95,a),smoothstep(-30.,30.,y)); float al=edge*flesh;
 // its shadow on the foot of the book and the wood
 vec2 e_=toS(Q+vec2(-26.,-22.)); float sh=textureLod(SN,e_,3.6).a*.78*smoothstep(-4.,24.,y)*step(0.,min(min(e_.x,1.-e_.x),min(e_.y,1.-e_.y))); if(GR.x>0.){ float d=P.y-GR.y; vec2 q=toS(vec2(P.x-d*.95,GR.y-6.-d*GR.z)); float s2=d>-30.?textureLod(SN,q,2.2+2.4*smoothstep(0.,90.,d)).a*.66*exp(-max(d,0.)/150.)*step(0.,min(min(q.x,1.-q.x),min(q.y,1.-q.y))):0.; vec2 q3=toS(P+vec2(-7.,-13.)); float s3=textureLod(SN,q3,3.).a*.85; sh=mix(sh,max(s2,s3),GR.x); } float A=al+sh*(1.-al); return vec4(o*al/max(A,.001),A); }
"""
PINN,PINR=36,120.          # pinbake.py: how many drawings (the first is t=-.75), radius in their pixels
class Margin:
    def __init__(s,S):
        s.way=path()
        s.S=S; s.fool=fists(S,Puppet(S,'assets/cut/fool/motley')); s.mar=Puppet(S,'assets/cut/fool/marotte'); s.snail=Puppet(S,'assets/cut/cast/snail'); s.brush=S.tex('assets/cut/s19/brush.png'); s.dab=[S.tex(f'assets/cut/s19/dab{i}.png') for i in range(4)]; s.ini=S.tex('assets/cut/s19/initial.png')
        r=np.random.default_rng(5); q=names('leaf'); b=names('berry')+names('bud'); f=names('flower'); s.rows=[]
        for i,x in enumerate(np.linspace(-830,790,15)):
            up=i%2==0; y=float(by(x)); x+=r.uniform(-30,30)
            if up and -640<x<560: continue
            k=[q,f,q,b][i%4]; s.rows.append((k[int(r.integers(len(k)))],x,y+(-4 if up else 6),(-62 if up else 66)+r.uniform(-24,24),r.uniform(95,150),bool(i%3==0)))
        s.rows+=[(q[2],-866,float(by(-866)),200,170),(f[0],-800,float(by(-800))-3,-120,110),(q[5%len(q)],858,float(by(858)),-18,170,True),(b[1],700,float(by(700)),-75,105)]
    def desk(s,k=1.):
        """the table in the dark round the last page: the facing page, the clasps, the wood. Camera set to the page. Draw it first, then the page (w 3300 at 0,80) over it. For the last wide shot of scene 18 and the first second of this one: both must show the same"""
        s.S.sprite(s.S.tex('assets/plates/s19/desk.png'),0,40,w=1920/.35,anchor=(.5,.5),opacity=k,bright=1.75)
    def veil(s,k):
        """the painter left the skin bare here: same vellum, border fading out"""
        S=s.S
        if k<=0: return
        with S.group(keep=True) as m: S.sprite(s.soft(),-10,897,w=2150,sy=662/2150,opacity=1.)
        with S.group(mask=m['tex'],opacity=k) as g: page(S,'bare',0,0,1.,framed=False,paper=None)
    def soft(s):
        if not hasattr(s,'_soft'):
            y,x=np.mgrid[-1:1:256j,-1:1:256j]; d=(np.abs(x)**3+np.abs(np.maximum(y,0))**3)**(1/3); a=np.clip((1-d)/.26,0,1); a=a*a*(3-2*a)*np.clip((y+1)/.012,0,1); s._soft=s.S.tex(np.dstack([np.full((256,256,3),255.),a*255]).astype(np.uint8),key='s19soft')
        return s._soft
    def draw(s,t,veil=1.,light=1.):
        S=s.S; p=step(t); s.veil(veil)
        if veil>0: X=np.linspace(-880,870,150); P=np.stack([X,by(X)],1); u=np.linspace(0,1,150); w=15*np.clip(np.minimum(u,1-u)/.10,.12,1)**.7; _ribbons(S,PA+'stem_green.png',[(P,w,0.)],1.); leaves(S,s.rows,shadow=.25,off=(3,6),glint=.3)
        else: leaves(S,[q for q in s.rows if -640<q[1]<330 and q[3]>0],shadow=.25,off=(3,6),glint=.3)          # on the finished page the branch is s18's own: the red thread that turned green
        S.sprite(s.ini,IX,IY,w=248,shadow=.35,shadow_off=(3,5),shadow_blur=8)
        # ---- the last hole of the tear, at the end of the seam, and the snail that sits down on it
        lk=light*pick(p,[(0,1.),(PRESS+.125,.84),(PRESS+.25,.66),(PRESS+.375,.48),(PRESS+.5,.30),(PRESS+.625,.14),(DARK,0.)]); s.lk=lk          # under its foot the light gets smaller, step by step, and is out
        if p<DARK: s.pin(p,t,lk)
        if p<CRAWL: s._snail(p,t)
        elif s.lip(p)>LIP-420: g=s._layer(p,t,1.); c=S.cam; S.shader(CLIP,dict(SN=g,C=(c[0],c[1],c[3]),LIP=s.lip(p)))          # the paper snail ends at the edge of the leaf; the rest is drawn by cross()
        s._fool(p,t); return lk
    def hole(s,p):
        """middle and radius of the last hole: as at the end of scene 18; k: the close view is there"""
        return HX,HY+(0. if p<PRESS else 17.*(1-getattr(s,'lk',1.))),PR,smooth(max(0.,min(1.,(p-.125)/.875)))          # under the foot it shrinks downwards: one sees it get small
    def lip(s,p):
        """the line under which it is no longer paper. When the snail is out, all of it is flesh, also the back that stands before the page"""
        w=float(np.interp(p,*zip(*WAY))); return LIP-430.*smooth(max(0.,min(1.,(w-300.)/160.)))
    def pin(s,p,t,lk):
        """the last light of the tear, small, with rays: torn skin, violet and blue tongues, and its colour on the skin round it"""
        if lk<.02: return
        S=s.S; x,y,r,c=s.hole(p); S.points([(x,y)],[330],(.44,.24,.98,.34*lk*(1-.40*c))); S.points([(x,y)],[150],(.40,.20,1.,.42*lk*(1-.30*c)))
        if c>0: s.rays(x,y,p,lk,c,'over',.85)
        S.sprite(s._pin(p),x,y,scale=r/PINR*(1. if p<=0 else .10+.90*lk),shadow=.30*min(1.,lk*1.6),shadow_off=(2,4),shadow_blur=4)
    def rays(s,x,y,p,lk,c,blend,op):
        """thin violet rays, drawn, they flicker in three drawings and go in with the light"""
        import skia
        v=int(round(p*8))%3; q=round(lk,2); R0,R1=15.*(.3+.7*q),(26.+58.*q)
        def f(cv):
            rr=np.random.default_rng(40+v)
            for i in range(18):
                a=i*2*math.pi/18+rr.uniform(-.07,.07); l=R1*(1. if i%2 else .62)*rr.uniform(.86,1.1); w=(3.8 if i%2 else 2.8)*(.5+.5*q); P=skia.Path(); ca,sa=math.cos(a),math.sin(a); P.moveTo(ca*R0-sa*w,sa*R0+ca*w); P.lineTo(ca*l,sa*l); P.lineTo(ca*R0+sa*w,sa*R0-ca*w); P.close()
                cv.drawPath(P,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((0,0),l,[0xff7a35ff,0xe08a4dff,0x00a070ff],[0.,.45,1.])))
        s.S.draw2d(f,key=f's19rays{v}_{q}',w=240,h=240,x=x,y=y,opacity=op*c,blend=blend)
    def _pin(s,p,k=''): return f'assets/cut/s19/pin{k}{max(0,min(PINN-1,int(round((p+.75)*8)))):02d}.png'
    def cross(s,t,C,light=1.,el=math.pi/2,op=1.):
        """the snail goes over the edge of the leaf: what is past the lip is no longer paper but wet, round flesh, larger, with a shadow on the wood. Drawn over the candlelit page; C: page point in the middle of the picture, and the scale"""
        S=s.S; p=step(t)
        if p<CRAWL: return
        g=s._layer(p,t,0.)
        S.shader(CROSS,dict(SN=g,C=(float(C[0]),float(C[1]),float(C[2])),LIP=s.lip(p),LK=float(light),GR=(smooth(max(0.,min(1.,(p-REST+.375)/.375))),s.y+4.,1.5/max(.25,math.sin(el)))),opacity=op)
    def _layer(s,p,t,sh):
        S=s.S
        if not hasattr(s,'_own'): s._own=S._fbo()          # a layer of its own: the shared ones keep small copies of older pictures
        prev=S._cur; S._cur=s._own; s._own.use(); S._gl.clear(0,0,0,0); s._snail(p,t,sh=sh); S._cur=prev; prev.use(); g=s._own.color_attachments[0]; g.build_mipmaps(); g.filter=(9987,9729); return g
    def snailx(s,p): return float(np.interp(p,*zip(*IN)))
    def _snail(s,p,t,only=False,sh=1.):
        S=s.S; x=s.snailx(p); H=208; mv=GO<=p<LOOK or ONTO<=p<LIFT; flip=True; rate=2.; sq=None
        pose=dm.snail_crawl(p-GO,rate) if mv else dict(neck=(2*math.sin(p*1.7),0,0),eyeL=6*math.sin(p*2.1),eyeR=-5*math.sin(p*1.6+1),feelL=10*math.sin(p*3),feelR=-9*math.sin(p*2.6))
        face=pick(p,[(0,'happy'),(GO,'calm'),(LOOK,'down'),(PRESS+.5,"asleep"),(OFF,'calm')])
        y=float(by(x))+7; rt=math.degrees(math.atan2(float(by(x+60)-by(x-60)),120))*.8; a=dict(shadow=.40*sh,shadow_off=(4,7),shadow_blur=9,rim=.35*sh)
        if LOOK<=p<ONTO: pose=dict(neck=(-7,0,16),head=(-10,0,0),eyeL=-12,eyeR=-9,feelL=8*math.sin(p*3),feelR=-7*math.sin(p*2.6))          # it bends down to the light
        if LIFT<=p<PRESS: k=pick(p,[(0,.5),(LIFT+.125,1.)]); rt-=11*k; y-=20*k; pose=dict(neck=(5*k,0,-12*k),head=(-20*k,0,0),eyeL=-10,eyeR=-6)          # it lifts its front: the light lies free under it
        if PRESS<=p<OFF: k=pick(p,[(0,.42),(PRESS+.125,.55),(PRESS+.25,.68),(PRESS+.375,.80),(PRESS+.5,.92),(PRESS+.625,1.)]); pose=dict(shell=(0,0,14*k),foot=(0,0,0,1.02,1-.05*k),neck=(-13*k,-10*k,46*k),head=(-4*k,0,8*k),eyeL=-8*k,eyeR=9*k)          # and lowers its foot on the light
        if OFF<=p<TURN: j=int(round((p-OFF)*8)); flip=j<1; pose=dict(root=(0,0,0,(.62,.30,.66)[min(j,2)],1.02),neck=(3,0,0)); sq=1
        if p>=TURN: flip=False; rt=0. if p<CRAWL else rt
        if TURN<=p<CRAWL: pose=dict(neck=(3,0,-6),head=(2,0,0),eyeL=4*math.sin(p*2.1),eyeR=-4*math.sin(p*1.6+1),feelL=6*math.sin(p*3),feelR=-6*math.sin(p*2.6))
        if CRAWL<=p<QP.W0:          # down the page, over the edge, out of the book (cross()); the neck goes first, the body follows; it comes to stand level on the table
            w=float(np.interp(p,*zip(*WAY))); l,P=s.way; at=lambda d:np.array([float(np.interp(min(max(d,0.),l[-1]),l,P[:,i])) for i in(0,1)]); hd=lambda u,v:math.degrees(math.atan2(-(v[1]-u[1]),-(v[0]-u[0])))
            q0=at(w-110) if w>110 else at(0.)+np.array([110.-w,-3.]); rt=hd(q0,at(w+110)); lead=max(-34.,min(34.,(hd(at(w+110),at(w+230))-rt+180)%360-180)); x,y=at(w); H=208*(1+.36*smooth(max(0.,min(1.,(w-190)/300.)))); lv=1-smooth(max(0.,min(1.,(w-200)/300.))); rt*=lv; lead*=lv; go=p<REST; q=p-CRAWL
            pose=dm.snail_crawl(q,2.) if go else dict(neck=(4+1.5*math.sin(p*1.7),0,-4),eyeL=(-10 if p>=REST+.125 else 0)+3*math.sin(p*2.1),eyeR=(11 if p>=REST+.125 else 0)-3*math.sin(p*1.6),feelL=10*math.sin(p*3),feelR=-9*math.sin(p*2.6))
            if go: n_=pose['neck']; pose=dict(pose,neck=(n_[0]+.55*lead,)+tuple(n_[1:]),head=(pose['head'][0]+.35*lead,)+tuple(pose['head'][1:]))
            face='us' if p>=REST+.125 else 'calm'; mv=go
        if p>=QP.W0:          # it walks round on the table, turns once, and comes to stand where the modelled snail stands
            w=QP.walk(p); x,y=tab(QP.at(w)); g=smooth(min(1.,w/1.1)); H=208*1.36*(1+(H1-1)*g); rt=0.; mv=p<QP.W1; face='calm'; tw=QP.WPOSE; j=int(round((p-tw)*8))+1; flip=j>=1
            pose=dm.snail_crawl(p-QP.W0,2.) if mv else dict(neck=(1.5*math.sin(p*1.7),0,0))
            e=smooth(max(0.,min(1.,(w-.80)/.45))); y+=26*e; pose=dict(pose,shell=(4*e,110*e,0,1-.10*e,1-.10*e),neck=(pose['neck'][0]-7*e,pose['neck'][1]+110*e)+tuple(pose['neck'][2:]),eyeL=pose.get('eyeL',0)+12*e,eyeR=pose.get('eyeR',0)+16*e)          # and becomes more and more like the modelled one
            if 0<=j<=2: pose=dict(pose,root=(0,0,0,(.62,.30,.66)[j],1.02)); sq=1
        s.y=y
        if mv: a['parts_fx']=dict(foot=dict(wave=(16.,430.,-p*2*math.pi*rate,0),wave_pin='top'))          # the foot ripples
        M=s.snail.draw(x,y,H,t=t,pose=pose,face=face,flip=flip,seed=1,rot=rt,**a)
        n=5; SP=[(330,560),(470,300),(735,190),(790,400),(1010,250),(1250,420),(1370,590),(1330,760)]
        for i in range(min(n,len(SP))): q=SP[i]; S.sprite_m(s.dab[i%4],M['shell']@mat(q[0],q[1],i*47,.62,.62,130,130),opacity=.96)
        s.M=M; s.sp=SP; return M
    def _fool(s,p,t):
        """he is content. Three pictures: he paints the shell; the brush stays in the air while the snail goes; when the light is out he lays the brush in his lap and sits"""
        S=s.S; H=510; a=dict(shadow=.42,shadow_off=(4,7),shadow_blur=9,rim=.35); q=.25 if p>=1. else 1.; sw=math.sin(p*2.6)*q          # his feet swing while he paints; in the holds they nearly stand still
        if p<=0: to,AL,FL=(3+math.sin(p*2.1),58+2*math.sin(p*2.6),34+3*math.sin(p*3.1)) if p<0 else (0,72,43); rt,hd=8,6+2*math.sin(p*1.9)
        else: o=beats(t,PAINT,soft=0)['pose']; to,AL,FL,rt,hd=[o[k] for k in('torso','armL','foreL','root','head')]; hd+=.8*math.sin(p*1.6)
        pose=dict(root=(rt,0,0),torso=(to,0,0),legL=(64+3*sw,0,0),shinL=(-58+12*sw,0,0),legR=(52-3*sw,0,0),shinR=(-50-13*q*math.sin(p*2.6+.9),0,0),armL=(AL,0,0),foreL=(FL,0,0),armR=(22,0,0),foreR=(24,0,0),head=(hd,0,0),crest=(pick(p,[(0,0),(1.,3)]),0,0))
        pose=add(pose,dangle(t,.8 if p<1.5 else .35)); face='calm' if p>0 else 'concentrate'; sw=dict(eyes='closed') if p in(1.625,5.625) else {}
        M=s.fool.solve(0,0,H,pose,True,0,1.,1.,11,t); hx,hy=s.fool.point(M,'hips',390,455); x0=-505.; y0=float(by(x0))-2
        m=s.mar.draw(-690,float(by(-690))+16,270,t=t,pose=dict(stick=(7+3*math.sin(p*1.9),0,0),head=(6,0,0),crest=6*math.sin(p*3),earL=8*math.sin(p*2.3),earR=-8*math.sin(p*2.3+1)),face='blink' if p in(1.25,4.75) else 'happy',flip=True,seed=12,**a)
        M=s.fool.draw(x0-hx,y0-hy,H,t=t,pose=pose,face=face,swap=sw,flip=True,seed=11,**a)
        hx,hy=s.fool.parts['handL']['at']; S.sprite_m(s.brush,M['foreL']@mat(hx,hy,-76,1.02,1.02,400,45),shadow=.3,shadow_off=(3,5),shadow_blur=6)
        if 'handL' in M: S.sprite_m(os.path.join(s.fool.dir,s.fool.parts['handL']['img']),M['handL'],edge=.62,shadow=0)          # the fingers lie over the brush
        s.F=M
    def glow(s,t,k=1.):
        """what comes from outside: drawn after the candlelight, because it needs none"""
        S=s.S; lk=getattr(s,'lk',1.)
        if lk>.02:
            with S.group(keep=True) as g: s._snail(step(t),t)
            X,Y,r,c=s.hole(step(t)); o=lk*k*(1+.05*math.sin(t*3.1))
            with S.group(mask=g['tex'],invert=True,blend='add'):
                # what the snail covers it covers; round it one sees the light get less
                S.sprite(s._pin(step(t),'f'),X,Y,scale=r/PINR*(1. if t<=0 else .10+.90*lk),opacity=(.55-.15*c)*o); S.points([(X,Y)],[230+150*c],(.42,.20,1.,.20*o*(1+.5*c))); S.points([(X,Y)],[80],(.55,.36,1.,.34*o*(1-.25*c)))
                if c>0: s.rays(X,Y,step(t),lk,c,'over',.30*k)
            if step(t)>=ONTO:          # and through its flesh a little of it shines
                with S.group(mask=g['tex'],blend='add'): S.points([(X,Y)],[210],(.50,.24,1.,.42*o)); S.points([(X,Y)],[90],(.62,.40,1.,.40*o))
        c=smooth(max(0.,min(1.,(t-.1)/.9))); tq=min(t,.1+.45*(1-math.exp(-max(0.,t-.1)/.45))); outsider(S,tq+3.,IX,IY,56,open=1.-.30*c,opacity=(1.-.45*c)*k)          # it stays, small and still, in its window
