"""s25: tools. Copies of what s10 uses (reach, onhead, the black devil), the light of this scene, a cut-out that walks."""
from kit import *
import numpy as np,math,os,skia
from kit.puppet import mat
from kit.acting import beats
from kit.hands import fists
from kit.motion import _mix,step
from kit import tear as TR
from kit.tear import small as _small
import importlib.util as _iu
def _mod(n,f): q=_iu.spec_from_file_location(n,f); m=_iu.module_from_spec(q); q.loader.exec_module(m); return m
dm=_mod('dm25','scenes/t_drolleries/moves.py'); vm=_mod('vm25','scenes/t_villagers/moves.py')
C10='assets/cut/s10/'; S25='assets/cut/s25/'; CA='assets/cut/cast/'
def setup_base(S):
    S.cpu=getattr(S,'cpu',0); dm.SHELL=C10+'shell_big.png'
    S.V_={n:Puppet(S,CA+n) for n in('vil_green','vil_orange','vil_yellow','vil_rosegown','vil_pilgrim','vil_pointer','vil_redhood')}
    S.stocking=Puppet(S,CA+'stocking'); 
    for q in('legL','legR','torso','tail'): S.stocking.parts[q]['img']=f'../../s10/clean_stocking_{q}.png'
    S.stocking.parts['hip']=dict(img='../../s10/hip.png',pivot=[80,90],z=.5,parent='torso',at=[252,545]); S.stocking.parts['legR']['pivot']=[S.stocking.parts['legR']['pivot'][0]+60,S.stocking.parts['legR']['pivot'][1]]
    S.giant=Puppet(S,CA+'giant'); S.snail=Puppet(S,CA+'snail'); S.snail.parts['shell']['img']='../../s10/shell_small.png'; [S.snail.parts[n].update(img=f'../../s10/snail_{n}.png') for n in('foot','neck','head')]
    S.fool=Puppet(S,'assets/cut/fool/motley'); [S.fool.parts[n].update(z=z) for n,z in(('armR',8.3),('foreR',17.8),('foreRo',18.),('handR',18.2),('h_compass',18.1),('foreL',17.9),('foreLo',18.),('handL',18.3),('tasB',8.25))]
    S.twb=S.tex(C10+'tower_back.png'); S.twf=S.tex(C10+'tower_front.png'); S.sky3=S.tex('assets/plates/s10/sky3.jpg')
    for n in('d1','d3','d4','d5','d8','d9','d10','luc','luc_blow','hell_up_us','hell_up_l','hell_up_r','hell_back','roll_end','field_top','tongue','root','hell_back2'): S.tex(S25+n+'.png')
def small(S,*a,**k):
    if S.cpu: S.disc(a[0],a[1],a[2],(.6,.35,.9)); return
    return _small(S,*a,**k)
def foot(S,x,y,w): S.points([(x,y)],[(w*2.1,w*.42)],(.015,.0,.03,.62))
def shake(S,t,t0,a,dur=.5):
    if t0<=t<t0+dur: u=(t-t0)/dur; e=a*(1-u)**2; S.shake=(S.shake[0]+e*math.sin(t*61),S.shake[1]+e*math.cos(t*73))
def mix_(a,b,u): return tuple(v if i<3 else b[i] for i,v in enumerate(_mix(a,b,u))) if isinstance(b,tuple) else _mix(a,b,u)
def reach(P,x,y,h,pose,flip,rot,seed,p,side,to,open_=False,bend=1,squash=1.,k=1.):
    """angles for the arm on `side` ('L' or 'R' of the rig) so that the fist (or the open palm) lies on the stage point `to` (from s10/act1.py)"""
    a,f=('armL','foreLo' if open_ else 'foreL') if side=='L' else ('armR','foreRo' if open_ else 'foreR'); hp=((215,560) if side=='L' else (205,560)) if open_ else P.parts['handL' if side=='L' else 'handR']['at']
    q={n:v for n,v in pose.items() if n not in(a,f)}; q[a]=(0,0,0,k,k); M=P.solve(x,y,h,q,flip,rot,squash,1.,seed,p); S=np.array(P.point(M,a,*P.parts[a]['pivot'])); E=np.array(P.point(M,f,*P.parts[f]['pivot'])); W=np.array(P.point(M,f,*hp)); T=np.array(to,float)
    L1,L2=np.hypot(*(E-S)),np.hypot(*(W-E)); v=T-S; d=min(max(np.hypot(*v),abs(L1-L2)+1),L1+L2-.5); A=math.acos(max(-1,min(1,(L1*L1+d*d-L2*L2)/(2*L1*d)))); th=math.atan2(v[1],v[0])+bend*A; E2=S+L1*np.array([math.cos(th),math.sin(th)]); T2=S+v/max(np.hypot(*v),1e-6)*d; ph=math.atan2(*(T2-E2)[::-1])
    sg=-1 if flip else 1; w=lambda q:(q+180)%360-180; t1=w(math.degrees(th-math.atan2(*(E-S)[::-1]))*sg); t2=w(math.degrees(ph-math.atan2(*(W-E)[::-1]))*sg-t1); return {a:t1 if k==1 else (t1,0,0,k,k),f:t2}
def onhead(P,x,y,h,pose,flip,rot,seed,p,L=(10,150),R=(980,330),k=1.12):
    M=P.solve(x,y,h,pose,flip,rot,1.,1.,seed,p); o={}
    for s,q in(('L',L),('R',R)): o.update(reach(P,x,y,h,pose,flip,rot,seed,p,s,P.point(M,'head',*q),True,-1 if (s=='L')!=flip else 1,k=k))
    return o
def blackdevil(S,x,y,h,st=0.,lean=0.,flip=False):
    k=h/730.; g=-1 if flip else 1; X,Y=x,y-300*k; f=lambda n,a,dx=0,dy=0,**q: S.sprite(C10+f'hell_devil_{n}.png',X+g*dx*k,Y+dy*k,scale=k,rot=g*a,anchor=(492/660,440/770),flip=flip,edge=0,**q)
    f('leg',-54-24*st+lean*.3,22,6,bright=.72); f('leg',-18+24*st+lean*.3); f('body',lean+3*st)
# hip (part of the height), middle of the body (part of the width)
DEV=dict(d1=(.60,.32),d3=(.55,.52),d4=(.60,.62),d5=(.50,.48),d8=(.55,.55),d9=(.55,.50),d10=(.62,.46))
def dev(S,n,x,y,h,open_=1.,rot=0.,flip=False,tint=(1,1,1)):
    """a cut-out devil; (x,y) between his feet. open_ 1: the stride as painted; less: the legs closed (the drawing is bent below the hip)"""
    T_=S.tex(S25+n+'.png'); w=h*T_.size[0]/T_.size[1]; hip,mid=DEV[n]; v=np.r_[0,np.linspace(hip,1,7)]; u=np.linspace(0,1,7); k=np.where(v>hip,1-(1-open_)*(np.maximum(v-hip,0)/(1-hip))**.8,1.)
    fx=.5 if n not in('d9','d10','d8') else .5; X=((u[None]-mid)*k[:,None]+(mid-fx)*0)*w; X=X+(mid-mid)*w; Y=(v[:,None]-1)*h*np.ones_like(X); X=-X if flip else X; a=math.radians(rot); G=np.stack([x+X*math.cos(a)-Y*math.sin(a),y+X*math.sin(a)+Y*math.cos(a)],-1); S.mesh(T_,G,uv=np.stack(np.broadcast_arrays(u[None],v[:,None]),-1).astype(float),shade=np.ones(X.shape),tint=tint)
def beam(S,a,b,w,tn): d=math.hypot(b[0]-a[0],b[1]-a[1]); T_=S.tex('assets/cut/s02/beam.png'); S.sprite(T_,(a[0]+b[0])/2,(a[1]+b[1])/2,scale=1,sx=d/T_.size[0],sy=w/T_.size[1],rot=math.degrees(math.atan2(b[1]-a[1],b[0]-a[0])),tint=tn)
# ---------------------------------------------------------------- the snail that goes by: same shell, same speed as in s10 and s11
VSH=1400.; VAC=600.; HF=1540*3600/1574.
def shell(S,t,DUR):
    """it goes by to the left. At the cuts exactly as fast as in s10 and s11 (1400 px/s); in between it hurries, so that the picture is free sooner"""
    if t<2.2:
        S.camera(0,0,0,1); S.shake=(0,0); X=-VSH*t-VAC*t*t
        if X>-3300: dm.shell_fill(S,3600,x=X,screen=True,edge=.85,**({} if S.cpu else dict(shadow=.55 if t>.01 else 0,shadow_blur=40,shadow_off=(34,20))))
        q=1-smooth(clamp((t-.4)/.8))
    elif t>DUR-1.75:
        S.camera(0,0,0,1); S.shake=(0,0); v=DUR-t; X=VSH*v+VAC*v*v
        if X<3300: dm.shell_fill(S,3600,x=X,screen=True,edge=.85,**({} if S.cpu else dict(shadow=.55 if X>300 else 0,shadow_blur=40,shadow_off=(-34,20))))
        q=smooth(clamp((t-DUR+1.1)/.8))
    else: return
    S.post.update(vig=lerp(.34,0,q),bloom=.42,paper=lerp(.28,.45,q),sat=lerp(1.06,1.05,q),contrast=1.+.02*q)
def poly(S,pts):
    """a mask from a list of stage points"""
    with S.group(keep=True) as M:
        def fn(c):
            k=skia.Path(); k.moveTo(*pts[0]); [k.lineTo(*v) for v in pts[1:]]; k.close(); c.drawPath(k,skia.Paint(AntiAlias=True,Color=skia.ColorWHITE))
        S.draw2d(fn,w=2600,h=1700)
    return M['tex']
