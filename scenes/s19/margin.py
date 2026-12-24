"""The little lives on the last page, in page units (frame centre = 0,0; y down; page 3300 x 2320). Scene 18 may import this to end on exactly the same picture:
    import sys; sys.path.insert(0,'scenes/s19'); from margin import Margin;  S.mg=Margin(S);  S.mg.draw(0.)   with the camera set to the page (scale .4655)"""
import math,sys,os
import numpy as np
sys.path.insert(0,'scenes/t_drolleries')
from kit import *
from kit.page import page,hole,leaves,names,_ribbons,resample,A as PA
from kit.outsider import outsider
from kit.puppet import mat
from kit.acting import beats
from kit.hands import fists          # his new closed hands: put on once, here; scene 18 must not do it again to this puppet
import moves as dm
# version 2, round 1. Nothing here may change what is drawn at t <= 0: scene 18 ends on it.
GO=.875; LOOK=1.75; SIT=2.5; DARK=3.0          # the snail sets off, stops before the hole and looks into it, sits down on it, the last light is out
OFF=3.375; TURN=3.625; CRAWL=4.125; REST=5.25; ON=6.125          # it opens its eyes, has turned round and looks back at him, crawls down the page, stands whole on the table, goes on to the left
IN=[(0,-205.),(GO,-205.),(1.,-188.),(1.125,-140.),(1.25,-78.),(1.375,-16.),(1.5,38.),(1.625,72.),(LOOK,86.),(2.125,86.),(2.25,170.),(2.375,262.),(SIT,325.)]          # where it is on the branch
PAINT=[dict(t=0,pose=dict(root=8,torso=0,head=6,armL=72,foreL=43)),dict(t=.125,pose=dict(root=8,torso=5,head=6,armL=59,foreL=23),mv=1),dict(t=1.,pose=dict(root=4,torso=-3,head=7,armL=16,foreL=24),mv=5),dict(t=TURN+.125,pose=dict(root=4,torso=2,head=3,armL=50,foreL=72),mv=4)]          # he paints its shell; it goes: he lowers the brush; it looks back: he lifts the brush, good-bye
PR=24.; PRC=57.                       # radius of the last hole (page units): at the end of scene 18, and in the close view. It is the tear itself: 36 drawings made from kit/tear.py (pinbake.py), no rays, no smoke
HC=(368.,954.)                        # where the hole is in the close view: at the end of the seam, clear of the red branch
LIP=1240.          # the edge of the leaf
PATH=[(325,1022),(268,1034),(226,1072),(206,1128),(198,1190),(188,1252),(160,1318),(108,1368),(36,1400),(-64,1424),(-170,1452)]          # its way off the page and over the table (page units, as the big light picture sees them); then on along the wet way of the 3D set (scene.py)
WAY=[(CRAWL+.125*i,float(w)) for i,w in enumerate((0,26,74,134,200,270,342,412,474,506))]+[(ON,506.)]+[(ON+.125*i,506.+w) for i,w in enumerate((0,20,64,130,212,304,404,508,612,716,820,*range(924,3600,150)),0)][1:]
def path(ext=None,n=500):
    """points of the way, and how far (units) each is"""
    P=np.array(PATH if ext is None else [*PATH,*ext],float); q=[P[0]*2-P[1],*P,P[-1]*2-P[-2]]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=[np.array(v) for v in q[i:i+4]]; u=np.linspace(0,1,30,endpoint=i==len(P)-2)[:,None]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o=np.vstack(o); l=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; return l,o
HX,HY=385.,979.                                      # the last pinhole
IX,IY=95.,692.                                        # the initial
def by(x): return 1022-20*np.sin((np.asarray(x,float)+500)/330.)+.000045*(np.asarray(x,float))**2      # the branch
CLIP="""
uniform sampler2D SN; uniform vec3 C; uniform float LIP;
vec4 image(vec2 p){ float y=C.y-p.y*540./C.z-LIP; vec4 c=texture(SN,vec2(p.x*R.y/R.x,p.y)*.5+.5); return vec4(c.rgb/max(c.a,.001),c.a*(1.-smoothstep(-4.,2.,y))); }
"""
CROSS="""
uniform sampler2D SN; uniform vec3 C; uniform float LIP; uniform float LK;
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
 vec2 e_=toS(Q+vec2(-26.,-22.)); float sh=textureLod(SN,e_,3.6).a*.78*smoothstep(-4.,24.,y)*step(0.,min(min(e_.x,1.-e_.x),min(e_.y,1.-e_.y))); float A=al+sh*(1.-al); return vec4(o*al/max(A,.001),A); }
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
        lk=light*pick(p,[(0,1.),(SIT+.125,.70),(SIT+.25,.42),(SIT+.375,.16),(DARK,0.)]); s.lk=lk
        if p<OFF: s.pin(p,t,lk)
        if p>=SIT: s.seam()
        if p>=CRAWL: s.trail(p,t)
        if p<CRAWL: s._snail(p,t)
        elif s.lip(p)>LIP-420: g=s._layer(p,t,1.); c=S.cam; S.shader(CLIP,dict(SN=g,C=(c[0],c[1],c[3]),LIP=s.lip(p)))          # the paper snail ends at the edge of the leaf; the rest is drawn by cross()
        s._fool(p,t); return lk
    def hole(s,p):
        """middle and radius of the last hole: small on the whole page (scene 18), larger and clear of the branch in the close view; it breathes a little"""
        k=smooth(max(0.,min(1.,(p-.125)/.875))); return HX+(HC[0]-HX)*k,HY+(HC[1]-HY)*k,(PR+(PRC-PR)*k)*(1+.045*k*math.sin(p*5.2)),k
    def slit(s,c):
        """in the close view one sees that it is the end of the seam that still gapes: a slit between two lips, in the direction of the seam"""
        return dict(sx=1-.40*c,sy=1+.16*c,rot=-17.*c)
    def lip(s,p):
        """the line under which it is no longer paper. When the snail is out, all of it is flesh, also the back that stands before the page"""
        w=float(np.interp(p,*zip(*WAY))); return LIP-430.*smooth(max(0.,min(1.,(w-300.)/170.)))
    def pin(s,p,t,lk):
        """the light of the tear, small: torn skin, violet and blue tongues, and its colour on the skin round it"""
        if lk<.02: return
        S=s.S; x,y,r,c=s.hole(p); k=smooth(min(1.,lk*1.6)); S.points([(x,y)],[330],(.44,.24,.98,.34*lk*(1-.62*c))); S.points([(x,y)],[150+90*c],(.40,.20,1.,.42*lk*(1-.55*c))); S.sprite(s._pin(p),x,y,scale=r/PINR*(.35+.65*k),**s.slit(c),shadow=.30*k,shadow_off=(2,4),shadow_blur=4)
    def seam(s):
        """the hole is shut: its torn lips lie together, a pale welt with one dark hair line, wet from the snail"""
        import skia
        def f(c):
            P=skia.Path(); P.moveTo(352,922); P.cubicTo(362,938,356,952,366,966); P.cubicTo(374,980,366,994,380,1012)
            for w,col,dx in((15,0x38 <<24|0x5a3018,1.5),(8,0x90dcbf92,-.8),(2.6,0xe05a2c1c,0.)): c.save(); c.translate(dx,abs(dx)*.6); c.drawPath(P,skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap,Color=col)); c.restore()
            for a,b in(((349,936),(359,929)),((350,958),(364,951)),((359,980),(375,974)),((364,1000),(381,995))): c.drawLine(*a,*b,skia.Paint(AntiAlias=True,StrokeWidth=1.7,StrokeCap=skia.Paint.kRound_Cap,Color=0xa05a2c1c))
        def g(c): c.translate(-366,-967); f(c)
        s.S.draw2d(g,key='s19seam',w=140,h=160,x=366,y=967)
    def _pin(s,p,k=''): return f'assets/cut/s19/pin{k}{max(0,min(PINN-1,int(round((p+.75)*8)))):02d}.png'
    def trail(s,p,t):
        """the wet way on the page: the skin is a little darker, with broken bright edges; only where the snail has been"""
        S=s.S; w=float(np.interp(p,*zip(*WAY)))-60.; l,P=s.way
        if w>0: s.wet(P,l,w,lambda q:(q,1.),0.,LIP,1.,dark=True)
    def wet(s,P,l,upto,proj,y0,y1,k=1.,dark=False,u1=None):
        """a wet way along P: proj gives the place on the screen and units per unit there. Drawn as many small drops of light: two broken edges and a few patches"""
        S=s.S; n=int(min(upto,l[-1])/4.)
        if n<4: return
        d=np.arange(n)*4.; Q=np.stack([np.interp(d,l,P[:,i]) for i in(0,1)],1); T=np.gradient(Q,axis=0); T/=np.hypot(*T.T)[:,None]+1e-6; N=np.stack([-T[:,1],T[:,0]],1); hw=np.interp(d,[0,500,1100,2200],[15,24,40,52])
        if not hasattr(s,'_wn'): r=np.random.default_rng(12); z=r.normal(0,1,(3,2000)); K=np.exp(-.5*(np.arange(-12,13)/3.4)**2); z=np.stack([np.convolve(v,K,'same') for v in z]); s._wn=z/z.std(1)[:,None]
        ok=(Q[:,1]>=y0)&(Q[:,1]<y1); fa=np.clip(d/40.,0,1)*np.clip((n*4.-d)/60.,0,1); z=s._wn[:,:n] if n<=2000 else np.resize(s._wn,(3,n)); fa=fa*(1. if u1 is None else np.clip((u1-d)/200.,0,1))
        if dark: a,m=proj(Q); S.points(a[ok],(hw*2.1*m)[ok],np.stack([np.full(n,.42),np.full(n,.33),np.full(n,.24),.055*fa*k],1)[ok])
        for j,(o,g,b) in enumerate(((-.86,.62,.55),(.86,.48,.42),(.1,.0,.95))):
            v=np.clip(g+.55*z[j]-(1.25 if j==2 else 0.),0,1.3)*fa*k*b; a,m=proj(Q+N*(hw*o*(1+.10*z[(j+1)%3]))[:,None]); h=ok&(v>.02)
            if h.any(): S.points(a[h],np.broadcast_to((5.5 if j<2 else 16.)*m,(n,))[h],np.stack([np.full(n,.86),np.full(n,.92),np.full(n,.90),v*(.55 if j<2 else .13)],1)[h],blend='add')
    def cross(s,t,C,light=1.):
        """the snail goes over the edge of the leaf: what is past the lip is no longer paper but wet, round flesh, larger, with a shadow on the wood. Drawn over the candlelit page; C: page point in the middle of the picture, and the scale"""
        S=s.S; p=step(t)
        if not CRAWL<=p<ON+3.: return
        g=s._layer(p,t,0.)
        S.shader(CROSS,dict(SN=g,C=(float(C[0]),float(C[1]),float(C[2])),LIP=s.lip(p),LK=float(light)))
    def _layer(s,p,t,sh):
        S=s.S
        if not hasattr(s,'_own'): s._own=S._fbo()          # a layer of its own: the shared ones keep small copies of older pictures
        prev=S._cur; S._cur=s._own; s._own.use(); S._gl.clear(0,0,0,0); s._snail(p,t,sh=sh); S._cur=prev; prev.use(); g=s._own.color_attachments[0]; g.build_mipmaps(); g.filter=(9987,9729); return g
    def snailx(s,p): return float(np.interp(p,*zip(*IN)))
    def _snail(s,p,t,only=False,sh=1.):
        S=s.S; x=s.snailx(p); H=208; mv=GO<=p<LOOK or 2.125<=p<SIT; flip=True; sq=1.; rate=2.
        pose=dm.snail_crawl(p-GO,rate) if mv else dict(neck=(2*math.sin(p*1.7),0,0),eyeL=6*math.sin(p*2.1),eyeR=-5*math.sin(p*1.6+1),feelL=10*math.sin(p*3),feelR=-9*math.sin(p*2.6))
        face=pick(p,[(0,'happy'),(GO,'calm'),(LOOK,'down'),(SIT+.125,'asleep'),(OFF,'us'),(TURN,'left')])
        if LOOK<=p<2.125: pose=dict(neck=(-7,0,16),head=(-10,0,0),eyeL=-12,eyeR=-9,feelL=8*math.sin(p*3),feelR=-7*math.sin(p*2.6))          # it bends down to the light
        if SIT<=p<OFF: k=pick(p,[(0,.2),(SIT+.125,1.),(SIT+.25,.8),(SIT+.375,1.),(DARK,.8),(DARK+.125,.6)]); pose=dict(shell=(0,0,46*k),foot=(0,0,0,1.02+.03*k,1-.10*k),neck=(-4*k,250*k,20*k),head=(6*k,70*k,0),eyeL=-8*k,eyeR=9*k)
        y=float(by(x))+7; rt=math.degrees(math.atan2(float(by(x+60)-by(x-60)),120))*.8; a=dict(shadow=.40*sh,shadow_off=(4,7),shadow_blur=9,rim=.35*sh)
        if OFF<=p<TURN: pose=dict(neck=(4,250,20),head=(6,70,0),shell=(0,0,18)) if p<OFF+.125 else dict(root=(0,0,0,.34,1.03),neck=(6,150,10)); flip=p<OFF+.125
        if p>=TURN: flip=False; rt=0. if p<CRAWL else rt
        if TURN<=p<CRAWL: pose=dict(neck=(9,0,-14),head=(5,0,0),eyeL=4*math.sin(p*2.1),eyeR=-4*math.sin(p*1.6+1),feelL=6*math.sin(p*3),feelR=-6*math.sin(p*2.6))          # it looks back at him, neck up
        if p>=CRAWL:          # down the page, over the edge, out of the book (cross()); the neck goes first, the body follows
            w=float(np.interp(p,*zip(*WAY))); l,P=s.way; at=lambda d:np.array([float(np.interp(min(max(d,0.),l[-1]),l,P[:,i])) for i in(0,1)]); hd=lambda u,v:math.degrees(math.atan2(-(v[1]-u[1]),-(v[0]-u[0])))
            q0=at(w-110) if w>110 else at(0.)+np.array([110.-w,-3.]); rt=hd(q0,at(w+110)); lead=max(-34.,min(34.,(hd(at(w+110),at(w+230))-rt+180)%360-180)); x,y=at(w); H=208*(1+.36*smooth(max(0.,min(1.,(w-150)/300.)))+.75*smooth(max(0.,min(1.,(w-560)/1500.)))); rt*=1-.6*smooth(max(0.,min(1.,(w-330)/170.))); go=w<505 or p>=ON; q=p-CRAWL
            pose=dm.snail_crawl(q,2.) if go else dict(neck=(8+1.5*math.sin(p*1.7),0,-10),eyeL=(-16 if p>=REST+.125 else 0)+3*math.sin(p*2.1),eyeR=(17 if p>=REST+.125 else 0)-3*math.sin(p*1.6),feelL=10*math.sin(p*3),feelR=-9*math.sin(p*2.6))
            if go: n_=pose['neck']; pose=dict(pose,neck=(n_[0]+.55*lead,)+tuple(n_[1:]),head=(pose['head'][0]+.35*lead,)+tuple(pose['head'][1:]))
            face='us' if REST+.125<=p<ON else 'calm'; mv=go
        if mv: a['parts_fx']=dict(foot=dict(wave=(16.,430.,-p*2*math.pi*rate,0),wave_pin='top'))          # the foot ripples
        M=s.snail.draw(x,y,H,t=t,pose=pose,face=face,flip=flip,seed=1,rot=rt,**a)
        n=pick(p,[(0,5),(.375,6)]); SP=[(330,560),(470,300),(735,190),(790,400),(1010,250),(1250,420),(1370,590),(1330,760)]
        for i in range(min(n,len(SP))): q=SP[i]; S.sprite_m(s.dab[i%4],M['shell']@mat(q[0],q[1],i*47,.62,.62,130,130),opacity=.96)
        s.M=M; s.sp=SP; return M
    def _fool(s,p,t):
        """he is content. Three pictures: he paints the shell; the brush stays in the air while the snail goes; when the light is out he lays the brush in his lap and sits"""
        S=s.S; H=510; a=dict(shadow=.42,shadow_off=(4,7),shadow_blur=9,rim=.35); q=.25 if p>=1. else 1.; sw=math.sin(p*2.6)*q          # his feet swing while he paints; in the holds they nearly stand still
        if p<=0: to,AL,FL=(3+math.sin(p*2.1),58+2*math.sin(p*2.6),34+3*math.sin(p*3.1)) if p<0 else (0,72,43); rt,hd=8,6+2*math.sin(p*1.9)
        else: o=beats(t,PAINT,soft=0)['pose']; to,AL,FL,rt,hd=[o[k] for k in('torso','armL','foreL','root','head')]; hd+=.8*math.sin(p*1.6)
        pose=dict(root=(rt,0,0),torso=(to,0,0),legL=(64+3*sw,0,0),shinL=(-58+12*sw,0,0),legR=(52-3*sw,0,0),shinR=(-50-13*q*math.sin(p*2.6+.9),0,0),armL=(AL,0,0),foreL=(FL,0,0),armR=(22,0,0),foreR=(24,0,0),head=(hd,0,0),crest=(pick(p,[(0,0),(1.,3)]),0,0))
        pose=add(pose,dangle(t,.8)); face='calm' if p>0 else 'concentrate'; sw=dict(eyes='closed') if p in(2.25,4.875) else {}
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
            with S.group(mask=g['tex'],invert=True,blend='add'):
                # the snail covers it: nothing swells, the light only gets less
                X,Y,r,c=s.hole(step(t)); o=lk*k*(1+.05*math.sin(t*3.1)); S.sprite(s._pin(step(t),'f'),X,Y,scale=r/PINR*(.35+.65*smooth(min(1.,lk*1.6))),**s.slit(c),opacity=(.55-.27*c)*o); S.points([(X,Y)],[230+60*c],(.42,.20,1.,.20*o*(1-.45*c))); S.points([(X,Y)],[80],(.55,.36,1.,.34*o*(1-.35*c)))
        c=smooth(max(0.,min(1.,(t-.1)/.9))); tq=min(t,.1+.45*(1-math.exp(-max(0.,t-.1)/.45))); outsider(S,tq+3.,IX,IY,56,open=1.-.55*c,opacity=(1.-.90*c)*k)          # it calms down and turns on, small, in its window: here the snail and the Fool act
