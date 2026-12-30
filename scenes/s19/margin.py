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
import moves as dm, pull19 as QP, walk19 as WK
# version 2, round 1. Nothing here may change what is drawn at t <= 0: scene 18 ends on it.
UPAT=1.25; GO=1.; LOOK=1.75; ONTO=2.25; LIFT=2.625; PRESS=3.; DARK=3.875          # the snail sets off; stops before the last hole and looks at it; crawls onto it; lifts its front; lowers its foot on the light; the light is out
OFF=4.125; TURN=4.5; CRAWL=WK.CRAWL; REST=WK.REST          # it opens its eyes and turns round; has turned; crawls down the page and over the edge (walk19.py); stands whole on the table
IN=[(0,-205.),(GO,-205.),(1.125,-172.),(1.25,-116.),(1.375,-52.),(1.5,12.),(1.625,62.),(LOOK,86.),(ONTO,86.),(2.375,128.),(2.5,176.),(LIFT,196.),(2.75,206.),(2.875,226.),(PRESS,246.),(TURN,246.),(4.625,228.),(CRAWL,208.)]          # where it is on the branch
PAINT=[dict(t=0,pose=dict(root=8,torso=9,head=6,armL=40,foreL=30)),dict(t=.125,pose=dict(root=4,torso=-3,head=7,armL=16,foreL=24),mv=4,ant=False),dict(t=4.875,pose=dict(root=4,torso=-3,head=13,armL=16,foreL=24),mv=3,ant=False),dict(t=6.125,pose=dict(root=8,torso=7,head=33,armL=13,foreL=22),mv=3,ant=False)]          # the shell under his brush sets off: he lets the brush sink into his lap; then he sits and watches it go
PR=24.                       # radius of the last hole (page units), the same from scene 18 on. It is the tear itself: 36 drawings made from kit/tear.py (pinbake.py)
LIP=1240.          # the edge of the leaf
KT=1.079779          # the table lies lower than the page: book units per page unit as the big light picture sees it
HX,HY=385.,979.                                      # the last pinhole
IX,IY=95.,692.                                        # the initial
def by(x): return 1022-20*np.sin((np.asarray(x,float)+500)/330.)+.000045*(np.asarray(x,float))**2      # the branch
CLIP="""
uniform sampler2D SN; uniform vec3 C; uniform float LIP; uniform float HD;
vec4 image(vec2 p){ vec2 P=C.xy+vec2(p.x,-p.y)*540./C.z; float y=P.y-LIP+420.*(1.-smoothstep(HD-9.,HD+9.,P.x))-3.*sin(P.x*.021)-2.*sin(P.x*.057+1.); vec4 c=texture(SN,vec2(p.x*R.y/R.x,p.y)*.5+.5); return vec4(c.rgb/max(c.a,.001),c.a*(1.-smoothstep(-11.,9.,y))); }
"""
DOTS=[(330,560),(470,300),(735,190),(790,400),(1010,250),(1250,420),(1370,590),(1330,760)]
LIPE=1050.
def lip(t):
    """the line where paper turns to flesh: the edge of the leaf; when the snail lies on the wood the light goes on up over its back (smooth, it is light)"""
    return LIP-(LIP-LIPE)*smooth(max(0.,min(1.,(t-5.55)/.60)))
def headline(p):
    """left of this x (page units) it is flesh also above the edge of the leaf: from the moment its head has passed the edge, the head and the horns are alive as a whole"""
    if p<5.2: return -1e6
    f,Q,T,sd=WK.spine(p); k=WK.height(p)/1540; i=lambda A,v:np.array([np.interp(v,f,A[:,j]) for j in(0,1)]); fb=WK.PXA-WK.PXS; t_=i(T,fb); t_/=np.hypot(*t_); x=(i(Q,fb)[0]-.7112)*2320/KT+(-300-fb)*k*t_[0]+690*k*t_[1]*sd-905*k; return float(min(x-5.,(np.interp(800.,f,Q[:,0])-.7112)*2320/KT))          # never into the shell
LKS=[(0,1.),(PRESS+.25,.84),(PRESS+.375,.66),(PRESS+.5,.48),(PRESS+.625,.30),(PRESS+.75,.14),(DARK,0.)]          # one held pose with its foot on the light, then it goes
PINN,PINR=36,120.          # pinbake.py: how many drawings (the first is t=-.75), radius in their pixels
SL0,SL1=-.875,2.75          # the camera follows the new branch from the painter to the last hole, across the cut from scene 18 to scene 19
def slide(m):
    """middle and scale of the picture; m: the clock of the margin, going on evenly (it does not skip as OT does)"""
    u=max(0.,min(1.,(m-SL0)/(SL1-SL0))); k=.6*u*u*(3-2*u)+.4*u*u*u*(u*(6*u-15)+10); a=(-575.,892.,1.66); b=(208.,896.,1.66); return a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,math.exp(math.log(a[2])+(math.log(b[2])-math.log(a[2]))*k)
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
        S=s.S; p=step(t); s.veil(veil)          # s.lag: how long the whole page has stood (scene.py): the deeds wait for t, what breathes goes on
        if veil>0: X=np.linspace(-880,870,150); P=np.stack([X,by(X)],1); u=np.linspace(0,1,150); w=15*np.clip(np.minimum(u,1-u)/.10,.12,1)**.7; _ribbons(S,PA+'stem_green.png',[(P,w,0.)],1.); leaves(S,s.rows,shadow=.25,off=(3,6),glint=.3)
        else: x=1e6 if s.tip is None else s.tip; k=lambda q:1. if s.tip is None else max(0.,min(1.,(x-q[1])/60.)); leaves(S,[(*q[:4],q[4]*k(q),*q[5:]) for q in s.rows if -640<q[1]<330 and q[3]>0 and k(q)>.05],shadow=.25,off=(3,6),glint=.3)          # on the finished page the branch is s18's own: the red thread that turned green
        S.sprite(s.ini,IX,IY,w=248,shadow=.35,shadow_off=(3,5),shadow_blur=8)
        # ---- the last hole of the tear, at the end of the seam, and the snail that sits down on it
        lk=light*pick(p,LKS); s.lk=lk          # under its foot the light gets smaller, step by step, and is out
        if p<DARK: s.pin(p,t,lk)
        if p>=PRESS+.25: s.scar(1.)
        if p<CRAWL: s._snail(p,t)
        elif lip(t)>LIPE+15: g=s._layer(p,t,1.,s._bent); c=S.cam; S.shader(CLIP,dict(SN=g,C=(c[0],c[1],c[3]),LIP=lip(t),HD=headline(p)))          # the paper snail ends at the edge of the leaf; the rest is drawn by the living one (walk19.py), which lies exactly on it
        s._fool(p,t); return lk
    def hole(s,p):
        """middle and radius of the last hole: as at the end of scene 18; k: the close view is there"""
        c=smooth(max(0.,min(1.,(p-.125)/.875))); return HX+(0. if p<PRESS else 26.*(1-getattr(s,'lk',1.))),HY+6*c+(0. if p<PRESS else 17.*(1-getattr(s,'lk',1.))),PR*(1+.80*c),c          # under the foot it shrinks downwards: one sees it get small
    def pin(s,p,t,lk):
        """the last light of the tear, small, with rays: torn skin, violet and blue tongues, and its colour on the skin round it"""
        if lk<.02: return
        S=s.S; x,y,r,c=s.hole(p); S.points([(x,y)],[330],(.44,.24,.98,.34*lk*(1-.40*c))); S.points([(x,y)],[150],(.40,.20,1.,.42*lk*(1-.30*c)))
        if c>0: s.rays(x,y,p,lk,c,'over',.55)
        S.sprite(s._pin(p),x,y,scale=r/PINR*(1. if p<=0 else .10+.90*lk),shadow=.30*min(1.,lk*1.6),shadow_off=(2,4),shadow_blur=4)
    def rays(s,x,y,p,lk,c,blend,op):
        """thin violet rays, drawn, they flicker in three drawings and go in with the light"""
        import skia
        v=int(round(p*8))%3; q=round(lk,2); R0,R1=22.*(.3+.7*q),(30.+64.*q)
        def f(cv):
            rr=np.random.default_rng(40+v)
            for i in range(18):
                a=i*2*math.pi/18+rr.uniform(-.07,.07); l=R1*(1. if i%2 else .62)*rr.uniform(.86,1.1); w=(3.8 if i%2 else 2.8)*(.5+.5*q); P=skia.Path(); ca,sa=math.cos(a),math.sin(a); P.moveTo(ca*R0-sa*w,sa*R0+ca*w); P.lineTo(ca*l,sa*l); P.lineTo(ca*R0+sa*w,sa*R0-ca*w); P.close()
                cv.drawPath(P,skia.Paint(AntiAlias=True,Shader=skia.GradientShader.MakeRadial((0,0),l,[0xff7a35ff,0xe08a4dff,0x00a070ff],[0.,.45,1.])))
        s.S.draw2d(f,key=f's19rays{v}_{q}',w=240,h=240,x=x,y=y,opacity=op*c,blend=blend)
    tip=None          # scene 18: how far the branch has grown (grow18.py); None = all of it
    lag=0.; stands=False          # stands: scene 19 lets the page stand first; there he goes on painting as in scene 18 and lifts the brush at UPAT
    def _pin(s,p,k=''):
        """the flames; while the page stands they run back to their first drawing and forth again, so that they meet p = 0 once more"""
        i=int(round((p+.75)*8)); i=abs(6-int(round(step(s.lag+1e-4)*8))) if p==0 and s.lag>0 else i; return f'assets/cut/s19/pin{k}{max(0,min(PINN-1,i)):02d}.png'
    def _layer(s,p,t,sh,fn=None):
        S=s.S
        if not hasattr(s,'_own'): s._own=S._fbo()          # a layer of its own: the shared ones keep small copies of older pictures
        prev=S._cur; S._cur=s._own; s._own.use(); S._gl.clear(0,0,0,0); (fn or s._snail)(p,t,sh=sh); S._cur=prev; prev.use(); g=s._own.color_attachments[0]; g.build_mipmaps(); g.filter=(9987,9729); return g
    def snailx(s,p): return float(np.interp(p,*zip(*IN)))
    def _snail(s,p,t,only=False,sh=1.):
        S=s.S; b=p+step(s.lag+1e-4); x=s.snailx(p); H=208; mv=GO<=p<LOOK or ONTO<=p<LIFT; flip=True; rate=2.; sq=None
        pose=dm.snail_crawl(p-GO,rate) if mv else dict(neck=(2*math.sin(b*1.7),0,0),eyeL=6*math.sin(b*2.1),eyeR=-5*math.sin(b*1.6+1),feelL=10*math.sin(b*3),feelR=-9*math.sin(b*2.6))
        face=pick(p,[(0,'happy'),(GO,'calm'),(LOOK,'down'),(PRESS+.5,"asleep"),(OFF,'calm')])
        y=float(by(x))+7; rt=math.degrees(math.atan2(float(by(x+60)-by(x-60)),120))*.8; a=dict(shadow=.40*sh,shadow_off=(4,7),shadow_blur=9,rim=.35*sh)
        if LOOK<=p<ONTO: pose=dict(neck=(-7,0,16),head=(-10,0,0),eyeL=-12,eyeR=-9,feelL=8*math.sin(p*3),feelR=-7*math.sin(p*2.6))          # it bends down to the light
        if LIFT<=p<PRESS: k=pick(p,[(0,.5),(LIFT+.125,1.)]); rt-=15*k; y-=26*k; pose=dict(neck=(-4*k,0,-10*k),head=(6*k,0,0),eyeL=12,eyeR=15)          # it lifts its front: the light lies free under it
        if PRESS<=p<OFF: k=pick(p,[(0,.42),(PRESS+.25,.55),(PRESS+.375,.68),(PRESS+.5,.80),(PRESS+.625,.92),(PRESS+.75,1.)]); pose=dict(shell=(0,0,14*k),foot=(0,0,0,1.02,1-.05*k),neck=(-19*k,-26*k,92*k),head=(15*k,0,8*k),eyeL=-8*k,eyeR=9*k)          # and lowers its foot on the light
        if OFF<=p<TURN: j=int(round((p-OFF)*8)); flip=j<1; pose=dict(root=(0,0,0,(.66,.42,.70)[min(j,2)],1.02),neck=(3,0,0)); sq=1
        if p>=TURN: flip=False; rt=0.
        if TURN<=p<CRAWL: pose=dict(neck=(3,0,-6),head=(2,0,0),eyeL=4*math.sin(p*2.1),eyeR=-4*math.sin(p*1.6+1),feelL=6*math.sin(p*3),feelR=-6*math.sin(p*2.6))
        s.y=y
        if mv: a['parts_fx']=dict(foot=dict(wave=(16.,430.,-p*2*math.pi*rate,0),wave_pin='top'))          # the foot ripples
        M=s.snail.draw(x,y,H,t=t,pose=pose,face=face,flip=flip,seed=1,rot=rt,**a)
        n=5; SP=DOTS
        for i in range(min(n,len(SP))): q=SP[i]; S.sprite_m(s.dab[i%4],M['shell']@mat(q[0],q[1],i*47,.62,.62,130,130),opacity=.96)
        s.M=M; s.sp=SP; return M
    def _bent(s,p,t,sh=1.):
        """the paper snail on its way down: drawn straight, then laid along the middle line of walk19.py; the shell does not bend. Drawn into the layer of _layer()"""
        S=s.S; cam=list(S.cam); z=cam[3]; H=WK.height(p); k=H/1540.; f,Q,T,sd=WK.spine(p); q=np.stack([(Q[:,0]-.7112)*2320/KT,40.+(.0172414-Q[:,1])*2320/KT],1); T=np.stack([T[:,0],-T[:,1]],1); N=np.stack([-T[:,1],T[:,0]],1)*sd          # page units, y down; N: up from its foot
        pose=dm.snail_crawl(p-CRAWL,2.) if p<REST-.13 else dict(neck=(4,0,-4)); a=dict(shadow=.40*sh,shadow_off=(4,7),shadow_blur=9,rim=.35*sh); pf=dict(foot=dict(wave=(16.,430.,-p*4*math.pi,0),wave_pin='top'))
        if not hasattr(s,'_own2'): s._own2=S._fbo()
        prev=S._cur; S._cur=s._own2; s._own2.use(); S._gl.clear(0,0,0,0); S.camera(0,-90,0,z); s.snail.draw(0,0,H,t=t,pose=pose,face='calm',hide=('shell',),jitter=0.,seed=1,parts_fx=pf,**a); S._cur=prev; prev.use(); S.camera(cam[0],cam[1],cam[2],z,cam[4]); g=s._own2.color_attachments[0]; g.build_mipmaps(); g.filter=(9987,9729)
        up=np.linspace(-520,1800,40); F=f[(f>-1690)&(f<1940)]; i=lambda A,v:np.stack([np.interp(v,f,A[:,j]) for j in(0,1)],-1); n=i(N,F); n/=np.linalg.norm(n,axis=1)[:,None]; P=i(q,F)[None]+n[None]*(up*k)[:,None,None]; uv=np.stack(np.broadcast_arrays(-F[None]*k*z/1920+.5,1-(((8-up)*k+90)*z/1080+.5)[:,None]),-1); S.mesh(g,P,uv=uv)
        fb=WK.PXA-WK.PXS; Tb,Nb,qb=i(T,fb),i(N,fb),i(q,fb); Nb=Nb/np.linalg.norm(Nb); Tb=Tb/np.linalg.norm(Tb); D=np.array([[-Tb[0],-Nb[0],0],[-Tb[1],-Nb[1],0],[0,0,1.]]); D[:2,2]=qb+Tb*(-fb*k); D[:2,2]+=Nb*(8*k); M=s.snail.solve(0,0,H,pose,False,0,1.,0.,1,t); m=D@M['shell']; S.sprite_m(os.path.join(s.snail.dir,'shell.png'),m,edge=getattr(S,'edge',0.),**a)
        for j,v in enumerate(DOTS[:5]): S.sprite_m(s.dab[j%4],m@mat(v[0],v[1],j*47,.62,.62,130,130),opacity=.96)
    def scar(s,k):
        """where the last hole was: whole skin; the closed line runs on into the vine, with one last red stitch over it, like all the others"""
        import skia
        def f(cv):
            c=lambda col,w,a:skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,Color=skia.Color(*col,a)); P=skia.Path(); P.moveTo(-14,-38); P.cubicTo(-9,-20,-3,4,2,34); cv.drawPath(P,c((60,48,38),2.4,215))
            cv.save(); cv.rotate(-9); cv.drawLine(-27,3,29,3,c((40,18,10),9,70)); cv.drawLine(-28,0,28,0,c((122,24,20),9.5,255)); cv.drawLine(-27,-.6,27,-.6,c((186,44,36),7,255))
            for x in range(-24,25,6): cv.drawLine(x-2.5,3,x+2.5,-4,c((226,92,72),1.5,170))
            cv.restore()
        s.S.draw2d(f,key='s19scar',w=120,h=110,x=HX,y=HY+4,opacity=k)
    def _fool(s,p,t):
        """he is content. Three pictures: he paints the shell; the brush stays in the air while the snail goes; when the light is out he lays the brush in his lap and sits"""
        S=s.S; H=510; b=p+step(s.lag+1e-4); a=dict(shadow=.42,shadow_off=(4,7),shadow_blur=9,rim=.35); q=.25 if p>=1. else 1.; sw=math.sin(b*2.6)*q          # his feet swing while he paints; in the holds they nearly stand still
        if p<=0: to,AL,FL=(3+math.sin(p*2.1),58+2*math.sin(p*2.6),34+3*math.sin(p*3.1)) if p<0 else (3+math.sin(b*2.1),58+2*math.sin(b*2.6),34+3*math.sin(b*3.1)) if s.stands and s.lag<UPAT-1e-3 else (0,72,43); rt,hd=8,6+2*math.sin(b*1.9)
        else: o=beats(t,PAINT,soft=0)['pose']; to,AL,FL,rt,hd=[o[k] for k in('torso','armL','foreL','root','head')]; hd+=.8*math.sin(p*1.6)
        pose=dict(root=(rt,0,0),torso=(to,0,0),legL=(64+3*sw,0,0),shinL=(-58+12*sw,0,0),legR=(52-3*sw,0,0),shinR=(-50-13*q*math.sin(b*2.6+.9),0,0),armL=(AL,0,0),foreL=(FL,0,0),armR=(22,0,0),foreR=(24,0,0),head=(hd,0,0),crest=(pick(p,[(0,0),(1.,3)]),0,0))
        pose=add(pose,dangle(t+s.lag,.8 if p<1.5 else .35)); face='calm' if p>0 else 'concentrate'; sw=dict(eyes='closed') if p in(1.625,) else dict(eyes='down') if p>=5. else {}          # his eyes follow it down
        M=s.fool.solve(0,0,H,pose,True,0,1.,1.,11,t); hx,hy=s.fool.point(M,'hips',390,455); x0=-505.; y0=float(by(x0))-2
        m=s.mar.draw(-690,float(by(-690))+16,270,t=t,pose=dict(stick=(7+3*math.sin(b*1.9),0,0),head=(6,0,0),crest=6*math.sin(b*3),earL=8*math.sin(b*2.3),earR=-8*math.sin(b*2.3+1)),face='blink' if p in(1.25,4.75) else 'happy',flip=True,seed=12,**a)
        M=s.fool.draw(x0-hx,y0-hy,H,t=t,pose=pose,face=face,swap=sw,flip=True,seed=11,**a)
        hx,hy=s.fool.parts['handL']['at']; S.sprite_m(s.brush,M['foreL']@mat(hx,hy,-76,1.02,1.02,400,45),shadow=.3,shadow_off=(3,5),shadow_blur=6)
        if 'handL' in M: S.sprite_m(os.path.join(s.fool.dir,s.fool.parts['handL']['img']),M['handL'],edge=.62,shadow=0)          # the fingers lie over the brush
        s.F=M
    def glow(s,t,k=1.):
        """what comes from outside: drawn after the candlelight, because it needs none"""
        S=s.S; lk=getattr(s,'lk',1.)
        if lk>.02:
            with S.group(keep=True) as g: s._snail(step(t),t)
            X,Y,r,c=s.hole(step(t)); o=lk*k*(1+.05*math.sin((t+s.lag)*3.1))
            with S.group(mask=g['tex'],invert=True,blend='add'):
                # what the snail covers it covers; round it one sees the light get less
                S.sprite(s._pin(step(t),'f'),X,Y,scale=r/PINR*(1. if t<=0 else .10+.90*lk),opacity=(.55-.15*c)*o); S.points([(X,Y)],[230+150*c],(.42,.20,1.,.20*o*(1+.5*c))); S.points([(X,Y)],[80],(.55,.36,1.,.34*o*(1-.25*c)))
                if c>0: s.rays(X,Y,step(t),lk,c,'over',.16*k)
            if step(t)>=ONTO:          # and through its flesh a little of it shines
                with S.group(mask=g['tex'],blend='add'): S.points([(X,Y)],[210],(.50,.24,1.,.42*o)); S.points([(X,Y)],[90],(.62,.40,1.,.40*o))
        c=smooth(max(0.,min(1.,(t-.1)/.9))); tq=min(t,.1+.45*(1-math.exp(-max(0.,t-.1)/.45))); outsider(S,tq+3.,IX,IY,56,open=1.-.30*c,opacity=(1.-.45*c)*k)          # it stays, small and still, in its window
