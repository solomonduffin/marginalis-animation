"""s39: the dragon of all his steps. One clock of his life, counted backwards from the front in slats: one slat is one pose, an eighth of a second. Plain numpy, used by bake39.py (our python) and r39.py (Blender)."""
import numpy as np, math
R=4.4; TAU=2*math.pi; LAP=TAU*R          # the page is a small globe; LAP: once round
SL=.135                                  # length of a slat when he is grown up (units of his height)
END=25.9                                 # the tail: his first step. It lies just before his own feet: LAP is 27.65
SUB=10; FRONT=20                         # samples in a slat; the first FRONT slats are bodies of their own (he makes them while we look)
def size(q): return np.interp(q,[0,10.6,13.5,17,20,23,26.6],[1,1,.94,.76,.62,.50,.36])
def head(q): return np.interp(q,[0,12,15,18,21,24,27],[1,1,1.05,1.14,1.24,1.36,1.5])
_e=[0.]
while _e[-1]<END: _e.append(_e[-1]+SL*float(size(_e[-1])))
EDGE=np.array(_e); NS=len(EDGE)-1        # EDGE[k]: where slat k begins
KING=(4.45,8.1); MAR=(8.1,12.3)          # the stretch of red gown, the stretch with the Marotte
def show(q): return ('crown','robe') if KING[0]<=q<KING[1] else ('crown',) if q<KING[0] else ('marotte',) if q<MAR[1] else ()
def life(k):
    """pose of slat number k (may be broken)"""
    q=float(np.interp(k,np.arange(NS+1),EDGE)); u=-k/8.; a=TAU*u*.9; s=math.sin(a); c=math.cos(a); w=math.sin(TAU*u*.225); A=1.
    dance=np.interp(q,[8.3,9.2,11.6,12.6],[0,1,1,0]); boy=np.interp(q,[14.6,15.6,18,18.8],[0,1,1,0]); tot=np.interp(q,[22.5,24],[0,1]); king=1. if KING[0]<=q<KING[1] else 0.
    hop=max(0,math.sin(TAU*u*.225))**2*(.45+.9*dance)+boy*1.2*max(0,math.sin(TAU*u*.45))**2; hop*=1-tot; A=1-.35*tot+.3*dance
    P=dict(legL=30*s*A,legR=-30*s*A,shinL=22*max(0,-c)+6,shinR=22*max(0,c)+6,armL=-26*s+14+58*hop+30*tot,armR=26*s-14-58*hop-30*tot,foreL=18+14*c+30*tot,foreR=-20-12*c-30*tot,torso=4*c+2*w+9*dance*math.sin(a*.5),head=-5*c+7*w-10*dance*math.sin(a*.5+.5),crest=16*math.sin(a-.8),tasL=18*math.sin(a-.9),tasR=18*math.sin(a-1.1),tasA=20*math.sin(a-1),tasB=20*math.sin(a-.7),tasC=16*math.sin(a-1),tasD=16*math.sin(a-1.2))
    if MAR[0]<=q<MAR[1]: arR,foR=-46+14*w+10*s,-50+10*s; P.update(armR=arR,foreR=foR,m_stick=-(arR+foR)+16*math.sin(a*.5))          # the Marotte goes up and down over his head: a red wave along the back
    if king: P.update(armL=26+8*s,armR=-26+8*s)
    h=float(head(q)); return P,-(44*hop)-6*abs(c),h,q
# ---- where things are: q along the body, X to its left/right, Z up. The body winds over the globe
def lat(q): b=np.clip((LAP-np.asarray(q,float))/2.6,0,1)*np.clip(np.asarray(q,float)/3.,0,1); return 1.15*np.sin(TAU*4*np.asarray(q,float)/LAP+.0)*np.sqrt(b)          # how far beside the middle of the page
_q=np.linspace(-3,LAP+3,6000); _l=lat(_q); _dl=np.gradient(_l,_q)
def frame(q):
    """centre on the ground, forward along the body (towards the past), right, up"""
    q=np.asarray(q,float); f=q/R; l=np.interp(q,_q,_l)/R; d=np.interp(q,_q,_dl); cl,sl=np.cos(l),np.sin(l); up=np.stack([sl,cl*np.sin(f),cl*np.cos(f)],-1); e=np.stack([0*f,np.cos(f),-np.sin(f)],-1); n=np.stack([cl,-sl*np.sin(f),-sl*np.cos(f)],-1); t=e+n*d[...,None]; t/=np.linalg.norm(t,axis=-1,keepdims=True); r=np.cross(t,up); return up*R,t,r,up
def put(q,X,Z):
    c,t,r,up=frame(q); a=np.asarray(X,float)/R; return (up*np.cos(a)[...,None]+r*np.sin(a)[...,None])*(R+np.asarray(Z,float))[...,None]
def pole(q,X,Z):
    """a place counted from the middle of the page, not from the body (the lens)"""
    f=q/R; l=X/R; return np.array([math.sin(l),math.cos(l)*math.sin(f),math.cos(l)*math.cos(f)])*(R+Z)
