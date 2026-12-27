"""s37 THE FOOL HAS A BACK, 17 s. See NOTES.md
0 to 3.875 he is paper: the puppet of the kit, turned about its own upright axis. From 3.875 on he is wood: pictures from Blender (r37.py), played here. act37.py is the clock of the wooden part."""
from kit import *
import numpy as np, skia, os, sys, math
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import act37 as A, plan as PLAN
from kit.motion import smoother
DUR=17.0
PL='assets/plates/s37/'; F3=os.environ.get('S37F','out/frames3d/s37')+'/'
BX,BT,BB=621.,-290.,189.          # the bar line: x, top, bottom (stage units of the first picture)
Z1,CX,CY=1.6,330.,-24.            # the camera after the first push
IN3=A.T3D+.25          # first picture with him in it from Blender
# how far he is turned out of the page: 0 = a line, 1 = he faces us, minus = he looks the other way
TURN=[(0,0.),(.5,.16),(.625,.62),(.75,1.),(1.75,.60),(1.875,.16),(2.0,0.),(2.375,-.16),(2.5,-.62),(2.625,-1.),(3.375,-.45),(3.5,0.)]
LOOK1=dict(torso=-6,head=-8,crest=8,armL=84,foreLo=74,armR=-16,foreR=-12,legL=-5,shinL=2,legR=7,shinR=-3,tasL=8,tasR=-6,tasB=14)
LOOK2=dict(torso=5,head=9,crest=-8,armL=52,foreLo=96,armR=-20,foreR=-30,legL=-6,shinL=3,legR=8,shinR=-3,tasL=-6,tasR=8,tasB=-8)
def cam2(t): u=keys(t,[(.875,0.),(2.1,1.,smoother),(99,1.)]); z=math.exp(u*math.log(Z1)); w=(1-1/z)/(1-1/Z1); return CX*w,CY*w,z
def setup(S):
    S.first=S.tex(PL+'first.png'); S.clean=S.tex(PL+'first_clean.png'); S.fine=S.tex(PL+'first2.jpg'); S.p=Puppet(S,'assets/cut/fool/motley'); S.c=Puppet(S,'assets/cut/fool/compass'); S.fr={}
    S.comp=S.tex('assets/plates/s37/rig/parts/compass.png'); q=S.p.parts['hips']; S.belt=(q['pivot'][0]-150,q['pivot'][1]+40)
def pic(S,n):
    """a picture from Blender; the last one that exists if it is missing"""
    while n>0 and not os.path.exists(f'{F3}{n:05d}.png'): n-=1
    for k in list(S.fr):
        if k!=n and k!='e': S.fr.pop(k).release()
    if n not in S.fr:
        from PIL import Image; a=np.asarray(Image.open(f'{F3}{n:05d}.png').convert('RGB')); a=np.dstack([a,np.full(a.shape[:2],255,np.uint8)]); S.fr[n]=S._gl.texture((a.shape[1],a.shape[0]),4,np.ascontiguousarray(a).tobytes()); S.fr[n].repeat_x=S.fr[n].repeat_y=False
    S.shown=n; return S.fr[n]
def paper(S,t,room=0.):
    p=step(t); x,y,z=cam2(t); S.camera(x,y,0,z); q=pick(p,TURN); S.sprite(S.clean,0,0,w=1920); S.sprite(S.fine,0,0,w=1920,opacity=ramp(t,.875,1.6))
    if room>0:
        S.sprite(S.empty,0,0,w=1920,screen=True,opacity=room)
    if abs(q)<.05: S.sprite(S.first,BX,(BT+BB)/2,w=16,crop=((BX+960-8)/1920,(BT+540-4)/1080,(BX+960+8)/1920,(BB+540+4)/1080)) if 0 else bar(S)
    else:
        H=486.
        with S.group(keep=True) as g:
            cam=list(S.cam); S.camera(0,0,0,1); one=p<2.2; P=LOOK1 if one else LOOK2; d=dangle(t,.6); k=1.95
            M=S.p.draw(16*k,(BB-BT)/2*k-4,H*k*.93,t=t,pose=add(P,d),face='curious' if one else 'worry',show=('crown','openL'),jitter=.6,seed=4)
            hx,hy=S.p.point(M,'hips',*S.belt); L=H*k*.25; S.draw2d(cordink(hx,hy,k)); S.sprite(S.comp,hx,hy+26*k,h=L,anchor=(.5,.078),rot=3*math.sin(t*3)); S.cam=cam
        T=g['tex']; w,h=T.size; s=1920/w/k; f=1. if q>0 else -1.; off=(4+10*abs(q),9)
        S.sprite_m(T,np.array([[s*q,0,BX-s*q*w/2],[0,-s,(BT+BB)/2+s*h/2],[0,0,1.]]),shadow=.42*abs(q)**.5,shadow_off=off,shadow_blur=11,tint=(1-.35*(1-abs(q)),)*3)
def cordink(x,y,k):
    def f(c):
        p=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=2.6*k,Color=skia.Color(150,28,26),StrokeCap=skia.Paint.kRound_Cap)
        for s in(-1,1): b=skia.Path(); b.moveTo(x,y); b.cubicTo(x+s*7*k,y+8*k,x+s*6*k,y+18*k,x,y+25*k); c.drawPath(b,p)
        c.drawCircle(x,y,2.4*k,p)
    return f
def bar(S):
    M=np.array([[1920/S.first.size[0],0,-960.],[0,1080/S.first.size[1],-540.],[0,0,1.]]); S.sprite_m(S.first,M,crop=((BX+960-6)/1920,(BT+540-1)/1080,(BX+960+5)/1920,(BB+540+2)/1080))
def proj(t,P):
    """a point of the wooden world (x, y away from us, z up) on the 1080p stage"""
    e,to=A.cam(t); e,to,P=np.array(e),np.array(to),np.array(P); f=to-e; f/=np.linalg.norm(f); r=np.cross(f,(0,0,1.)); r/=np.linalg.norm(r); u=np.cross(r,f); d=P-e; z=d@f; k=64/36*1920/z; return d@r*k,-(d@u)*k,k
BURST=[(5.5,(1.25,-.12,.60),16,.30),(6.125,(1.27,-.10,.86),10,.24),(7.75,(1.245,-.13,.62),7,.13),(8.0,(1.245,-.13,.62),9,.15),(14.25,(1.24,.24,.66),10,.16)]          # when, where, how many, how fast: chips of paint and dust jump off when he fills, is knocked on, bumps
def chips(S,t):
    p=step(t)
    for j,(t0,P,n,v) in enumerate(BURST):
        a=p-t0
        if not 0<=a<.80: continue
        a+=.06
        for i in range(n):
            w=rnd('w',j,i)*6.283; q=v*(.5+rnd('v',j,i)); x,y,k=proj(t,(P[0]+math.cos(w)*(.05+q*a),P[1]-.06*a,P[2]+math.sin(w)*.05+q*(.7+.6*math.sin(w))*a-.62*a*a)); c=((214,200,172),(38,98,132),(196,146,82))[i%3]; r=k*(.0016+.0022*rnd('r',j,i)); g=p*9+i*2.
            def f(cv,x=x,y=y,r=r,g=g,c=c):
                pa=skia.Path(); [(pa.moveTo if m==0 else pa.lineTo)(x+r*math.cos(g+m*1.6)*(1.3 if m%2 else .7),y+r*math.sin(g+m*1.6)) for m in range(4)]; pa.close(); cv.drawPath(pa,skia.Paint(AntiAlias=True,Color=skia.Color(*(int(z*.8) for z in c))))
            yield f
def draw(S,t):
    S.post.update(bloom=0.,vig=0.,paper=0.,grain=.012,sharpen=0.,expo=.8,gain=(1.25,)*3)          # .8 and back: the grade of the film squeezes everything above .8, and this page is brighter
    if t<IN3-1e-4:
        r=smoother(min(1,max(0,(t-3.5)/.36))); S.post.update(vig=.30*r)          # the light of the room comes while he is a line
        if r>0 and 'e' not in S.fr:
            from PIL import Image; a=np.asarray(Image.open(F3+'empty.png').convert('RGBA')); S.fr['e']=S._gl.texture((a.shape[1],a.shape[0]),4,np.ascontiguousarray(a).tobytes())
        S.empty=S.fr.get('e'); paper(S,t,r); return
    P,f=A.act(t)[:2]; S.p.draw(0,500,900,t=t,face=f,pose={k:(v[0] if isinstance(v,tuple) else v)+(v[2] if isinstance(v,tuple) and len(v)>2 else 0)+(v[1] if isinstance(v,tuple) and len(v)>1 else 0) for k,v in P.items() if k in S.p.parts and not k.startswith('tas')},opacity=0.)          # not seen: only so that tools/acting.py can measure the wooden Fool too
    n=min(407,round(t*24)); T=pic(S,n); b=S.shown; q,o=(1.,(0.,0.)) if b==n else PLAN.near(n/24,b/24)          # between two poses the camera only drifts: the last picture, enlarged and shifted
    S.camera()
    if q!=1: k=1920/T.size[0]*q*1.012; S.sprite_m(T,np.array([[k,0,o[0]-960.*q*1.012],[0,k,o[1]-540.*q*1.012],[0,0,1.]]))          # nothing black at the edge
    k=1920/T.size[0]*q; S.sprite_m(T,np.array([[k,0,o[0]-960.*q],[0,k,o[1]-540.*q],[0,0,1.]])); S.post.update(vig=.30,sharpen=.20)
    L=list(chips(S,t))
    if L: S.draw2d(lambda c:[f(c) for f in L])
