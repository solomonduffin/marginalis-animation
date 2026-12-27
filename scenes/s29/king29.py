"""s29: kit/chaosfool.py with this scene's own arms, hands and Compass (bake_king.py). Nothing in kit/ is changed on disk.
 use(S,1)  sleeves with folds and a pointed elbow, shaded hands, the wrist INSIDE the cuff     use(S,0)  the king as s30 draws him (for the last two poses, which must be the first picture of s30)
 sunlit(S,g,...)  paints the kept group g with warm light on his edges that look to the left (sun, burning town)"""
import inspect,math,numpy as np
from kit import chaosfool as CF
from kit.puppet import Puppet
N_='assets/cut/s29/'; H0=dict(CF.HANDS); H1={**H0,'back':(N_+'back.png',)+H0['back'][1:],'palm':(N_+'palm.png',)+H0['palm'][1:]}
class King(Puppet):
    """a bent arm takes the forearm with the elbow; it is turned over so that the elbow points outwards"""
    def draw(self,x,y,h,pose=None,swap=None,**k):
        pose=dict(pose or {}); swap=dict(swap or {})
        for d in'LR':
            a=pose.get('slF'+d,0); a=a if isinstance(a,(int,float)) else a[0]; a=(a+180)%360-180; swap['slF'+d]='bent' if abs(a)>38 else 'straight'; pose['slF'+d]=(a,0,0,-1. if a<0 else 1.,1.)
        return Puppet.draw(self,x,y,h,pose=pose,swap=swap,**k)
def _fool():
    s=inspect.getsource(CF.fool)
    for a,b in(("big=lambda d:Q[d+'H']=='palm' or Q['z'+d]>1.6","big=lambda d:(Q[d+'H']=='palm' or Q['z'+d]>1.6) and not (_S29[0] and Q[d+'H']=='back')"),):
        assert s.count(a)==1,a; s=s.replace(a,b)
    exec(s,CF.__dict__)
def shears(S,c,dr,op,L):
    """CF._shears with the golden arc ending just behind the other leg"""
    cp,M,Mb,Mj=CF._comp(S,None,c,dr,op,L,0); sh=dict(shadow=.4,shadow_off=(L*.012,L*.02),shadow_blur=L*.02,glint=.6,emit=.12,edge=.6); q=int(min(66,max(6,6+4*round((op-6)/4))))
    S.sprite_m(N_+f'legA_{q:02d}.png',M@np.diag([2.,2.,1.]),**sh); S.sprite_m('assets/cut/fool/compass/legB.png',Mb,**sh); S.sprite_m('assets/cut/fool/compass/joint.png',Mj,**sh)
def on(S):
    if getattr(CF,'_S29',None) is None: CF._S29=[1]; _fool(); CF._shears=shears
    o=CF._load(S); S._k0=o.P; S._k1=King(S,N_+'king'); S._k1.parts['mouth']['faces']['grit']='../../s10/mouth_grit.png'; [S.tex(H1[n][0]) for n in('back','palm')]
    S._b0=o.B; B=S._b1=King(S,N_+'king'); [B.parts[n].update({k:v for k,v in o.B.parts[n].items() if k in('img','at')}) for n in('head','crest','earL','earR','crown')]; use(S,1)
def use(S,new): CF._S29[0]=new; o=CF._load(S); o.P=S._k1 if new else S._k0; o.B=S._b1 if new else S._b0; CF.HANDS.clear(); CF.HANDS.update(H1 if new else H0)
SUNLIT="""uniform sampler2D g; uniform float k,w; uniform vec3 col; vec4 image(vec2 p){ vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); if(c.a<.004) return vec4(0.); vec3 r=c.rgb/c.a; float a=0.; vec2 d=vec2(-.00052,-.00030)*w; for(int i=1;i<=10;i++) a+=1.-texture(g,v+d*float(i)).a; a/=10.; float n=fbm(p*34.); float h=abs(fract((p.x*.55+p.y)*62.+n*.8)-.5)*2.; float e=smoothstep(.22,.42,a)+smoothstep(.02,.24,a-.10*h)*.38; float l=dot(r,vec3(.3,.6,.1)); r+=col*k*e*(.06+.62*l)*(1.-.92*smoothstep(.34,.72,l)); r*=1.+.16*k*smoothstep(.02,.3,a); return vec4(r*c.a,c.a); }"""
def sunlit(S,g,col,k=1.,w=7.): S.shader(SUNLIT,dict(g=g['tex'],k=float(k),w=float(w),col=tuple(map(float,col))))
