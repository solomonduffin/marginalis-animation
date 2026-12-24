"""The little lives on the last page, in page units (frame centre = 0,0; y down; page 3300 x 2320). Scene 18 may import this to end on exactly the same picture:
    import sys; sys.path.insert(0,'scenes/s19'); from margin import Margin;  S.mg=Margin(S);  S.mg.draw(0.)   with the camera set to the page (scale .4655)"""
import math,sys,os
import numpy as np
sys.path.insert(0,'scenes/t_drolleries')
from kit import *
from kit.page import page,hole,rays,leaves,names,_ribbons,resample,A as PA
from kit.outsider import outsider
from kit.puppet import mat
import moves as dm
GO=.5; SIT=3.375; DARK=3.875; US=4.625                          # the snail sets off, arrives, the light is out, the Fool looks at us
HX,HY=385.,979.                                      # the last pinhole
IX,IY=95.,692.                                        # the initial
def by(x): return 1022-20*np.sin((np.asarray(x,float)+500)/330.)+.000045*(np.asarray(x,float))**2      # the branch
class Margin:
    def __init__(s,S):
        s.S=S; s.fool=Puppet(S,'assets/cut/fool/motley'); s.mar=Puppet(S,'assets/cut/fool/marotte'); s.snail=Puppet(S,'assets/cut/cast/snail'); s.brush=S.tex('assets/cut/s19/brush.png'); s.dab=[S.tex(f'assets/cut/s19/dab{i}.png') for i in range(4)]; s.ini=S.tex('assets/cut/s19/initial.png')
        r=np.random.default_rng(5); q=names('leaf'); b=names('berry')+names('bud'); f=names('flower'); s.rows=[]
        for i,x in enumerate(np.linspace(-830,790,15)):
            up=i%2==0; y=float(by(x)); x+=r.uniform(-30,30)
            if up and -640<x<560: continue
            k=[q,f,q,b][i%4]; s.rows.append((k[int(r.integers(len(k)))],x,y+(-4 if up else 6),(-62 if up else 66)+r.uniform(-24,24),r.uniform(95,150),bool(i%3==0)))
        s.rows+=[(q[2],-866,float(by(-866)),200,170),(f[0],-800,float(by(-800))-3,-120,110),(q[5%len(q)],858,float(by(858)),-18,170,True),(b[1],700,float(by(700)),-75,105)]
    def desk(s,k=1.):
        """the table in the dark round the last page: the facing page, the clasps, the wood. Camera set to the page. Draw it first, then the page (w 3300 at 0,80) over it. For the last wide shot of scene 18 and the first second of this one: both must show the same"""
        s.S.sprite(s.S.tex('assets/plates/s19/desk.png'),0,40,w=1920/.35,anchor=(.5,.5),opacity=k)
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
        # ---- light from the last pinhole, and the snail that sits on it
        lk=light*pick(p,[(0,1.),(SIT+.125,.75),(SIT+.25,.5),(SIT+.375,.22),(DARK,0.)]); hole(S,HX,HY,15,t,.12,light=(.93,.89,1.) if lk>.05 else None,seed=3,power=max(.05,lk))
        s.lk=lk; s._snail(p,t); s._fool(p,t); return lk
    def snailx(s,p):
        x0,x1=-205.,392.; q=max(0.,min(1.,(p-GO)/(SIT-GO))); n=5; a=q*n; i=math.floor(a); f=a-i; f=0 if f<.42 else smooth((f-.42)/.58); return x0+(x1-x0)*(i+f)/n if q<1 else x1
    def _snail(s,p,t,only=False):
        S=s.S; x=s.snailx(p); H=208; mv=GO<=p<SIT; rate=5/(SIT-GO)
        pose=dm.snail_crawl(p-GO,rate) if mv else dict(neck=(2*math.sin(p*1.7),0,0),eyeL=6*math.sin(p*2.1),eyeR=-5*math.sin(p*1.6+1),feelL=10*math.sin(p*3),feelR=-9*math.sin(p*2.6))
        if p>=SIT: k=pick(p,[(0,0.),(SIT+.125,-.35),(SIT+.25,.5),(SIT+.375,1.),(DARK,.75),(DARK+.25,.45)]); pose=dict(shell=(0,0,46*max(0,k)),foot=(0,0,0,1.02+.03*k,1-.10*k),neck=(-4*k,0,20*max(0,k)),eyeL=-8*k,eyeR=9*k)
        face=pick(p,[(0,'happy'),(GO,'calm'),(2.4,'blink'),(2.525,'calm'),(SIT+.25,'asleep'),(DARK+.25,'us'),(DARK+.75,'happy')])
        y=float(by(x))+7; rt=math.degrees(math.atan2(float(by(x+60)-by(x-60)),120))*.8; a=dict(shadow=.40,shadow_off=(4,7),shadow_blur=9,rim=.35)
        M=s.snail.draw(x,y,H,t=t,pose=pose,face=face,flip=True,seed=1,rot=rt,**a)
        n=pick(p,[(0,5),(.375,6)]); SP=[(330,560),(470,300),(735,190),(790,400),(1010,250),(1250,420),(1370,590),(1330,760)]
        for i in range(min(n,len(SP))): q=SP[i]; S.sprite_m(s.dab[i%4],M['shell']@mat(q[0],q[1],i*47,.62,.62,130,130),opacity=.96)
        s.M=M; s.sp=SP; return M
    def _fool(s,p,t):
        S=s.S; H=510; a=dict(shadow=.42,shadow_off=(4,7),shadow_blur=9,rim=.35); go=p>=GO
        # dab: draw back, touch, back. After the snail has left, one more dab at nothing, and a look at the brush
        TC=[(5,59,23),(11,32,44),(9,40,38)]; to,AL,FL=3+math.sin(p*2.1),58+2*math.sin(p*2.6),34+3*math.sin(p*3.1)
        for q,c in zip((.375,1.375,2.0),TC):
            if q-.375<=p<q: to,AL,FL=c[0]-5,c[1]+13,c[2]+20
            elif q<=p<q+.25: to,AL,FL=c
        sw=math.sin(p*2.6); arm=pick(p,[(0,None),(2.25,'look'),(3.,'rest'),(DARK+.125,'up'),(DARK+.5,'sink'),(DARK+.625,'low'),(US+.125,'over'),(US+.25,'lap')])
        if arm: to,AL,FL=dict(look=(-3,58,92),rest=(-3,24,60),up=(-5,105-6*math.sin(p*12),48),sink=(1,66,58),low=(3,40,48),over=(-1,11,14),lap=(-3,16+1.2*math.sin(p*1.6),24))[arm]
        pose=dict(root=(8 if arm is None else 4,0,0),torso=(to,0,0),legL=(64+3*sw,0,0),shinL=(-58+12*sw,0,0),legR=(52-3*sw,0,0),shinR=(-50-13*math.sin(p*2.6+.9),0,0),armL=(AL,0,0),foreL=(FL,0,0),armR=(22,0,0),foreR=(24,0,0),head=(pick(p,[(0,6),(2.25,-2),(2.5,8),(3.,3),(DARK+.125,-3),(DARK+.5,5),(US,-9),(US+.125,-13)])+(2*math.sin(p*1.9) if p<US else .8*math.sin(p*1.6)),0,0),crest=(pick(p,[(0,0),(1.625,-14),(2.,-4),(3.,4),(DARK,-16),(DARK+.5,0),(US,8),(US+.25,3)]),0,0))
        pose=add(pose,dangle(t,.8)); face=pick(p,[(0,'concentrate'),(2.125,'curious'),(2.375,'shock'),(2.75,'happy'),(3.25,'wonder'),(DARK+.125,'delight'),(DARK+.5,'happy'),(US,'us'),(US+1.,'blink'),(US+1.125,'us'),(US+2.5,'blink'),(US+2.625,'us')]); sw={}
        if face=='us': face,sw='happy',dict(eyes='fwd',brows='calm',mouth='smile')
        M=s.fool.solve(0,0,H,pose,True,0,1.,1.,11,t); hx,hy=s.fool.point(M,'hips',390,455); x0=-505.; y0=float(by(x0))-2
        m=s.mar.draw(-690,float(by(-690))+16,270,t=t,pose=dict(stick=(7+3*math.sin(p*1.9),0,0),head=(pick(p,[(0,6),(1.75,14),(2.875,8),(DARK,-6),(DARK+.4,8)]),0,0),crest=6*math.sin(p*3),earL=8*math.sin(p*2.3),earR=-8*math.sin(p*2.3+1)),face=pick(p,[(0,'happy'),(1.0,'blink'),(1.125,'happy'),(1.75,'curious'),(2.375,'laugh'),(3.,'happy'),(3.375,'wonder'),(DARK+.125,'delight'),(DARK+.625,'happy'),(US+.5,'blink'),(US+.625,'happy')]),flip=True,seed=12,**a)
        M=s.fool.draw(x0-hx,y0-hy,H,t=t,pose=pose,face=face,swap=sw,flip=True,seed=11,**a)
        S.sprite_m(s.brush,M['foreL']@mat(292,432,-76,1.02,1.02,400,45),shadow=.3,shadow_off=(3,5),shadow_blur=6)
        s.F=M
    def glow(s,t,k=1.):
        """what comes from outside: drawn after the candlelight, because it needs none"""
        S=s.S; lk=getattr(s,'lk',1.)
        if lk>.02:
            with S.group(keep=True) as g: s._snail(step(t),t)
            with S.group(mask=g['tex'],invert=True,blend='add'):
                fl=1+.06*math.sin(t*7)+.04*math.sin(t*11.3); rays(S,HX,HY,15,k=.55*lk*fl*k); S.points([(HX,HY)],[330*fl],(.62,.50,1.,.34*lk*k)); S.points([(HX,HY)],[92*fl],(.90,.84,1.,.85*lk*k)); S.points([(HX,HY)],[34],(1.6,1.5,1.9,1.*lk*k))
            S.points([(HX,HY-20)],[560*fl],(.42,.30,.95,.13*lk*k),blend='add')
        c=smooth(max(0.,min(1.,(t-.9)/1.5))); outsider(S,t+3.,IX,IY,56,open=1.-.42*c,opacity=(1.-.45*c)*k)          # it calms down and turns on, small, in its window: here the snail and the Fool act
