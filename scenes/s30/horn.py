"""s30, 5b to 5d, u = seconds after the cut (13.5). ONE wide picture: May, July, winter and the good valley lie torn side by side in the burning land, the bull stands over it as high as a mountain.
 0 to 2.5   he breathes in: fire, trees, smoke, devils, everything leans and slides to the horn; the king on his tower holds his crown
 2.5 HIT    he blows: the stars fly off the sky, the devils off the land, the fires lie flat, the light of the hole bends like a candle; the king lies flat
 3.6 to 5   one light after the other goes out; the stars lie on the land; one window is left in the empty sky, somebody blows out the candle (5.25)
 5.5        black. 6.0 the hole flickers up, small, at (0,0)
Everything on the land is a card of flight/w3d.py with its own place X (right), Y, Z (depth), in heights of a man; each one takes the wind by itself."""
import math,numpy as np
from kit import *
from kit import gags, chaosfool as CF, tear as TR
import flight as F, places as PL
R=lambda *k:rnd(*k)
HIT=2.5; DARK=6.; BACK=6.25; sm=lambda a,b,x:float(F.sm(a,b,x))
BB=[-99.,-10.5,-4.2,2.2,8.4,15.5,999.,999.]          # the borders of the pictures on the ground: hell | May | July | winter | the valley | hell
CAM=(0.,6.4,-6.); BULL=(17.2,27.,19.6)             # the bull: X, Z, height in men
_A,_B=(-46,-17,-7,1.5,9.5,18,40),(-40,-10.5,-4.2,2.2,8.4,15.5,40)
def mx(x):
    """the four pictures were laid out wider (build() still thinks so): pushed together, so that all four stand free between the hole and the bull"""
    return float(np.interp(x,_A,_B))
def hgt(X,Z): return .30*np.sin(X*.31+Z*.17)+.25*np.sin(Z*.23-X*.11)+F.sm(34,90,Z)*(4.5+2.2*np.sin(X*.09+1.)+1.3*np.sin(X*.23))-.45*np.exp(-((X+7.85-1.0*np.sin(Z*.16))/1.7)**2)
def ground(X,Z): return hgt(X,Z),X,Z
class Land:
    """cards with what they need for the wind: base place, height, kind, how much they give way"""
    def __init__(l,J): l.J=J; l.r=[]
    def put(l,n,x,z,h,y=0.,flip=False,rot=0.,tint=(1,1,1),mode=0,give=0.,kind='set',a=1.,w=None): x=mx(x); l.r.append((n,x,float(hgt(np.array(float(x)),np.array(float(z))))+y,z,h,w,rot,flip,tint,a,6 if mode==0 and n[:2] in('t_','tu','fl','fg','w_','fe') else mode,give,kind))
    def fire(l,x,z,h,y=0.,n=3,w=None):
        w=w or h*.9
        for i in range(n): hh=h*(.6+.7*R('fi',x,z,i)); l.put(f'flame{(0,1,2,3,5)[int(R("fk",x,z,i)*5)]}',x+((i+.5)/n-.5)*w,z-.1-.02*i,hh,y=y-.08*hh,flip=R('ff',x,i)<.5,mode=1,give=1.,kind='fire')
    def done(l):
        J=l.J; r=l.r; g=lambda i:np.array([q[i] for q in r],float); l.x,l.y,l.z,l.h=g(1),g(2),g(3),g(4); q=[J[a[0]] for a in r]; asp=np.array([k['w']/k['h'] for k in q]); l.w=np.array([a[5] if a[5] else a[4]*s for a,s in zip(r,asp)])*np.where([a[7] for a in r],-1,1); l.rot=g(6); l.a=g(9); l.give=g(11); l.kind=np.array([dict(set=0,fire=1,body=2,tree=3)[a[12]] for a in r]); l.uv=np.array([k['uv'] for k in q]); l.arr=np.array([k['arr'] for k in q]); l.lay=np.array([k['layer'] for k in q],float); l.mode=g(10); l.tint=np.array([a[8] for a in r],float); l.n=len(r); l.q=np.array([R('hq',i) for i in range(l.n)]); l.q2=np.array([R('hr',i) for i in range(l.n)])
        l.d=np.hypot(l.x-HORN[0],(l.z-HORN[2])*.7)          # how far from the horn: the blast needs time
HORN=(9.8,18.,26.)
def build(J):
    l=Land(J); P=l.put; fl=lambda i:i%2==0
    # hell at the left edge and behind
    for i in range(16): l.fire(-46+92*R('a',i),62+30*R('b',i),3.5+5*R('c',i),n=3,w=7)
    P('tower_toes',-27,50,14,y=-.5,tint=(1.1,1.,1.)); P('gallows',-20,40,6.5,y=-.2); P('mid_rock',-33,58,9,y=-1); P('tree_man',2,78,13,y=-1.,tint=(1.3,1.1,1.)); P('house_woman',-9,66,8,y=-.6); P('rock_arch',17,72,9,y=-.8); P('wing_ship',30,60,8,y=9,rot=-8)
    # MAY: the river into the depth, the bridge, riders, the boat party, castle and barn, round trees
    P('bridge_l',-15.6,31,3.4,y=-.25); P('bridge_r',-9.0,31,3.4,y=-.25); P('riders',-15.2,31.1,1.8,y=2.35,flip=True); P('footman',-12.9,31.1,1.25,y=2.55); P('fish_walker',-13.6,31.05,.5,y=3.5)
    P('castle_may',-16.5,44,8.5,y=-.3); l.fire(-15.5,43.8,2.6,y=5.5); P('barn',-8.6,41,4.6,y=-.2); l.fire(-9,40.8,2.6,y=3.2)
    P('boat',-12.3,17.2,1.75,y=.0,rot=-4); P('kk_grin_cat',-13.9,17.1,.8,y=.55); P('giant_mouth',-10.2,18.3,2.3,y=-.7,tint=(1.3,1.1,1.))
    for i,(n,x,z,h) in enumerate([('t_mayr',-17.5,25,5.6),('t_round',-8.2,24,4.6),('t_bapl',-19,35,6.5),('t_clump',-7.8,35,5.4),('t_mayr',-10.4,37,4.6),('t_clump',-17,20,3.6)]): P(n,x,z,h,y=-.15,flip=fl(i),tint=(1.05,1.05,.85),give=.30,kind='tree'); l.fire(x,z-.1,h*.30,y=h*.62)
    # JULY: stooks, the hay cart, the mowers
    P('cart',-3.8,26,4.2,y=-.1); l.fire(-4.6,25.9,2.2,y=2.5); P('red',-5.4,18.5,1.7); P('second',-1.0,19.5,1.75); P('raker',.2,23,1.4,flip=True); P('woman22',-2.8,21.3,1.4); P('sq_drinker',-2.0,21.2,1.25,flip=True)
    for i,(x,z) in enumerate([(-6,22),(-.4,28),(-5.8,33),(-2.2,36),(1.0,34),(-6.4,29),(-3.2,41),(.6,43)]): P('bundle',x,z,1.7+R('bh',i),y=-.15,flip=fl(i),tint=(1.35,1.12,.70),give=.4,kind='tree'); l.fire(x,z-.1,1.5+R('bk',i),y=1.)
    # WINTER: snow trees, the lit house, the two men of November and the skaters
    for i,(n,x,z,h) in enumerate([('w_ltree',2.6,25,7.2),('trunk0',8.6,21,6.6),('w_oak',5.4,41,8.5),('w_ltree',8.2,34,7.4),('w_ltree',2.4,37,7.),('w_oak',9.6,47,9)]): P(n,x,z,h,y=-.15,flip=i%3==1,tint=(.72,.80,1.02),give=.18,kind='tree')
    P('w_house',5.2,31,4.6,y=-.2,tint=(.98,.98,1.12)); P('wred',3.6,20.4,1.4); P('wblue',5.2,21.6,1.3,flip=True); P('d_neck',7.3,24.5,2.2,flip=True); P('d_sewer',6.2,24.4,1.5)
    # THE GOOD VALLEY: castle, crooked house, plough, sheep
    P('castle',14.2,50,11,y=-1.2); l.fire(13,49.8,3.4,y=7,w=5); P('house_run',12.6,27,4.4,y=.9,rot=-9,tint=(1.15,1.05,.95)); P('plough',10.8,20,1.5); P('sheepg',13.8,22,1.2); P('sheep1',11.6,23.6,.8); P('painter',9.2,17.6,1.6); P('easel',9.9,17.6,1.7)
    for i,(n,x,z,h) in enumerate([('t_flora',10.6,33,5.2),('t_mayr',15,36,5),('t_clump',11.2,43,5)]): P(n,x,z,h,y=-.15,flip=fl(i),tint=(1.1,1.05,.88),give=.32,kind='tree'); l.fire(x,z-.1,h*.3,y=h*.62)
    P('mid_rock',29,30,5,y=-.5); P('near_right',30,44,9,y=-1.)
    # tongues of fire everywhere but in the snow and the water
    for i in range(120):
        x=-34+72*R('gx',i); z=13+60*R('gz',i)**1.4
        if BB[3]-.6<x<BB[4]+.6 or abs(x+12.8-1.6*math.sin(z*.16))<3.2: continue
        P(fl_(i),x,z,(.6+2.3*R('gh',i)**3)*(1+z/60),y=-.06,flip=fl(i),mode=1,give=1.,kind='fire')
    for i in range(420):
        x=-30+62*R('tx',i); z=12+30*R('tz',i)
        if BB[3]-.4<x<BB[4]+.4 or abs(x+12.8-1.6*math.sin(z*.16))<2.8: continue
        P(('tuft0','tuft1','tuft2')[i%3],x,z,.2+.2*R('th',i),tint=(1.15,.92,.5) if BB[2]<x<BB[3] else (.85,.9,.6),give=.9,kind='tree')
    # the devils: in the four pictures and round them, all on their way to the horn
    N=[n for n in J if J[n].get('crew')]; k=0
    for i in range(270):
        z=13.5+58*R('dz',i)**1.7; x=(R('dx',i)-.5)*(18+z*1.7); n=N[(i*37+11)%len(N)]
        if abs(x+12.8-1.6*math.sin(z*.16))<2.2 and z<40: continue
        air=R('da',i)<.22; h=(1.55+.9*R('dg2',i) if z<19 and i%3==0 else .85+.45*R('dh',i))*(1+z/130); face=J[n]['face']; P(n,x,z,h,y=(2.+7*R('dy',i)) if air else 0.,flip=face=='left',give=.55+.4*R('dg',i),kind='body',tint=((1.22,1.14,1.08) if z<19 else (.34,.22,.22) if z<34 else (.22,.14,.17)))
    l.done(); return l
def fl_(i): return f'flame{(0,1,2,3,5)[int(R("fl",i)*5)]}'
# ---------------------------------------------------------------- the wind
def breath(u): return (.50*sm(.15,.9,u)+.50*min(1.,max(0.,u)/HIT)**1.8)*(1-sm(HIT-.02,HIT+.06,u))*(.92+.08*math.sin(u*9))      # it grows to the very end
def blow(u,d=0.): v=u-HIT-np.asarray(d)/75.; return F.sm(0,.16,v)*(1-.55*F.sm(1.0,2.0,v))
OUT0=3.7
def wind(l,W,u,p):
    """every card in the wind of this moment"""
    b=breath(p); g=blow(p,l.d); near=np.clip(1.25-l.d/70,.35,1.); tr=np.sin(l.q*50+p*(17+9*l.q2)); fire=l.kind==1; body=l.kind==2; tree=l.kind==3; v=np.maximum(0,u-HIT-l.d/75.)
    ro=l.rot+l.give*b*(60*fire+46*body+70*tree)*near*(1+.10*tr)-l.give*g*(66*fire+60*tree)*(1+.05*tr)-6*g*(l.kind==0)*(l.h>1.)*(l.h<9)+np.where(l.kind==1,6*tr*(1-b-g).clip(0,1),0.)
    sy=1+fire*(b*1.0*near+g*1.25)+tree*b*.12; x,y,z=l.x.copy(),l.y.copy(),l.z.copy(); a=l.a.copy()
    # the devils run and are dragged to the horn, then they fly
    run=(1.2+2.2*l.q)*min(p,HIT)+7.5*max(0,min(p,HIT)-.5)**2*.5*(.4+l.q2); x=x+body*run; k8=int(p*8); hop=np.sin(l.q*40+k8*(1.5+l.q))
    y=y+body*(.12*np.abs(hop)+b*l.q2*3.4*near); ro=ro+body*(7*hop*(1-g))
    V=(44+50*l.q)*(1.15-l.d/90).clip(.5,1.2); X=V*(1-np.exp(-v*1.2))/1.2*1.6; x=x-body*X; y=y+body*np.maximum(-.2,(5+12*l.q2)*v-7.*v*v); z=z-body*v*(4+14*l.q)*(l.q2>.35); ro=ro-body*np.where(v>0,(300+500*l.q)*np.floor(v*8)/8,0.); a=np.where(body,a*(1-F.sm(1.2,1.5,v)),a)
    # the fires go out one after another, away from the horn
    off=np.where(fire,F.sm(0,.30,u-(OUT0+l.d/60.+.55*l.q)),0.); sy=sy*(1-.93*off)*np.where(fire,.86+.22*np.sin(l.q*70+k8*2.3),1.); a=a*(1-off*off)
    r=np.radians(ro); c,s=np.cos(r)[:,None],np.sin(r)[:,None]; ri=np.array(W.r0)[None]; up=np.array([0,1.,0])[None]; w=l.w*(1-fire*(.30*b+.50*g))*(1-.8*off)
    return dict(pos=np.stack([x,y,z],1),right=(ri*c-up*s)*w[:,None],up=(up*c+ri*s)*(l.h*sy)[:,None],uv=l.uv,col=np.concatenate([l.tint,a[:,None]],1),ex=np.stack([l.lay,l.mode,l.q,0*a],1),arr=l.arr)
def smokes(S,W,u,p,H=None):
    """all the smoke of hell goes into the horn; after the blow it comes out again as wind"""
    J=S.J; rows=[]
    for i in range(110):
        life=1.25; w=u/life+R('sq',i); j=math.floor(w); v=w-j; born=(j-R('sq',i))*life
        if born<.1 or born>HIT-.35 or u>HIT: 
            if not(born<.1 and u<1.3): continue
        a0=np.array([-34+44*R('sx',i,j),1.5+5*R('sy',i,j),18+34*R('sz',i,j)]); q=v**1.9; P=a0*(1-q)+H*q; P[1]+=5*math.sin(math.pi*min(1,v))*(R('sa',i,j)-.2)*(1-v); h=(3.4+3*R('sh',i,j))*(1-.90*q)*min(1,v*5+.2)
        rows.append((f'smoke{int(R("sk",i,j)*5)}',*P,h,None,-70*v+R('sr',i)*60,i%2==0,(1.7,1.45,1.5),min(1,v*6)*.9,4))
    for i in range(230):      # sparks and burning straw
        life=.9; w=u/life+R('eq',i); j=math.floor(w); v=w-j
        if u<HIT:
            if u<.3: continue
            a0=np.array([-24+42*R('ex',i,j),.5+4*R('ey',i,j),14+26*R('ez',i,j)]); q=v**2.2; P=a0*(1-q)+H*q; rows.append(('statue',*P,.34,.34,0,False,(1.9,.85,.22),1.*min(1,v*5)*(1-F.sm(.72,.92,v)),5))
    return PL.one(S,W,rows) if rows else PL.one(S,W,[('statue',0,-99,0,.1,None,0,False,(1,1,1),0,0)])
# ---------------------------------------------------------------- the sky
ST=[]
for i in range(1500):
    x,y=-1010+2020*R('stx',i),-560+560*R('sty',i); s=.26+.62*R('sts',i)**3
    if all((x-a)**2+(y-b)**2>(34+62*(s+c))**2 for a,b,c,*_ in ST): ST.append((x,y,s,R('str',i)*360,i%14,i))
SKYB='''uniform float hz,g,k; vec4 image(vec2 p){ float n=fbm(p*2.2+3.),m=fbm(p*vec2(3.,9.)+7.); vec3 c=mix(vec3(.010,.013,.034),vec3(.030,.044,.105),n)*(.8+.5*m); float h=p.y*540.-hz; c+=vec3(.62,.15,.03)*exp(-max(h,0.)/95.)*g*(.6+.6*fbm(vec2(p.x*2.6,1.)))+vec3(.22,.04,.05)*exp(-max(h,0.)/260.)*g*.5; return vec4(c*k,1.); }'''
def stars(S,u,p,hx,hy,hz,front):
    """they hang on the sky like gold leaf; the blast tears them off, the nearest first; many fall on the land and go on shining there"""
    B={}
    for x,y,s,r,n,i in ST:
        d=math.hypot(x-hx,y-hy); th=HIT+.03+d/3400.; v=p-th; op=1.; em=1.
        if v<0:
            if front: continue
            b=breath(p); X,Y,ro,sq=x+(hx-x)*.10*b,y+(hy-y)*.10*b,r+4*math.sin(p*20+i)*b,1.; tw=.82+.18*math.sin(p*3+i*1.7)
        else:
            if not front: continue
            dx,dy=(x-hx)/max(d,1),(y-hy)/max(d,1); sp=1500+1500*R('v1',i); vx=sp*dx-380; vy=sp*.62*dy-260*R('v2',i); gy=150+360*R('gy',i)**1.3; G=1500.; A=G/2; dd=vy*vy+4*A*(gy-y); tl=(-vy+math.sqrt(dd))/(2*A); land=i%5!=0; w=min(v,tl) if land else v
            X=x+vx*(1-math.exp(-w*1.9))/1.9; Y=y+vy*w+A*w*w; ro=r-w*520; sq=1.; tw=1.15
            if land and v>=tl: q=v-tl; bo=abs(math.sin(q*9))*math.exp(-q*5)*60; Y=gy-bo; X-=90*min(q,.35); sq=.42 if bo<8 else .85; ro=r%24-12; tw=(1.05+.35*math.sin(p*5+i))*(1-sm(DARK-1.12,DARK-.72,u+.25*R('go',i))); s=max(s,.34)*(.7+.75*(gy-150)/360)
        if tw>.02: B.setdefault((n,sq),[]).append((X,Y,s*104,ro,tw))
    for (n,sq),v in B.items():
        t=S.tex(f'assets/cut/s10/star{n:02d}.png'); a=np.array(v,float); asp=t.size[1]/t.size[0]; k=a[:,4:5]; S.points(a[:,:2],np.stack([a[:,2]*.62,a[:,2]*.62*sq],1),np.concatenate([np.repeat(k,1,1)*1.45,k*1.22,k*.85,np.ones_like(k)],1),rot=a[:,3],img=t)
def gale(S,u,hx,hy):
    """the wind itself, as the old map-makers drew it: long strokes out of the mouth of the horn"""
    v=u-HIT
    if v<0 or v>1.6: return
    rows=[]; k=(1-sm(.9,1.6,v))
    for i in range(130):
        q=((v+.02)*1.9+R('g1',i))%1.; 
        if v*1.9<q-.02 and v<.5: continue
        a=math.radians(180+74*(R('g2',i)-.5)-4+3*math.sin(i+u*14)); d=40+2300*q**.85; rows.append((hx+math.cos(a)*d,hy-math.sin(a)*d*.9+80*q*q,(180+480*q)*(.5+R('g3',i)),5+12*q*R('g4',i),-math.degrees(a),math.sin(math.pi*min(1,q*1.05))**.7*k*1.))
    a=np.array(rows); S.points(a[:,:2],a[:,2:4]*np.array([1.,1.4]),np.stack([a[:,5]*0+1.05,a[:,5]*0+.96,a[:,5]*0+.80,a[:,5]],1),rot=a[:,4])
# ---------------------------------------------------------------- the bull
def hornat(S,W,p):
    """the mouth of the horn: its place in the land, and on the stage (the stage is turned by W.roll, the land is not)"""
    x,y,h,q=stance(W,p); M=S.bull.solve(x,y,h,q,True,0,1.,1.,46,p); im=S.tex('assets/cut/s10/clean_bull_horn.png').size; m=S.bull.point(M,'horn',im[0]*.97,im[1]*.30); r=math.radians(W.roll); X,Y=m[0]*math.cos(r)-m[1]*math.sin(r),m[0]*math.sin(r)+m[1]*math.cos(r); z=(W.project((BULL[0],0.,BULL[1]))[2]-.8); return W.C+W.F*z+W.R*(X*z/W.foc)-W.U*(Y*z/W.foc),(float(m[0]),float(m[1]))
def stance(W,p):
    x,y,z=W.project((BULL[0],float(hgt(np.array(BULL[0]),np.array(BULL[1])))-.6,BULL[1])); k=W.foc/z; h=BULL[2]*k; b=breath(p); on=HIT-.05<=p<HIT+1.5; hs=1.+(.15*(1+.35*math.sin(p*40)) if on else 0.)
    q=dict(root=(0,0,0),head=0,armR=0,tail=10*math.sin(p*3))
    if p<HIT-.06: q=keys(p,[(0,dict(root=(0,0,0),head=4,armR=0,tail=0)),(.5,dict(root=(5,0,0,1.0,.97),head=8,armR=4,tail=-14),ease_out),(1.0,dict(root=(-4,2,0,1.04,1.02),head=-7,armR=-6,tail=20)),(1.75,dict(root=(-9,6,0,1.07,1.05),head=-11,armR=-13,tail=40)),(2.44,dict(root=(-11,8,0,1.09,1.07),head=-14,armR=-17,tail=48))])
    elif p<HIT+1.5: q=dict(root=(8,26,0,1.05,.98),head=7+1.5*math.sin(p*34),armR=6,tail=-28)
    else: q=dict(root=(2,6,0),head=12,armR=16,tail=-6)
    q['horn']=(0,0,0,1+(hs-1)*.8,hs+(hs-1)*1.3); return x,y,h,q
def bull(S,W,u,p):
    x,y,h,q=stance(W,p); f=pick(p,[(0,'calm'),(.4,'us'),(.9,'blink'),(1.1,'calm'),(HIT-.1,'shock'),(HIT+1.5,'blink'),(HIT+1.75,'calm')])
    dk=1-.90*sm(3.7,4.9,u); wm=1.+.25*sm(HIT,HIT+.1,u)*(1-sm(HIT+.8,HIT+1.4,u))
    return beast(S,x,y,h,p,q,f,dk,.95*(1-sm(3.5,4.6,u))*wm,puff=keys(p,[(0,0.),(.5,-.10),(1.,.35),(1.75,.8),(2.44,1.)]) if p<HIT-.02 else -.16*(1-sm(HIT+.6,HIT+1.6,p)))
def beast(S,x,y,h,p,q,f,dk=1.,k=.95,puff=0.):
    """the bull with the fire of the land on him from below; gives back the mouth of his horn"""
    with S.group(keep=True) as g: S.bull.draw(x,y,h,t=p,pose=q,face=f,flip=True,seed=46,tint=(1.30*dk,.90*dk,.72*dk),contrast=1.12,shadow=.4)
    M=S.bull.solve(x,y,h,q,True,0,1.,1.,46,p); im=S.tex('assets/cut/s10/clean_bull_horn.png').size; m=S.bull.point(M,'horn',im[0]*.97,im[1]*.30); bc=S.bull.point(M,'body',205,430); ck=S.bull.point(M,'head',300,190); s_=h/1100.; S.shader(UNDER,dict(g=g['tex'],y0=float(-y),k=float(k),t=float(p),pc=(float(bc[0]),float(-bc[1])),pr=float(330*s_),pk=float(puff),cc=(float(ck[0]),float(-ck[1])),cr=float(110*s_)))
    return float(m[0]),float(m[1])
def rise(S,W,t,p,scr):
    """the last second of the flight: behind hell he stands up, horn first, in three heaves"""
    c=F.cam(13.2); a=math.radians(c['yaw']); z=44.; x=20.5; up=pick(p,[(0,-40),(12.0,-29),(12.125,-24),(12.25,-22),(12.375,-21.5),(12.5,-16),(12.625,-12.5),(12.75,-11.5),(12.875,-11),(13.,-5),(13.125,-1.8),(13.25,-1.),(13.375,-.8)]); X=c['X']+math.sin(a)*z+math.cos(a)*x; Z=c['Z']+math.cos(a)*z-math.sin(a)*x; q=W.project((X,c['y']-10.5+up,Z)); r=math.radians(-W.roll); k=W.foc/q[2]
    beast(S,q[0]*math.cos(r)-q[1]*math.sin(r),q[0]*math.sin(r)+q[1]*math.cos(r),28.5*k,p,dict(root=(0,0,0),head=pick(p,[(0,10),(12.875,2),(13.25,-5)]),armR=0),'calm' if p<13 else 'us',1.,.85)
BIGS=(('bundle',.45,-3.4,-5.2,11.,2.2,.95),('cart',.75,-1.,-5.6,11.,3.2,1.),('t_mayr',1.0,-5.4,-4.6,11.,4.2,.95),('w_oak',1.25,3.4,-6.4,11.5,6.2,.95),('barn',1.45,-5.,-4.6,11.,3.6,.95),('t_clump',1.62,.6,-6.6,10.5,4.2,.85),('castle_may',1.8,-5.6,-4.4,12.,4.6,.9),('house_done',2.0,2.0,-6.4,10.5,3.4,.8))      # carts, trees, roofs: larger and larger things are torn off the land (name, from, right, up, away, height, seconds)
def close(S,W,u,p,H=None):
    """large ones between the king and the land: dragged to the horn, then hurled back over everything"""
    rows=[]; C=W.C
    for i,(n,t0,x0,y,z,h) in enumerate((('jug_man',.0,-6.5,.6,9.,2.1),('cn_leaner',.2,-9.,.2,10.5,3.),('hood_drinker',.7,-9.,.3,9.5,2.6),('kk_frog_lamp',1.1,-8.5,.3,9.,2.4),('mace_howler',1.45,-8.,.3,10.,2.8))):
        v=min(p,HIT)-t0; x=x0+2.2*v+1.9*v*v; w=max(0.,p-HIT-.05); k=int(p*8)
        if v<0 or n not in S.J: continue
        rows.append((n,C[0]+x-34*w,C[1]-6.0+y+.15*(k%2)+9*w-8*w*w,C[2]+z,h,None,(8 if k%2 else -5)+12*breath(p)-520*w,S.J[n]['face']=='left',(.80,.72,.74),1.,0))
    for i,(n,t0,x0,y0,z,h,T_) in enumerate(BIGS):
        q=(p-t0)/T_
        if not 0<=q<1 or p>=HIT or H is None or n not in S.J: continue
        A=np.array([C[0]+x0,C[1]+y0,C[2]+z]); e=q**2.1; P=A*(1-e)+H*e; P[1]+=2.2*math.sin(math.pi*q)*(1-q); rows.append((n,*P,h*(1-.86*e),None,(-20 if i%2 else 14)+(230 if i%2 else 300)*q*q,i%2==1,(1.10,1.0,.92),1.,6 if n[:2] in('t_','w_') else 0))
        if n[:2]!='w_': [rows.append((fl_(i+3*j),P[0]+(j-1)*h*.18*(1-e),P[1]+h*.45*(1-.86*e),P[2]-.05,h*.42*(1-.86*e),None,50+20*q,j%2==0,(1.1,1.,.9),1.,1)) for j in range(3)]
    for i,(n,t0,y,z,h,dy) in enumerate((('red_shaggy',2.62,2.6,9.,3.4,2.),('feather_bird',2.75,4.6,10.,2.9,1.),('in_dog_dragon',2.95,1.6,9.6,3.6,3.),('white_runner',3.1,5.2,8.6,2.3,-1.),('beak_hood',3.2,3.2,11.,3.6,2.),('kk_drum_fish',3.35,1.5,8.8,2.3,2.5),('horn_hunter',3.45,4.2,10.,3.2,0.),('cloth_dragger',2.85,.6,11.5,3.4,1.))):
        v=p-t0
        if v<0 or v>.8 or n not in S.J: continue
        rows.append((n,C[0]+11.-30*v,C[1]-4.2+y+dy*v*2-5*v*v,C[2]+z,h,None,-30-420*v+i*40,i%2==0,(1.,.92,.94),1.,0))
    return PL.one(S,W,rows) if rows else PL.one(S,W,[('statue',0,-99,0,.1,None,0,False,(1,1,1),0,0)])
UNDER='''uniform sampler2D g; uniform float y0,k,t,pr,pk,cr; uniform vec2 pc,cc; vec4 image(vec2 p){ { vec2 e=p*540.-pc; float w=exp(-dot(e,e)/(pr*pr*.55)); p-=e*vec2(1.,.55)*w*pk*.58/540.; e=p*540.-cc; w=exp(-dot(e,e)/(cr*cr)); p-=e*w*max(pk,0.)*.40/540.; } vec2 v=(p/vec2(R.x/R.y,1.)+1.)*.5; vec4 c=texture(g,v); if(c.a<.004) return vec4(0.); vec3 r=c.rgb/c.a; float e=0.; for(int i=1;i<=7;i++) e+=1.-texture(g,v+vec2(-.0016,-.0024)*float(i)).a; e/=7.; float cold=0.; for(int i=1;i<=6;i++) cold+=1.-texture(g,v+vec2(.0014,.0022)*float(i)).a; cold/=6.; float h=clamp((p.y*540.-y0)/760.,0.,1.); r*=mix(vec3(1.25,.86,.62),vec3(.50,.48,.66),smoothstep(0.,.85,h)); r+=vec3(1.5,.52,.12)*k*pow(e,1.2)*(1.-.55*h)*(.85+.15*sin(t*11.)); r+=vec3(.16,.22,.42)*pow(cold,1.5)*.8*(.3+.7*k); return vec4(r,c.a); }'''
# ---------------------------------------------------------------- he, his tower, the hole
FALL=((0.,'HEAD',-26,-14,0),(.125,'SIT',-46,60,-90),(.25,'CARRIED',-16,170,-150),(.375,'CARRIED',-2,140,-172),(.5,'CARRIED',9,120,-140),(.625,'CARRIED',3,150,-66),(.75,'LIES',0,-36,0),(.875,'LIES',5,-44,-15),(1.,'LIES',0,-48,0))
LYING=dict(tL=-16,tR=-70,fL=(-42,-12),fR=(24,-20),lean=-16,head=54,c1=30)
BEND='''uniform sampler2D g; uniform vec2 c; uniform float r,b,s; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.,p.y*540.)-c; float h=length(q)/r; q.x-=b*r*(.25+.75*h*h)*.55; q.y-=abs(b)*r*.16*h*h; vec2 u=((q+c)/540./vec2(R.x/R.y,1.)+1.)*.5; vec4 k=texture(g,1.-abs(1.-abs(u))); return vec4(k.rgb*s*mix(vec3(1.),vec3(.85,.55,1.),1.-s),1.); }'''
def left(S,W,u,p,t):
    z=7.2; k=222.; ks=k/196.; sw=(6*math.sin(u*2.1),4*math.sin(u*1.7)); x,y=-590.+sw[0],392.+sw[1]; hx,hy=x-.22*k,y-1.68*k; hr=1.30*k; b=breath(p)*.75-float(blow(p,38.))*1.6*(1+.10*math.sin(p*27)); b=b if b>=0 else .35*b; dead=sm(3.9,4.9,u); b*=1-sm(3.25,3.9,p); gl=lambda tt:1-sm(3.9,4.9,tt-F_CUT); out=1-sm(3.5,4.75,u)
    if u<5.1:
        with S.group(keep=True) as fl: TR.flames(S,hx,hy,hr*1.0,t,1.,0.,1.,26,None,.85)
        fl['tex'].build_mipmaps()
        with S.group(keep=True) as be: S.shader(BEND,dict(g=fl['tex'],c=(hx,-hy),r=hr,b=float(b),s=float(out*(1-.62*CANL(u)))))
        am=(.62-.5*dead,.50-.42*dead,.56-.42*dead)
        T=TR.tear(S,hx,hy,hr,t,glow=gl,behind=be,amb=am,ringw=1.6,band=1.25,spill=1.*(1-dead),opacity=1.) if False else TR.tear(S,hx,hy,hr,t,glow=gl,behind=be,amb=am,ringw=1.6,band=1.25,spill=1.*(1-dead))
        candle(S,fl,hx,hy,hr,u,1-dead)
    else: T=None
    w=2.3*k; dk=1-.92*sm(4.0,5.0,u); h=1.95*k; fx,fy=x,y+.10*k
    def body():
        S.sprite('assets/cut/s10/tower_back.png',x,y-.28*k,w=w,anchor=(.5,.08),tint=(.62*dk,.52*dk,.66*dk))
        if p<HIT-.01:      # the breath drags him over the stones: he leans back against it, his heels slide
            d=pick(p,[(0,0),(.625,.10),(.875,.10),(1.,.26),(1.25,.26),(1.375,.46),(1.625,.46),(1.75,.66),(2.,.80),(2.25,.95)]); CF.fool(S,fx+118*d,fy,h,t,[(-9.,'HEAD')],'shock',flip=True,look='right',wind=1.,rot=pick(p,[(0,0),(.5,6),(.875,10),(1.375,15),(1.75,20),(2.125,25)]),q=dict(fL=(-40-34*d,0),fR=(36+18*d,2),hy=16+16*d,sk=26*d,c1=-40*d),seed=3)
        else:
            _,ps,ro,dx,dy=[f for f in FALL if p>=HIT+f[0]-1e-6][-1]; ly=ps=='LIES'; ly and S.points([(fx+10,fy+4)],[(520,74)],(0,0,0,.62)); CF.fool(S,fx+dx*ks+(1.22*k if ly else 0),fy+dy*ks+(.11*k if ly else 0),h,t,ps,'shock' if p<4.1 else 'worry',flip=not ly,look=None if ly else 'right',wind=1.*float(blow(p,38.)),rot=ro,q=LYING if ly else None,seed=3,tint=(1.12*dk,1.08*dk,1.08*dk))
            if .74<p-HIT<1.12: v=p-HIT-.62; S.points([(fx-200+400*R('du',i)+(R('dv',i)-.5)*300*v,fy+10-(60+90*R('dw',i))*v*1.6) for i in range(30)],[34+60*R('dx',i) for i in range(30)],(.50,.38,.42,.42*(1-(v-.12)/.4)))
        S.sprite('assets/cut/s10/tower_front.png',x,y-.28*k,w=w,anchor=(.5,.08),tint=(.64*dk,.50*dk,.62*dk),shadow=.4,crop=(0,0,1,.8))
    if T is not None and T.glow>.02:
        with CF.lit_by(S,T,amb=(1.02*dk,.92*dk,1.0*dk),rim=6.): body()
    else: body()
F_CUT=13.5
CANDLE='''uniform sampler2D g; uniform vec2 c; uniform float r,l,k,t; vec4 image(vec2 p){ vec2 q=(p*540.-c)/r; if(abs(q.x)>4.||abs(q.y)>2.) return vec4(0.); float best=9.; vec2 lo=vec2(0.); vec2 a0=vec2(0.,-.55); for(int i=1;i<=24;i++){ float s=float(i)/24.; vec2 a1=vec2(-l*2.5*pow(s,1.55),-.55+(1.75-.95*l)*s+.07*sin(s*7.-t*17.)*s*l),e=a1-a0; float j=clamp(dot(q-a0,e)/dot(e,e),0.,1.); vec2 a=a0+e*j; a0=a1; s=(float(i)-1.+j)/24.; float w=.72*pow(max(1.-s,0.),.62)*(.55+.45*smoothstep(0.,.25,s)); float d=length((q-a)*vec2(1.,1.+.35*l))-w; if(d<best){ best=d; lo=vec2(dot(q-a,normalize(vec2(-e.y,e.x))),s); } } float px=1./r; float m=smoothstep(px*2.,-px*2.,best); if(m<=0.) return vec4(0.); vec2 u=((c+r*vec2(-lo.x*.9-.25*lo.y,.15+lo.y*.8))/540./vec2(R.x/R.y,1.)+1.)*.5; vec3 x=textureLod(g,u,0.).rgb; float f=.5+.5*sin(best*58.+lo.y*9.-t*6.); x=mix(x,x*vec3(.45,.35,.75),smoothstep(.55,.8,f)*.55); x=mix(x,vec3(1.05,1.,1.1),smoothstep(-.22,-.52,best)*(1.-lo.y*.7)); x=mix(x,vec3(.10,.03,.30),smoothstep(-.035,-.012,best)); return vec4(x,m*k); }'''
def CANL(u): v=u-HIT; return min(1.,v/.22)*(1-sm(1.05,1.5,v)) if 0<v<1.5 else 0.
def candle(S,fl,x,y,r,u,k):
    """the light of the hole is ONE flame now, and the blast bends it over to the left, out over the torn edge; then it stands up again and is the hole as before"""
    v=u-HIT
    if not 0<v<1.5: return
    l=CANL(u)*(.90+.10*math.sin(u*31)); S.shader(CANDLE,dict(g=fl['tex'],c=(x,-y),r=float(r),l=float(l),k=float(min(1.,v/.04)*(1-F.sm(1.15,1.5,v))*k),t=float(u)))
def plume(S,x,y,r,u,p,b,k):
    """what of the light hangs out of the hole and goes with the wind, like the flame of a candle"""
    if k<=.02 or b>0: return
    a=min(1.,abs(b))*k; n=26; i=np.arange(n); q=(i/n+u*1.6)%1.; sg=1 if b>0 else -1; X=x+sg*(r*.35+q*r*(1.5+1.3*abs(b))); Y=y+(np.modf(np.sin(i*12.99)*43758.5)[0]-.0)*r*.55*(1-q*.75)-abs(b)*r*.25*q*q*(-1 if b<0 else 1)
    c=np.where((i%2)[:,None]==0,np.array([[.95,.35,1.25]]),np.array([[.30,.80,1.35]])); S.points(np.stack([X,Y],1),np.stack([r*(.9-.3*q),r*.10*(1-q*.6)],1),np.concatenate([c,(np.sin(math.pi*q)*a*.55)[:,None]],1),rot=0.,blend='add')
# ---------------------------------------------------------------- the last window
def drawin(S,u,p,hx,hy):
    """the breath: long pen strokes from the whole land and sky, curved, that run together in the mouth of the horn"""
    b=breath(p)
    if b<.03 or p>=HIT-.02: return
    k=np.arange(150); r=lambda j:np.modf(np.abs(np.sin(k*12.9898+j*78.233)*43758.5453))[0]; life=.95; q=(u/life*(.8+.4*r(5))+r(1))%1.; a=math.pi+.42+(r(2)-.5)*1.7; d0=700+1050*r(3); sw=(r(4)-.5)*1.1
    def P(v): d=d0*(1-v)**1.35+6; an=a+sw*(1-v)*1.1+.35*(1-v)**2; return np.stack([hx+np.cos(an)*d,hy-np.sin(an)*d*.80],1)
    q=q**1.25; A=P(q); B=P(np.minimum(q+.018,1.)); D=B-A; L=np.hypot(D[:,0],D[:,1]); near=1-q; al=np.minimum(1,q*6)*F.sm(110.,330.,np.hypot(A[:,0]-hx,A[:,1]-hy))*b*.80; ln=np.minimum(340,60+L*5.2)*(.25+.75*near); S.points(A,np.stack([ln,3.+5.*near*r(6)],1),np.stack([1.12+0*q,1.0+0*q,.80+0*q,al],1),rot=np.degrees(np.arctan2(D[:,1],D[:,0])))
def rings(S,p,hx,hy):
    """the blast itself: rings out of the bell, as an engraver would draw a tone"""
    v=p-HIT
    if v<0 or v>1.5: return
    n=[]
    for i in range(7):
        w=v-i*.14
        if not 0<=w<.95 or i>4 and v>1.2: continue
        q=w/.95; d=60+1750*q**.8; m=46; a=math.pi+np.linspace(-1.,1.,m)*(.42+.42*q); j=6*np.sin(np.arange(m)*1.7+i)*q; X=hx+np.cos(a)*(d+j); Y=hy-np.sin(a)*(d+j)*.95+60*q*q; D=np.gradient(X),np.gradient(Y); al=(1-q)**1.1*np.sin(np.linspace(.06,1,m)*math.pi*.97)**.5*.85; [n.append(np.stack([X-g*(9+16*q),Y,np.hypot(*D)*3.4,(5+7*(1-q))+0*X,np.degrees(np.arctan2(D[1],D[0])),al*(1.,.7,.45)[g]],1)) for g in range(3)]
    if n: a=np.concatenate(n); S.points(a[:,:2],a[:,2:4],np.stack([a[:,5]*0+1.25,a[:,5]*0+.98,a[:,5]*0+.55,a[:,5]],1),rot=a[:,4])
    S.points([(hx-20,hy+4)],[(420,340)],(1.5,.75,.22,.60*max(0.,1-v/1.1)),blend='add')
LOOSE=('hat_flying','goose','pig','cloth_ghost','sheep1','kasa_flying_open','bundle','easel','star_pilgrim','umbrella_fish','swan','hurdy_gurdy','knee_house','lamb1','potlid_cape','tub','egg_fly','kk_drum_fish')
def loose(S,W,u,p,H):
    """what is not nailed down goes into the horn, spinning and getting smaller; the blast throws all of it out again"""
    rows=[]; N=[n for n in LOOSE if n in S.J]; k=int(p*8)
    for i in range(34):
        n=N[(i*5)%len(N)]; t0=.25+1.55*(i/34.)+.08*R('lt',i); q=(min(p,HIT)-t0)/.85; fl=S.J[n]['face']=='left'
        if p<HIT:
            if not 0<=q<1: continue
            A=np.array([-14+30*R('lx',i),.2+1.2*R('ly',i),15+9*R('lz',i)]); e=q**1.9; P=A*(1-e)+H*e; P[1]+=3.2*math.sin(math.pi*q)*(.3+R('la',i))*(1-q*.4); h=(1.5+.8*R('lh',i))*(1-.88*e); rows.append((n,*P,h,None,(200+260*R('lr',i))*q*q+10*(k%2),fl,(1.15,1.08,1.),1.,0))
        elif i<18:
            v=p-HIT-.02-.5*(i%9)/9.
            if not 0<=v<.9: continue
            D=np.array([-30-14*R('ox',i),-6+19*R('oy',i),-9-16*R('oz',i)]); P=H+D*v+np.array([0,-7*v*v,0]); h=.4+2.6*min(1,v*2.2); rows.append((n,*P,h,None,-560*v+i*50,fl,(1.15,1.08,1.),1.,0))
    return PL.one(S,W,rows) if rows else PL.one(S,W,[('statue',0,-99,0,.1,None,0,False,(1,1,1),0,0)])
def window(S,u,p):
    a=1. if p>=3.875 else .55
    if p<3.75 or p>=5.875: return
    x,y,h=-150,-250,158; W_='assets/cut/gags/window/'; K=h/760.; lean=-60 if p>=5.75 else -30 if p>=5.625 else 6*math.sin(p*9); lit=1. if p<5.75 else .45
    S.points([(x,y-h*.5)],[(640,520)],(.75,.36,.10,.30*a*lit),blend='add'); S.sprite(W_+'back.png',x,y,h=h,anchor=(.5,.98),bright=1.25*lit,opacity=a)
    S.windowman.draw(x+15,y-2,h*.60,t=p,pose=dict(head=-10 if p>=5.0 else 0),flip=False,face='calm',tint=(.42*lit,.24*lit,.20*lit),opacity=a,hide=[n for n in S.windowman.parts if n[:3] in('leg','shi')])
    S.sprite(W_+'candle.png',x-24,y-h*.07,h=h*.30,anchor=(.5,1),opacity=a,bright=lit); S.sprite(W_+'flame.png',x-24,y-h*.36,h=h*.19,anchor=(.5,.95),rot=lean,emit=1.6*a,opacity=a)
    S.sprite(W_+'front.png',x,y,h=h,anchor=(.5,.98),bright=.9*lit,opacity=a)
def sweeper(S,u,t):
    """R24: the stars lie on the ground; the one with the broom sweeps them into a heap; the last breath of the blast takes the heap; he looks at the broom"""
    if not 3.2<=u<5.3: return
    k=1-sm(4.75,5.2,u); gags.broom(S,-20,420,165,t,'sweep' if u<4.3 else 'look',heap='stars' if u<4.3 else None,opacity=min(1.,(u-3.2)*6),tint=(1.0*k,.88*k,.78*k))
    v=u-4.3
    if 0<=v<.7: [S.sprite(f'assets/cut/s10/star{i:02d}.png',70-(700+500*R('hx',i))*v,405-(380+300*R('hy',i))*v+700*v*v,h=38,rot=-600*v+i*30,tint=(1.4,1.2,.85),opacity=1-sm(.4,.7,v)) for i in range(12)]
def setup(S):
    S.land=build(S.J); S.bull=Puppet(S,'assets/cut/cast/bull'); [S.bull.parts[q].update(img=f'../../s10/clean_bull_{q}.png') for q in('body','head','horn','armR','legL','legR','tail')]
    S.windowman=Puppet(S,'assets/cut/cast/worrier'); gags.setup(S,'broom')
HOLD=2.25
def draw(S,u):
    t=u+F_CUT; u=u if u>=HIT else min(u*HIT/HOLD,HIT-.004); p=step(u)      # he has filled himself by HOLD and holds his breath: for half a second only the light of the hole moves
    if u>=DARK:
        S.camera(0,-60,0); S.shader('vec4 image(vec2 p){ return vec4(0.,0.,0.,1.); }',{})
        v=p-BACK
        if v>=0: TR.tear(S,0,-70,300,t,glow=1.,open=pick(v,[(0,.035),(.125,.012),(.25,.075),(.375,.05)]),amb=(.30,.24,.26),ring=0.,snap=0.,ringw=1.5,reach=1.5,spill=pick(v,[(0,.5),(.125,.2),(.25,.9),(.375,.5)]),shadow=0.)
        S.post.update(vig=.45,vcol=(0,0,0),bloom=.55,paper=.35,sat=1.06,contrast=1.07,expo=1.12); return
    W=S.W; F._NEAR=0.; sh=blowshake(u,p); pul=sm(.3,2.3,u)*(1-sm(HIT,HIT+.35,u)); W.look((CAM[0]+1.6*pul+sh[0]/38,CAM[1]+sh[1]/60,CAM[2]+3.6*pul+.8*sm(HIT+.3,DARK,u)),3.6*pul,keys(u,[(0,2.4),(HIT,6.2),(HIT+.3,3.4),(DARK,3.4)]),sh[2]-4.6*breath(u)); hz=-W.project((0,CAM[1],400.))[1]
    dk=sm(3.6,5.1,u); fire=1-sm(3.6,4.9,u); S.camera(0,0,0,1,W.roll); S.shader(SKYB,dict(hz=float(hz),g=float(fire*(1-.45*sm(HIT,HIT+.5,u))),k=1-.75*dk))
    H,(hx,hy)=hornat(S,W,p); stars(S,u,p,hx,hy,hz,False)
    dim=lambda c,m=.93:tuple(float(v*(1-m*dk)) for v in c); X,Z=0,0
    un=dict(stat=(0.,-99.,0.),statk=0.,B=BB,fogd=130.,hole=(-9.5,5.,8.,1.5*(1-sm(3.7,4.7,u))),amb=dim((.98,.88,.92)),low=dim((.34,.13,.02),1.),boat=(0.,0.,0.),wade=0.,road=0.,hotk=.40-.06*sm(HIT,HIT+.2,u),wide=1.,mayk=.9*(1-dk),skyc=dim((.16,.20,.34)),skyb=.8,skyg=1.1*fire)
    pos={}
    def bl(): S.camera(0,0,0,1,W.roll); pos['m']=bull(S,W,u,p); S.camera(0,0,0)
    def he(): S.camera(0,0,0,1,W.roll); left(S,W,u,p,t); S.camera(0,0,0)
    gd=(lambda X_,Z_:ground(X_,Z_)); W.frame(t if u>=HIT else F_CUT+u,gd,F.join(wind(S.land,W,u,p),smokes(S,W,u,p,H),loose(S,W,u,p,H),close(S,W,u,p,H)),mid=[(BULL[1]-W.C[2],bl),(7.2,he)],un=un)
    F.clean(S)
    if dk>0: S.camera(0,0,0); S.shader('uniform float k; vec4 image(vec2 p){ return vec4(0.,0.,.004,k); }',dict(k=float(dk*.80)))
    S.camera(0,0,0,1,W.roll); m=pos.get('m',(hx,hy)); drawin(S,u,p,*m); gale(S,u,*m); rings(S,p,*m); stars(S,u,p,hx,hy,hz,True); sweeper(S,u,t); window(S,u,p)
    S.post.update(vig=.45,vcol=(.10,.05,.10),bloom=.55,paper=.35,sat=1.06,contrast=1.07,expo=1.12*(1-.0*dk))
def blowshake(u,p):
    v=p-HIT; a=3+4*breath(u)
    if v>=0: k=int(v*8); a=dict(enumerate(((-40,14,-1.5),(26,-9,1.0),(-13,5,-.5)))).get(k); 
    if v>=0 and a is not None: return a
    a=a if v<0 else 8*(1-sm(.4,1.8,v)); return (a*math.sin(p*61),a*.6*math.cos(p*73),0.)
