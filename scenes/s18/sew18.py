"""s18 version 2: he holds out his hand and the small ones come to him; then everybody pulls and the Marotte sews. Page units"""
import math
from kit import *
from kit.motion import clamp,smooth
import numpy as np
import kit.page as KP
from kit import tear as TR
from timing import *
PC=CH=None; PALM=(-412.,268.); N=5
hopy=lambda u:4*u*(1-u)
SHF=dict(shadow=.36,shadow_off=(6,10),shadow_blur=10,rim=.25)
# ================================================================ taken in. name: start, spring from, place on the page, height there
TAKEN=[('rabbit',HARE,(-300,250),(-520,508),250),('oni',MONK,(-170,330),(-365,540),255),('worrier',WORR,(-120,340),(-230,548),250)]
WAVE=[('cat',REST,(-150,350),(-90,560),250),('dog',REST+.125,(160,360),(70,590),250),('cock',REST+.25,(250,330),(230,560),230)]
WMIN=[('rabbitB',REST+.125,(-60,440),(-20,640)),('whome',REST+.25,(40,450),(120,650)),('laundry',REST+.375,(-10,450),(-150,660)),('sewer',REST+.375,(90,440),(300,640)),('stocking',REST+.5,(20,450),(10,680))]
def palmdip(p):
    """his hand gives a little when somebody lands on it"""
    d=0.
    for _,t0,*_r in TAKEN: d+=pick(p,[(0,0.),(t0+.25,14.),(t0+.375,6.),(t0+.625,0.)])
    return d+pick(p,[(0,0.),(CHILD+.125,10.),(CHILD+.375,0.)])
def gone(p): return {n for n,t0,*_ in TAKEN+WAVE if p>=t0+.125}
_LIMB=dict(rabbit='rabbit/',cat='cat/',worrier='worrier/',oni='oni/',cock='claw.png',dog='dog/')
def left(S17,p):
    """who still hangs on to the edge"""
    if not hasattr(S17,'_folk0'): S17._folk0=list(S17.FOLK); S17._limb0=list(S17.LIMBS)
    g=gone(p); calm=p>=HAND+.5; F=[]
    for r in S17._folk0:
        n=r[0]; q=list(r)
        if n in g: q[4]=q[4]+4000
        elif calm and n!='cock' and n!='dog' and n!='cat': q[6]={'rabbit':'front','worrier':'peek','oni':'calm'}[n]          # they look at the hand
        F.append(tuple(q))
    S17.FOLK=F; S17.LIMBS=[l for l in S17._limb0 if not any(_LIMB[n] in l[0] for n in g)]
FACE_=dict(rabbit='happy',oni='happy',worrier='relief',cat='happy',dog='happy',cock='happy')
def spring(p,t0,a,b,h0,h1,palm=True):
    """from the edge on to his palm, a moment there, down beside him: x, y of the feet, height, turn, squash, landed"""
    i=round((p-t0)*8); P=(PALM[0]+22,PALM[1]+12)
    if palm:
        T=[(a[0],a[1]+40,h0,6,.88),(lerp(a[0],P[0],.55),min(a[1],P[1])+25,h0*.80,-8,1.08),(P[0],P[1]+12,h1*.92,0,.84),(P[0],P[1]+4,h1*.92,0,1.03),(P[0],P[1],h1*.92,0,1.),(P[0],P[1],h1*.92,0,1.),(lerp(P[0],b[0],.45),min(P[1],b[1])+10,h1*.96,-8,1.06),(b[0],b[1],h1,0,.84),(b[0],b[1],h1,0,1.04),(b[0],b[1],h1,0,1.)]
    else: T=[(a[0],a[1]+40,h0,6,.88),(lerp(a[0],b[0],.3),a[1]+10,h0*.9,-10,1.08),(lerp(a[0],b[0],.7),lerp(a[1],b[1],.35),h0*.8,6,1.05),(b[0],b[1],h1,0,.84),(b[0],b[1],h1,0,1.04),(b[0],b[1],h1,0,1.)]
    j=min(i,len(T)-1); return (*T[j],i>=len(T)-1)
def taking(S,t,p):
    """from 15.0: one after another over his open hand; then the rest all at once; the painted child last"""
    if p<HARE: return
    L=[(v,True) for v in TAKEN]+[(v,False) for v in WAVE]
    for (n,t0,a,b,h1),pm in sorted(L,key=lambda v:v[0][3][1]):
        if p<t0-1e-6 or n not in gone(p) and p>=t0+.125: continue
        if p<t0+.125: continue          # the crouch is played behind the edge
        x,y,h,r,sq,on=spring(p,t0,a,b,350,h1,pm); S.folk[n].draw(x,y,h,t=p,pose=dict(PC.dm.hop(p)) if not on and n in('rabbit','cock') else {},face=FACE_[n] if p>=t0+.25 else 'calm',flip=n not in('dog','cock'),rot=r,squash=sq,seed=len(n)*7,jitter=.6,**SHF)
    for n,t0,a,b in WMIN:
        if p<t0-1e-6: continue
        x,y,h,r,sq,on=spring(p,t0,a,b,210,225,False); S.cast.P[n].draw(x,y,h,t=p,face='happy' if n!='rabbitB' else 'happy',flip=False,rot=r,squash=sq,seed=len(n),jitter=.6,hide=('horn',) if n=='rabbitB' else (),**PC.SH)
    child(S,p)
CK=1.45; CB=(-560.,300.)
def child(S,p):
    """the painted child of scene 4, grey, hangs on his hand; where the hand touches it its red comes back"""
    if p<CHILD: return
    H=150*CK; i=round((p-CHILD)*8); px,py=PALM; X,Y=px+57*CK,py+181*CK-10
    a=[(X+70,Y+60,'hang','fear',8,-6),(X,Y,'hang','o',-6,5),(X,Y-6,'hang','hit',5,-4),(X,Y,'hang','see',-3,3)]; x,y,bo,hd,ln,ti=a[min(i,3)] if i<4 else (X,Y,'hang','see' if i<6 else 'smile',0,3)
    k=dict(lean=ln,tilt=ti,flip=1,hf=1,h=H); R=[0,0,60,100,150,215,300,420][min(i,7)]
    if i<7: CH.put(S,x,y,bo,hd,c='g',**k)
    if R: (CH.red(S,x-50*CK,y-172*CK,R,lambda:CH.put(S,x,y,bo,hd,**k,shadow=0)) if i<7 else CH.put(S,x,y,bo,hd,**k))
def behind(S,t,p):
    """the little angel stands behind him now"""
    x,y=-832.,62.; S.an.draw(x,y+3*math.sin(p*1.6),400.,2,look=0,hl=(x+10,y+135),hr=(x+60,y+128),head=8,wing=2*math.sin(p*2),shadow=.3)
# ================================================================ the sewing. Stitch i: prick left at ST0+i*GAP, through and over to the right by +.375, everybody pulls at +PULL
def T_(i): return ST0+i*GAP
def done(p):
    """k of kit/tear.py sew(): how far the thread is"""
    if p<ST0: return 0.
    i=min(N-1,int((p-ST0)/GAP+1e-6)); u=p-T_(i)
    return i+pick(u,[(0,0.),(.125,.04),(.25,.28),(.375,.5)]+([(GAP-.25,.68),(GAP-.125,.88)] if i<N-1 else []))
def shut(p):
    if p<ST0+PULL: return 0.
    i=min(N-1,int((p-ST0-PULL)/GAP+1e-6)); u=p-T_(i)-PULL; a,b=i/N,(i+1)/N; k=pick(u,[(0,.55),(.125,.95),(.25,1.10),(.375,1.)]); return min(1.,lerp(a,b,min(k,1.)) if i==N-1 else lerp(a,b,k))
def heave(p):
    if p<ST0: return .15
    i=min(N-1,int((p-ST0)/GAP+1e-6)); u=p-T_(i)
    if i==N-1 and u>PULL+.5: return 0.
    return pick(u,[(0,.15),(PULL-.25,-.25),(PULL,.75),(PULL+.125,1.1),(PULL+.25,1.),(PULL+.5,.45),(PULL+.625,.15)])
def after(p): return p>=LASTPULL+.375
FX_,FYG,FH=-560.,476.,640.
SEWF=[dict(t=0,pose=dict(torso=6,head=6,armL=62,foreL=30,armR=48,foreR=44,legL=6,legR=-8),face='concentrate')]
def fool(S,t,p):
    h=heave(p); e=after(p); q=dict(torso=5-9*h,head=4+7*h,armL=66-6*h,foreL=26+16*h,armR=50-6*h,foreR=36+18*h,legL=10+16*max(0,h),shinL=-6*max(0,h),legR=-12-8*max(0,h),shinR=-10*max(0,h),crest=-8*h)
    f='concentrate'
    if e: q=dict(torso=3,head=6,armL=16,foreL=10,armR=-8,foreR=-6,legL=3,legR=-6)
    S.fx_=FX_-26*h; M=S.mgfool.draw(S.fx_,FYG,FH,t=t,pose=add(q,dangle(t,.6)),face=f,swap=dict(eyes='left' if not e else 'left'),flip=True,rot=-7*h if not e else 0,seed=11,shadow=.40,shadow_off=(7,12),shadow_blur=12,rim=.3); P=S.mgfool; S.fist=[P.point(M,n,*P.parts[n]['pivot']) for n in('handL','handR')]; return M
# who pulls, behind him: name, x, y of the feet, height, big puppet
ROW2=[('laundry',-900,430,235),('sewer',-1015,424,230),('whome',-1130,428,235),('stocking',-1235,424,230)]
ROW1=[('rabbit',-838,520,262),('cat',-955,526,262),('oni',-1068,520,268),('worrier',-1180,528,262),('dog',-1290,522,262)]
SMILE=dict(rabbit='happy',cat='happy',oni='happy',worrier='relief',dog='happy',cock='happy',laundry='happy',sewer='happy',whome='happy',stocking='happy')
WORK=dict(rabbit='angry',cat='angry',oni='down',worrier='shut',dog='angry',cock='angry',laundry='concentrate',sewer='concentrate',whome='calm',stocking='effort')
def crew(S,t,p):
    """everybody in one line behind him, holding the red thread; they lean back together"""
    h=heave(p); e=after(p); F=SMILE if e else WORK
    for n,x,y,hh in ROW2: S.cast.P[n].draw(x-20*h,y,hh,t=p,face=F[n],flip=n not in('sewer',),rot=-9*h,seed=len(n),jitter=.6,**PC.SH)
    x,y=-742-24*h,128.; S.an.draw(x,y,420.,-7*h,look=0,hl=(x+40,y+150),hr=(x+100,y+140),head=6,wing=3*h,shadow=.3)
    fool(S,t,p)
    for n,x,y,hh in ROW1: S.folk[n].draw(x-24*h,y,hh,t=p,face=F[n],flip=n not in('dog','cock'),rot=-9*h,seed=len(n)*7,jitter=.6,**SHF)
    lean=-10*h; CH.put(S,-436-14*h,FYG+40,'reach','smile' if e else 'see',lean,-3,0,0,h=190)
def daisyat(p,T):
    """the poet's daisy: at his knee; with the last stitch it jumps into the seam"""
    a=(-376.,470.); b=T.pt(0.,.30); i=round((p-(T_(N-1)))*8)
    if i<0: return a[0],a[1],-76,.80
    if i<4: u=(i+1)/4.; return lerp(a[0],b[0],u),lerp(a[1],b[1],u)-170*hopy(u),lerp(-76,-8,u),.95
    return b[0],b[1],[-20,6,-10,-6][min(i-4,3)],1.
def flower(S,p,T,top=False):
    x,y,r,k=daisyat(p,T); S.sprite('assets/cut/s18/daisy_top.png' if top else 'assets/cut/s18/daisy.png',x,y,h=205*k,rot=r,anchor=(.60,.62),tint=(1.1,1.08,1.04),**({} if top else dict(shadow=.4,shadow_off=(5,8),shadow_blur=8,edge=.6)))
def seam(S,T,t,p):
    S.needle=None
    if p>=ST0:
        u=pick(p,[(0,0.),(LASTPULL+.125,.45),(LASTPULL+.25,1.12),(LASTPULL+.375,1.)])
        if u: S.needle=(*TR.stitch(T,N-1,N)[1],0.); bars(S,T,u)
        else: S.needle=TR.sew(S,T,done(p),N,width=15.)
def front(S,T,t,p):
    """the thread to his hands and through the line, the daisy, and the Marotte, who is the needle"""
    h=heave(p); e=after(p); f1,f2=S.fist; flower(S,p,T); 
    if p>=T_(N-1)+.5: TR.sew(S,T,done(p),N,width=15.) if 0 else flower(S,p,T,True)
    i=int((p-ST0)/GAP+1e-6) if p>=ST0 else -1; u=p-T_(max(i,0)); nx,ny,na=S.needle or (0,0,0); taut=PULL-.13<u<PULL+.5 and i>=0
    tail=[(f1[0]-70,f1[1]+40),(-760-24*h,372),(-900-24*h,392),(-1060-24*h,396),(-1220-24*h,402),(-1420,430)]
    # where she is: jumping over from his hands, or at the point of the thread
    if p<ST0: v=clamp((p-SEW-.125)/.625); b=TR.stitch(T,0,N)[0]; mx,my=lerp(f1[0]+40,b[0],v),lerp(f1[1]+90,b[1],v)-150*hopy(v); mr=lerp(-10,24,v); sq=1.05
    elif e and p>=LASTPULL+.5: mx,my,mr,sq=-300.,FYG+20,8.,1.
    else: side=1 if .3<u<GAP-.3 else -1; mx,my=nx,ny+6; mr=24*side*(1 if not taut else .6); sq=.90 if u<.125 or .375<=u<.5 else 1.04
    w=13.; s=(0 if taut else 60)*(1 if not e else 0)
    if not e: S.pt_=None; Q=[(mx,my-20),((mx+f1[0])/2,(my+f1[1])/2+s),f1,((f1[0]+f2[0])/2,(f1[1]+f2[1])/2+4),f2]+tail; KP.thread(S,Q,width=w,shadow=.42,fray=False)
    M=S.N.M.draw(mx,my,310,t=t,pose=dangle(t,.8,1.6),face='concentrate' if not e else 'happy',flip=True,rot=mr,squash=sq,seed=11,shadow=.36,shadow_off=(6,10),shadow_blur=10,rim=.3)
    for n in('handL','handR'):          # the fingers over the thread
        pass
def bars(S,T,u):
    """the last pull draws the zigzag tight: what is left are five short red bars across the closed line. u 0..1"""
    e=np.array([T.pt(0.,v)[1] for v in(-1.,1.)]); ys=np.linspace(e[0]-8,e[1]+8,60); w=np.linspace(0,1,60); q=np.stack([T.x+5*np.sin(ys*.045)+3*np.sin(ys*.13+1),ys],1); so=KP._P(S)['soft']; KP._ribbons(S,so,[(q+[3.,4.],13*np.sin(np.pi*w)**.4+2,0.)],1.,0,.30*min(u,1.),(.20,.10,.06)); KP._ribbons(S,so,[(q,6.*np.sin(np.pi*w)**.4+1.,0.)],1.,0,.50*min(u,1.),(.24,.12,.07))
    for i in range(N):
        a,b=[np.array(v,float) for v in TR.stitch(T,i,N)]; y=(a[1]+b[1])/2; sg=9 if i%2 else 14; a=a+(np.array([T.x-62-6*(i%3),y-sg])-a)*u; b=b+(np.array([T.x+62+5*((i+1)%3),y+sg])-b)*u
        for v in(a,b): S.sprite(KP.A+'prick.png',v[0],v[1],w=54)
        KP.thread(S,[tuple(a),((a[0]+b[0])/2,(a[1]+b[1])/2+4),tuple(b)],width=19.,shadow=.45,fray=False,v0=.17*i)
def small(S,P):
    """small stitches down the longest crack, over the edge of the picture, to the last pinhole in the margin"""
    q=KP.resample(P,4.); n=int(len(q)*4/44); T=np.gradient(q,axis=0); T/=np.hypot(*T.T)[:,None]; so=KP._P(S)['soft']; KP._ribbons(S,so,[(q,np.full(len(q),4.5),0.)],1.,0,.45,(.28,.14,.08))
    for i in range(n):
        j=int((i+.5)*len(q)/n); d=np.array([-T[j][1],T[j][0]]); d=d+T[j]*.28*(1 if i%2 else -1); L=21+4*(i%3); a,b=q[j]-d*L,q[j]+d*L; KP.thread(S,[tuple(a),tuple(q[j]+[0,1.5]),tuple(b)],width=9.,shadow=.40,fray=False,v0=.21*i)
def stitched(S,T):
    """the scar in the finished picture"""
    bars(S,T,1.); x,y=T.pt(0.,.30); [S.sprite(f'assets/cut/s18/{n}.png',x,y,h=205,rot=-6,anchor=(.60,.62),**fx) for n,fx in(('daisy',dict(shadow=.4,shadow_off=(4,7),shadow_blur=7)),('daisy_top',{}))]
def setup(S): S.tex('assets/cut/s18/daisy.png'); S.tex('assets/cut/s18/daisy_top.png')
