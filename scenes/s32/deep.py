"""s32, 7c to 7e: the many-headed one, awe, the fall. The Form, its rays, the broken floor and the fall come from scenes/s12 (loaded here as X, not copied); its clock is `old`.
7c  rise()   wide: the hell sky goes, gold light comes up behind the land, he rises, all arms open; the thousands on the hills sit down row after row; every flame stands still
7d  awe()    near: his arms sink, the closed red gown slides off him; the grey child stands on the parapet
7e  fall_()  the floor gives way (X.edge_shot, X.falling with the gown as the heap and a red thread out of his sleeve)"""
import os,sys,math,importlib.util
HD=os.path.dirname(os.path.abspath(__file__)); P12=os.path.join(HD,'..','s12')
for q in (os.path.join(HD,'..','t_world'),P12):
    if q not in sys.path: sys.path.insert(0,q)
_s=importlib.util.spec_from_file_location('s12scene',os.path.join(P12,'scene.py')); X=importlib.util.module_from_spec(_s); _s.loader.exec_module(X)
from kit import *
from kit import flow as FL, gags, chaosfool as CF
from kit.tear import small
import numpy as np, skia
from scipy.interpolate import PchipInterpolator
import fall as FA, fool12 as F12
from form import Form
KD='assets/cut/s09/king/'; HP='assets/plates/hell3/'; PL=X.PL
C0,D0,E0,END=5.,10.,13.5,18.
def setup(S):
    S.form=Form(S); S.tex(X.A+'form/hair3.png'); S.hug=F12.load(S); S.star=S.tex('assets/cut/s13/parts/star.png'); S.tex('assets/cut/s32/parapet.png'); gags.setup(S,'child cloth')
    S.st=dict(np.load(PL+'stars.npz')); S.stw=dict(xy=np.concatenate([S.st['xy']+np.array([3134.*i,2050.*j]) for i in(-1,0,1) for j in(-3,-2,-1,0,1)]),**{k:np.tile(S.st[k],15) for k in('sz','ph','ro')})
    for f in [PL+f for f in('blue.jpg','sun0.png','sun1.png','dome.png')]+[X.A+f'ftower_{n}.png' for n in('front','back')]+[KD+f'{n}.png' for n in('gown','slU','slF','slU2','slF2')]+[HP+'far.png',HP+'sky.jpg']: S.tex(f)
    names=FL.pickn(None,None,'wild',None,130,4); S.crowd=FL.cast(S,names=[n for n in names if n not in FL.HEADS],size='far'); S.crowdm=FL.cast(S,names='in_pink_asura vigne_wing div_spotted kk_frog_lamp hat_devil cn_table_head moon_bird vigne_hook kk_hat_frog griet nest_owl jp_ibaraki_flying in_green_asura hs_yellow_sitter kk_ringstaff_bird div_orange_skirt strap_head rk_headache tr_jinn_green'.split(),size='near')
    S.flame=S.tex(flame_(),key='s32flame')
def flame_():
    y,x=np.mgrid[0:128,0:48].astype(float); u=(x-23.5)/24; v=y/127; w=np.where(v>.68,np.sqrt(np.clip(1-((v-.68)/.32)**2,0,1)),np.clip(v/.68,0,1)**1.5)*.62; a=np.clip((w-np.abs(u))/.10,0,1); c=np.clip((w*.55-np.abs(u))/.2,0,1); o=np.zeros((128,48,4)); o[...,0]=255; o[...,1]=150+105*c; o[...,2]=40+170*c; o[...,3]=255*a; return o.astype(np.uint8)
# ------------------------------------------------------------------ 7c
GOLD=(1.,.72,.30)
def rot(t):
    """scene time -> the clock of the Form in s12: 13.375 nothing, 17.5 he stands whole, 20.0 to 21.35 the arms"""
    return float(np.interp(t,[C0+.15,C0+2.35,C0+2.45,C0+4.15,D0],[13.4,17.5,20.0,21.6,22.2]))
CAMZ=lambda t:lerp(1.30,1.06,smoother(prog(t,C0,C0+3.6)))
def glow(S,t):
    """the light he brings: behind the land at first, then behind his shoulders"""
    k=lerp(1.,0.,smooth(prog(t,C0+1.4,C0+3.2))); c=S.cam; z=c[3]
    S.points([(0,250)],np.array([[3300.,1500.]]),(1.10,.50,.12,.56*k*smooth(prog(t,C0-.2,C0+.3))),blend='add'); S.points([(0,280)],np.array([[1200.,480.]]),(1.15,.66,.22,.30*k),blend='add')
    S.points([(0,60)],np.array([1500.]),(1.10,.62,.16,.36*smooth(prog(t,C0+1.6,C0+4.2))),blend='add')
def crown_of_hands(S,t,to):
    """a third, far ring of open hands behind the others: it runs out of the picture"""
    F=S.form; k=X.K0; f=dict(flat=.62,flatcol=(.10,.15,.30),shadow=.3,shadow_off=(3,8),shadow_blur=14)
    for sg in(-1,1):
        cx,cy=sg*F.CX*k,X.HY+(F.CY-F.YH)*k
        for i in range(8):
            w=prog(to,20.75+i*.05,21.4+i*.05)
            if w>0: u=back_out(w,1.1); F.long_hand(cx,cy,sg,math.radians(3.+7.4*i-20*(1-u)),(2660-1300*(1-u))*k,k*1.12,**{**f,'tint':((1.4,1.05,.72),(1.5,.72,.42),(1.2,1.2,1.2),(1.45,1.12,.45),(1.,1.12,.52))[(i*2+(sg>0))%5]})
def rise(S,t):
    p=step(t); z=CAMZ(t); to=rot(t); S.camera(0,lerp(60,0,smoother(prog(t,C0,C0+3.6))),0,z); main=list(S.cam)
    S.sprite(HP+'sky.jpg',-560,250,w=3700,bright=.8,sat=.9); glow(S,t)      # hell's sky, the last of its red
    X.formcam=lambda S_,m,t_:S_.camera(0,-34,0,1.12+.5*(z-1.06))
    def between():
        a=smooth(prog(t,C0+2.6,C0+4.2)); S.sprite(PL+'sun0.png',0,X.HY-60,w=2650,opacity=.75*a,bright=1.7,gild=.8,rot=2.5-(t-7)*.25); c=list(S.cam); S.camera(*main); glow(S,t); S.camera(*c); crown_of_hands(S,t,to)
    X.form(S,to,t,hole=between); S.camera(*main)
    a=smooth(prog(t,C0+.6,C0+2.4)); hx,hy,hr=lerp(700,790,a),lerp(-300,-408,a),lerp(120,84,a); X.far_hole(S,hx,hy,hr,t-END,a)
    land(S,t,p)
HILLS=[ # contour far to near; colour, height of the figures, rows, way down, number
 dict(P=[(-1300,232),(-900,205),(-600,262),(-300,318),(0,340),(300,318),(620,255),(900,200),(1300,225)],col=(.075,.055,.085),h=(22,36),rows=6,dy=120,n=560,s=1,ink=.30,tint=(.36,.33,.44)),
 dict(P=[(-1300,350),(-900,352),(-560,392),(-250,455),(0,475),(250,452),(560,385),(900,345),(1300,340)],col=(.045,.032,.055),h=(58,84),rows=3,dy=95,n=150,s=2,ink=.42,tint=(.32,.27,.35)),
 dict(P=[(-1300,480),(-800,500),(-400,560),(0,610),(400,556),(800,492),(1300,470)],col=(.022,.016,.030),h=(170,250),rows=1,dy=60,n=19,s=3,ink=.30,tint=(.30,.24,.31))]
def sat(t,f):
    """0..1 how far row f (0 far .. 1 near) has sat down; the wave runs from the near ones to the far ones"""
    return smooth(prog(t,C0+.9+1.3*(1-f),C0+1.5+1.3*(1-f)))
def hillpath(xs,ys): 
    q=skia.Path(); q.moveTo(-1300,720); [q.lineTo(float(a),float(b+3*math.sin(a*.05)+2*math.sin(a*.13))) for a,b in zip(xs,ys)]; q.lineTo(1300,720); q.close(); return q
def land(S,t,p):
    up=smooth(prog(t,C0+.2,C0+2.2)); LT=FL.night(dir=(0.,-1.),key=tuple(v*lerp(.35,1.,up) for v in(1.5,1.02,.50)),amb=(.20,.17,.24),rim=tuple(v*lerp(.4,1.,up) for v in(6.5,4.2,1.6)),fog=(.20,.10,.08),torch=0.,shadow=.0,unify=.45)
    for i,H in enumerate(HILLS):
        if i==1: tower(S,0,300,.80,t,p)
        if i==2 and t>C0+.6: gags.cloth(S,-600,470,112,t,'sink',u=clamp((p-C0-2.)/2.),tint=(.60,.62,.52),shadow=0)
        P=np.array(H['P'],float); xs=np.linspace(-1300,1300,90); ys=np.interp(xs,P[:,0],P[:,1]); ys=np.convolve(np.pad(ys,6,'edge'),np.ones(13)/13,'valid')
        n=H['n']; R=H['rows']; k=np.arange(n); row=k%R; f=row/max(1,R-1); u=((k//R+.5*(row%2)+.35*(FL.hsh(k,3)-.5))/(n//R))%1; x=-1250+2500*u; h=(H['h'][0]+(H['h'][1]-H['h'][0])*f)*(.88+.30*FL.hsh(k,i+1)); y=np.interp(x,xs,ys)+H['dy']*f+h*.10
        crew=S.crowd if i<2 else S.crowdm; who=(k*7+k//len(crew)+i*31)%len(crew); s=np.array([sat(p-.04*(FL.hsh(j,5)-.5)*8,(i+.5*ff)/2.5) for j,ff in zip(k,f)]); keep=(np.abs(x)>(150 if i==1 else 60 if i==2 else 0)); y=y+h*(.46 if i<2 else .34)*s
        for r in range(R):
            j=k[(row==r)&keep]
            S.draw2d(lambda c,r=r:(c.drawPath(hillpath(xs,ys+H['dy']*r/max(1,R-1)-(6 if r==0 else 0)),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*[v*(1-.10*r) for v in H['col']],1)))),key=f'hill{i}_{r}',w=2700,h=1450,add=(.05*up,.030*up,.010*up) if r==0 else (0,0,0)) if r==0 or i<2 else None
            FL.draw_(S,crew,who[j],x[j],y[j],h[j],0.,np.where(x[j]<0,1.,-1.)*crew.face[who[j]],0.,0.,.0,'still','foot',0.,1.,H['tint'],H['ink'],1.,0.,LT,shadow=0)
            m=j[FL.hsh(j,11)<(.13,.17,.22)[i]]
            if len(m)==0: continue
            q=1-smooth(prog(p,C0,C0+.5)); fx=x[m]+h[m]*.30; fy=y[m]-h[m]*(1.0 if i<2 else .95); fh=h[m]*(.50,.36,.24)[i]*(1+.35*q*np.sin(p*19+m*3.)); S.points(np.stack([fx,fy],1),fh*5,(.42,.20,.05,.35),blend='add'); S.points(np.stack([fx,fy],1),np.stack([fh*.375,fh],1),(1.9,1.5,1.0,.95),rot=q*22*np.sin(p*15+m*2.),img=S.flame)
def rimmed(S,g,dark=(.34,.26,.30),rim=(1.7,1.05,.38),d=1.6):
    """a dark thing before the light: a thin gold edge at the top and the sides, the rest nearly black"""
    for dx,dy in((0,-d),(-d*.5,-d*.6),(d*.5,-d*.6)): S.layer_sprite(g,dx,dy,1920,screen=True,flat=1.,flatcol=rim)
    S.layer_sprite(g,0,0,1920,screen=True,tint=dark)
def tower(S,x,y,s,t,p,him=True):
    k=292/792*s; w=292*s; yy=y+(18-182*292/792)*s; lit=smooth(prog(t,C0+1.2,C0+3.)); dk=tuple(lerp(a,b,lit) for a,b in zip((.20,.13,.14),(.62,.50,.50)))
    with S.group(keep=True) as g:
        S.sprite(X.A+'ftower_back.png',x,yy,w=w,anchor=(393/792,0))
        if him: CF.fool(S,x+6*s,y+26*s,170*s,t,'BACK' ,'wonder',comp='R',wind=.05,shake=.3)
        S.sprite(X.A+'ftower_front.png',x,yy,w=w,anchor=(393/792,0))
    rimmed(S,g,dk)
# ------------------------------------------------------------------ 7d
AX_,AY_,AH=-560.,1240.,1500.
ACAM=(-72.,-26.,0.,1.96)
SINK,SLIDE=D0+.625,D0+1.375
HEADP=('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown')
# how far the gown has slid, pose by pose, in the pixels of his chest: (left shoulder, right shoulder, folds)
GL=[(0,0,0.),(130,16,.3),(262,70,.6),(280,190,.85),(286,274,1.),(292,288,1.),(420,380,1.),(640,590,1.),(930,880,1.),(1280,1240,1.),(1700,1660,1.),(2200,2200,1.)]
def gown(S,M,F,Mall,v,lum,p):
    """the closed gown of the king on him: a sheet of cloth on his chest and hips, and two empty sleeves on his arms. It slides: one shoulder, the other, hangs on his elbows, goes down"""
    dl,dr,c=GL[max(0,min(v,len(GL)-1))]; n,m=40,17; vv=np.linspace(0,1,n)[:,None]; u=np.linspace(0,1,m)[None]
    X=u*1256+c*30*np.sin(vv*20+u*3.)*(1-vv)-(u-.5)*c*60*np.exp(-vv*6.); Y=vv*1950*(1-.08*c)+dl*(1-u)+dr*u+c*46*np.sin(u*9+vv*4)*(1-vv)+c*120*(4*u*(1-u))*np.exp(-vv*8.)
    hang=np.clip(vv-.44,0,1); X=X+(u-.5)*hang*(260+520*c)+np.sin(p*5+vv*5)*18*hang; SX=(X-587)*1.03*1.10+328; SY=(Y-51)*1.03+97; x=M[0,0]*SX+M[0,1]*SY+M[0,2]; y=M[1,0]*SX+M[1,1]*SY+M[1,2]
    sh=1.-.55*c*(.5-.5*np.cos(vv*20+u*3.+.7))*np.exp(-vv*1.6)*np.ones_like(u)+.10*np.sin(u*9+2)*hang
    G=np.stack([x,y],-1); S.mesh(KD+'gown.png',G+np.array([9.,14.]),shade=np.zeros(G.shape[:2]),opacity=.35); S.mesh(KD+'gown.png',G,shade=sh,tint=lum)
def sleeves(S,F,Mall,v,lum,s,back):
    """on his arms at first; when the gown slides they come off his arms and hang from its shoulders, empty (drawn behind it)"""
    dl,dr,c=GL[max(0,min(v,len(GL)-1))]
    for sd,arm,fore,wr,d,pic,sg in(('R','armR','foreR',(218.5,405.),dr,'2',-1),('L','armL','foreL',(201.,405.),dl,'',1)):
        off=v>=3 or (v==2 and sd=='L')
        if off!=back: continue
        a=np.array(F.point(Mall,arm,*F.parts[arm]['pivot'])); b=np.array(F.point(Mall,fore,*F.parts[fore]['pivot'])); w=np.array(F.point(Mall,fore,*wr)); dn=lambda P,Q:math.degrees(math.atan2((Q-P)[1],(Q-P)[0]))-90
        kw=dict(tint=lum,shadow=.35,shadow_off=(6,9),shadow_blur=10); L=float(np.hypot(*(b-a)))
        if off: a=a+np.array([sg*26.,d*s*1.03+44]); r=-sg*(48+10*math.sin(v*1.7)); q=math.radians(r+90); b=a+np.array([math.cos(q),math.sin(q)])*L*.55; S.sprite(KD+f'slF{pic}.png',*b,scale=s*1.1,rot=r*.4,anchor=(.5,112/460),**kw); S.sprite(KD+f'slU{pic}.png',*a,scale=s*1.05,rot=r,anchor=(.5,130/550),sy=.55,**kw); continue
        dirn=(b-a)/max(1,L); o=dirn*d*s*.6; S.sprite(KD+f'slF{pic}.png',*(b+o),scale=s*1.12,rot=dn(b,w),anchor=(.5,112/460),**kw); S.sprite(KD+f'slU{pic}.png',*(a+o),scale=s*1.10,rot=dn(a,b),anchor=(.5,130/550),sy=max(.75,L/(300*s*1.1)),**kw)
CHX,CHY,CHH=-150.,398.,176.
def awe(S,t):
    p=step(t); S.camera(0,0,0,1); X.form(S,21.45+.05*prog(t,D0,E0),t,cam=ACAM,hole=lambda:X.far_hole(S,842,-398,86,t-END)); S.camera(0,0,0,1)
    lum=(1.10,1.02,.94); F=S.hug; v=int(math.floor((p-SLIDE)*8+.01))
    S.sprite('assets/cut/s32/parapet.png',-152,372,w=1230,anchor=(.468,0),tint=(.70,.62,.62),shadow=.5,shadow_off=(0,-6),shadow_blur=26,edge=.6)
    if v<8: gags.child(S,CHX,CHY,CHH,t,'near',flip=True)
    u=smooth(prog(p,SINK,SINK+.5)); q=dict(F12.HUG,torso=lerp(4,9,u),head=lerp(13,19,u),TL=12,KY=lerp(-6,640,u),KX=lerp(520,470,u),KG=lerp(-6,4,u),HT=5*math.sin(p*1.7)); pq={**F12.rig(F,q),**X.AWEM}
    M=F.solve(AX_,AY_,AH,pose=pq,flip=True,jitter=0.,seed=5,t=t); kw=dict(t=t,swap=dict(eyes='up',mouth='o'),flip=True,pose=pq,robe=False,jitter=0,lum=lum); on=v<len(GL)-1; front=HEADP+((COMP+('handR','q_F')) if v<3 else ())
    F12.draw(S,F,AX_,AY_,AH,q,'wonder',hide=front,shadow=.45,shadow_off=(12,18),shadow_blur=22,rim=.45,**kw)
    if on: sleeves(S,F,M,v,lum,AH/3130.,True); gown(S,M['torso'],F,M,v,lum,p); sleeves(S,F,M,v,lum,AH/3130.,False)
    F12.draw(S,F,AX_,AY_,AH,q,'wonder',hide=tuple(n for n in F.parts if n not in front),shadow=.35,shadow_off=(6,12),shadow_blur=16,rim=.45,**kw)
COMP=('k_A','k_B','k_J')
_heap=X.heap
def heap(S,t,p):
    """the red gown where it fell, its empty sleeves out to both sides"""
    kw=dict(z=X.ZT,tint=(.92,.84,.84),shadow=.4,shadow_off=(1,2),shadow_blur=3)
    S.sprite(KD+'slF.png',X.TX-34,X.TY+17,h=27,rot=98,**kw); S.sprite(KD+'slF2.png',X.TX+27,X.TY+20,h=27,rot=-104,**kw)
    f=S.mesh; S.mesh=lambda img,*a,**k:f(KD+'gown.png' if 'robe' in str(img) else img,*a,**k)
    try: _heap(S,t,p)
    finally: del S.mesh
X.heap=heap
_fd=F12.draw
def _keep(S,F,*a,**k): M=_fd(S,F,*a,**k); S.lastM=M; return M
F12.draw=_keep
BREAK=30.3
def thread(S,o,t,p):
    """the loose red end in the sleeve of the hand he stretches out: it runs out while he falls, up to the hole. It breaks when the star flashes"""
    if o<X.TIPS or o>30.85: return
    from kit.page import thread as silk
    F=S.hug; po=X.TIPS+max(0.,o-X.TIPS); hx,hy,hr=FA.hole(o); E_=np.array([hx-.55*hr,hy+.62*hr]); W=np.array(F.point(S.lastM,'foreL',201,372)) if o<30.2 else np.array(FA.S1,float)
    k=smooth(prog(o,X.TIPS,X.TIPS+.75)); d=E_-W; L=float(np.hypot(*d)); n=np.array([-d[1],d[0]])/max(L,1); sl=lerp(.30,.055,smooth(prog(o,X.TIPS,29.4))); u=np.linspace(0,1,26)[:,None]
    P=W+d*u+n*(L*sl*np.sin(u*math.pi*2.2+t*1.3)*np.sin(u*math.pi)*1.1)+np.array([0,1.])*(L*sl*.6*np.sin(u*math.pi)); w=lerp(9.,2.2,smooth(prog(o,X.TIPS,29.6)))
    if o<BREAK: P=P[:max(2,int(26*k))] if k<1 else P; silk(S,[tuple(q) for q in P],width=w,shadow=.3)
    else: v=prog(o,BREAK,30.85); i=int(24*smooth(v)); Q=P[i:]; Q=Q+n*(np.sin(np.linspace(0,7,len(Q)))[:,None]*22*(1-np.linspace(0,1,len(Q))[:,None])*min(1,v*4)); silk(S,[tuple(q) for q in Q],width=w,shadow=0.,opacity=1-smooth(prog(v,.7,1.)))
def fall_(S,t): 
    o=old(t); po=old(step(t))
    if o>=X.I0: X.falling(S,o,po)
    else: X.edge_shot(S,o,po)
    S.camera(0,0,0,1); thread(S,o,t,po)
_old=PchipInterpolator([E0,14.0,14.5,14.625,15.05,17.3,END],[25.5,26.0,26.75,26.875,27.375,30.28,31.0])
def old(t): return float(_old(min(max(t,E0),END)))
