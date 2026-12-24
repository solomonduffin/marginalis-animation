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
GO=.375; SIT=2.375; SLIDES=4; DARK=2.875; REST=3.0          # version 2: the snail sets off, arrives and sits down, the last light is out, the Fool lays the brush in his lap
PAINT=[dict(t=0,pose=dict(root=8,torso=0,head=6,armL=72,foreL=43)),dict(t=.125,pose=dict(root=8,torso=5,head=6,armL=59,foreL=23),mv=1),dict(t=.5,pose=dict(root=4,torso=-3,head=3,armL=58,foreL=92),mv=3),dict(t=REST,pose=dict(root=4,torso=-3,head=7,armL=16,foreL=24),mv=3)]
OFF=3.5                    # the snail goes on its way, off the page (gone from it at 5.4)
PR=24.                       # radius of the last pinhole (page units). Its light is the light of the tear: 36 drawings made from kit/tear.py itself (pinbake.py), no gold, no rays, no smoke
TB=(330.,950.,620.,1290.)                            # the box of the snail's trail on the page
TRAIL=[(386,1002),(410,1032),(438,1072),(464,1120),(486,1172),(504,1220),(518,1262),(530,1300)]          # the way of the snail: from where it sat to the foot of the page
LIP=1240.; ROUND=200.          # the edge of the leaf, and how round it goes over it (page units)
WAY=[(OFF+.125*i,float(w)) for i,w in enumerate((0,12,30,54,84,118,150,180,204,218,222,226,262,350,480,620,760))]          # how far: slow, over the lip, a moment on the edge, then its own weight takes it
TURN=[(OFF+a,b) for a,b in((0.,10.),(.125,22.),(.25,34.),(.375,45.),(.5,54.),(.625,60.),(.875,66.),(1.375,70.),(1.625,74.))]
def trail(n=200):
    """u 0..1 and points: from the last pinhole over the foot of the page and off its edge"""
    P=np.array(TRAIL,float); q=[P[0]*2-P[1],*P,P[-1]*2-P[-2]]; o=[]
    for i in range(len(P)-1):
        a,b,c,d=[np.array(v) for v in q[i:i+4]]; u=np.linspace(0,1,24,endpoint=i==len(P)-2)[:,None]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u*u+(3*b-a-3*c+d)*u**3))
    o=np.vstack(o); l=np.r_[0,np.cumsum(np.hypot(*np.diff(o,axis=0).T))]; l/=l[-1]; u=np.linspace(0,1,n); return u,np.stack([np.interp(u,l,o[:,0]),np.interp(u,l,o[:,1])],1)
HX,HY=385.,979.                                      # the last pinhole
IX,IY=95.,692.                                        # the initial
def by(x): return 1022-20*np.sin((np.asarray(x,float)+500)/330.)+.000045*(np.asarray(x,float))**2      # the branch
CLIP="""
uniform sampler2D SN; uniform vec3 C; uniform float LIP;
vec4 image(vec2 p){ float y=C.y-p.y*540./C.z-LIP; vec4 c=texture(SN,vec2(p.x*R.y/R.x,p.y)*.5+.5); return vec4(c.rgb/max(c.a,.001),c.a*(1.-smoothstep(-4.,2.,y))); }
"""
CROSS="""
uniform sampler2D SN; uniform vec3 C; uniform float LIP; uniform float RO; uniform float LK;
vec2 toS(vec2 P){ vec2 q=(P-C.xy)*C.z/540.; return vec2(q.x*R.y/R.x,-q.y)*.5+.5; }
float hgt(vec2 s){ float a=0.; for(int i=0;i<4;i++){ a+=textureLod(SN,s,3.2+float(i)*1.05+log2(C.z*R.y/1080.*.75)).a; } a*=.25; vec4 c=textureLod(SN,s,2.2); float l=dot(c.rgb,vec3(.3,.6,.1)); return sqrt(clamp(a,0.,1.))+.10*l; }
vec4 image(vec2 p){ vec2 P=C.xy+vec2(p.x,-p.y)*540./C.z; float wob=3.*sin(P.x*.021)+2.*sin(P.x*.057+1.); float y=P.y-LIP-wob; if(y<-90.) return vec4(0.);
 float k=clamp(y/RO,0.,1.); float ph=asin(k); float d=y<0.?y:RO*ph; float persp=1.-.10*(1.-cos(ph)); vec2 Q=vec2(520.+(P.x-520.)/persp,LIP+wob+d); if(y>RO) return vec4(0.);
 vec2 s=toS(Q); vec4 c=texture(SN,s); float a=c.a; vec3 col=c.rgb/max(a,.01); float flesh=smoothstep(-70.,18.,y);
 // roundness from the drawing's own outline
 float e=5.; float hx=hgt(toS(Q+vec2(e,0.)))-hgt(toS(Q-vec2(e,0.))), hy=hgt(toS(Q+vec2(0.,e)))-hgt(toS(Q-vec2(0.,e))); vec3 n=normalize(vec3(-hx*4.2,hy*4.2,1.)); float grain=fbm(Q*.09)-fbm(Q*.09+vec2(.35,.2)); n=normalize(n+vec3(grain*.35,grain*.25,0.));
 float cs=cos(ph),sn=sin(ph); n=vec3(n.x,n.y*cs-n.z*sn,n.y*sn+n.z*cs);
 vec3 l=normalize(vec3(-.62,.52,.58)); vec3 h=normalize(l+vec3(0.,0.,1.)); float df=clamp(dot(n,l)*.85+.15,0.,1.); float sp=pow(max(dot(n,h),0.),46.); float sp2=pow(max(dot(n,normalize(vec3(-.25,.75,.6))),0.),14.); float rim=pow(1.-max(n.z,0.),2.5);
 vec3 base=pow(max(col,0.),vec3(2.2)); float g=dot(base,vec3(.3,.6,.1)); base=mix(vec3(g),base,1.25)*1.25;
 vec3 L=base*(vec3(1.,.74,.46)*df*1.9+vec3(.16,.13,.12))+vec3(1.,.82,.56)*(sp*1.5+sp2*.16)+base*vec3(1.,.55,.28)*rim*.5; L*=mix(1.,.10,smoothstep(.70,1.,k)); vec3 o=pow(1.-exp(-L*1.5*LK),vec3(1./2.2));
 float ae=textureLod(SN,s,1.5+log2(C.z*R.y/1080.*.75)).a; float edge=mix(smoothstep(.35,.9,a),smoothstep(.74,.95,ae)*smoothstep(.5,.95,a),smoothstep(-30.,30.,y)); float al=edge*flesh*(1.-smoothstep(.96,1.,k));
 // its shadow on the foot of the book and the wood
 float sh=textureLod(SN,toS(Q+vec2(-44.,-34.)),4.4).a*.80*smoothstep(-4.,24.,y)*(1.-k); float A=al+sh*(1.-al); return vec4(o*al/max(A,.001),A); }
"""
PINN,PINR=36,120.          # pinbake.py: how many drawings (the first is t=-.75), radius in their pixels
class Margin:
    def __init__(s,S):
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
        # ---- the last pinhole of the tear, and the snail that sits down on it
        lk=light*pick(p,[(0,1.),(SIT+.125,.75),(SIT+.25,.5),(SIT+.375,.22),(DARK,0.)]); s.lk=lk
        if p<OFF: s.pin(p,t,lk)
        else: s.trail(p,t)
        if p<OFF: s._snail(p,t)
        elif p<OFF+2.: g=s._layer(p,t,1.); c=S.cam; S.shader(CLIP,dict(SN=g,C=(c[0],c[1],c[3]),LIP=LIP))          # the paper snail ends at the edge of the leaf; the rest is drawn by cross()
        s._fool(p,t); return lk
    def pin(s,p,t,lk):
        """the light of the tear, small: torn skin, violet and blue tongues, and its colour on the skin round it"""
        if lk<.02: return
        S=s.S; k=smooth(min(1.,lk*1.6)); S.points([(HX,HY)],[330],(.44,.24,.98,.34*lk)); S.points([(HX,HY)],[150],(.40,.20,1.,.42*lk)); S.sprite(s._pin(p),HX,HY,scale=PR/PINR*(.35+.65*k),shadow=.30*k,shadow_off=(2,4),shadow_blur=4)
    def _pin(s,p,k=''): return f'assets/cut/s19/pin{k}{max(0,min(PINN-1,int(round((p+.75)*8)))):02d}.png'
    def trail(s,p,t):
        """where the snail sat: a thin shining trail over the foot of the page and off its edge"""
        S=s.S; x0,y0,x1,y1=TB; w=float(np.interp(p,*zip(*WAY))); u,P=trail(120); L=float(np.hypot(*np.diff(P,axis=0).T).sum()); v=1. if w>=L else (float(np.interp(w/L,u,P[:,1]))-y0)/(y1-y0)          # only where it has been
        if v>.02: S.sprite('assets/cut/s19/trail.png',x0,y0,w=x1-x0,anchor=(0,0),crop=(0,0,1,v))
        g=(np.exp(-((u-((t*.42)%1.5-.2))/.07)**2)+.55*np.exp(-((u*7+t*.5)%1-.5)**2/.01))*(P[:,1]<y0+v*(y1-y0)); S.points(P+[-2.5,-1.5],7.,np.stack([np.full(120,1.25),np.full(120,1.15),np.full(120,.95),.60*g],1),blend='add')
    def cross(s,t,C,light=1.):
        """the snail goes over the edge of the leaf: what is past the lip is no longer paper but wet, round flesh; it bends down with the edge and goes into the dark. Drawn over the candlelit page; C: page point in the middle of the picture, and the scale"""
        S=s.S; p=step(t)
        if not OFF<=p<OFF+2.: return
        g=s._layer(p,t,0.)
        S.shader(CROSS,dict(SN=g,C=(float(C[0]),float(C[1]),float(C[2])),LIP=LIP,RO=ROUND,LK=float(light)))
    def _layer(s,p,t,sh):
        S=s.S
        if not hasattr(s,'_own'): s._own=S._fbo()          # a layer of its own: the shared ones keep small copies of older pictures
        prev=S._cur; S._cur=s._own; s._own.use(); S._gl.clear(0,0,0,0); s._snail(p,t,sh=sh); S._cur=prev; prev.use(); g=s._own.color_attachments[0]; g.build_mipmaps(); g.filter=(9987,9729); return g
    def snailx(s,p):
        x0,x1=-205.,392.; q=max(0.,min(1.,(p-GO)/(SIT-GO))); n=SLIDES; a=q*n; i=math.floor(a); f=a-i; f=0 if f<.42 else smooth((f-.42)/.58); return x0+(x1-x0)*(i+f)/n if q<1 else x1
    def _snail(s,p,t,only=False,sh=1.):
        S=s.S; x=s.snailx(p); H=208; mv=GO<=p<SIT; rate=SLIDES/(SIT-GO)
        pose=dm.snail_crawl(p-GO,rate) if mv else dict(neck=(2*math.sin(p*1.7),0,0),eyeL=6*math.sin(p*2.1),eyeR=-5*math.sin(p*1.6+1),feelL=10*math.sin(p*3),feelR=-9*math.sin(p*2.6))
        if p>=SIT: k=pick(p,[(0,0.),(SIT+.125,-.35),(SIT+.25,.5),(SIT+.375,1.),(DARK,.75),(DARK+.25,.45)]); pose=dict(shell=(0,0,46*max(0,k)),foot=(0,0,0,1.02+.03*k,1-.10*k),neck=(-4*k,0,20*max(0,k)),eyeL=-8*k,eyeR=9*k)
        face=pick(p,[(0,'happy'),(GO,'calm'),(SIT+.125,'asleep')])
        y=float(by(x))+7; rt=math.degrees(math.atan2(float(by(x+60)-by(x-60)),120))*.8; a=dict(shadow=.40*sh,shadow_off=(4,7),shadow_blur=9,rim=.35*sh)
        if p>=OFF:          # its work is done: it turns, crawls to the foot of the page and over the edge, out of the book (cross())
            w=float(np.interp(p,*zip(*WAY))); u,P=trail(200); L=float(np.hypot(*np.diff(P,axis=0).T).sum()); x,y=[float(np.interp(min(w/L,1.),u,P[:,i])) for i in(0,1)]; x-=20*min(1.,w/80); y+=18*(1-min(1.,w/80)); d_=max(0.,w-L); x+=.32*d_; y+=.947*d_; rt=float(np.interp(p,*zip(*TURN)))
            q=p-OFF; pose=dm.snail_crawl(q,2.); pose=dict(pose,eyeL=pick(q,[(0,pose['eyeL']),(1.,-16),(1.5,10)]),eyeR=pick(q,[(0,pose['eyeR']),(1.,17),(1.5,-10)])); face='us' if q>=1. else 'calm'
        if GO<=p<SIT or OFF<=p<OFF+1.25: a['parts_fx']=dict(foot=dict(wave=(16.,430.,-p*2*math.pi*(rate if p<SIT else 2.),0),wave_pin='top'))          # the foot ripples
        M=s.snail.draw(x,y,H,t=t,pose=pose,face=face,flip=True,seed=1,rot=rt,**a)
        n=pick(p,[(0,5),(.375,6)]); SP=[(330,560),(470,300),(735,190),(790,400),(1010,250),(1250,420),(1370,590),(1330,760)]
        for i in range(min(n,len(SP))): q=SP[i]; S.sprite_m(s.dab[i%4],M['shell']@mat(q[0],q[1],i*47,.62,.62,130,130),opacity=.96)
        s.M=M; s.sp=SP; return M
    def _fool(s,p,t):
        """he is content. Three pictures: he paints the shell; the brush stays in the air while the snail goes; when the light is out he lays the brush in his lap and sits"""
        S=s.S; H=510; a=dict(shadow=.42,shadow_off=(4,7),shadow_blur=9,rim=.35); q=.25 if p>=.5 else 1.; sw=math.sin(p*2.6)*q          # his feet swing while he paints; in the holds they nearly stand still
        if p<=0: to,AL,FL=(3+math.sin(p*2.1),58+2*math.sin(p*2.6),34+3*math.sin(p*3.1)) if p<0 else (0,72,43); rt,hd=8,6+2*math.sin(p*1.9)
        else: o=beats(t,PAINT,soft=0)['pose']; to,AL,FL,rt,hd=[o[k] for k in('torso','armL','foreL','root','head')]; hd+=.8*math.sin(p*1.6)
        pose=dict(root=(rt,0,0),torso=(to,0,0),legL=(64+3*sw,0,0),shinL=(-58+12*sw,0,0),legR=(52-3*sw,0,0),shinR=(-50-13*q*math.sin(p*2.6+.9),0,0),armL=(AL,0,0),foreL=(FL,0,0),armR=(22,0,0),foreR=(24,0,0),head=(hd,0,0),crest=(pick(p,[(0,0),(.5,-6),(REST,3)]),0,0))
        pose=add(pose,dangle(t,.8)); face='calm' if p>0 else 'concentrate'; sw=dict(eyes='closed') if p in(1.75,4.25) else {}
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
                # u: the snail covers it: what is left presses out from under its foot, then goes out in four steps
                o=lk*k*(1+.05*math.sin(t*3.1)); S.sprite(s._pin(step(t),'f'),HX,HY,scale=PR/PINR*(.35+.65*smooth(min(1.,lk*1.6))),opacity=.55*o); u=smooth(max(0.,min(1.,(t-1.7)/.6))); S.points([(HX,HY+26*u)],[230+230*u],(.42,.20,1.,(.20+.36*u)*o)); S.points([(HX,HY)],[80],(.55,.36,1.,.34*o))
        c=smooth(max(0.,min(1.,(t-.2)/1.3))); outsider(S,t+3.,IX,IY,56,open=1.-.45*c,opacity=(1.-.62*c)*k)          # it calms down and turns on, small, in its window: here the snail and the Fool act
