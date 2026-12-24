"""s17 THE BLANK PAGE. 29 s. Almost nothing moves. See NOTES.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math
from kit import *
import numpy as np
from world import World,GY,Z0,hole_layer
from poses import *
from kit.page import thread
DUR=29.0
A='assets/cut/s17/'; K=.36; KM=.31; FX=-470.          # card pixel -> units, for the Fool and for the Marotte; where the Fool sits
# ================================================================ the seated Fool
def crownhold(oo,deg=-16):
    """the crown in the closed hand of the turned view: its rim lies in the fist"""
    a=math.radians(deg); R=.80*np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]]); d=np.array([752-oo[0],1046-oo[1]])-R@np.array([330.,330.]); return np.array([[R[0,0],R[0,1],d[0]],[R[1,0],R[1,1],d[1]],[0,0,1.]])
class Fool:
    def __init__(s,S):
        s.S=S; s.p={(v,k):Puppet(S,f'{A}{v}_{k}') for v,ks in(('back',('line',)),('turn',('line',)),('emb',('line','col','arr')),('sit',('line','col','arr'))) for k in ks}; s.crest={k:S.tex(f'{A}crest_{k}.png') for k in('line','col','arr')}; s.org=np.array(json.load(open(A+'crest.json'))['org']); s.crown=S.tex(A+'crown_line.png'); s.last=None; s.tear=None
    def solve(s,view,pose,t,x=FX,y=GY,seed=3,flip=False): return s.p[view,'line'].solve(x,y,1250*K,pose,seed=seed,t=t,jitter=.55,**(dict(flip=True) if flip else {}))
    def draw(s,view,kind,pose,t,head='hood',c=0.,lag=0.,cflip=False,crown=False,up=False,face=None,swap=None,zr='all',x=FX,y=GY,seed=3,fx=None,hide=(),zo={},held=False,arms=None,flip=False):
        P=s.p[view,kind]; S=s.S; s.M=M=s.solve(view,pose,t,x,y,seed,flip); fx=fx or {}; fc=P.parts
        hid=set(hide)|set(NOSL)|(ARMS-set(arms) if arms else set())
        if view=='back': hid|=set(FRONTHEAD+(() if up else ('cape',)) if head=='hood' else BACKHEAD)|set(NOBR)|{'tasS3'}|{'armR' if up else 'armUp'}
        cz=17 if view=='back' and head=='hood' else 11.9
        items=sorted([(zo.get(n,fc[n].get('z',0)) if n!='crest' else cz,n) for n in fc if n not in hid]+([(8.9 if view=='turn' else 17.6 if held else 16.5,'crown')] if crown or held else []))
        for z,n in items:
            if zr!='all' and ((9.15<=z<=9.7)!=(zr=='arms')): continue
            if n=='crest':
                g,u=crest_grid(c,lag,0.,1. if head=='hood' else .5); o=np.array([1186-4,640-4.]); 
                if cflip: g=g.copy(); g[...,0]=2*1160-g[...,0]
                q=(g-o)@M['crest'][:2,:2].T+M['crest'][:2,2]; tx=s.crest[kind]; uv=(u-s.org)/np.array(tx.size); S.mesh(tx,q,uv=uv); continue
            if n=='crown' and view=='turn': oo=s.orig(view)['armH']; S.sprite_m(s.crown,M['armH']@crownhold(oo),**fx); continue
            if n=='crown' and held: oo=s.orig(view)['armUp']; S.sprite_m(s.crown,M['armUp']@np.array([[.80,0,927-oo[0]],[0,.80,424-oo[1]],[0,0,1.]]),**fx); continue
            if n=='crown':
                m=M['neck']@np.array([[.80*.98,0,1138-4-1131-.80*259+0*0],[0,.80,1040-4-1036+ -.80*382-318],[0,0,1.]]); S.sprite_m(s.crown,m,**fx); continue
            if kind=='arr' and n in('brows','mouth'): continue          # they take colour with the face they sit on; only the eyes wait
            q=fc[n]; f=q.get('faces',{}); img=f.get((swap or {}).get(n,face),q['img']) if f else q['img']; S.sprite_m(os.path.join(P.dir,img),M[n],**{**fx,**q.get('fx',{})})
            if n=='eyes' and s.tear is not None and view in('sit','emb') and kind=='col':          # one tear, sliding
                u=s.tear; k=min(1.,.45+u*1.6); S.sprite_m(A+'others/tear.png',M['eyes']@np.array([[k*1.5,0,505-36*k*1.5+16*u],[0,k*1.5,206+u*330],[0,0,1.]]),opacity=min(1,(1.-u)*6))
        return M
    def pt(s,M,view,n,cx,cy):
        """a point given in card pixels on part n -> stage"""
        r=s.p[view,'line'].parts; o=s.orig(view); return s.p[view,'line'].point(M,n,cx-o[n][0],cy-o[n][1])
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
 t+=(g-.5)*.035; float d1=tau-(t-.085); float d2=tau-(t+.030); float w1=smoothstep(0.,.016,d1)*(1.-smoothstep(.86,.90,t)); float w2=smoothstep(0.,.075,d2); float ink=1.-smoothstep(.30,.62,dot(L,vec3(.333)));
 vec3 wash=mix(vec3(.93,.50,.38),vec3(.80,.20,.13),smoothstep(.0,.10,d1)*.75+.25*g); wash=mix(wash,mix(vec3(.97,.74,.62),vec3(.93,.60,.47),g),smoothstep(.455,.50,t)*(1.-smoothstep(.585,.615,t))*.86);      // the face does not turn red, it blushes
 float pool=exp(-pow((d1-.010)/.0085,2.)); wash*=1.-pool*.34; vec3 c=mix(L,L*wash*(.96+.12*g),w1); c=mix(c,L*.35*vec3(1.,.55,.45)+c*.35,w1*ink*.5); float e2=exp(-pow((d2-.02)/.016,2.))*step(0.,d2); c=mix(c,C*(1.-.16*e2),w2); float al=mix(a.a,max(b.a,a.a*(1.-w2)),w2); return vec4(c,al); }
'''
# ================================================================ timing
CAM=[(0,(0,0,0)),]
def camera(t):
    """x, y, zoom. A long fall towards the dot, a rest at the hole, then a slow drift to the one who sits beside it."""
    if t<3.3: u=ramp(t,.30,3.3,0,1,lambda q:smooth(q)**.92); z=math.exp(lerp(math.log(Z0),math.log(2.36),u)); q=smooth((z-.55)/1.8); return 138*q,-20*q,z
    k=keys(t,[(3.3,(138.,-20.,math.log(2.36))),(4.0,(140.,-20.,math.log(2.42))),(6.0,(-292.,16.,0.),smoother),(15.9,(-292.,16.,math.log(1.045)),lambda u:u),(18.1,(-590.,22.,math.log(1.27)),smoother),(20.5,(-598.,18.,math.log(1.30)),lambda u:u),(22.7,(-474.,-52.,math.log(1.78)),smoother),(24.5,(-478.,-56.,math.log(1.86)),lambda u:u),(25.75,(-292.,16.,0.),smoother),(29,(-292.,16.,0.))]); return k[0],k[1],math.exp(k[2])
def mood(t):
    """0 = bare flat colour of the page, 1 = evening light. warmth comes with the Marotte"""
    n=ramp(t,.5,3.0); w=ramp(t,16.6,21.5); g=ramp(t,20.8,23.4); d=ramp(t,10.2,14.6)-ramp(t,14.9,17.5)
    return dict(night=n,dark=(.40-.13*d+.06*w,.283-.097*d+.037*w,.165-.055*d+.0*w),warm=(1.21-.33*d+.05*w,1.0-.285*d+.0*w,.85-.28*d+.0*w),pool=(-360+30*d-20*w,-60,930-130*d+60*w,600-80*d+20*w),glow=(-480,20,430,.55*g*(1-.62*near(t))))
def near(t):
    """1 in the close shot: thinner, sharper shadows and less glow there"""
    return smooth((camera(t)[2]-1.02)/.62)
def hopy(u): return 4*u*(1-u)
def marotte(p):
    """x,y,rot,squash,pose,face,where"""
    if p<16.625: return None
    x=y=r=0.; sq=1.; q={}; f='worry'; wh='ground'
    def hop(t0,x0,x1,h,n=4):
        i=round((p-t0)*8)
        if i<=0: return x0,0,-9,.86
        if i<=n: u=i/(n+.0); v=(i-.35)/n; return lerp(x0,x1,v),-h*hopy(v),lerp(-7,9,v),1.07
        return x1,0,6,.84 if i==n+1 else .97
    ln=keys(p,[(0,0)])
    if p<17.25: x,y,r,sq=hop(16.625,-1300,-1180,78); f='concentrate'
    elif p<17.99: x,y,r,sq=hop(17.25,-1180,-1076,96); f='concentrate'
    elif p<19.375:                                                      # over it goes
        i=min(10,round((p-18.0)*8)); x=-1076+[0,4,10,16,18,18,18,18,16,8,0][i]; r=[14,34,66,97,88,93,92,92,74,34,-12][i]; y=[0,0,0,0,-7,0,0,0,-6,-20,0][i]; f='shock' if i<4 else 'asleep' if i<7 else 'worry' if i==7 else 'concentrate'; q=dict(head=[0,-6,-14,10,-4,2,0,-14,-20,-10,8][i])          # down, out cold, one eye, and up again
    elif p<20.125: x,y,r,sq=hop(19.375,-1076,-868,84); f='curious'
    elif p<20.625: x=-868; f='wonder' if p>20.2 else 'worry'; q=dict(head=-8 if p>20.12 else 0); sq=.80 if p>=20.5 else 1.; r=-10 if p>=20.5 else 0
    elif p<21.125: u=[.18,.43,.66,.86][min(3,round((p-20.625)*8))]; X,Y,ro=hold(21.125); x=lerp(-868,X,u); y=lerp(0,Y-GY,u)-105*hopy(u); r=lerp(-6,ro,u); sq=1.07; f='delight'
    elif p<LEAVE:
        wh='lap'; x,Y,r=hold(p); y=Y-GY; f=pick(p,[(21,'delight'),(21.625,'happy'),(23.9,'wonder'),(24.25,'laugh'),(25.25,'happy'),(25.875,'curious'),(26.25,'worry'),(26.625,'concentrate')]); q=dict(head=pick(p,[(21,-14),(21.25,10),(21.375,4),(26.625,-8),(26.75,10),(26.875,-8),(27.,8),(27.125,0)]))
    else:
        i=round((p-LEAVE)*8)
        if i<=4: v=[.0,.22,.52,.80,1.][i]; X,Y,ro=hold(LEAVE-.125); x=lerp(X,-905,v); y=lerp(Y-GY,0,v)-90*hopy(v); r=lerp(ro,-10,v); sq=1.06; wh='ground' if i>0 else 'lap'
        elif i<=9: v=(i-5)/4; x=lerp(-905,-1010,min(1,max(0,(i-5.4)/3))) if i>5 else -905; y=-54*hopy(clamp((i-5)/4)); r=-10; sq=.86 if i==5 else 1.02
        else: x=-1010; r=[-20,-24,-19,-22][min(3,i-10)]; q=dict(head=-6)
        f='concentrate' if i<13 else 'happy'
    return x,y+GY,r,sq,q,f,wh
LAP=(-517.,GY-8.); LEAVE=27.25
TOUCH=21.125
def hold(p):
    """the little one in his arms: it goes where his chest goes"""
    cx,cy,ro=pick(p,[(21.125,(908,1672,-9)),(21.25,(950,1662,-11)),(21.375,(976,1650,-15)),(21.5,(972,1650,-12)),(26.625,(972,1650,-14)),(26.75,(966,1650,-20)),(26.875,(972,1650,-12)),(27.,(966,1650,-20)),(27.125,(970,1650,-15))]); o=fool(p,p); M=_F.solve('emb',o['pose'],p); P=_F.pt(M,'emb','torso',cx,cy); return P[0],P[1],ro+.8*math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0]))
def tau(t): return ramp(t,TOUCH,23.95,-.05,1.16,lambda u:u**.92)
def fool(p,t):
    """everything about the Fool at pose time p"""
    o=dict(view='back',head='hood',c=0.,lag=0.,cflip=False,crown=p<8.25,held=False,zo={},up=False,arms=None,flip=False,swap=dict(eyes='gold',brows='up',mouth='flat'),pose=dict(BACK0)); q=o['pose']; br=1.6*math.sin(p*1.5)   # breath
    q['torso']=q['torso']+.35*math.sin(p*1.5); q['neck']=(1.0*math.sin(p*1.5-.6),0,14+br); dr=wind(p)
    q['tasBL']=22+5*dr; q['tasS2']=(-70-5*dr,0,0,TS,TS); q['earBL']=-25+2*dr
    def turn(side,face=None): o['head']='front'; q['neck']=((-5,0,8,1,1) if side<0 else (5,0,8,-1,1)); o['cflip']=False
    if p<10.375:
        if 6.125<=p<6.875: turn(-1); q['torso']=-2
        elif 6.875<=p<7.125: q['neck']=(0,0,18)
        elif 7.125<=p<7.75: turn(1); q['torso']=2
        elif 7.75<=p<8.0: q['neck']=(0,0,20)
        if 7.875<=p<8.625: o['up']=True; q['armUp']=pick(p,[(7.875,22),(8.0,6),(8.125,-1),(8.25,0),(8.5,9),(8.625,33),(8.75,50),(8.875,47),(9.0,55),(9.125,50),(9.5,38),(9.625,22)])
        o['held']=8.25<=p<9.0
        s2=0.
        if 8.625<=p<10.375:          # he has turned to the hole: looks at the crown in his hand, draws back, lets it go
            o['view']='turn'; o['flip']=True; o['head']='front'; o['arms']=('armF','armH') if p<9. else ('armF','armG') if p<9.875 else ('armF','armN'); o['c']=.0
            q=o['pose']=dict(torso=pick(p,[(8.625,2),(8.875,8),(9.0,-9),(9.25,-7),(9.625,-4),(10.0,0)]),neck=pick(p,[(8.625,(-9,-6,12)),(8.875,(2,4,10)),(9.0,(-8,-8,6)),(9.5,(-11,-10,8)),(9.875,(-7,-4,14)),(10.125,(-16,-8,30))]),armH=pick(p,[(8.625,-6),(8.75,-4),(8.875,26)]),armG=pick(p,[(9.0,-12),(9.125,-18),(9.375,-14),(9.625,-24),(9.75,-40)]),earL=-10+2*dr,earR=14)
            o['swap']=dict(eyes='gold',brows='sad',mouth=pick(p,[(8.625,'frown'),(9.0,'o'),(9.5,'flat'),(9.875,'frown')]))
        if o['up'] and p<8.625: o['zo']=dict(cape=18.5)          # the cape again, over the raised shoulder
    elif p<16.5:
        s=ramp(p,10.375,11.0); up=ramp(p,14.9,15.6); s2=ramp(p,11.2,14.4)*(1-up); sg=pick(p,[(0,0.),(12.25,.5),(12.375,1.),(12.625,.6),(12.75,-.5),(13.,-.3),(13.25,0.)])          # one sigh, and the shoulders go down with it
        q['neck']=(q['neck'][0]+3+5*s2,0,q['neck'][2]+5*s+17*s2-9*sg); q['torso']+=1.2*s+2.2*s2; q['armL']=(3*s2-2.2*sg,3*s2,11*s2-7*sg); q['armR']=(-3*s2+2.2*sg,-3*s2,11*s2-7*sg); o['c']=-.10*s2; q['earBL']-=9*s2; q['tasBL']+=6*s2
    if 15.0<=p:      # the cock hears it first
        o['c'],o['lag']=pick(p,[(15.0,(.0,0)),(15.125,(-.06,.05)),(15.25,(.30,.35)),(15.375,(.78,.40)),(15.5,(1.14,.05)),(15.625,(1.04,-.16)),(15.75,(.97,.03)),(15.875,(1.,0))])
        if 16.0<=p: o['cflip']=True
        if 16.0<=p<16.125: o['c']=.86
        if 16.125<=p<16.25: o['c'],o['lag']=1.10,-.15
    if 16.5<=p<16.75:          # a dip, then the look over the shoulder, and the shoulders follow the head
        o['cflip']=False; o['c']=.8
        if p<16.625: q['neck']=(4,3,30); q['torso']=3; q['armL']=(-4,0,6); q['armR']=(4,0,6)
        else: turn(-1); q['neck']=(-7,-6,6,1,1); q['torso']=-3; o['c']=1.2; o['swap']['brows']='up'
    elif 16.75<=p<17.0: o['view']='turn'; o['head']='front'; o['cflip']=False; o['arms']=('armF','armN'); o['c']=pick(p,[(16.75,1.15),(16.875,.9)]); o['swap']=dict(eyes='gold',brows='up',mouth='flat'); o['pose']=dict(torso=pick(p,[(16.75,4),(16.875,-3)]),neck=pick(p,[(16.75,(2,2,2)),(16.875,(-7,-6,8))]),armN=pick(p,[(16.75,-8),(16.875,2)]),armF=pick(p,[(16.75,8),(16.875,0)]),earL=-10,earR=14)
    elif 17.0<=p<LEAVE:
        q=dict({k:v for k,v in SIT0.items() if k[:3] not in('arm','for')}); o['view']='emb'; o['pose']=q; o['head']='front'; o['crown']=False; o['cflip']=False; br=math.sin(p*1.5)
        L=pick(p,[(17.,'rest'),(18.625,'open'),(19.125,'rest'),(20.25,'open'),(21.125,'hug')]); Rr=pick(p,[(17.,'rest'),(20.25,'open'),(21.25,'hug')]); o['arms']=(('aL_hugU','aL_hug') if L=='hug' else ('aL_'+L,))+('aR_'+Rr,)
        q['torso']=pick(p,[(17.,3),(17.125,-5),(17.875,-6),(18.,-3),(18.125,2),(18.375,8),(18.5,6),(18.625,-7),(18.75,-10),(19.0,-9),(19.125,7),(19.25,4),(19.5,0),(20.0,-3),(20.25,1),(20.375,4),(20.5,5),(20.625,-2),(20.75,-4),(21.125,8),(21.25,12),(21.375,-7),(21.5,-5),(25.875,-1),(26.,2),(26.25,-1),(26.625,-3)])+.5*br
        q['neck']=pick(p,[(17.,(2,2,6)),(17.125,(-7,-6,8)),(18.,(-8,-6,6)),(18.125,(2,4,0)),(18.5,(-4,0,4)),(18.625,(-12,-10,12)),(18.875,(-15,-12,14)),(19.125,(6,8,-4)),(19.25,(0,2,2)),(19.5,(-6,-4,4)),(20.,(-12,-8,10)),(20.25,(-4,-2,4)),(20.5,(3,2,-2)),(20.75,(-6,-6,2)),(21.125,(7,6,-4)),(21.25,(4,2,2)),(21.375,(-15,-10,17)),(21.5,(-12,-8,14)),(25.875,(-2,0,4)),(26.,(8,6,2)),(26.5,(4,3,5)),(26.75,(-13,-8,13))])
        q['aL_rest']=pick(p,[(17.,-4),(17.125,3),(18.125,10),(18.375,16),(18.5,9),(19.125,14),(19.25,6),(19.5,2),(20.,0)]); q['aR_rest']=pick(p,[(17.,4),(17.125,0),(18.125,-10),(18.375,-16),(18.5,-9),(18.625,2),(19.125,-14),(19.25,-6),(19.5,-1)])
        q['aL_open']=pick(p,[(18.625,-34),(18.75,-44),(18.875,-40),(19.0,-45),(20.25,-46),(20.375,-14),(20.5,8),(20.625,2),(20.75,-3),(21.,-6)]); q['aR_open']=pick(p,[(20.25,46),(20.375,14),(20.5,-8),(20.625,-2),(20.75,1),(21.125,12)])
        q['aR_hug']=pick(p,[(21.25,-20),(21.375,4),(21.5,0),(26.875,0),(27.,-6),(27.125,-26)]); q['aL_hugU']=pick(p,[(21.125,2),(21.25,-3),(21.375,2),(21.5,0)])
        if p>=26.75 and p<27.25: o['jog']=1
        o['c']=pick(p,[(17.,1.05),(18.125,1.25),(18.5,.8),(18.75,.95),(19.125,1.25),(19.375,1.05),(20.,.95),(20.25,.9),(20.5,1.12),(21.125,1.25),(21.25,.8),(21.5,.95),(22.,.9),(25.875,1.2),(26.05,1.)]); o['lag']=pick(p,[(17.,0),(18.125,-.2),(18.375,0),(21.125,.3),(21.25,-.3),(21.5,0)])
        e='gold'; b=pick(p,[(17.,'up'),(18.125,'wild'),(18.625,'sad'),(19.125,'wild'),(19.5,'up'),(20.,'sad'),(20.375,'up'),(21.5,'sad')]); m=pick(p,[(17.,'flat'),(18.125,'o'),(18.625,'wobble'),(19.125,'o'),(19.5,'flat'),(20.,'wobble'),(20.5,'smile'),(21.125,'o'),(21.375,'wobble')])
        if 21.375<=p<ON:                                 # held: eyes shut on it, a small squeeze, a breath
            e='closed' if p>=21.5 else 'gold'; m=pick(p,[(21.,'wobble'),(21.875,'flat'),(22.75,'wobble')]); q['torso']+=pick(p,[(21,0),(22.25,-1.5),(22.5,-2.),(22.875,0)]); q['aR_hug']+=pick(p,[(21,0),(22.25,2),(22.875,0)])
        if p>=ON:
            i=round((p-ON)*8); e='closed' if i<2 else 'wide' if i<4 else 'left' if i<7 else 'happy'; m='wobble' if i<5 else 'smile' if i<7 else 'laugh'; b='sad'; o['tear']=True
            if 2<=i<7: q['neck']=(-6,-3,8); q['torso']+=2.5
            if i>=7 and p<25.875: s=[1,0,-1,0][i%4]; q['torso']+=2.6*s+(3 if i<9 else 0); q['neck']=(-9+[5,-1,-5,0][i%4],-6,10+[-7,2,3,-3][i%4]); q['aR_hug']+=[-7,2,-7,2][i%4]; q['aL_hugU']=1.6*s; o['c']+=.09*s; q['seat']=(0,0,[-4,0,0,-3][i%4])          # the whole of him laughs, and pats it on the back
        if p>=25.875: e=pick(p,[(25.875,'wide'),(26.05,'right'),(26.75,'down')]); b=pick(p,[(25.875,'up'),(26.75,'calm')]); m=pick(p,[(25.875,'o'),(26.75,'flat')])
        o['swap']=dict(eyes=e,brows=b,mouth=m)
    if p>=LEAVE:
        q=dict(SIT0); o['view']='sit'; o['pose']=q; o['head']='front'; o['crown']=False; o['cflip']=False
        OPEN=dict(armL=(30,46,0),foreL=22,armR=-34,foreR=-14,torso=2,neck=(-2,0,6)); HOLD=dict(armL=(-13,0,0),foreL=-44,armR=16,foreR=66,torso=-4,neck=(-13,-8,14))
        if p<21.25 or p>=LEAVE+.125: o['zo']=dict(armL=6.5)
        a=pick(p,[(20.25,.55),(20.375,.9),(20.5,1.),(21.125,.8),(21.25,.35),(21.375,-.06),(21.5,.0)])
        for k in OPEN: q[k]=tuple(lerp(h,w,a) for h,w in zip(HOLD[k],OPEN[k])) if isinstance(OPEN[k],tuple) else lerp(HOLD[k],OPEN[k],a)
        if 21.125<=p<21.375: q['torso']+=5; q['neck']=(q['neck'][0]+6,6,q['neck'][2]-4)        # the bump
        ct=[(20.25,.9),(20.5,1.12),(21.125,1.25),(21.25,.8),(21.5,.95),(22.,.9)]; o['c']=pick(p,ct); o['lag']=pick(p,[(20.25,0),(21.125,.3),(21.25,-.3),(21.5,0)])
        tt=tau(p); on=tt>1.02
        e='gold'; b='up'; m='o' if p<21.375 else 'flat' if p<22.4 else 'wobble'
        if p>=22.4: b='sad'
        if on:
            i=round((p-ON)*8); e='closed' if i<2 else 'wide' if i<4 else 'left' if i<7 else 'happy'; m='wobble' if i<5 else 'smile' if i<7 else 'laugh'; b='sad'
            if i>=7 and p<25.875: s=[0,1,0,-1][i%4]; q['torso']+=1.5*s; q['neck']=(q['neck'][0]+[2.2,-.6,2.6,-.4][i%4],q['neck'][1],q['neck'][2]+[0,-5,1,-4][i%4]); q['armL']=(q['armL'][0]+1.2*s,*q['armL'][1:]); o['c']+=.05*s
        o['tear']=on
        if p>=25.9:
            e=pick(p,[(25.9,'wide'),(26.05,'right'),(27.0,'down'),(27.6,'left')]); b=pick(p,[(25.9,'up'),(27.,'calm'),(27.6,'up')]); m=pick(p,[(25.9,'smile'),(26.1,'o'),(26.7,'flat'),(27.9,'smile')]); o['c']=pick(p,[(25.9,1.2),(26.05,1.0)]); o['cflip']=False
            q['neck']=pick(p,[(25.9,(-4,0,6)),(26.05,(6,4,4)),(27.0,(-12,-6,12)),(27.6,(-6,-2,6)),(28.4,(-3,0,5))])
            if p>=LEAVE:
                for k,v in dict(armL=pick(p,[(LEAVE,(8,20,0)),(LEAVE+.125,(32,60,0)),(LEAVE+.25,(46,70,0)),(LEAVE+.5,(56,70,0)),(28.375,(66,58,0)),(28.5,(61,64,0)),(28.625,(63,62,0))]),foreL=pick(p,[(LEAVE,-10),(LEAVE+.125,20),(LEAVE+.25,46),(LEAVE+.5,56),(28.375,50),(28.5,58),(28.625,55)]),armR=10,foreR=58,torso=pick(p,[(LEAVE,-2),(28.0,0),(28.375,-5),(28.5,-3)])).items(): q[k]=v
        o['swap']=dict(eyes=e,brows=b,mouth=m)
    return o
ON=next(i/8 for i in range(8*24,8*26) if tau(i/8)>1.02)
def wind(t): return .6*math.sin(t*1.25)+.4*noise1(t*1.9,4)
def crownpos(p):
    """the wind takes it out of the hand; it catches on the edge, thinks about it, and is gone"""
    i=round((p-9.0)*8); T=[(-258,-52,34,1),(-214,-92,84,1),(-178,-84,136,1),(-152,-52,184,1),(-134,-30,206,1),(-139,-37,198,1),(-129,-28,211,1),(-92,-4,250,.90),(-50,18,312,.68),(-18,34,384,.44),(0,42,450,.24)]
    return T[i] if 0<=i<len(T) else None
# ================================================================ the others, at the edge
def others(S,t,p):
    """they hang on at the edge and look in at the two in the light"""
    if t<25.7: return
    O=A+'others/'; up=lambda t0,n=3:back_out(clamp((p-t0+.125)/(n/8.)),1.2) if p>=t0 else 0.
    tr=lambda sd,a=1.:rnds(-1.3,1.3,sd,p,'tr')*a                             # small tremble
    def limb(n,t0,x,y,dx,dy,**kw):
        k=up(t0,2)
        if k>0: S.sprite(O+n+'.png',x-dx*(1-k),y-dy*(1-k)+tr(len(n),.4),**kw)
    def limbs(**fx):
        limb('wing',26.25,88,-22,150,70,h=206,rot=-64+pick(p,[(0,0),(26.5,7),(26.625,-3),(26.75,0)])+tr(5),anchor=(.42,.05),tint=(.95,.90,.88),**fx)
        limb('claw',26.75,34,112,80,40,h=112,rot=-58+pick(p,[(0,0),(27.,-9),(27.125,0)]),anchor=(.22,.05),tint=(1.,.96,.90),**fx)
        limb('paw',25.75,-50,86,-110,30,h=110,rot=-4+pick(p,[(0,0),(26.,12),(26.125,-3),(26.25,0)])+tr(4,.6),anchor=(.12,.72),flip=True,tint=(1.,.97,.93),**fx)
    def head(n,t0,x,y,h,faces,rot=0,flip=False,rise=80,tint=1.,sd=1):
        k=up(t0,3); f=pick(p,faces)
        if k>0: S.sprite(O+n+'_'+f+'.png',x+tr(sd,.5),y+rise*(1-k),h=h,rot=rot+tr(sd+9,.5),flip=flip,tint=(tint,tint*.96,tint*.93))
    with S.group(keep=True) as mk: hole_layer(S,S.W,0)
    with S.group(keep=True) as mo: hole_layer(S,S.W,-1)
    with S.group(keep=True) as g:
        limbs(); hole_layer(S,S.W,3)
        head('cat',26.0,-66+pick(p,[(0,0),(26.5,-9),(26.625,-5),(26.75,0),(27.25,-6),(27.375,0)]),-28+pick(p,[(0,0),(27.25,-7),(27.375,0)]),112,[(0,'shock'),(26.625,'calm'),(27.375,'blink'),(27.5,'calm'),(28.375,'shock')],rot=6,flip=True,tint=.74,sd=2)
        head('angel',26.375,82,-66,172,[(0,'shock'),(26.75,'left'),(27.75,'blink'),(27.875,'left'),(28.375,'shock')],rot=9,tint=.80,sd=3)
        head('cock',27.0,70+pick(p,[(0,0),(27.375,7),(27.5,0)]),92,100,[(0,'shock'),(27.625,'calm'),(28.0,'blink'),(28.125,'calm'),(28.375,'shock')],rot=-4,flip=True,tint=.76,sd=4)
        hole_layer(S,S.W,1.92)
        head('rabbit',27.125,-14,118,214,[(0,'shock'),(27.5,'front'),(27.75,'blink'),(27.875,'front'),(28.375,'shock'),(28.75,'front')],rot=-5,rise=130,tint=.90,sd=5)
    S.layer(g,mask=mk['tex'])
    with S.group(keep=True) as h: limbs(shadow=.45,shadow_off=(6,9),shadow_blur=9)
    S.layer(h,mask=mo['tex'])
# ================================================================ the red silk
def silk(S,t,p,o,m):
    if p<26.625 or m is None: return
    F=S.F; a=S.M.point(S.mM,'coil',122,150); M=F.M; w=9.
    if p<LEAVE:                                                             # it shakes the loose end free and holds it out; the hand on its back takes it
        i=min(4,int(round((p-26.625)*8))); tip=F.pt(M,'emb','aR_hug',838,1128)
        if i<3: dx,dy=[(-40,62),(-74,22),(-50,58)][i]; e=(a[0]+dx,a[1]+dy); thread(S,[a,(a[0]+dx*.40,a[1]+dy*.18+4),(a[0]+dx*.78,a[1]+dy*.55+2),e],width=w); return
        if i==3: thread(S,[a,(a[0]-26,a[1]+20),(tip[0]-16,tip[1]+16),tip,(tip[0]+4,tip[1]+24),(tip[0]-3,tip[1]+46)],width=w); return
        thread(S,[a]+[(lerp(a[0],tip[0],v),lerp(a[1],tip[1],v)+16*math.sin(math.pi*v)) for v in(.33,.66)]+[tip,(tip[0]+7,tip[1]+26),(tip[0]+1,tip[1]+52)],width=w); return
    h1=F.pt(M,'sit','foreL',900,1885); h2=F.pt(M,'sit','handR',1612,1560)
    if p<27.5:                                                              # drawn out across him by the one hand, before the other picks it up
        sg=46 if p<27.375 else 34; thread(S,[a]+[(lerp(a[0],h2[0],v),lerp(a[1],h2[1],v)+sg*math.sin(math.pi*v)) for v in(.2,.4,.6,.8)]+[h2,(h2[0]+22,h2[1]+10),(h2[0]+34,h2[1]+32),(h2[0]+38,h2[1]+56)],width=w,shadow=.42); return
    u=ramp(p,LEAVE,28.375); tight=p>=28.375; vib=0. if not tight else 15*math.exp(-(t-28.375)*7)*math.cos((t-28.375)*62); sag=(1-u)*120+18*(not tight)
    pts=[a]+[(lerp(a[0],h1[0],v),lerp(a[1],h1[1],v)+(sag if not tight else vib)*math.sin(math.pi*v)) for v in(.17,.33,.5,.67,.83)]+[h1]
    wv=wind(t); q=[(lerp(h1[0],h2[0],v),lerp(h1[1],h2[1],v)+(1-u)*34*math.sin(math.pi*v)) for v in(.33,.66)]+[h2]; tl=[(h2[0]+L*u*.98,h2[1]-10*u*L/90+(9+4*wv)*math.sin(L*.045-t*5.5)*L/110) for L in(24,48,72,96,120,146)]
    thread(S,pts+q+tl,width=w,shadow=.42)
# ================================================================ drawing
def setup(S):
    S.W=World(S); S.F=globals()['_F']=Fool(S); S.M=Puppet(S,A+'marotte')
def draw(S,t):
    p=step(t); cx,cy,zm=camera(t); S.camera(cx,cy,0,zm); S.post.update(paper=.55*ramp(t,.3,2.5),vig=.35,bloom=.35*ramp(t,.1,1.))
    a=(p-ON-.75)/1.5; S.F.tear=a if 0<=a<1 else None
    if t<3.7: S.W.page(t,None,tex=ramp(t,.15,1.4),**mood(t))
    else:
        o=fool(p,t); m=marotte(p); view=o['view']; kw=dict(head=o['head'],c=o['c'],lag=o['lag'],cflip=o['cflip'],crown=o['crown'],up=o['up'],swap=o['swap'],zo=o['zo'],held=o['held'],arms=o['arms'],flip=o['flip']); kn=near(t); fx=dict(shadow=.26,shadow_off=(4+3*kn,6+2*kn),shadow_blur=9-5*kn,rim=.25-.15*kn); tt=tau(t) if view in('sit','emb') else -1.
        lap=m is not None and m[6]=='lap'; ranges=['body','arms'] if lap else ['all']; L=[]
        for zr in ranges:
            if tt<=-.02:
                with S.group(keep=True) as g: S.F.draw(view,'line',o['pose'],t,zr=zr,fx=fx,**kw)
            elif tt>=1.14:
                with S.group(keep=True) as g: S.F.draw(view,'col',o['pose'],t,zr=zr,fx=fx,**kw)
            else:
                with S.group(keep=True) as a: S.F.draw(view,'line',o['pose'],t,zr=zr,fx=fx,**kw)
                with S.group(keep=True) as b: S.F.draw(view,'col',o['pose'],t,zr=zr,fx=fx,**kw)
                with S.group(keep=True) as c: S.F.draw(view,'arr',o['pose'],t,zr=zr,**kw)
                with S.group(keep=True) as g: S.shader(SOAK,dict(ln=a['tex'],cl=b['tex'],ar=c['tex'],tau=tt))
            L.append(g)
        def mar():
            if m is None: return
            x,y,r,sq,q,f,wh=m; S.mM=S.M.draw(x,y,1156*KM,t=t,pose=add(q,dangle(t,.8,1.6)),face=f,flip=True,hide=('thread',) if p>=26.625 else (),rot=r,squash=sq,seed=11,jitter=.6,shadow=.28,shadow_off=(4+3*kn,6+2*kn),shadow_blur=9-5*kn,rim=.3-.18*kn)
        with S.group(keep=True) as U:
            if not lap: [S.layer(g) for g in L]; mar()
            else: S.layer(L[0]); mar(); S.layer(L[1])
            cp=crownpos(p)
            if cp: S.sprite(S.F.crown,cp[0],cp[1],w=519*.80*K*cp[3],rot=cp[2],shadow=.25*(cp[3]>.95),tint=(cp[3]**1.6,)*3)
        S.W.page(t,U,soft=17.-7.*kn,soff=(13.+3.*kn,9.+5.*kn),**mood(t)); others(S,t,p); mt=ramp(t,TOUCH,24.); S.layer(U,tint=tuple(lerp(a,b,mt)*(1-.05*(1-mood(t)['night'])) for a,b in zip((1.05,.945,.895),(1.04,.985,.945))))
        silk(S,t,p,o,m)
    S.W.fibres(t,wind=.75+.25*wind(t),op=ramp(zm,.55,1.1) if t>3.7 else ramp(zm,.28,.85)); S.W.dust(t,ramp(t,2.8,4.2))
