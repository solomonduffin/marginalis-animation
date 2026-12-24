"""s17 THE BLANK PAGE. 29 s. Almost nothing moves. See NOTES.md"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math
from kit import *
import numpy as np
from world import World,GY,Z0,hole_layer
from poses import *
from kit.page import thread
from kit.outsider import outsider
DUR=29.0
A='assets/cut/s17/'; K=.36; KM=.31; FX=-470.          # card pixel -> units, for the Fool and for the Marotte; where the Fool sits
# ================================================================ the seated Fool
class Fool:
    def __init__(s,S):
        s.S=S; s.p={(v,k):Puppet(S,f'{A}{v}_{k}') for v in('back','sit') for k in('line','col','arr')}; s.crest={k:S.tex(f'{A}crest_{k}.png') for k in('line','col','arr')}; s.org=np.array(json.load(open(A+'crest.json'))['org']); s.crown=S.tex(A+'crown_line.png'); s.last=None
    def solve(s,view,pose,t,x=FX,y=GY,seed=3): return s.p[view,'line'].solve(x,y,1250*K,pose,seed=seed,t=t,jitter=.55)
    def draw(s,view,kind,pose,t,head='hood',c=0.,lag=0.,cflip=False,crown=False,up=False,face=None,swap=None,zr='all',x=FX,y=GY,seed=3,fx=None,hide=()):
        P=s.p[view,kind]; S=s.S; s.M=M=s.solve(view,pose,t,x,y,seed); fx=fx or {}; fc=P.parts
        hid=set(hide)|set(NOSL)
        if view=='back': hid|=set(FRONTHEAD if head=='hood' else BACKHEAD)|set(NOBR)|{'armR' if up else 'armUp'}
        cz=17 if view=='back' and head=='hood' else 11.9
        items=sorted([(fc[n].get('z',0) if n!='crest' else cz,n) for n in fc if n not in hid]+([(16.5,'crown')] if crown else []))
        for z,n in items:
            if zr!='all' and ((7.9<=z<=10.)!=(zr=='arms')): continue
            if n=='crest':
                g,u=crest_grid(c,lag); o=np.array([1186-4,640-4.]); 
                if cflip: g=g.copy(); g[...,0]=2*1160-g[...,0]
                q=(g-o)@M['crest'][:2,:2].T+M['crest'][:2,2]; tx=s.crest[kind]; uv=(u-s.org)/np.array(tx.size); S.mesh(tx,q,uv=uv); continue
            if n=='crown':
                m=M['neck']@np.array([[.80*.98,0,1138-4-1131-.80*259+0*0],[0,.80,1040-4-1036+ -.80*382-318],[0,0,1.]]); S.sprite_m(s.crown,m,**fx); continue
            q=fc[n]; f=q.get('faces',{}); img=f.get((swap or {}).get(n,face),q['img']) if f else q['img']; S.sprite_m(os.path.join(P.dir,img),M[n],**{**fx,**q.get('fx',{})})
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
 t+=(g-.5)*.035; float d1=tau-(t-.085); float d2=tau-(t+.030); float w1=smoothstep(0.,.016,d1); float w2=smoothstep(0.,.075,d2); float ink=1.-smoothstep(.30,.62,dot(L,vec3(.333)));
 vec3 wash=mix(vec3(.93,.50,.38),vec3(.80,.20,.13),smoothstep(.0,.10,d1)*.75+.25*g); float pool=exp(-pow((d1-.010)/.0085,2.)); wash*=1.-pool*.34; vec3 c=mix(L,L*wash*(.96+.12*g),w1); c=mix(c,L*.35*vec3(1.,.55,.45)+c*.35,w1*ink*.5); float e2=exp(-pow((d2-.02)/.016,2.))*step(0.,d2); c=mix(c,C*(1.-.16*e2),w2); float al=mix(a.a,max(b.a,a.a*(1.-w2)),w2); return vec4(c,al); }
'''
# ================================================================ timing
CAM=[(0,(0,0,0)),]
def camera(t):
    """x, y, zoom. A long fall towards the dot, a rest at the hole, then a slow drift to the one who sits beside it."""
    if t<3.3: u=ramp(t,.30,3.3,0,1,lambda q:smooth(q)**.92); return 0.,0.,math.exp(lerp(math.log(Z0),math.log(1.92),u))
    k=keys(t,[(3.3,(0.,0.,math.log(1.92))),(4.3,(0.,0.,math.log(1.98))),(6.2,(-292.,16.,0.),smoother),(15.0,(-292.,16.,math.log(1.045)),lambda u:u),(20.6,(-300.,14.,math.log(1.05)),smooth),(22.9,(-478.,-22.,math.log(2.12)),smoother),(24.7,(-480.,-24.,math.log(2.2)),lambda u:u),(26.3,(-292.,16.,0.),smoother),(29,(-292.,16.,0.))]); return k[0],k[1],math.exp(k[2])
def mood(t):
    """0 = bare flat colour of the page, 1 = evening light. warmth comes with the Marotte"""
    n=ramp(t,.5,3.0); w=ramp(t,16.6,21.5); g=ramp(t,20.8,23.4); d=ramp(t,10.2,14.6)-ramp(t,14.9,17.5)
    return dict(night=n,dark=(.46-.07*d+.05*w,.335-.045*d+.015*w,.225-.02*d-.01*w),warm=(1.06-.10*d+.03*w,.995-.09*d+.01*w,.89-.06*d-.03*w),pool=(-330+40*d-30*w,-70,1010-150*d+30*w,650-90*d),glow=(-470,40,430,.75*g))
def hopy(u): return 4*u*(1-u)
def marotte(p):
    """x,y,rot,squash,pose,face,where"""
    if p<16.75: return None
    x=y=r=0.; sq=1.; q={}; f='worry'; wh='ground'
    def hop(t0,x0,x1,h,n=4):
        i=round((p-t0)*8)
        if i<=0: return x0,0,-9,.86
        if i<=n: u=i/(n+.0); v=(i-.35)/n; return lerp(x0,x1,v),-h*hopy(v),lerp(-7,9,v),1.07
        return x1,0,6,.84 if i==n+1 else .97
    ln=keys(p,[(0,0)])
    if p<17.375: x,y,r,sq=hop(16.75,-1345,-1190,74); f='concentrate'
    elif p<17.99: x,y,r,sq=hop(17.375,-1190,-1035,92); f='concentrate'
    elif p<19.25:                                                       # over it goes
        i=round((p-18.0)*8); R=[14,34,66,97,88,94,92,92,92,92,86,96,70,30,-14,5]; x=-1035+[0,4,10,16,18,18,18,18,18,18,18,20,14,6,0,0][min(i,15)]; r=R[min(i,15)]; y=[0,0,0,0,-7,0,0,0,0,0,-3,0,-10,-16,-4,0][min(i,15)]; f='shock' if i<4 else 'asleep' if i<6 else 'worry' if i<10 else 'concentrate'; q=dict(head=[0,-6,-14,10,-4,2,0,0,-10,-12,-22,14,-18,-10,8,0][min(i,15)])
    elif p<20.0: x,y,r,sq=hop(19.25,-1035,-862,80); f='curious'
    elif p<20.625: x=-862; f='wonder' if p>20.2 else 'worry'; q=dict(head=-8 if p>20.12 else 0); sq=.80 if p>=20.5 else 1.; r=-10 if p>=20.5 else 0
    elif p<21.125: u=[.18,.45,.72,.93][min(3,round((p-20.625)*8))]; x=lerp(-862,LAP[0],u); y=lerp(0,LAP[1]-GY,u)-190*hopy(u); r=lerp(-6,-12,u); sq=1.08; f='delight'; wh='ground' if u<.8 else 'lap'
    elif p<LEAVE: wh='lap'; x,y=LAP[0],LAP[1]-GY; r=[-6,-19,-14,-15][min(3,round((p-21.125)*8))]; f=pick(p,[(21,'delight'),(21.6,'happy'),(24.2,'laugh'),(25.0,'happy'),(25.9,'curious'),(26.25,'worry')])
    else:
        i=round((p-LEAVE)*8)
        if i<=4: v=[.0,.22,.52,.80,1.][i]; x=lerp(LAP[0],-905,v); y=lerp(LAP[1]-GY,0,v)-120*hopy(v); r=lerp(-14,-10,v); sq=1.06; wh='ground' if i>0 else 'lap'
        elif i<=9: v=(i-5)/4; x=lerp(-905,-1010,min(1,max(0,(i-5.4)/3))) if i>5 else -905; y=-54*hopy(clamp((i-5)/4)); r=-10; sq=.86 if i==5 else 1.02
        else: x=-1010; r=[-20,-24,-19,-22][min(3,i-10)]; q=dict(head=-6)
        f='concentrate' if i<13 else 'happy'
    return x,y+GY,r,sq,q,f,wh
LAP=(-500.,GY-8.); LEAVE=27.25
TOUCH=21.25
def tau(t): return ramp(t,TOUCH,24.55,-.05,1.16,lambda u:u**.92)
def fool(p,t):
    """everything about the Fool at pose time p"""
    o=dict(view='back',head='hood',c=0.,lag=0.,cflip=False,crown=p<8.55,up=False,swap=dict(eyes='gold',brows='up',mouth='flat'),pose=dict(BACK0)); q=o['pose']; br=1.6*math.sin(p*1.5)   # breath
    q['torso']=q['torso']+.35*math.sin(p*1.5); q['neck']=(1.0*math.sin(p*1.5-.6),0,14+br); dr=wind(p)
    q['tasBL']=22+5*dr; q['tasS2']=(-70-5*dr,0,0,TS,TS); q['earBL']=-25+2*dr
    def turn(side,face=None): o['head']='front'; q['neck']=((-5,0,8,1,1) if side<0 else (5,0,8,-1,1)); o['cflip']=False
    if p<10:
        if 6.375<=p<7.125: turn(-1); q['torso']=-2
        elif 7.125<=p<7.375: q['neck']=(0,0,18)
        elif 7.375<=p<8.0: turn(1); q['torso']=2
        elif 8.0<=p<8.25: q['neck']=(0,0,20)
        if 8.25<=p<9.5: o['up']=True; q['armUp']=pick(p,[(8.25,14),(8.375,2),(8.5,0),(8.75,18),(8.875,44),(9.0,52),(9.25,54),(9.375,30)])
        if 8.875<=p<10.0: turn(1); q['torso']=2.5
        if p>=9.75: q['neck']=(4,0,10,-1,1)
    elif p<16.5:
        s=ramp(p,10.,10.6); q['neck']=(q['neck'][0]+3,0,q['neck'][2]+5*s); q['torso']+=1.2*s
    if 15.0<=p:      # the cock hears it first
        o['c'],o['lag']=pick(p,[(15.0,(.0,0)),(15.125,(-.06,.05)),(15.25,(.30,.35)),(15.375,(.78,.40)),(15.5,(1.14,.05)),(15.625,(1.04,-.16)),(15.75,(.97,.03)),(15.875,(1.,0))])
        if 16.0<=p: o['cflip']=True
        if 16.0<=p<16.125: o['c']=.86
        if 16.125<=p<16.25: o['c'],o['lag']=1.10,-.15
    if 16.5<=p<20.25:
        turn(-1); q['neck']=pick(p,[(16.5,(-3,0,10,1,1)),(16.625,(-8,0,4,1,1)),(18.0,(-10,-6,2,1,1)),(18.4,(-6,-2,6,1,1)),(19.25,(-9,-4,3,1,1))]); q['torso']=pick(p,[(16.5,-1),(18.0,-5),(18.5,-2.5),(19.25,-4)]); o['cflip']=False; o['c']=pick(p,[(16.5,1.05),(18.0,1.2),(18.25,.8),(18.75,.95),(19.25,1.08)]); o['swap']=dict(eyes='gold',brows=pick(p,[(16.5,'up'),(18.0,'wild'),(18.4,'sad'),(19.8,'up')]),mouth=pick(p,[(16.5,'flat'),(18.,'o'),(18.6,'frown'),(19.9,'o')]))
    if p>=20.25:
        q=dict(SIT0); o['view']='sit'; o['pose']=q; o['head']='front'; o['crown']=False; o['cflip']=False
        OPEN=dict(armL=26,foreL=22,armR=-34,foreR=-14,torso=2,neck=(-2,0,6)); HOLD=dict(armL=-13,foreL=-44,armR=16,foreR=66,torso=-4,neck=(-13,-8,14))
        a=pick(p,[(20.25,.55),(20.375,.9),(20.5,1.),(21.125,.8),(21.25,.35),(21.375,-.06),(21.5,.0)])
        for k in OPEN: q[k]=tuple(lerp(h,w,a) for h,w in zip(HOLD[k],OPEN[k])) if isinstance(OPEN[k],tuple) else lerp(HOLD[k],OPEN[k],a)
        if 21.125<=p<21.375: q['torso']+=5; q['neck']=(q['neck'][0]+6,6,q['neck'][2]-4)        # the bump
        ct=[(20.25,.9),(20.5,1.12),(21.125,1.25),(21.25,.8),(21.5,.95),(22.,.9)]; o['c']=pick(p,ct); o['lag']=pick(p,[(20.25,0),(21.125,.3),(21.25,-.3),(21.5,0)])
        tt=tau(p); on=tt>1.02
        e='gold'; b='up'; m='o' if p<21.375 else 'flat' if p<22.4 else 'wobble'
        if p>=22.4: b='sad'
        if on:
            i=round((p-ON)*8); e='closed' if i<2 else 'wide' if i<5 else 'fwd' if i<8 else pick(p,[(0,'happy')]); m='wobble' if i<6 else 'laugh'; b='sad'
            if i>=6 and p<25.9: s=[0,1,0,-1][i%4]; q['torso']+=1.5*s; q['neck']=(q['neck'][0]+[2.2,-.6,2.6,-.4][i%4],q['neck'][1],q['neck'][2]+[0,-5,1,-4][i%4]); q['armL']=q['armL']+1.2*s; o['c']+=.05*s
        o['tear']=on
        if p>=25.9:
            e=pick(p,[(25.9,'wide'),(26.05,'right'),(27.0,'down'),(27.6,'left')]); b=pick(p,[(25.9,'up'),(27.,'calm'),(27.6,'up')]); m=pick(p,[(25.9,'smile'),(26.1,'o'),(26.7,'flat'),(27.9,'smile')]); o['c']=pick(p,[(25.9,1.2),(26.05,1.0)]); o['cflip']=False
            q['neck']=pick(p,[(25.9,(-4,0,6)),(26.05,(6,4,4)),(27.0,(-12,-6,12)),(27.6,(-6,-2,6)),(28.4,(-3,0,5))])
            if p>=LEAVE:
                for k,v in dict(armL=pick(p,[(LEAVE,8),(LEAVE+.125,30),(LEAVE+.25,44),(28.375,52),(28.5,47)]),foreL=pick(p,[(LEAVE,-20),(LEAVE+.125,6),(LEAVE+.25,18),(28.375,26),(28.5,22)]),armR=10,foreR=58,torso=pick(p,[(LEAVE,-2),(28.0,0),(28.375,-5),(28.5,-3)])).items(): q[k]=v
        o['swap']=dict(eyes=e,brows=b,mouth=m)
    return o
ON=next(i/8 for i in range(8*24,8*26) if tau(i/8)>1.02)
def wind(t): return .6*math.sin(t*1.25)+.4*noise1(t*1.9,4)
def crownpos(p):
    """after it leaves the hand: hop, roll along the line, tip over the edge, gone"""
    i=round((p-9.0)*8); T=[(-292,-10,18,1),(-262,40,52,1),(-228,128,96,1),(-196,150,150,1),(-160,96,214,.98),(-122,62,286,.94),(-84,44,350,.84),(-46,40,420,.66),(-14,34,500,.44),(6,26,590,.24)]
    return T[i] if 0<=i<len(T) else None
# ================================================================ the others, at the edge
def bust(P,part,x,y,h,t,keep,face,seed,rot=0,flip=False,**fx):
    """only the head of somebody (or an arm), its joint at (x,y)"""
    M=P.solve(0,0,h,None,flip,rot,jitter=0); a=P.parts[part]['pivot']; ax,ay=P.point(M,part,*a); P.draw(x-ax,y-ay,h,t=t,face=face,hide=[n for n in P.parts if n not in keep],flip=flip,rot=rot,seed=seed,jitter=.7,**fx)
def others(S,t,p):
    if t<24.7: return
    up=lambda t0,n=3:back_out(clamp((p-t0)/(n/8.)),1.1)
    tr=lambda sd:rnds(-1.6,1.6,sd,p,'tr')                                     # they tremble a little
    with S.group(keep=True) as mk: hole_layer(S,S.W,0)
    with S.group(keep=True) as g:
        k=up(26.0); outsider(S,t,34,-122,9*ramp(t,25.4,26.6),open=ramp(t,25.4,26.4),opacity=.8)
        if k>0: bust(S.eth,'head',74+30*(1-k)+tr(1)*.6,-46+120*(1-k),205,t,('head',),pick(p,[(0,'down'),(26.0,'left'),(26.75,'shock'),(27.125,'left'),(28.0,'blink'),(28.125,'left')]),31,rot=9,tint=(.80,.74,.72))
        k=up(26.625); 
        if k>0: bust(S.oni,'head',4+tr(2)*.6,22+110*(1-k),200,t,('head','jaw'),pick(p,[(0,'down'),(26.625,'up'),(27.0,'shock'),(27.75,'left'),(28.4,'blink'),(28.525,'left')]),32,rot=-6,tint=(.62,.56,.55))
        hole_layer(S,S.W,1.95)
        k=up(25.5); d=pick(p,[(25.5,0),(26.375,26),(26.625,0)])
        if k>0: bust(S.rab,'head',-58+tr(3)*.5,146+130*(1-k)+d,235,t,('head','earL','earR','eye'),pick(p,[(0,'front'),(25.875,'front_shock'),(26.625,'front'),(27.25,'front_blink'),(27.375,'front'),(28.25,'front_blink'),(28.375,'front')]),33,rot=-7,tint=(.93,.90,.88))
    S.layer(g,mask=mk['tex'])
    fx=dict(shadow=.42,shadow_off=(5,8),shadow_blur=9,rim=.25)
    with S.group(keep=True) as h:                                           # hands over the edge: in front of the skin
        k=up(25.125,2); j=[0,-5,3,0,0,0,0,0][int(max(0,(p-25.375)*8))] if 25.375<=p<26 else 0
        if k>0: S.sprite(S.catarm,-84+88*(1-k),46+tr(4)*.4+j,h=74,rot=-14+18*(1-k)+j,anchor=(.12,.70),flip=True,**fx)
        k=up(25.875,3); w_=[0,7,-4,3,0,0,-3,0][int((p*8)%8)]
        if k>0: S.sprite(S.wing,86-10*(1-k),-108+150*(1-k),h=235,rot=205+w_*.5+tr(5)*.4,anchor=(.40,.06),**fx)
        k=up(26.375,2)
        if k>0: S.sprite(S.claw,86-70*(1-k),96+20*(1-k)+tr(6)*.4,h=100,rot=58,anchor=(.72,.86),**fx)
    S.layer(h)
# ================================================================ the red silk
def silk(S,t,p,o,m):
    if p<26.875 or m is None: return
    F=S.F; a=S.M.point(S.mM,'coil',122,150); M=F.M; h1=F.pt(M,'sit','foreL',900,1885); h2=F.pt(M,'sit','handR',1612,1560); w=10.5
    if p<LEAVE:                                                             # two tugs at the loose end
        j=[0,1,.2,1][int((p-26.875)*8)%4]; e=(h1[0]*.0+a[0]+40+22*j,a[1]+46-10*j); thread(S,[a,((a[0]+e[0])/2,(a[1]+e[1])/2+14*(1-j)),e],width=w); return
    u=ramp(p,LEAVE,28.375); tight=p>=28.375; vib=0. if not tight else 15*math.exp(-(t-28.375)*7)*math.cos((t-28.375)*62); sag=(1-u)*120+18*(not tight)
    pts=[a]+[(lerp(a[0],h1[0],v),lerp(a[1],h1[1],v)+(sag if not tight else vib)*math.sin(math.pi*v)) for v in(.17,.33,.5,.67,.83)]+[h1]
    wv=wind(t); q=[(lerp(h1[0],h2[0],v),lerp(h1[1],h2[1],v)+(1-u)*34*math.sin(math.pi*v)) for v in(.33,.66)]+[h2]; tl=[(h2[0]+L*u*.98,h2[1]-10*u*L/90+(9+4*wv)*math.sin(L*.045-t*5.5)*L/110) for L in(24,48,72,96,120,146)]
    thread(S,pts+q+tl,width=w,shadow=.42)
# ================================================================ drawing
def setup(S):
    S.W=World(S); S.F=Fool(S); S.M=Puppet(S,A+'marotte'); c='assets/cut/cast/'; S.rab=Puppet(S,c+'rabbit'); S.oni=Puppet(S,c+'oni'); S.eth=Puppet(S,c+'ethiopian_green'); S.catarm=S.tex(c+'cat/armR.png'); S.wing=S.tex(c+'ethiopian_green/tipR.png'); S.claw=S.tex(c+'cock/legR.png')
def draw(S,t):
    p=step(t); cx,cy,zm=camera(t); S.camera(cx,cy,0,zm); S.post.update(paper=.55*ramp(t,.3,2.5),vig=.35,bloom=.35)
    if t<4.0: S.W.page(t,None,tex=ramp(t,.15,1.4),**mood(t))
    else:
        o=fool(p,t); m=marotte(p); view=o['view']; kw=dict(head=o['head'],c=o['c'],lag=o['lag'],cflip=o['cflip'],crown=o['crown'],up=o['up'],swap=o['swap']); fx=dict(shadow=.26,shadow_off=(4,6),shadow_blur=9,rim=.25); tt=tau(t) if view=='sit' else -1.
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
            x,y,r,sq,q,f,wh=m; S.mM=S.M.draw(x,y,1156*KM,t=t,pose=add(q,dangle(t,.8,1.6)),face=f,flip=True,hide=('thread',) if p>=26.875 else (),rot=r,squash=sq,seed=11,jitter=.6,shadow=.28,shadow_off=(4,6),shadow_blur=9,rim=.3)
        with S.group(keep=True) as U:
            if not lap: [S.layer(g) for g in L]; mar()
            else: S.layer(L[0]); mar(); S.layer(L[1])
            cp=crownpos(p)
            if cp: S.sprite(S.F.crown,cp[0],cp[1],w=519*.80*K*cp[3],rot=cp[2],shadow=.25)
        S.W.page(t,U,**mood(t)); others(S,t,p); mt=ramp(t,TOUCH,24.); S.layer(U,tint=tuple(lerp(a,b,mt)*(1-.05*(1-mood(t)['night'])) for a,b in zip((.985,.955,.90),(1.0,.985,.945))))
        silk(S,t,p,o,m)
    S.W.fibres(t,wind=.75+.25*wind(t),op=ramp(zm,.55,1.1)); S.W.dust(t,ramp(t,2.8,4.2))
