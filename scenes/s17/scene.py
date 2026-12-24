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
RIM_=(92.,322.)          # where he takes hold of the crown: the front of its rim (its own pixels)
def crownin(P,deg,flip=True):
    """the crown in his fist: the front of the rim lies in the hand at P (stage), leaning by deg"""
    a=math.radians(deg); k=.80*K; R=np.array([[math.cos(a),-math.sin(a)],[math.sin(a),math.cos(a)]])@np.diag([-k if flip else k,k]); d=np.array(P)-R@np.array(RIM_); return np.array([[R[0,0],R[0,1],d[0]],[R[1,0],R[1,1],d[1]],[0,0,1.]])
def crownworn(M): return M['neck']@np.array([[.80*.98,0,1138-4-1131-.80*259],[0,.80,1040-4-1036-.80*382-318],[0,0,1.]])
class Fool:
    def __init__(s,S):
        s.S=S; s.p={(v,k):Puppet(S,f'{A}{v}_{k}') for v,ks in(('back',('line',)),('turn',('line',)),('emb',('line','col','arr')),('sit',('line','col','arr'))) for k in ks}; s.crest={k:S.tex(f'{A}crest_{k}.png') for k in('line','col','arr')}; s.org=np.array(json.load(open(A+'crest.json'))['org']); s.crown=S.tex(A+'crown_line.png'); s.last=None; s.tear=None; s.tilt=0.; s.dorg=json.load(open(A+'others/dome.json'))['org']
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
                g,u=crest_grid(c,lag,0.,1. if head=='hood' else .5); o=np.array([1186-4,640-4.]); 
                if cflip: g=g.copy(); g[...,0]=2*1160-g[...,0]
                q=(g-o)@M['crest'][:2,:2].T+M['crest'][:2,2]; tx=s.crest[kind]; uv=(u-s.org)/np.array(tx.size); S.mesh(tx,q,uv=uv); continue
            if n=='dome': S.sprite_m(A+'others/dome.png',M['head']@np.array([[3.,0,-3.*s.dorg[0]],[0,3.,-3.*s.dorg[1]],[0,0,1.]]),**fx); continue          # the round top of the hood: his skull is not sawn flat when the crown is off
            if n=='crown': S.sprite_m(s.crown,crownworn(M) if not held else crownin(s.palm(M,view,'handL'),s.tilt),**fx); continue
            if kind=='arr' and n in('brows','mouth'): continue          # they take colour with the face they sit on; only the eyes wait
            q=fc[n]; f=q.get('faces',{}); img=f.get((swap or {}).get(n,face),q['img']) if f else q['img']; S.sprite_m(os.path.join(P.dir,img),M[n],**{**fx,**q.get('fx',{})})
            if n=='eyes' and s.tear is not None and view in('sit','emb') and kind=='col':          # one tear, sliding
                u=s.tear; k=min(1.,.45+u*1.6); S.sprite_m(A+'others/tear.png',M['eyes']@np.array([[k*1.5,0,505-36*k*1.5+16*u],[0,k*1.5,206+u*330],[0,0,1.]]),opacity=min(1,(1.-u)*6))
        return M
    def pt(s,M,view,n,cx,cy):
        """a point given in card pixels on part n -> stage"""
        if view in('sit','emb') and n in('foreL','handR') and cx in(900,1612): return s.palm(M,view,'handL' if n=='foreL' else n)          # what s18 asks for: the hands of the old arms
        r=s.p[view,'line'].parts; o=s.orig(view); return s.p[view,'line'].point(M,n,cx-o[n][0],cy-o[n][1])
    def palm(s,M,view,n):
        """where a hand holds: the middle of a fist, the palm of an open hand"""
        P=s.p[view,'line']; x,y=P.parts[n]['pivot']; return P.point(M,n,*((x,y) if n[:4]=='hand' else (x+(15 if n=='foreLo' else -15),y+470)))
    def reach(s,q,p,arm,T,stick=None,view='emb',flip=False,sh=None):
        """turns shoulder and elbow so that the hand lies on T (stage). arm: foreL foreR (fists), foreLo foreRo (open hands), foreRh (round the stick). The elbow hangs. stick: how the shaft in the fist leans, on the stage"""
        P=s.p[view,'line']; a='arm'+arm[4]; h={'foreL':'handL','foreR':'handR','foreRh':'handRh'}.get(arm); q[a]=(0,*sh) if sh else 0; q[arm]=0
        if h: q[h]=0
        M=s.solve(view,q,p,flip=flip); sg=-1 if flip else 1; S0=np.array(P.point(M,a,*P.parts[a]['pivot'])); E=np.array(P.point(M,arm,*P.parts[arm]['pivot'])); H=np.array(s.palm(M,view,h or arm)); u,g=E-S0,H-E; A,B=np.hypot(*u),np.hypot(*g); d=np.array(T,float)-S0; D=clamp(float(np.hypot(*d)),abs(A-B)*1.03,(A+B)*.997); th=math.atan2(d[1],d[0]); c=math.acos(clamp((A*A+D*D-B*B)/(2*A*D),-1,1)); w=max((th+c,th-c),key=math.sin); e=np.array([math.cos(w),math.sin(w)])*A; f=np.array([math.cos(th),math.sin(th)])*D-e; wr=lambda x:(math.degrees(x)+180)%360-180; wa=w-math.atan2(u[1],u[0]); wb=math.atan2(f[1],f[0])-math.atan2(g[1],g[0]); q[a]=(sg*wr(wa),*sh) if sh else sg*wr(wa); q[arm]=sg*wr(wb-wa)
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
# ================================================================ timing
CAM=[(0,(0,0,0)),]
def camera(t):
    """x, y, zoom. A long fall towards the dot, a rest at the hole, then a slow drift to the one who sits beside it."""
    if t<3.3: u=ramp(t,.30,3.3,0,1,lambda q:smooth(q)**.92); z=math.exp(lerp(math.log(Z0),math.log(2.36),u)); q=smooth((z-.55)/1.8); return 138*q,-20*q,z
    k=keys(t,[(3.3,(138.,-20.,math.log(2.36))),(4.0,(140.,-20.,math.log(2.42))),(6.0,(-292.,16.,0.),smoother),(6.875,(-292.,16.,0.)),(8.75,(-384.,-14.,math.log(1.56)),smoother),(12.625,(-376.,-12.,math.log(1.60)),lambda u:u),(15.25,(-292.,16.,math.log(1.03)),smoother),(15.9,(-292.,16.,math.log(1.045)),lambda u:u),(18.1,(-590.,22.,math.log(1.27)),smoother),(20.5,(-598.,18.,math.log(1.30)),lambda u:u),(22.7,(-526.,-15.,math.log(1.66)),smoother),(24.9,(-532.,-16.,math.log(1.74)),lambda u:u),(25.75,(-292.,16.,0.),smoother),(29,(-292.,16.,0.))]); return k[0],k[1],math.exp(k[2])
def mood(t):
    """0 = bare flat colour of the page, 1 = evening light. warmth comes with the Marotte"""
    n=ramp(t,.5,3.0); w=ramp(t,16.6,21.5); g=ramp(t,20.8,23.4); d=.55*ramp(t,6.7,8.3)+.45*ramp(t,12.0,14.7)-ramp(t,14.9,17.5)          # it gets darker for the white flower, and once more when the crown is gone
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
    elif p<21.125: u=[.18,.43,.66,.86][min(3,round((p-20.625)*8))]; X,Y,ro=hold(21.125); i=min(3,round((p-20.625)*8)); x=lerp(-868,X,u); y=lerp(0,Y-GY,u)-168*hopy(u); r=[20,22,2,-22][i]; sq=[1.12,1.05,1.0,1.03][i]; q=dict(head=[-10,-14,2,16][i]); f='delight'          # off with a spring, over in an arc, feet first into his arms
    elif p<LEAVE:
        wh='lap'; x,Y,r=hold(p); y=Y-GY; f=pick(p,[(21,'delight'),(21.625,'happy'),(23.9,'wonder'),(24.25,'laugh'),(25.25,'happy'),(25.875,'curious'),(26.5,'concentrate')]); q=dict(head=pick(p,[(21,-14),(21.25,10),(21.375,4),(26.5,-10),(26.625,12),(26.75,-10),(26.875,8),(27.,0)]))
    else:
        i=round((p-LEAVE)*8)          # he lifts it out of his lap and sets it on the line; it stands; it hops off with its end of the thread
        if i<3: x,Y,r=carry(p); y=Y-GY; sq=1.; wh='lap'
        elif i<9: x0=carry(LEAVE+LIFT-.125)[0]; k=i-3; v=[0,.30,.66,.94,1.,1.][k]; x=lerp(x0,-1010,v); y=[0,-44,-58,-24,0,0][k]; r=[3,-12,-10,-7,-4,-14][k]; sq=[.86,1.06,1.03,1.03,.86,1.02][k]
        elif i==9: x=-1010; r=-10; sq=1.02
        else: x=-1010; r=[-20,-24,-19,-22][min(3,i-10)]; q=dict(head=-6)
        f='concentrate' if i<13 else 'happy'
    return x,y+GY,r,sq,q,f,wh
LAP=(-517.,GY-8.); LEAVE=27.25; HAIL=26.125
TOUCH=21.125
def tau(t): return ramp(t,TOUCH,23.95,-.05,1.16,lambda u:u**.92)
ON=next(i/8 for i in range(8*24,8*26) if tau(i/8)>1.02)
def lapstick(p): return pick(p,HUGS)
HUGA=21.125; FREE=HAIL+.75          # between these he holds it with the two arms that are drawn for this hug (build_peak.py); the stick keeps its place in them
HUGS=[(21.125,(954,1654,-10)),(21.25,(960,1650,-10)),(21.375,(960,1650,-10)),(21.5,(962,1650,-10)),(FREE,(972,1650,-12.4))]          # upright against him, its cheek on his; it gets its old place again when he looks up
CURL=[(21.375,-5),(21.5,-10),(21.75,-13),(22.25,-15.5),(22.5,-16.5),(22.875,-13.5),(23.125,-11.),(23.375,-8.5),(23.625,-10.5),(23.875,-9.),(24.125,-8.),(24.375,-6.)]
def curl(p):
    """how far his back rounds over the little one (degrees at the neck): the squeeze, a breath, a slow rock, and then the laughter shakes it"""
    if not 21.375<=p<25.875: return 0.
    if p>=ON+.875: return [-9.,-3.5,-8.,-5.][round((p-ON)*8)%4]*(1. if p<25.375 else .5)
    return pick(p,CURL)
SPX,SPY,SPL=-512.,118.,215.          # his waist, and the length of back that bends
def bend(P,deg):
    """a bent back instead of a stiff barrel: everything above the waist follows an arc, the head goes along whole"""
    P=np.asarray(P,float); th=math.radians(deg); s=np.maximum(0.,SPY-P[...,1]); l=P[...,0]-SPX; u=np.minimum(s/SPL,1.); a=th*u; e=1e-9+th; arc=SPL/e*(1-np.cos(a)); up=SPL/e*np.sin(a); ov=np.maximum(0.,s-SPL); x=SPX+arc+ov*np.sin(a)+l*np.cos(a); y=SPY-up-ov*np.cos(a)+l*np.sin(a); k=(s>0)[...,None]; return np.where(k,np.stack([x,y],-1),P)
def hold(p):
    """the little one in his arms: it goes where his chest goes"""
    cx,cy,ro=lapstick(p); o=fool(p,p); M=_F.solve('emb',o['pose'],p); P=_F.pt(M,'emb','torso',cx,cy); return P[0],P[1],ro+math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0]))
def grip(q,p,arm,d):
    """a fist round the stick, d card pixels up from its foot"""
    cx,cy,ro=lapstick(p); a=math.radians(ro); M=_F.solve('emb',q,p); _F.reach(q,p,arm,_F.pt(M,'emb','torso',cx+d*math.sin(a),cy-d*math.cos(a)),ro+math.degrees(math.atan2(M['torso'][1,0],M['torso'][0,0])))
def at(q,p,fr,xy): return _F.pt(_F.solve('emb',q,p),'emb',fr,*xy)
WRAP=[(21.25,(500,30)),(21.375,(540,-10)),(21.5,(556,-30)),(22.25,(570,-40)),(22.875,(556,-32)),(25.75,(540,-20))]          # where the open hand lies: how far up the stick, how far past it
STROKE=[(21.375,0),(22.375,-5),(22.5,-10),(22.625,-13),(22.75,-6),(22.875,0),(23.125,-5),(23.25,-11),(23.375,-13),(23.5,-6),(23.625,0)]
LIFT=.375; LETGO=.625          # from LEAVE: the stick stands; the open hand closes again, on the thread
GRIP=270.; CARRYRO=(-15,-15,-7)
def carry(p):
    """the far arm holds the stick by its lower third and swings it from his lap to the ground beside him: the stick goes where the fist goes"""
    i=round((p-LEAVE)*8); o=fool(p,p); M=_F.solve('emb',o['pose'],p); P=_F.palm(M,'emb','handL'); ro=CARRYRO[i]; a=math.radians(ro); d=(GRIP*K,GRIP*K,0)[i] or (GY-P[1])/math.cos(a); return P[0]-d*math.sin(a),P[1]+d*math.cos(a),ro
def turned(o,q,p):
    """the arms of the turned view: both hands on his knees; or the near one takes the crown by its rim, holds it before him, throws it, and stays open. Targets in card pixels of the drawing that looks to the left"""
    fl=o['flip']; R=lambda arm,T,st=None:_F.reach(q,p,arm,T,st,'turn',fl); at_=lambda fr,xy:_F.pt(_F.solve('turn',q,p,flip=fl),'turn',fr,*xy); R('foreRo',at_('seat',(716,1772))); far=('armR','foreRo')
    if not(CR<=p<THROW+.875 and fl): R('foreLo',at_('seat',pick(p,[(0,(846,1716)),(LAND,(818,1728)),(CR,(846,1716))]))); o['arms']=far+('armL','foreLo'); return
    o['zo']=dict(armL=15.,foreL=16.6,foreLo=16.6,crown=16.65,handL=16.7)
    if p<CR+.25: R('foreLo',at_('torso',[(700,1230),(800,850)][round((p-CR)*8)])); o['arms']=far+('armL','foreLo')
    elif p<THROW:
        i=round((p-CR)*8)-2; W=_F.solve('turn',q,p,flip=fl); _F.tilt=[0,-7,10,14,12,13,12,12,-16,-30][i] if i<10 else -30
        T=tuple((crownworn(W)@np.array([*RIM_,1.]))[:2]) if i==0 else at_('torso',[0,(926,590),(672,806),(640,986),(632,1010),(636,1004),(632,1010),(632,1010),(716,1040),(784,1070)][min(i,9)]); R('foreL',T,8); o['arms']=far+('armL','foreL','handL')
    else: R('foreLo',at_('torso',pick(p,[(THROW,(420,960)),(THROW+.125,(452,990)),(THROW+.375,(480,1050)),(THROW+.625,(560,1240)),(THROW+.75,(700,1500))]))); o['arms']=far+('armL','foreLo')
def fool(p,t):
    """everything about the Fool at pose time p"""
    o=dict(view='back',head='hood',c=0.,lag=0.,cflip=False,crown=p<8.,worn=False,held=False,zo={},up=False,arms=None,flip=False,swap=dict(eyes='gold',brows='up',mouth='flat'),pose=dict(BACK0)); q=o['pose']; br=1.6*math.sin(p*1.5)   # breath
    q['torso']=q['torso']+.35*math.sin(p*1.5); q['neck']=(1.0*math.sin(p*1.5-.6),0,14+br); dr=wind(p)
    q['tasBL']=22+5*dr; q['tasS2']=(-70-5*dr,0,0,TS,TS); q['earBL']=-25+2*dr
    def turn(side,face=None): o['head']='front'; q['neck']=((-5,0,8,1,1) if side<0 else (5,0,8,-1,1)); o['cflip']=False
    if p<BACK:
        if 6.125<=p<6.875: turn(-1); q['torso']=-2                     # to the left: nobody
        elif 6.875<=p<7.625: q['neck']=(0,0,18)
        elif 7.625<=p<8.: turn(1); q['torso']=2; o['swap'].update(brows='up',mouth='o' if p>=7.75 else 'flat')          # something moves in the hole
        elif p>=8.:                                                     # he turns to it. The daisy comes down; he looks; he understands; he takes off the crown
            o['view']='turn'; o['flip']=True; o['head']='front'; o['worn']=o['crown']=p<CR+.375; o['held']=CR+.375<=p<THROW
            q=o['pose']=dict(torso=pick(p,[(8.,-3),(8.125,-5),(8.5,-2),(8.75,2),(LAND,7),(9.5,8),(CR,2),(CR+.25,-1),(CR+.375,-4),(CR+.5,0),(CR+.625,3),(CR+1.,4),(THROW-.25,-9),(THROW-.125,-13),(THROW,15),(THROW+.125,12),(THROW+.375,7),(THROW+.625,4),(THROW+1.,2)]),
                neck=pick(p,[(8.,(6,2,0)),(8.125,(11,4,-6)),(8.375,(8,2,-2)),(8.625,(2,0,4)),(8.875,(-6,-4,12)),(LAND,(-15,-8,24)),(LAND+.125,(-19,-10,30)),(9.5,(-22,-11,33)),(CR-.125,(-20,-10,30)),(CR,(-12,-6,18)),(CR+.125,(-4,-2,12)),(CR+.375,(0,0,6)),(CR+.625,(-8,-5,10)),(THROW-.25,(3,2,6)),(THROW,(-8,-8,10)),(THROW+.25,(-11,-10,8)),(THROW+.75,(-9,-6,12)),(THROW+1.,(-15,-8,26))]),
                earL=-10+2*dr,earR=14)
            turned(o,q,p)
            dn=LAND-.125<=p<CR; o['swap']=dict(eyes='down' if dn or CR+.625<=p<THROW-.25 else 'gold',brows=pick(p,[(8.,'up'),(9.375,'sad'),(CR+.125,'calm'),(CR+.625,'sad'),(THROW-.25,'calm'),(THROW+.25,'sad')]),mouth=pick(p,[(8.,'o'),(8.625,'flat'),(LAND,'o'),(9.375,'frown'),(CR,'flat'),(CR+.625,'frown'),(THROW-.25,'flat'),(THROW,'o'),(THROW+.375,'flat'),(THROW+.875,'frown')])); o['c']=.0
    elif p<16.5:
        s=ramp(p,BACK,BACK+.375); up=ramp(p,14.9,15.6); s2=ramp(p,BACK+.25,14.4)*(1-up); sg=pick(p,[(0,0.),(13.5,.5),(13.625,1.),(13.875,.6),(14.,-.5),(14.25,-.3),(14.5,0.)])          # one sigh, and the shoulders go down with it
        q['neck']=(q['neck'][0]+3+5*s2,0,q['neck'][2]+5*s+17*s2-9*sg); q['torso']+=1.2*s+2.2*s2; q['armL']=(3*s2-2.2*sg,3*s2,11*s2-7*sg); q['armR']=(-3*s2+2.2*sg,-3*s2,11*s2-7*sg); o['c']=-.10*s2; q['earBL']-=9*s2; q['tasBL']+=6*s2; q['tasS2']=(-16-4*dr,-6,2,TS,TS)          # the tassel of this shoe lies towards us: the flower beside it is clear of his clothes
    if 15.0<=p:      # the cock hears it first
        o['c'],o['lag']=pick(p,[(15.0,(.0,0)),(15.125,(-.06,.05)),(15.25,(.30,.35)),(15.375,(.78,.40)),(15.5,(1.14,.05)),(15.625,(1.04,-.16)),(15.75,(.97,.03)),(15.875,(1.,0))])
        if 16.0<=p: o['cflip']=True
        if 16.0<=p<16.125: o['c']=.86
        if 16.125<=p<16.25: o['c'],o['lag']=1.10,-.15
    if 16.5<=p<16.625:          # a dip, then the look over the shoulder, and the shoulders follow the head
        o['cflip']=False; o['c']=.8
        q['neck']=(4,3,30); q['torso']=3; q['armL']=(-4,0,6); q['armR']=(4,0,6)
    elif 16.625<=p<LEAVE:
        q=dict({k:v for k,v in SIT0.items() if k[:3] not in('arm','for')}); o['view']='emb'; o['pose']=q; o['head']='front'; o['crown']=False; o['cflip']=False; br=math.sin(p*1.5)
        L=pick(p,[(16.,'open'),(21.125,'hug')]); Rr=pick(p,[(16.,'open'),(21.25,'hug'),(HAIL,'open'),(HAIL+.75,'card')]); o['arms']=('armL',)+(('foreL','handL') if L=='hug' else ('foreLo',))+('armR',)+dict(open=('foreRo','flank'),hug=('foreRo','flank'),card=('foreR','handR','flank'))[Rr]
        q['torso']=pick(p,[(16.625,7),(16.75,4),(16.875,-2),(17.,-4),(17.125,-5),(17.875,-6),(18.,-3),(18.125,2),(18.375,8),(18.5,6),(18.625,-7),(18.75,-10),(19.0,-9),(19.125,7),(19.25,4),(19.5,0),(20.0,-3),(20.25,1),(20.375,4),(20.5,5),(20.625,-2),(20.75,-4),(21.125,8),(21.25,12),(21.375,-7),(21.5,-5),(25.875,-1),(26.,2),(26.25,-1),(26.625,-3)])+.5*br
        if p<17.: q['seat']=pick(p,[(16.625,(0,0,3,.74,.985)),(16.75,(0,0,0,.90,1.)),(16.875,(0,0,0,1.,1.))])          # he comes round: narrow first, then broad
        q['neck']=pick(p,[(16.625,(9,5,14)),(16.75,(4,2,6)),(16.875,(-3,-3,4)),(17.,(-6,-5,6)),(17.125,(-7,-6,8)),(18.,(-8,-6,6)),(18.125,(2,4,0)),(18.5,(-4,0,4)),(18.625,(-12,-10,12)),(18.875,(-15,-12,14)),(19.125,(6,8,-4)),(19.25,(0,2,2)),(19.5,(-6,-4,4)),(20.,(-12,-8,10)),(20.25,(-4,-2,4)),(20.5,(3,2,-2)),(20.75,(-6,-6,2)),(21.125,(7,6,-4)),(21.25,(4,2,2)),(21.375,(-15,-26,26)),(21.5,(-14,-30,30)),(22.25,(-17,-36,34)),(22.5,(-18,-38,36)),(22.875,(-14,-30,30)),(23.25,(-10,-28,28)),(23.5,(-13,-32,31)),(25.875,(2,2,8)),(26.,(-3,8,2,-1,1)),(26.125,(3,14,-2,-1,1)),(26.25,(0,12,2,-1,1)),(HAIL+.5,(-3,14,2,-1,1)),(HAIL+.625,(-4,0,12)),(26.875,(-13,-8,13))]); o['cflip']=26.<=p<HAIL+.625
        if p>=26.75 and p<27.25: o['jog']=1
        o['c']=pick(p,[(16.625,.72),(16.75,1.2),(16.875,1.12),(17.,1.0),(18.125,1.25),(18.5,.8),(18.75,.95),(19.125,1.25),(19.375,1.05),(20.,.95),(20.25,.9),(20.5,1.12),(21.125,1.25),(21.25,.8),(21.5,.95),(22.,.9),(25.875,1.2),(26.05,1.)]); o['lag']=pick(p,[(16.625,.4),(16.75,-.25),(16.875,.1),(17.,0),(18.125,-.2),(18.375,0),(21.125,.3),(21.25,-.3),(21.5,0)])
        e='gold'; b=pick(p,[(16.,'up'),(18.125,'wild'),(18.625,'sad'),(19.125,'wild'),(19.5,'up'),(20.,'sad'),(20.375,'up'),(21.5,'sad')]); m=pick(p,[(16.,'flat'),(18.125,'o'),(18.625,'wobble'),(19.125,'o'),(19.5,'flat'),(20.,'wobble'),(20.5,'smile'),(21.125,'o'),(21.375,'wobble')])
        if 21.375<=p<ON:                                 # held: eyes shut on it, a small squeeze, a breath
            e='closed' if p>=21.5 else 'gold'; m=pick(p,[(21.,'wobble'),(21.875,'flat'),(22.75,'wobble')]); q['torso']+=pick(p,[(21,0),(22.25,-1.5),(22.5,-2.),(22.875,0)])
        if p>=ON:
            i=round((p-ON)*8); e='closed' if i<2 else 'wide' if i<4 else 'left' if i<7 else 'happy'; m='wobble' if i<5 else 'smile' if i<7 else 'laugh'; b='sad'; o['tear']=True
            if 2<=i<7: q['neck']=(-6,-3,8); q['torso']+=2.5
            if i>=7 and p<25.875: s=[1,0,-1,0][i%4]; q['torso']+=2.6*s+(3 if i<9 else 0); q['neck']=(-9+[5,-1,-5,0][i%4],-6,10+[-7,2,3,-3][i%4]); o['c']+=.09*s; q['seat']=(0,0,[-4,0,0,-3][i%4])          # the whole of him laughs, and the little one is shaken with him
        if p>=25.875: e=pick(p,[(25.875,'wide'),(26.375,'fwd'),(26.75,'down')]); b=pick(p,[(25.875,'up'),(26.875,'calm')]); m=pick(p,[(25.875,'o'),(26.375,'smile'),(26.75,'flat')])
        o['swap']=dict(eyes=e,brows=b,mouth=m)
        # the arms last, when chest and seat are known. On his knees the hands stay where they are while he leans; everything else goes with the chest (card pixels)
        if HUGA<=p<FREE:          # the hug: two whole arms, drawn round the stick; they go with the chest. Its thumb strokes the little one
            near_=21.25<=p<HAIL; o['arms']=('hugL','hugF','flank')+(('hugR','hugT') if near_ else ('armR','foreRo')); q['hugT']=pick(p,STROKE)
        if L=='hug': grip(q,p,'foreL',pick(p,[(21.,128),(HAIL+.75,200),(HAIL+.875,GRIP)]))
        elif p<18.625 or 19.125<=p<20.25: _F.reach(q,p,'foreLo',at(q,p,'seat',(612,1846)))
        else: _F.reach(q,p,'foreLo',at(q,p,'torso',pick(p,[(18.625,(310,1290)),(18.75,(236,1392)),(18.875,(258,1366)),(19.,(232,1398)),(20.25,(236,1300)),(20.375,(262,1010)),(20.5,(256,850)),(20.625,(248,836)),(20.75,(262,960)),(20.875,(330,1150)),(21.,(470,1330))])))
        if Rr=='hug': cx,cy,ro=lapstick(p); a=math.radians(ro); d,e=pick(p,WRAP); _F.reach(q,p,'foreRo',at(q,p,'torso',(cx+d*math.sin(a)+e*math.cos(a),cy-d*math.cos(a)+e*math.sin(a))),sh=(-20,-16))          # the whole arm goes round it, the open hand behind its neck
        elif Rr=='card': q['armR']=pick(p,[(HAIL+.75,-16),(HAIL+.875,2),(LEAVE-.125,7)]); q['foreR']=pick(p,[(HAIL+.75,92),(HAIL+.875,112),(LEAVE-.125,86)])
        elif p<20.25: _F.reach(q,p,'foreRo',at(q,p,'seat',(1676,1838)))
        else: _F.reach(q,p,'foreRo',at(q,p,'torso',pick(p,[(20.25,(2030,1290)),(20.375,(2016,1010)),(20.5,(2010,850)),(20.625,(2016,836)),(20.75,(1990,960)),(20.875,(1880,1060)),(21.,(1690,1090)),(21.125,(1190,1250)),(HAIL,(2020,1210)),(HAIL+.125,(1950,870)),(HAIL+.25,(1980,960)),(HAIL+.375,(1955,872)),(HAIL+.5,(1980,950)),(HAIL+.625,(1990,1160))])))
    if p>=LEAVE:
        q=dict(SIT0); o['view']='sit'; o['pose']=q; o['head']='front'; o['crown']=False; o['cflip']=False
        OPEN=dict(armL=(30,46,0),foreL=22,armR=-34,foreR=-14,torso=2,neck=(-2,0,6)); HOLD=dict(armL=(-13,0,0),foreL=-44,armR=16,foreR=66,torso=-4,neck=(-13,-8,14))
        if p<LEAVE+LETGO: o['view']='emb'; o['arms']=('armL',)+(('foreL','handL') if p<LEAVE+LIFT else ('foreLo',))+('armR','foreR','handR','flank')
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
                for k,v in dict(armL=pick(p,[(LEAVE+.5,53),(LEAVE+.75,56),(28.375,66),(28.5,61),(28.625,63)]),foreL=pick(p,[(LEAVE+.5,52),(LEAVE+.75,56),(28.375,50),(28.5,58),(28.625,55)]),armR=10,foreR=pick(p,[(LEAVE,68),(LEAVE+.125,58)]),torso=pick(p,[(LEAVE,-2),(LEAVE+.125,-6),(LEAVE+.25,-7),(LEAVE+LIFT,-4),(LEAVE+.5,-2),(28.0,0),(28.375,-5),(28.5,-3)])).items(): q[k]=v
                i=round((p-LEAVE)*8)
                if i<3: _F.reach(q,p,'foreL',at(q,p,'seat',((800,1452),(610,1392),(520,1552))[i]),CARRYRO[i])
                elif p<LEAVE+LETGO: _F.reach(q,p,'foreLo',at(q,p,'seat',((506,1536),(352,1400))[i-3]))          # and opens his hand
        o['swap']=dict(eyes=e,brows=b,mouth=m)
    return o
def wind(t): return .6*math.sin(t*1.25)+.4*noise1(t*1.9,4)
DAISY=7.25; LAND=9.125; CR=10.; THROW=11.375; BACK=12.75          # the daisy rises, it lands, his hand goes to the crown, he throws it in, he turns his back again
def crownpos(p):
    """he throws it; it catches on the edge, thinks about it, and is gone"""
    i=round((p-THROW)*8); T=[(-258,-52,34,1),(-214,-92,84,1),(-178,-84,136,1),(-152,-52,184,1),(-134,-30,206,1),(-144,-46,182,1),(-127,-25,224,1),(-92,-4,250,.90),(-50,18,312,.68),(-18,34,384,.44),(0,42,450,.24)]
    return T[i] if 0<=i<len(T) else None
# ================================================================ the others, at the edge
HB=dict(cat=383.,dog=365.,cock=346.,rabbit=449.)          # head heights in the bust pictures; the head's lower edge is at (420,560) of 840 x 1080
DPATH=[(6,74,.34),(2,34,.46),(-4,-14,.60),(-14,-66,.74),(-34,-118,.88),(-64,-160,1.),(-100,-182,1.),(-134,-176,1.),(-156,-146,1.),(-154,-104,1.),(-168,-62,1.),(-200,-26,1.),(-226,16,1.),(-222,66,1.),(-204,112,1.),(-206,162,1.),(-206,194,1.)]          # where the flower's head is, pose by pose; light as a feather
LEAF=[(20,92,.34),(32,66,.44),(24,36,.55),(6,12,.66),(-14,-4,.78),(-22,-16,.90),(-10,-22,1.),(8,-20,1.),(16,-8,1.),(6,8,1.),(-14,20,1.),(-36,32,1.),(-46,52,1.),(-44,80,1.),(-84,110,1.),(-126,142,1.),(-150,178,1.),(-168,214,1.),(-161,226,1.)]; LEAF0=7.75          # the flake: slower than the flower it stays on the black, turns over twice, slips over the lower lip, where the page is dark, and lies down beside it
TURN=[(0,20),(1,48),(2,70),(3,96),(1,130),(0,160),(0,185),(1,214),(2,236),(3,250),(1,276),(0,300),(0,322),(1,350),(2,372),(0,398),(1,420),(0,404),(0,411)]          # which side of it we see, and how it lies
GLINT={8.5:.8,8.625:.35,9.125:.55,9.25:1.,9.375:.4,9.875:.5,10.:1.,10.125:.45}
def daisy(S,p):
    """the poet's daisy (scene 8) comes up out of the hole and lies down at his knee, and a flake of gold leaf after it. It stays there: s18 sews it into the seam"""
    if p<DAISY: return
    O=A+'others/'; n=len(DPATH)-1; i=min(n,round((p-DAISY)*8)); x,y,k=DPATH[i]; r=[-30,-22,-10,4,18,26,20,2,-18,-30,-14,10,24,8,-20,-50,-80][i]; r=[-80,-68,-76][min(2,round((p-LAND)*8)-1)] if p>LAND else r; w=1.+.13*(ramp(p,BACK-.5,14.)-ramp(p,16.5,18.)) if p>=LAND else 1.08          # white from its first pose; whitest in the dark hold
    S.sprite(O+'daisy.png',x,y,h=164*(.45+.55*k),rot=r,anchor=(.366,.157),tint=(1.22*w,1.19*w,1.14*w),shadow=.55*(k>=1.),shadow_off=(4,6) if p>=LAND else (12,18),shadow_blur=6 if p>=LAND else 11,edge=.6 if p>=LAND else .25*(k>=1.))
    j=round((p-LEAF0)*8)
    if j<0: return
    n=len(LEAF)-1; x,y,k=LEAF[min(j,n)]; f,r=TURN[min(j,n)]; on=j>=14; S.sprite(f'{O}leaf_{f}.png',x,y,scale=LEAFW*k*(.86 if j>=n-1 else 1.)/200,rot=r,tint=(1.0,.97,.92) if on else (1.12,1.05,.95),shadow=.6*on,shadow_off=(2,3) if j>=n-1 else (8,12),shadow_blur=3 if j>=n-1 else 8)
    g=GLINT.get(p,0)
    if g: S.points([(x-3,y-4)],[LEAFW*(1.5+3.1*g)],(1.5,1.13,.46,.8*g),rot=.18,img=O+'star.png',blend='add')
LEAFW=36.
def others(S,t,p):
    """they hang on at the edge and look in at the two in the light"""
    daisy(S,p)
    if t<25.7: return
    O=A+'others/'; up=lambda t0,n=3:back_out(clamp((p-t0+.125)/(n/8.)),1.2) if p>=t0 else 0.
    tr=lambda sd,a=1.:rnds(-1.3,1.3,sd,p,'tr')*a                             # small tremble
    def limb(n,t0,x,y,dx,dy,**kw):
        k=up(t0,2)
        if k>0: S.sprite(O+n+'.png',x-dx*(1-k),y-dy*(1-k)+tr(len(n),.4),**kw)
    def limbs(**fx):
        limb('wing2',26.25,96,22,-120,20,h=104,rot=-16+pick(p,[(0,0),(26.5,-9),(26.625,5),(26.75,0)])+tr(5),anchor=(.94,.42),flip=True,tint=(.98,.90,.86),**fx)
        limb('claw',26.75,34,112,80,40,h=112,rot=-58+pick(p,[(0,0),(27.,-9),(27.125,0)]),anchor=(.22,.05),tint=(1.,.96,.90),**fx)
        limb('paw',25.75,-50,86,-110,30,h=110,rot=-4+pick(p,[(0,0),(26.,12),(26.125,-3),(26.25,0)])+tr(4,.6),anchor=(.12,.72),flip=True,tint=(1.,.97,.93),**fx)
    def head(n,t0,x,y,h,faces,rot=0,flip=False,rise=80,tint=1.,sd=1):
        k=up(t0,3); f=pick(p,faces)
        if k>0: S.sprite(f'{O}bust_{n}_{f}.png',x+tr(sd,.5),y+rise*(1-k),scale=h/HB[n],anchor=(.5,560/1080),rot=rot+tr(sd+9,.5),flip=flip,tint=(tint,tint*.96,tint*.93))
    with S.group(keep=True) as mk: hole_layer(S,S.W,0)
    with S.group(keep=True) as mo: hole_layer(S,S.W,-1)
    with S.group(keep=True) as g:
        limbs(); hole_layer(S,S.W,3)
        head('cat',26.0,-66+pick(p,[(0,0),(26.5,-9),(26.625,-5),(26.75,0),(27.25,-6),(27.375,0)]),-4+pick(p,[(0,0),(27.25,-7),(27.375,0)]),108,[(0,'shock'),(26.625,'calm'),(27.375,'blink'),(27.5,'calm'),(28.375,'shock')],rot=6,flip=True,tint=.74,sd=2)
        head('dog',26.375,40,-40,134,[(0,'shock'),(26.75,'calm'),(27.75,'blink'),(27.875,'calm'),(28.375,'shock')],rot=8,flip=True,tint=.78,sd=3)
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
        i=min(4,int(round((p-26.625)*8))); tip=F.palm(M,'emb','handR')
        if i<3: dx,dy=[(-40,62),(-74,22),(70,26)][i]; e=(a[0]+dx,a[1]+dy); thread(S,[a,(a[0]+dx*.40,a[1]+dy*.18+4),(a[0]+dx*.78,a[1]+dy*.55+2),e],width=w); return
        if i==3: thread(S,[a,(lerp(a[0],tip[0],.35),lerp(a[1],tip[1],.35)-14),(lerp(a[0],tip[0],.72),lerp(a[1],tip[1],.72)-8),tip,(tip[0]+14,tip[1]+18),(tip[0]+18,tip[1]+38)],width=w); return
        thread(S,[a]+[(lerp(a[0],tip[0],v),lerp(a[1],tip[1],v)+16*math.sin(math.pi*v)) for v in(.33,.66)]+[tip,(tip[0]+7,tip[1]+26),(tip[0]+1,tip[1]+52)],width=w); return
    v_='emb' if p<LEAVE+LETGO else 'sit'; h2=F.palm(M,v_,'handR')
    if p<LEAVE+LIFT:                                                              # drawn out across him by the one hand, before the other picks it up
        sg=(46,40,30)[min(2,round((p-LEAVE)*8))]; thread(S,[a]+[(lerp(a[0],h2[0],v),lerp(a[1],h2[1],v)+sg*math.sin(math.pi*v)) for v in(.2,.4,.6,.8)]+[h2,(h2[0]+22,h2[1]+10),(h2[0]+34,h2[1]+32),(h2[0]+38,h2[1]+56)],width=w,shadow=.42); return
    h1=F.palm(M,v_,'handL' if v_=='sit' else 'foreLo'); u=ramp(p,LEAVE,28.375); tight=p>=28.375; vib=0. if not tight else 15*math.exp(-(t-28.375)*7)*math.cos((t-28.375)*62); sag=((1-u)*120+18*(not tight))*min(1.,abs(a[0]-h1[0])/170)
    pts=[a]+[(lerp(a[0],h1[0],v),lerp(a[1],h1[1],v)+(sag if not tight else vib)*math.sin(math.pi*v)) for v in(.17,.33,.5,.67,.83)]+[h1]
    wv=wind(t); q=[(lerp(h1[0],h2[0],v),lerp(h1[1],h2[1],v)+(1-u)*34*math.sin(math.pi*v)) for v in(.33,.66)]+[h2]; tl=[(h2[0]+L*u*.98,h2[1]-10*u*L/90+(9+4*wv)*math.sin(L*.045-t*5.5)*L/110) for L in(24,48,72,96,120,146)]
    thread(S,pts+q+tl,width=w,shadow=.42)
def fists(S,t,p,o,kw,tint=(1.,1.,1.)):
    """the thread runs THROUGH his closed hands: the fists once more, over it"""
    F=S.F; n=[h for h,t0 in(('handR',27.),('handL',LEAVE+LETGO)) if p>=t0]
    if not n: return
    M=F.M
    with S.group(keep=True) as g: F.draw(o['view'],'col',o['pose'],t,hide=[k for k in F.p[o['view'],'col'].parts if k not in n],**{**kw,'arms':None})
    F.M=M; S.layer(g,tint=tint)
# ================================================================ drawing
def setup(S):
    S.W=World(S); S.full=S.W.plate; S.gap=S.tex('assets/plates/s17/vellum_gap.png'); S.F=globals()['_F']=Fool(S); S.M=Puppet(S,A+'marotte')
def draw(S,t):
    p=step(t); cx,cy,zm=camera(t); S.camera(cx,cy,0,zm); S.post.update(paper=.55*ramp(t,1.6,3.),vig=.35,bloom=.35*ramp(t,.1,1.))
    a=(p-ON-.75)/1.5; S.F.tear=a if 0<=a<1 else None
    if t<3.7: S.W.page(t,None,veins=ramp(t,.2,1.5,.30,.42),**mood(t))
    else:
        o=fool(p,t); m=marotte(p); view=o['view']; kw=dict(head=o['head'],c=o['c'],lag=o['lag'],cflip=o['cflip'],crown=o['crown'],up=o['up'],swap=o['swap'],zo=o['zo'],held=o['held'],arms=o['arms'],flip=o['flip'],worn=o['worn']); kn=near(t); fx=dict(shadow=.26,shadow_off=(4+3*kn,6+2*kn),shadow_blur=9-5*kn,rim=.25-.15*kn); tt=tau(t) if view in('sit','emb') else -1.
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
        cu=curl(p)
        if cu:
            hw,hh=960/zm,540/zm; g0=np.stack(np.meshgrid(np.linspace(cx-hw,cx+hw,97),np.linspace(cy-hh,cy+hh,73)),-1); uv=np.stack(np.meshgrid(np.linspace(0,1,97),np.linspace(1,0,73)),-1)
            with S.group(keep=True) as V: S.mesh(U['tex'],bend(g0,cu),uv=uv)
            U=V
        W=S.W; full=ramp(t,24.95,25.7); pk=dict(soft=17.-7.*kn,soff=(13.+3.*kn,9.+5.*kn),**mood(t)); W.plate=S.gap if full<1 else S.full; W.page(t,U,**pk)
        if 0<full<1:
            W.plate=S.full
            with S.group(opacity=full): W.page(t,U,**pk)
        W.plate=S.full; others(S,t,p); mt=ramp(t,TOUCH,24.); tint=tuple(lerp(a,b,mt)*(1-.05*(1-mood(t)['night']))*(1-.10*(ramp(t,12.7,14.4)-ramp(t,15.2,17.5))) for a,b in zip((1.05,.945,.895),(1.04,.985,.945))); S.layer(U,tint=tint)
        silk(S,t,p,o,m); fists(S,t,p,o,kw,tint)
    S.W.fibres(t,wind=.75+.25*wind(t),op=ramp(zm,.55,1.1) if t>3.7 else ramp(zm,.28,.85)); S.W.dust(t,ramp(t,2.8,4.2))
