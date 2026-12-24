"""the seated Fool of s17: rigs, crown, soaking colour, bent back. Taken out of scene_v1.py without a change (version 2 of the scene imports it)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math
from kit import *
import numpy as np
from poses import *
GY=212.
SLIDE=0.          # the cock's crest in the turned view. As long as it is limp it hangs behind his head and is not seen there (a pale lump with a cut end, said the viewer); it springs up from behind the hood
A='assets/cut/s17/'; K=.36; KM=.31; FX=-470.          # card pixel -> units, for the Fool and for the Marotte; where the Fool sits
# ================================================================ the seated Fool
RIM_=(92.,322.)          # where he takes hold of the crown: the front of its rim (its own pixels)
def crownin(P,deg,flip=True):
    """the crown in his fist: the front of the rim lies in the hand at P (stage), leaning by deg"""
    a=math.radians(deg); k=.80*K; R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])@np.diag([-k if flip else k,k]); d=np.array(P)-R@np.array(RIM_); return np.array([[R[0,0],R[0,1],d[0]],[R[1,0],R[1,1],d[1]],[0,0,1.]])
def crownworn(M): return M['neck']@np.array([[.80*.98,0,1138-4-1131-.80*259],[0,.80,1040-4-1036-.80*382-318],[0,0,1.]])
class Fool:
    def __init__(s,S):
        s.S=S; s.p={(v,k):Puppet(S,f'{A}{v}_{k}') for v,ks in(('back',('line',)),('turn',('line',)),('emb',('line','col','arr')),('sit',('line','col','arr'))) for k in ks}; s.crest={k:S.tex(f'{A}crest_{k}.png') for k in('line','col','arr')}; s.org=np.array(json.load(open(A+'crest.json'))['org']); s.crown=S.tex(A+'crown_line.png'); s.last=None; s.tear=None; s.tearsize=1.7; s.out=False; s.tilt=0.; s.fist='handL'; s.dorg=json.load(open(A+'others/dome.json'))['org']
    def solve(s,view,pose,t,x=FX,y=GY,seed=3,flip=False): return s.p[view,'line'].solve(x,y,1250*K,pose,seed=seed,t=t,jitter=.55,**(dict(flip=True) if flip else {}))
    def draw(s,view,kind,pose,t,head='hood',c=0.,lag=0.,cflip=False,crown=False,up=False,face=None,swap=None,zr='all',x=FX,y=GY,seed=3,fx=None,hide=(),zo={},held=False,arms=None,flip=False,worn=False):
        P=s.p[view,kind]; S=s.S; s.M=M=s.solve(view,pose,t,x,y,seed,flip); fx={'edge':.62,**(fx or {})}; fc=P.parts
        hid=set(hide)|set(NOSL)|(ARMS-set(arms) if arms else set())
        if view=='turn': hid.add('cape')          # the open collar and the buttons of the front view, not a round collar
        if view=='back': hid|=set(FRONTHEAD+(() if up else ('cape',)) if head=='hood' else BACKHEAD)|set(NOBR)|{'tasS3'}|{'armR' if up else 'armUp'}
        cz=17 if view=='back' and head=='hood' else 11.9; zo={k:v for k,v in zo.items() if k!='armL'}          # his arm has a shoulder of its own now: it lies on the jacket, not behind it
        items=sorted([(zo.get(n,fc[n].get('z',0)) if n!='crest' else cz,n) for n in fc if n not in hid]+([(zo.get('crown',16.5),'crown')] if crown or held else [])+([(11.95,'dome')] if view=='turn' else []))
        for z,n in items:
            if zr!='all' and ((9.15<=z<=9.7)!=(zr=='arms')): continue
            if n=='crest':
                if view=='turn' and c<.05: continue
                g,u=crest_grid(c,lag,0.,1. if head=='hood' else SLIDE if view=='turn' else .5); o=np.array([1186-4,640-4.]); 
                if cflip: g=g.copy(); g[...,0]=2*1160-g[...,0]
                q=(g-o)@M['crest'][:2,:2].T+M['crest'][:2,2]; tx=s.crest[kind]; uv=(u-s.org)/np.array(tx.size); S.mesh(tx,q,uv=uv); continue
            if n=='dome': S.sprite_m(A+'others/dome.png',M['head']@np.array([[3.,0,-3.*s.dorg[0]],[0,3.,-3.*s.dorg[1]],[0,0,1.]]),**fx); continue          # the round top of the hood: his skull is not sawn flat when the crown is off
            if n=='crown': S.sprite_m(s.crown,crownworn(M) if not held else crownin(s.palm(M,view,s.fist),s.tilt,not s.out),**fx); continue
            if kind=='arr' and n in('brows','mouth'): continue          # they take colour with the face they sit on; only the eyes wait
            q=fc[n]; f=q.get('faces',{}); img=f.get((swap or {}).get(n,face),q['img']) if f else q['img']; S.sprite_m(os.path.join(P.dir,img),M[n],**{**fx,**q.get('fx',{})})
            if n=='eyes' and s.tear is not None and view in('sit','emb') and kind=='col':          # one tear, sliding
                u=s.tear; k=min(1.,.45+u*1.6)*s.tearsize; S.sprite_m(A+'others/tear.png',M['eyes']@np.array([[k*1.5,0,505-36*k*1.5+16*u],[0,k*1.5,206+u*330],[0,0,1.]]),opacity=min(1,(1.-u)*6))
        return M
    def pt(s,M,view,n,cx,cy):
        """a point given in card pixels on part n -> stage"""
        if view in('sit','emb') and n in('foreL','handR') and cx in(900,1612): return s.palm(M,view,'handL' if n=='foreL' else n)          # what s18 asks for: the hands of the old arms
        r=s.p[view,'line'].parts; o=s.orig(view); return s.p[view,'line'].point(M,n,cx-o[n][0],cy-o[n][1])
    def palm(s,M,view,n):
        """where a hand holds: the middle of a fist, the palm of an open hand"""
        P=s.p[view,'line']; x,y=P.parts[n]['pivot']; return P.point(M,n,*((x,y) if n[:4]=='hand' else (x+(15 if n=='foreLo' else -15),y+470)))
    def reach(s,q,p,arm,T,stick=None,view='emb',flip=False,sh=None,side=None):
        """turns shoulder and elbow so that the hand lies on T (stage). arm: foreL foreR (fists), foreLo foreRo (open hands), foreRh (round the stick). The elbow hangs, or goes to one side of the picture (side -1 left, 1 right). stick: how the shaft in the fist leans, on the stage"""
        P=s.p[view,'line']; a='arm'+arm[4]; h={'foreL':'handL','foreR':'handR','foreRh':'handRh','foreLh':'handLh'}.get(arm); q[a]=(0,*sh) if sh else 0; q[arm]=0
        if h: q[h]=0
        M=s.solve(view,q,p,flip=flip); sg=-1 if flip else 1; S0=np.array(P.point(M,a,*P.parts[a]['pivot'])); E=np.array(P.point(M,arm,*P.parts[arm]['pivot'])); H=np.array(s.palm(M,view,h or arm)); u,g=E-S0,H-E; A,B=np.hypot(*u),np.hypot(*g); d=np.array(T,float)-S0; D=clamp(float(np.hypot(*d)),abs(A-B)*1.03,(A+B)*.997); th=math.atan2(d[1],d[0]); c=math.acos(clamp((A*A+D*D-B*B)/(2*A*D),-1,1)); w=max((th+c,th-c),key=math.sin if side is None else lambda v:side*math.cos(v)); e=np.array([math.cos(w),math.sin(w)])*A; f=np.array([math.cos(th),math.sin(th)])*D-e; wr=lambda x:(math.degrees(x)+180)%360-180; wa=w-math.atan2(u[1],u[0]); wb=math.atan2(f[1],f[0])-math.atan2(g[1],g[0]); q[a]=(sg*wr(wa),*sh) if sh else sg*wr(wa); q[arm]=sg*wr(wb-wa)
        if h and stick is not None: q[h]=sg*wr(math.radians(stick)-math.atan2(M[h][1,0],M[h][0,0]*1.)-wb)
    def orig(s,view):
        if (s.last or (None,))[0]==view: return s.last[1]
        r=s.p[view,'line'].parts; o={}; sc={}; root=s.p[view,'line'].root; o[root]=(1130-r[root]['pivot'][0],1700-r[root]['pivot'][1]); sc[root]=1.; todo=[n for n in r if n!=root]
        while todo:
            for n in list(todo):
                q=r[n]['parent']
                if q in o: sc[n]=sc[q]*r[n].get('scale',1); a=r[n]['at']; o[n]=(o[q][0]+a[0]*sc[q]-r[n]['pivot'][0]*sc[n],o[q][1]+a[1]*sc[q]-r[n]['pivot'][1]*sc[n]); todo.remove(n)
        s.last=(view,o); return o
# colour soaking into the drawing: a red wash first, then the true pigments behind it, each with a wet dark edge
SOAK='''
uniform sampler2D ln,cl,ar; uniform float tau; 
vec4 image(vec2 p){ vec2 u=p/vec2(R.x/R.y,1.)*.5+.5; vec4 a=texture(ln,u); if(a.a<.003) return vec4(0); vec3 L=a.rgb/a.a; vec4 b=texture(cl,u); vec3 C=b.rgb/max(b.a,1e-3); vec4 r=texture(ar,u); float t=r.r/max(r.a,1e-3); vec2 px=p*540.; float g=fbm(px*.11)*.6+.4*vnoise(px*.45);
 t+=(g-.5)*.035; float d1=tau-(t-.055); float d2=tau-(t+.030); float w1=smoothstep(0.,.016,d1)*(1.-smoothstep(.86,.90,t)); float w2=smoothstep(0.,.075,d2); float ink=1.-smoothstep(.30,.62,dot(L,vec3(.333)));
 vec3 wash=mix(vec3(.96,.62,.44),vec3(.89,.36,.22),smoothstep(.0,.10,d1)*.75+.25*g); wash=mix(mix(vec3(.99,.86,.60),vec3(.97,.70,.36),smoothstep(.0,.10,d1)),wash,smoothstep(.10,.42,t));          // where he holds it the first colour is gold, further away it is the red of the little one
 wash=mix(wash,mix(vec3(.97,.74,.62),vec3(.93,.60,.47),g),smoothstep(.455,.50,t)*(1.-smoothstep(.585,.615,t))*.86);      // the face does not turn red, it blushes
 float pool=exp(-pow((d1-.010)/.0085,2.)); wash*=1.-pool*.34; vec3 c=mix(L,L*wash*(.96+.12*g),w1); c=mix(c,L*.35*vec3(1.,.55,.45)+c*.35,w1*ink*.35); float e2=exp(-pow((d2-.02)/.016,2.))*step(0.,d2); c=mix(c,C*(1.-.16*e2),w2); float al=mix(a.a,max(b.a,a.a*(1.-w2)),w2); return vec4(c,al); }
'''
SPX,SPY,SPL=-512.,118.,215.          # his waist, and the length of back that bends
def bend(P,deg):
    """a bent back instead of a stiff barrel: everything above the waist follows an arc, the head goes along whole"""
    P=np.asarray(P,float); th=math.radians(deg); s=np.maximum(0.,SPY-P[...,1]); l=P[...,0]-SPX; u=np.minimum(s/SPL,1.); a=th*u; e=1e-9+th; arc=SPL/e*(1-np.cos(a)); up=SPL/e*np.sin(a); ov=np.maximum(0.,s-SPL); x=SPX+arc+ov*np.sin(a)+l*np.cos(a); y=SPY-up-ov*np.cos(a)+l*np.sin(a); k=(s>0)[...,None]; return np.where(k,np.stack([x,y],-1),P)
def hopy(u): return 4*u*(1-u)
