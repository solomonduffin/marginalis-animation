"""s32, 7c to 7e: the many-headed one, awe, the fall. The Form, its rays, the broken floor and the fall come from scenes/s12 (loaded here as X, not copied); its clock is `old`.
7c  rise()   wide: the hell sky goes, gold light comes up behind the land, he rises, all arms open; the thousands on the hills sit down row after row; every flame stands still
7d  awe()    near: his arms sink, the closed red gown slides off him; he looks down at himself in his own clothes; then up again
7e  fall_()  the floor gives way (X.edge_shot, X.falling with the gown as the heap and a red thread out of his sleeve)"""
import os,sys,math,importlib.util
HD=os.path.dirname(os.path.abspath(__file__)); P12=os.path.join(HD,'..','s12')
for q in (os.path.join(HD,'..','t_world'),P12):
    if q not in sys.path: sys.path.insert(0,q)
_s=importlib.util.spec_from_file_location('s12scene',os.path.join(P12,'scene.py')); X=importlib.util.module_from_spec(_s); _s.loader.exec_module(X)
from kit import *
from kit import flow as FL, gags, chaosfool as CF
from kit.tear import small
from kit.engine import ROOT
import numpy as np, skia
from scipy.interpolate import PchipInterpolator
import fall as FA, fool12 as F12
from form import Form
KD='assets/cut/s09/king/'; HP='assets/plates/hell3/'; PL=X.PL
C0,D0,E0,END=5.75,9.125,13.25,18.
NEW='assets/cut/s32/form/'          # cleaner pictures of the Form (bake_form.py)
NOW=[0.]                             # the clock of this scene, for the parts that only know the clock of s12
def setup(S):
    for n in [f'x_{a}' for a in 'L2 L3 L5 L8 L6 R11 R4 R5 R3 R6 R7 R10 R8'.split()]+['hair2','hair3','body2']: S._texs[os.path.normpath(os.path.join(ROOT,X.A+'form/'+n+'.png'))]=S.tex(NEW+n+('d' if n[0]=='h' else '')+'.png')
    S.form=Form(S)
    for n in [n for n in S.form.P if n[0]=='h' and n[1].isdigit()]: S.tex(NEW+f'half_{n}.png'); S.tex(NEW+f'shut_{n}.png')
    S.tex(NEW+'deco.png')
    S.tex(X.A+'form/hair3.png'); S.hug=F12.load(S); S.star=S.tex('assets/cut/s13/parts/star.png'); S.tex('assets/cut/s32/parapet.png'); S.tex('assets/cut/s32/slip.png'); S.tex('assets/cut/s32/horn.png')
    S.st=dict(np.load(PL+'stars.npz')); S.stw=dict(xy=np.concatenate([S.st['xy']+np.array([3134.*i,2050.*j]) for i in(-1,0,1) for j in(-3,-2,-1,0,1)]),**{k:np.tile(S.st[k],15) for k in('sz','ph','ro')})
    for f in [PL+f for f in('blue.jpg','sun0.png','sun1.png','dome.png')]+[X.A+f'ftower_{n}.png' for n in('front','back')]+[KD+f'{n}.png' for n in('gown','slU','slF','slU2','slF2')]+[HP+'far.png',HP+'sky.jpg']: S.tex(f)
    names=FL.pickn(None,None,'wild',None,130,4); S.crowd=FL.cast(S,names=[n for n in names if n not in FL.HEADS],size='far'); S.crowdm=FL.cast(S,names='in_pink_asura vigne_wing div_spotted kk_frog_lamp hat_devil cn_table_head moon_bird vigne_hook kk_hat_frog griet nest_owl jp_ibaraki_flying in_green_asura hs_yellow_sitter kk_ringstaff_bird div_orange_skirt strap_head rk_headache tr_jinn_green'.split(),size='near')
    S.flame=S.tex(flame_(),key='s32flame')
# he breathes; and when the hand goes up to him, all his faces shut their eyes, row after row, from the top down (bake_lids.py: half, shut)
LONG=.5          # the quiet look at himself lasts half a second longer: the clock of awe() runs to E0+LONG, that of the fall begins at E0
BLINK=D0+3.125+LONG
_heads=Form.heads
def heads(s,x,y,k,u,fx):
    t=NOW[0]; y=y+3.4*math.sin(2*math.pi*(t-8.6)/4.4)*smooth(prog(t,8.,9.4))*(1-smooth(prog(t,14.2,14.7))); S=s.S
    if t>8.: S.draw2d(lambda c:c.drawOval(skia.Rect.MakeXYWH(-52,-26,104,52),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.045,.080,.250,1),ImageFilter=skia.ImageFilters.Blur(2.,2.))),key='neck32',x=x+2,y=y-226,w=120,h=66,res=4,opacity=smooth(prog(t,8.,8.6)))          # night under the lowest chin, not lilac
    for n in s.P:
        if n[0]=='h' and n[1].isdigit(): v=t-BLINK-.125*int(n[1])-.02*(0 if n[2]=='C' else int(n[3:])+1); s.im[n]=(X.A+'form/' if v<0 else NEW+('half_' if v<.12 else 'shut_'))+n+'.png'
    _heads(s,x,y,k,u,fx)
Form.heads=heads
# the small faces, the moon and the bow lie on the hair, over the stars (bake_deco.py); in the fall they go: there is only night
_part,_arm_at=Form.part,Form.arm_at
def part(s,n,x,y,k,**fx):
    if n=='hair': s.at=(x,y,k)
    _part(s,n,x,y,k,**fx)
def arm_at(s,n,*a,img=None,**fx):
    if img=='w_R0':
        o=1-smooth(prog(NOW[0],14.9,15.5))
        if o>0: h=s.im['hair']; s.im['hair']=NEW+'deco.png'; _part(s,'hair',*s.at,**{**{q:fx[q] for q in('flat','flatcol','bright','sat') if q in fx},'opacity':o}); s.im['hair']=h
    _arm_at(s,n,*a,img=img,**fx)
Form.part,Form.arm_at=part,arm_at
# the far arms: no stamp. Each has its own length, angle and colour, and two of three hold something
FAR=dict(L=['L2','H','R6','L3','H','R8','L7','L1','H'],R=['R4','L6','H','R7','R3','H','L5','R6','H'])
TINTS=((1.5,.72,.42),(1.45,1.12,.45),(1.2,1.2,1.2),(1.0,1.12,.52),(1.4,1.05,.72))
def far_arm(s,cx,cy,sg,n,E,r,k,**fx):
    """arm n with what it holds, its hand at r from the centre"""
    if n=='H': s.long_hand(cx,cy,sg,E,r,k,**fx); return
    mir=(n[0]=='L')==(sg>0); q=s.P[n]['pivot']; h=s.hand[n]; vx,vy=(h[0]-q[0])*(-1 if mir else 1),h[1]-q[1]; dx,dy=sg*math.cos(E),-math.sin(E); L=math.hypot(vx,vy); fx={**fx,'tint':tuple(lerp(1.,v,.35) for v in fx.get('tint',(1,1,1)))}; r=r+330*k-L*k*1.15
    s.arm_at(n,cx+dx*r,cy+dy*r,k*1.15,math.degrees(math.atan2(dy,dx)-math.atan2(vy,vx)),mir,**fx)
def halo(s,x,y,k,t,T0,gap,dur,fx,cols):
    for sg in(-1,1):
        cx,cy=x+sg*s.CX*k,y+(s.CY-s.YH)*k
        for i in range(9):
            w=prog(t,T0+i*gap,T0+i*gap+dur)
            if w>0: u=back_out(w,1.1); j=i+9*(sg>0); far_arm(s,cx,cy,sg,FAR['R' if sg>0 else 'L'][i],math.radians(5.6+6.6*i+3.4*(rnd('fa',j)-.5)-20*(1-u)+.4*math.sin(NOW[0]*.8-i*.7)),(1960+260*rnd('fr',j)-1300*(1-u))*k,k*(.94+.16*rnd('fk',j)),**{**fx,'tint':TINTS[(i*2+(sg>0))%5]})
Form.halo=halo
def flame_():
    y,x=np.mgrid[0:128,0:48].astype(float); u=(x-23.5)/24; v=y/127; w=np.where(v>.68,np.sqrt(np.clip(1-((v-.68)/.32)**2,0,1)),np.clip(v/.68,0,1)**1.5)*.62; a=np.clip((w-np.abs(u))/.10,0,1); c=np.clip((w*.55-np.abs(u))/.2,0,1); o=np.zeros((128,48,4)); o[...,0]=255; o[...,1]=150+105*c; o[...,2]=40+170*c; o[...,3]=255*a; return o.astype(np.uint8)
# ------------------------------------------------------------------ 7c
GOLD=(1.,.72,.30)
def rot(t):
    """scene time -> the clock of the Form in s12: 13.375 nothing, 17.5 he stands whole, 20.0 to 21.35 the arms"""
    return float(np.interp(t,[C0+.15,C0+2.25,C0+2.27,C0+3.12,D0],[13.4,17.5,20.0,21.6,21.75]))
CAMZ=lambda t:lerp(1.30,1.06,smoother(prog(t,C0,C0+3.4)))
def glow(S,t):
    """the light he brings: behind the land at first, then behind his shoulders"""
    k=lerp(1.,0.,smooth(prog(t,C0+1.4,C0+3.2))); c=S.cam; z=c[3]
    S.points([(0,250)],np.array([[3300.,1500.]]),(1.10,.50,.12,(.30+.26*smooth(prog(t,C0+.4,C0+1.1)))*k),blend='add'); S.points([(0,280)],np.array([[1200.,480.]]),(1.15,.66,.22,.22*k),blend='add')
    S.points([(0,60)],np.array([1500.]),(1.10,.62,.16,.36*smooth(prog(t,C0+1.6,C0+3.3))),blend='add')
def crown_of_hands(S,t,to):
    """a third, far ring of open hands behind the others: it runs out of the picture"""
    F=S.form; k=X.K0; f=dict(flat=.60,flatcol=(.10,.15,.30),shadow=.3,shadow_off=(3,8),shadow_blur=14); W='R7 H L1 R3 H L8 R4 H H L3 R6 H L7 R8 H L2'.split()
    for sg in(-1,1):
        cx,cy=sg*F.CX*k,X.HY+(F.CY-F.YH)*k
        for i in range(8):
            w=prog(to,20.75+i*.05,21.4+i*.05); j=i+8*(sg>0)
            if w>0: u=back_out(w,1.1); far_arm(F,cx,cy,sg,W[j],math.radians(3.+7.4*i+4.*(rnd('ca',j)-.5)-20*(1-u)+.4*math.sin(t*.7-i*.6)),(2500+330*rnd('cr',j)-1300*(1-u))*k,k*(1.02+.2*rnd('ck',j)),**{**f,'tint':TINTS[(i*3+(sg>0))%5]})
def rise(S,t):
    NOW[0]=t; p=step(t); z=CAMZ(t); to=rot(t); S.camera(0,lerp(60,0,smoother(prog(t,C0,C0+3.4))),0,z); main=list(S.cam)
    S.sprite(HP+'sky.jpg',-560,250,w=3700,bright=.8,sat=.9); glow(S,t)      # hell's sky, the last of its red
    X.formcam=lambda S_,m,t_:S_.camera(0,-34,0,1.12+.5*(z-1.06))
    def between():
        a=smooth(prog(t,C0+2.3,C0+3.3)); S.sprite(PL+'sun0.png',0,X.HY-60,w=2650,opacity=.75*a,bright=1.7,gild=.8,rot=2.5-(t-7)*.25); c=list(S.cam); S.camera(*main); glow(S,t); S.camera(*c); crown_of_hands(S,t,to)
    X.form(S,to,t,hole=between); S.camera(*main)
    a=smoother(prog(t,C0+.2,C0+1.7)); b=math.sin(math.pi*a); hx,hy,hr=lerp(2,790,a),lerp(196,-408,a)-90*b,math.exp(lerp(math.log(168),math.log(84),a)); X.far_hole(S,hx,hy,hr,t-END,.55+.45*a)
    land(S,t,p)
HILLS=[ # contour far to near; colour, height of the figures, rows, way down, number
 dict(P=[(-1300,232),(-900,205),(-600,262),(-300,318),(0,340),(300,318),(620,255),(900,200),(1300,225)],col=(.075,.055,.085),h=(22,36),rows=6,dy=120,n=560,s=1,ink=.30,tint=(.36,.33,.44)),
 dict(P=[(-1300,350),(-900,352),(-560,392),(-250,455),(0,475),(250,452),(560,385),(900,345),(1300,340)],col=(.045,.032,.055),h=(58,84),rows=3,dy=95,n=150,s=2,ink=.34,tint=(.44,.36,.42)),
 dict(P=[(-1300,480),(-800,500),(-400,560),(0,610),(400,556),(800,492),(1300,470)],col=(.022,.016,.030),h=(170,250),rows=1,dy=60,n=23,s=3,ink=.20,tint=(.62,.47,.50))]
def sat(t,f):
    """0..1 how far row f (0 far .. 1 near) has sat down; the wave runs from the near ones to the far ones"""
    return smooth(prog(t,C0+.9+1.3*(1-f),C0+1.5+1.3*(1-f)))
def hillpath(xs,ys): 
    q=skia.Path(); q.moveTo(-1300,720); [q.lineTo(float(a),float(b+3*math.sin(a*.05)+2*math.sin(a*.13))) for a,b in zip(xs,ys)]; q.lineTo(1300,720); q.close(); return q
def land(S,t,p):
    up=smooth(prog(t,C0+.2,C0+2.2)); LT=FL.night(dir=(0.,-1.),key=tuple(v*lerp(.35,1.,up) for v in(1.9,1.30,.62)),amb=(.30,.25,.34),rim=tuple(v*lerp(.4,1.,up) for v in(6.5,4.2,1.6)),fog=(.20,.10,.08),torch=0.,shadow=.0,unify=.45)
    for i,H in enumerate(HILLS):
        if i==1: tower(S,0,300,.80,t,p)
        P=np.array(H['P'],float); xs=np.linspace(-1300,1300,90); ys=np.interp(xs,P[:,0],P[:,1]); ys=np.convolve(np.pad(ys,6,'edge'),np.ones(13)/13,'valid')
        n=H['n']; R=H['rows']; k=np.arange(n); row=k%R; f=row/max(1,R-1); u=((k//R+.5*(row%2)+.35*(FL.hsh(k,3)-.5))/(n//R))%1; x=-1250+2500*u
        if i==2: x[:3]=(-112,6,118)
        h=(H['h'][0]+(H['h'][1]-H['h'][0])*f)*(.88+.30*FL.hsh(k,i+1)); y=np.interp(x,xs,ys)+H['dy']*f+h*.10
        crew=S.crowd if i<2 else S.crowdm; who=(k*7+k//len(crew)+i*31)%len(crew); s=np.array([sat(p-.04*(FL.hsh(j,5)-.5)*8,(i+.5*ff)/2.5) for j,ff in zip(k,f)]); keep=np.ones(n,bool); y=y+h*(.46 if i<2 else .34)*s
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
    k=292/792*s; w=292*s; yy=y+(18-182*292/792)*s; lit=smooth(prog(t,C0+1.2,C0+3.4)); dk=tuple(lerp(a,b,lit) for a,b in zip((.20,.13,.14),(.98,.80,.76)))
    with S.group(keep=True) as g:
        S.sprite(X.A+'ftower_back.png',x,yy,w=w,anchor=(393/792,0))
        if him: CF.fool(S,x+6*s,y+26*s,170*s,t,'BACK' ,'wonder',comp='R',wind=.05,shake=.3)
        S.sprite(X.A+'ftower_front.png',x,yy,w=w,anchor=(393/792,0))
    rimmed(S,g,dk)
# ------------------------------------------------------------------ 7d
AX_,AY_,AH=-560.,1240.,1500.
ACAM=(-72.,-26.,0.,1.96)
SINK,SLIDE=D0+.375,D0+.75          # his hands sink | the gown slips from one shoulder, stays there a moment, then all of it falls by itself
DOWN,OFF,UP,HAND=SLIDE+.25,SLIDE+1.0,SLIDE+1.75+LONG,SLIDE+1.75+LONG          # he looks down at it | it is off: he looks down at himself, in his own old clothes, one hand opens | up again | one hand goes up to the great one: then all the eyes shut (BLINK)
HEADP=('head','crest','earL','tasL','earR','tasR','eyes','brows','mouth','crown')
# how far the gown has slid, pose by pose, in the pixels of his chest: (left shoulder, right shoulder, folds). The sleeves hang on it and go down with it, off his arms
GL=[(0,0,0.),(70,10,.15),(200,-95,.4),(215,-85,.4),(250,150,.6),(370,350,.8),(600,585,1.),(920,905,1.),(1330,1320,1.),(1820,1815,1.),(2350,2350,1.)]
SW=(0,)*len(GL)
def gown(S,M,F,Mall,v,lum,p,yoke=0):
    """the closed gown of the king on him: a sheet of cloth on his chest and hips, and two empty sleeves on his arms. It slides: one shoulder, the other, goes down. yoke: only so many rows from the top, drawn once more OVER the sleeves, so that they come out from under the shoulders"""
    dl,dr,c=GL[max(0,min(v,len(GL)-1))]; n,m=40,17; vv=np.linspace(0,1,n)[:,None]; u=np.linspace(0,1,m)[None]
    X=u*1256+(u-.5)*1256*SW[max(0,min(v,len(SW)-1))]+c*30*np.sin(vv*20+u*3.)*(1-vv)-(u-.5)*c*60*np.exp(-vv*6.); Y=vv*1950*(1-.08*c)+dl*(1-u)+dr*u+c*46*np.sin(u*9+vv*4)*(1-vv)+c*120*(4*u*(1-u))*np.exp(-vv*8.)
    hang=np.clip(vv-.44,0,1); X=X+(u-.5)*hang*(260+520*c)+np.sin(p*5+vv*5)*18*hang; SX=(X-587)*1.03*1.10+328; SY=(Y-51)*1.03+97; x=M[0,0]*SX+M[0,1]*SY+M[0,2]; y=M[1,0]*SX+M[1,1]*SY+M[1,2]
    sh=1.-.55*c*(.5-.5*np.cos(vv*20+u*3.+.7))*np.exp(-vv*1.6)*np.ones_like(u)+.10*np.sin(u*9+2)*hang
    G=np.stack([x,y],-1)
    if yoke:          # the breast between the two armholes once more, OVER the sleeves: they come out from under the shoulders; its lower edge melts into the same cloth, the armholes are seams
        r=yoke; to=lambda P:[(float(M[0,0]*a+M[0,1]*b_+M[0,2]),float(M[1,0]*a+M[1,1]*b_+M[1,2])) for a,b_ in ((a,b+dl*(1-(a+20)/690.)+dr*(a+20)/690.) for a,b in P)]
        def curve(P,open_=False):
            q=skia.Path(); P=to(P); q.moveTo(*P[0]); [q.cubicTo(*P[i],*P[i+1],*P[i+2]) for i in range(1,len(P)-2,3)]; return q
        L=[(62,96),(96,170),(118,250),(96,338)]; R=[(560,338),(536,250),(552,170),(584,96)]
        def m_(c): q=curve([*L,(200,440),(456,440),*R,(600,-60),(40,-60),L[0]]); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(1,1,1,1),MaskFilter=skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,3.)))
        with S.group(keep=True) as h: S.draw2d(m_)
        with S.group(mask=h['tex']): S.mesh(KD+'gown.png',G[:r],shade=sh[:r],tint=lum,uv=np.stack([np.repeat(u,r,0),np.repeat(vv[:r],m,1)],-1))
        def seam(c):
            for P in(L,R): c.drawPath(curve(P),skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.6,StrokeCap=skia.Paint.kRound_Cap,Color4f=skia.Color4f(.13,.02,.03,.85)))
        S.draw2d(seam); S.mesh('assets/cut/s32/horn.png',G+np.array([3.,5.]),shade=np.zeros(G.shape[:2]),opacity=.4); S.mesh('assets/cut/s32/horn.png',G,tint=lum); return
    S.mesh(KD+'gown.png',G+np.array([9.,14.]),shade=np.zeros(G.shape[:2]),opacity=.35); S.mesh(KD+'gown.png',G,shade=sh,tint=lum)
SLIP='assets/cut/s32/slip.png'          # the gown hanging from arm to arm (bake_slip.py)
def slipped(S,M,F,Mall,v,lum,s,p):
    """it is off his shoulders: the cloth hangs in folds from one arm to the other, the sleeves are pushed together on his arms; then it falls, the empty sleeves with it"""
    dl,dr,c=GL[max(0,min(v,len(GL)-1))]; n,m=26,17; w,u=np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,m),indexing='ij'); f=clamp((v-4)/4.)
    X=311+(u*1000-500)*.85*(1+.10*f*w)+10*np.sin(p*7+w*6.)*w; Y=189+(w*1500-120)*(.95-.12*f)+dl*(1-u)+dr*u+f*70*(1-(2*u-1)**2)*np.exp(-w*3); G=np.stack([M[0,0]*X+M[0,1]*Y+M[0,2],M[1,0]*X+M[1,1]*Y+M[1,2]],-1)
    if v>=5: sleeves(S,F,Mall,v,lum,s,p,'slF')
    S.mesh(SLIP,G+np.array([9.,14.]),shade=np.zeros(G.shape[:2]),opacity=.35); S.mesh(SLIP,G,tint=lum)
    if v<5: sleeves(S,F,Mall,0,lum,s,p,'slF')
def sleeves(S,F,Mall,v,lum,s,p,only=''):
    """on his arms; when the gown falls they fall with it, straight down over his hands."""
    dl,dr,c=GL[max(0,min(v,len(GL)-1))]
    for arm,fore,wr,d,pic,sg in(('armR','foreR',(218.5,405.),dr,'2',-1),('armL','foreL',(201.,405.),dl,'',1)):
        a=np.array(F.point(Mall,arm,*F.parts[arm]['pivot'])); b=np.array(F.point(Mall,fore,*F.parts[fore]['pivot'])); w=np.array(F.point(Mall,fore,*wr)); dn=lambda P,Q:math.degrees(math.atan2((Q-P)[1],(Q-P)[0]))-90
        kw=dict(tint=lum,shadow=.35,shadow_off=(6,9),shadow_blur=10); L=float(np.hypot(*(b-a))); short=only and d==0; o=np.array([sg*34.*min(1,d/500.),d*1.03*s*1.03]); f=min(1.,d/700.); ra=dn(a,b)*(1-f)-sg*10*f; rb=dn(b,w)*(1-f)-sg*(14+6*math.sin(p*9))*f          # empty, they hang straight
        q=math.radians(ra+90); e=a+np.array([math.cos(q),math.sin(q)])*L; S.sprite(KD+f'slF{pic}.png',*(e+o+((w-b)*.34 if short else 0)),scale=s*(.98 if short else 1.12),rot=rb,anchor=(.5,112/460),**{**kw,**(dict(sy=.72) if short else {})})
        if not only: S.sprite(KD+f'slU{pic}.png',*(a+o),scale=s*1.10,rot=ra,anchor=(.5,86/550),sy=max(.75,L/(300*s*1.1)),**kw)
FRIGHT=dict(brows='sad',mouth='wobble'); STARE=dict(brows='up',mouth='o'); QUIET=dict(brows='sad',mouth='flat',eyes='half'); WONDER=dict(brows='up',mouth='orig')          # fear first; when the gown is off: first the QUIET look at himself (lids low, mouth shut), then wonder with the mouth of the old card
ARM=('armL','foreL','tasA','handL')
def awe(S,t):
    NOW[0]=t; p=step(t); S.camera(0,0,0,1); X.form(S,21.45+.05*prog(t,D0,E0),t,cam=ACAM); X.far_hole(S,842,-398,86,t-END); S.camera(0,0,0,1)
    lum=(1.10,1.02,.94); F=S.hug; v=int(math.floor((p-SLIDE)*8+.01)); dn=DOWN<=p<UP; own=OFF<=p<UP
    S.sprite('assets/cut/s32/parapet.png',-152,372,w=1230,anchor=(.468,0),tint=(.70,.62,.62),shadow=.5,shadow_off=(0,-6),shadow_blur=26,edge=.6)
    a=min(2,int((p-D0)*8+.01)); u=smooth(prog(p,SINK,SINK+.375)); hu=int(max(0,min(3,round((p-HAND)*8)+1))); q=dict(F12.HUG,torso=lerp((-2,1,4)[a],9,u),head=lerp((0,6,13)[a],19,u),TL=12,KY=lerp(-6,640,u),KX=lerp(520,470,u),KG=lerp(-6,4,u),HT=5*math.sin(p*1.7))          # he comes up from behind his Compass
    if dn: k=int((p-DOWN)*8+.01); q.update(head=(8,-6,-12)[min(k,2)],torso=(7,4,2)[min(k,2)])
    if own: k=min(2,int((p-OFF)*8+.01)); q.update(head=(-10,-15,-17)[k],torso=(3,6,7)[k],hL=0.,LS=-1,LX=(40,-70,-110)[k],LY=(560,560,540)[k],OH=(100,150,165)[k])          # nothing but his own old clothes: he opens one hand and looks down at himself
    if hu: q.update(hL=0.,LS=-1,LX=(0,-60,-190,-250)[hu],LY=(0,330,60,-90)[hu],OH=(0,190,205,222)[hu],torso=(9,8,6,5)[hu])
    pq=F12.rig(F,q)
    M=F.solve(AX_,AY_,AH,pose=pq,flip=True,jitter=0.,seed=5,t=t); kw=dict(t=t,swap={**(QUIET if own else STARE if dn else FRIGHT),**({} if own else dict(eyes='down' if dn else 'up'))} if p<UP else dict(WONDER,eyes='up'),flip=True,pose=pq,robe=False,jitter=0,lum=lum,open_=hu>0 or own); on=v<len(GL)-1; front=HEADP+((COMP+('handR','q_F')) if on else ())
    if hu or own:          # the raised arm grows out from behind the shoulder; the loose red end hangs out of its cuff
        F12.draw(S,F,AX_,AY_,AH,q,'wonder',hide=tuple(n for n in F.parts if n not in ARM),shadow=.4,shadow_off=(10,16),shadow_blur=18,rim=.45,**kw); front=front+ARM
    F12.draw(S,F,AX_,AY_,AH,q,'wonder',hide=front,shadow=.45,shadow_off=(12,18),shadow_blur=22,rim=.45,**kw)
    if hu>1:
        from kit.page import thread as silk
        W=np.array(F.point(M,'foreL',176,385)); L=(0,0,110,190)[hu]; w=np.linspace(0,1,14); sw=math.sin(p*3.1)*.5; silk(S,[(float(W[0]+(10*np.sin(z*6)+34*z*z*sw)),float(W[1]-6+L*z)) for z in w],width=9,shadow=.4)
    if on and v<2: gown(S,M['torso'],F,M,v,lum,p); sleeves(S,F,M,v,lum,AH/3130.,p); gown(S,M['torso'],F,M,v,lum,p,12)
    elif on: slipped(S,M['torso'],F,M,v,lum,AH/3130.,p)
    F12.draw(S,F,AX_,AY_,AH,q,'wonder',hide=tuple(n for n in F.parts if n not in front or n in ARM),shadow=.35,shadow_off=(6,12),shadow_blur=16,rim=.45,**kw)
COMP=('k_A','k_B','k_J')
_heap=X.heap          # moved to the left, off the piece that breaks
def heap(S,t,p):
    """the red gown where it fell, its empty sleeves out to both sides"""
    kw=dict(z=X.ZT,tint=(.92,.84,.84),shadow=.4,shadow_off=(1,2),shadow_blur=3)
    S.sprite(KD+'slF.png',X.TX-50,X.TY+17,h=27,rot=98,**kw); S.sprite(KD+'slF2.png',X.TX+11,X.TY+20,h=27,rot=-104,**kw)
    f=S.mesh; X.TX,tx=X.TX-16,X.TX; S.mesh=lambda img,*a,**k:f(KD+'gown.png' if 'robe' in str(img) else img,*a,**k)
    try: _heap(S,t,p)
    finally: X.TX=tx; del S.mesh
X.heap=heap
_fd=F12.draw
def _keep(S,F,*a,**k):
    if NOW[0]>=CRK: k['hide']=(*k.get('hide',()),'tasL','tasR')          # turned over, they lay across his eyes like a mask
    M=_fd(S,F,*a,**k); S.lastM=M; return M
_rig=F12.rig
def rig(F,q):
    o=_rig(F,q)
    if q.get('hL')==0.: o['armL']=(o['armL'],*((62.,26.) if NOW[0]>=CRK else (30.,8.)))          # the raised arm comes out of the shoulder, not from beside it
    return o
F12.rig=rig
HGONE=30.0          # here (clock of s12; film about 16.2) the hole is wholly over the top edge
def _hole(o):
    """version 4: he falls away from it. It stays open and nearly as large as it was, slides up, faster and faster, and out over the top edge; s13 never shows it. His hand and the thread go on aiming at it"""
    s=max(0.,(o-FA.TIPS)/(HGONE-FA.TIPS)); return 520.+20*s,-330.-540*s**1.85,math.exp(lerp(math.log(192),math.log(150),smooth(min(1.,s))))
FA.hole=_hole; _hf=X.hole_fall
X.hole_fall=lambda S,o: _hf(S,o) if o<HGONE+.35 else None
FA.VX=165.; FA.P0=FA._drop(FA.UF); FA.FACE={}          # he goes down more than sideways; and it is another face than the wonder before

F12.draw=_keep
GO,HOME=16.95,17.86          # he is a star and flies | he is in his place among the others
SNAP,RUN=16.64,.29           # the thread slips out of his sleeve, just after the hole has gone, and is gone too before he becomes the star
T0_,T1_=E0+.0,E0+.5          # it runs out of the sleeve, up to the hole: while he still stands
def thread(S,o,t,p):
    """the loose red end in his sleeve: it runs out, up to the hole, before the floor breaks, and gets longer and longer while he falls. When the hole has left the picture it slips from him and runs up after it"""
    if t>SNAP+RUN: return
    from kit.page import thread as silk
    F=S.hug; hx,hy,hr=FA.hole(o); E_=np.array([hx-.55*hr,hy+.62*hr])
    W=np.array(S.wrist) if t<CRK else np.array(F.point(S.lastM,'foreL',201,372)) if t<GO else np.array(flight(t),float)
    k=smooth(prog(t,T0_-.2,T1_)); d=E_-W; L=float(np.hypot(*d)); n=np.array([-d[1],d[0]])/max(L,1); sl=lerp(.24,.055,smooth(prog(o,X.TIPS,29.4))); u=np.linspace(0,1,40)[:,None]
    P=W+d*u+n*(L*sl*np.sin(u*math.pi*2.2+t*1.3)*np.sin(u*math.pi)*1.1)+np.array([0,1.])*(L*sl*.6*np.sin(u*math.pi)); w=lerp(8.5,2.2,smooth(prog(o,X.TIPS,29.6)))
    if t<SNAP: P=P[:max(3,int(40*k))] if k<1 else P; silk(S,[tuple(q) for q in P],width=w,shadow=.35)
    else: v=prog(t,SNAP,SNAP+RUN); i=int(38*v**1.6); Q=P[i:]; Q=Q+n*(np.sin(np.linspace(0,7,len(Q)))[:,None]*9*(1-np.linspace(0,1,len(Q))[:,None])*min(1,v*4)); silk(S,[tuple(q) for q in Q],width=w,shadow=0.,opacity=1.)
# the piece that breaks off: the right third of the floor WITH the wall below it (stage units about the tower), so that he drops through a gap and not across a parapet
CRACK_=[(62,-26),(53,-12),(57,-3),(43,8),(47,17),(30,27),(37,37),(33,47),(42,58),(38,70),(52,80),(50,92)]
PIECE=X.ragged(CRACK_+[(66,103),(84,99),(100,112),(122,118),(172,126),(175,20),(150,-60),(90,-60)],seed=9,n=3,a=1.2)
CX0,CY0=95.,30.; BOX=dict(w=300,h=300,res=5)
C1,C2,SAG,CRK=E0+.625,E0+.75,E0+1.0,E0+1.25          # it cracks from the back edge to his feet, on through the wall; sags; gives way
def crack_(c,n,w,i0=0):
    """n points of the crack, open: black, with a light lip"""
    P=np.array(CRACK_[:n],float)-np.array([CX0,CY0]); u=np.linspace(0,1,len(P)); W=w*(.45+.55*np.sin(np.pi*np.clip(u*.9+.1,0,1))); P,W=P[i0:],W[i0:]; n-=i0; N=np.gradient(P,axis=0); N=np.stack([-N[:,1],N[:,0]],1)/np.maximum(np.hypot(*N.T),1e-6)[:,None]; A,B=P+N*W[:,None]*.5,P-N*W[:,None]*.5
    X.poly(c,[*(A+[.9,.7]),*(B[::-1]+[.9,.7])],(.95,.80,.55,1)); X.poly(c,[*A,*B[::-1]],(.05,.02,.02,1))
    for i in range(2,n-1,2): q=P[i]; e=q+N[i]*(9+3*(i%3))*(1 if i%4 else -1)+np.array([0,2.]); c.drawLine(*map(float,q),*map(float,e),skia.Paint(AntiAlias=True,Color4f=skia.Color4f(.07,.03,.02,1),StrokeWidth=.32*w))
def piece(S,x,y,rot):
    kw=dict(x=x,y=y,z=X.ZT,rot=rot); loc=[(a-CX0,b-CY0) for a,b in PIECE]; k=292/792
    S.draw2d(lambda c:X.poly(c,[(a-3.5,b+4.5) for a,b in loc[:len(loc)*13//20]],(.28,.17,.10,1)),key='piece_side',**BOX,**kw)
    with S.group(keep=True) as h: S.draw2d(lambda c:X.poly(c,loc),key='piece_m',**BOX,**kw)
    with S.group(mask=h['tex']):
        for n in('back','front'): im=X.A+f'ftower_{n}.png'; S.sprite(im,x,y,rot=rot,**{**S.tw,'anchor':((393*k+CX0)/292,(X.TY+CY0-S.ty)/(S.tex(im).size[1]*k)),'shadow':0})
def broken(S,t,p,him):
    """the tower; from the crack on in two parts. NOW: the clock of this scene"""
    n=step(NOW[0]); x0,y0=X.TX+CX0,X.TY+CY0
    if n<SAG:
        i=int((n-C1)*8+.01)+1; m=(5,9,12)[max(0,min(i,3)-1)]; w=(3.,4.2,5.4,5.4)[max(0,min(i,4)-1)]; cr=lambda a:S.draw2d(lambda c:crack_(c,m,w,a),key=f'crack{m}_{w}_{a}',x=x0,y=y0,z=X.ZT,**BOX)          # he stands on the crack: all of it under him, then the part in the wall once more, before the wall
        X.tower_back(S,t); heap(S,t,p); cr(0) if i>0 else None; him(); X.tower_front(S); cr(6) if i>0 and m>8 else None
        return
    with S.group(keep=True) as h: S.draw2d(lambda c:X.poly(c,[(a-CX0,b-CY0) for a,b in PIECE]),key='piece_m',x=x0,y=y0,z=X.ZT,**BOX)
    with S.group(mask=h['tex'],invert=True): X.tower_back(S,t); heap(S,t,p); X.tower_front(S)
    S.draw2d(lambda c:crack_(c,12,2.6,3),key='edge_',x=x0,y=y0,z=X.ZT,**BOX)          # the dark broken edge that stays
    if n<CRK: i=int((n-SAG)*8+.01); piece(S,x0+(2.5,4.)[min(i,1)],y0+(3.,6.)[min(i,1)],(1.6,3.4)[min(i,1)]); him(); return
    him(); w=max(0.,p-X.CRACK); piece(S,x0+5+16*w+20*w*w,y0+8+46*w+300*w*w,4+18*w+62*w*w)
    for i,(a,b,r_,vx) in enumerate(((40,34,4.6,-6),(56,44,3.4,26),(38,60,3.,-14),(70,60,2.6,34),(50,84,4.,8),(60,20,2.4,18))): w=max(0.,NOW[0]-SAG-.06*i); S.draw2d(lambda c,r_=r_,i=i:X.stone(c,r_,i),key=f'stone{i}_',x=X.TX+a+vx*w,y=X.TY+b+200*w*w+14*w,w=18,h=18,res=8,z=X.ZT,rot=200*w*(1 if i%2 else -1),shadow=.3,shadow_off=(1,2),shadow_blur=3)
X.broken=broken
def edge(S,t,o,po):
    """he stands and looks up; it cracks at his feet; he looks down; the piece sags, with him on it; it gives way"""
    S.camera(*X.GCAM); X.form(S,X.I_OLD,t,cam=X.GFORM); X.hole_fall(S,o); S.camera(*X.GCAM); lum=(1.08,1.05,1.0); n=step(NOW[0]); see=n>=C2+.125; i=int((n-SAG)*8+.01) if n>=SAG else -1
    q=dict(X.UP1,torso=5,head=15,legL=-9,shinL=4,legR=9,shinR=-4,HT=6*math.sin(po*1.7)) if not see else dict(X.UP1,torso=(-3,8)[i>=0],head=(-8,4)[i>=0],legL=(-14,-22)[i>=0],shinL=(10,14)[i>=0],legR=(14,20)[i>=0],shinR=-8,HT=(18,40)[i>=0])
    if n<CRK: dx,dy,ro=((0,0,0),(2.2,3.,3.),(4.,7.,7.))[min(i+1,2)]; him=lambda:F12.draw(S,S.hug,X.TX+FA.FEET[0]+dx,X.TY+FA.FEET[1]+dy,X.FH,q,'shock' if see else 'wonder',t,swap={} if see else dict(WONDER,eyes='up'),flip=True,rot=ro,pose=F12.rig(S.hug,q),robe=False,z=X.ZT,lum=lum,seed=13,jitter=.3)
    else: him=lambda:None
    broken(S,t,po,him)
    if n<CRK: a=S.hug.point(S.lastM,'foreL',201,372); S.wrist=S.project(a[0],a[1],X.ZT)
    if n>=CRK: S.camera(0,0,0,1); FA.body(S,o,po,lum)
WAY=np.array([(0,0),(-250,150),(-540,110),(-640,-130),(-430,-330),(-60,-330),(250,-150),(340,90),(190,200),(0,0)],float); _w=np.concatenate([[0],np.cumsum(np.hypot(*np.diff(WAY,axis=0).T))]); _way=PchipInterpolator(_w/_w[-1],WAY+np.array(FA.S1))
def flight(t): u=prog(t,GO,HOME); return _way(lerp(u,smooth(u),.6))
def spark(S,t):
    """he is a point of light, the point is a star: it flies one wide round through the night, leaves a few small stars behind, and is one of the others"""
    a=smooth(prog(t,16.7,16.98))*(1-smooth(prog(t,HOME-.05,17.945)))
    if a<=.01: return
    S.camera(0,0,0,1); u=smooth(prog(t,16.75,17.1))*(1-.72*smooth(prog(t,HOME-.16,HOME))); x,y=flight(t)
    for i in range(15):          # the small ones: each left where he was, sinks a little, goes out
        b=GO+.05+.052*i; v=t-b
        if v<0: continue
        q=flight(b); o=min(1,v/.06)*(1-smooth(prog(t,max(b+.30,17.55+.018*i),17.93))); X=q[0]+34*(rnd('sx',i)-.5)+14*(rnd('sv',i)-.5)*v; Y=q[1]+34*(rnd('sy',i)-.5)+46*v; z=34+34*rnd('ss',i)
        if o>.01: S.points([(X,Y)],np.array([z*2.6]),(1.2,.75,.25,.30*o),blend='add'); S.points([(X,Y)],np.array([z*(.6+.4*o)]),(2.0,1.55,.85,o),rot=360*rnd('sr',i)+40*v,img=S.star)
    if GO<t: T=[flight(max(GO,t-.008*i)) for i in range(1,16)]; S.points(T,np.array([(78-4.6*i)*(.3+.7*u) for i in range(1,16)]),(1.3,.85,.30,.20*a),blend='add')
    S.points([(x,y)],np.array([lerp(60,330,u)]),(1.3,.85,.30,.50*a),blend='add'); S.points([(x,y)],np.array([lerp(16,128,u)*(1+.10*math.sin(t*21))]),(2.4,1.9,1.05,a),rot=20*(t-17)+150*prog(t,GO,HOME),img=S.star)
def _draw(S,T,t,p):
    """FA.draw without the star that flashes where he goes out: now he flies on. From GO he is only light"""
    if NOW[0]>=GO+.06: return
    sh=1-smooth(prog(T,23.2,24.0)); l=smooth(prog(t,FA.I0,FA.I0+.4)); FA.body(S,t,p,tuple(lerp(a_,b_,l) for a_,b_ in zip((1.08,1.05,1.0),(1.12,1.10,1.06))),h=FA.size(T),shadow=.42*sh,shadow_off=(10,20),shadow_blur=12,rim=.4*sh,opacity=1-smooth(prog(NOW[0],GO-.08,GO+.06)))
FA.draw=_draw
def fall_(S,t): 
    NOW[0]=t; o=old(t); po=old(step(t))
    if o>=X.I0: X.falling(S,o,po)
    else: edge(S,t,o,po)
    S.camera(0,0,0,1); thread(S,o,t,po); spark(S,t)
_old=PchipInterpolator([E0,14.0,14.5,14.625,15.05,17.3,END],[25.5,26.0,26.75,26.875,27.375,30.28,31.0])
def old(t): return float(_old(min(max(t,E0),END)))
