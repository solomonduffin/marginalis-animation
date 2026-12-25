"""The Fool of scene 14, version 7: the best-painted figure of the kit, the same one and the same way of holding the Compass as in scene 13 (limb, held and rig are copied from there), so that near and far, before and after the hand, he is ONE drawing.
He kneels behind a broken piece of battlement, turned a little to the left; his face looks to the right, to the hand. Every pose is given by places on his own chest (pixels of the torso picture): C = the Compass (joint x, y, tilt, how far closed); hL hR = 1: that fist is on it (dL dR: how far below its joint), 0: open, at LX LY / RX RY, pointing along OL / OH; X = 1: his arms cross over it, each fist on the far leg."""
from kit import *
import math
DK=.4415; JO=(871*DK,52*DK); LEAN=18.9; FIST=(743-478)*.264
deg=lambda v:math.degrees(math.atan2(v[1],v[0])); lerp_=lambda a,b,u:a+(b-a)*u; cl01=lambda v:min(1.,max(0.,v))
def load(S):
    F=Puppet(S,'assets/cut/s13/fool13v3'); q=F.parts; D='../divider/'; M='../../fool/motley/'; q['foreL']['img'],q['foreR']['img']='foreL_b.png','foreR_b.png'; q['head']['img']='head_b.png'; aL,aR=q['handL']['at'],q['handR']['at']
    q['handR'].update(img=M+'handL_v4.png',scale=.264,pivot=(743.,516.),grp='fistR'); q['q_F']=dict(img=M+'handR_v4.png',scale=.264,pivot=(435.,516.),parent='foreL',at=(aL[0],aL[1]+7),z=12.4,grp='fistL')
    q['handL'].update(grp='openL',z=8.9); q['q_O']=dict(img='../../s04/rh_open.png',pivot=(330.,600.),scale=.275,parent='foreR',at=(aR[0]+5,aL[1]-9),z=6.9,grp='openR')          # his open hand, with five fingers: the painted hand of scene 4
    q['k_A']=dict(img=D+'legA.png',pivot=JO,parent='torso',at=(0.,0.),z=8.5,scale=.86); q['k_B']=dict(img=D+'legB.png',pivot=(78*DK,-52*DK),parent='k_A',at=JO,z=8.6); q['k_J']=dict(img=D+'joint.png',pivot=(144*DK,129*DK),parent='k_A',at=JO,z=8.7)
    q['eyes']['faces']['downside']='../fool13/eyes_downside.png'
    for n in('s13/fool13v3/foreL_b','s13/fool13v3/foreR_b','s13/fool13v3/head_b','fool/motley/handR_v4','fool/motley/handL_v4','s13/fool13/eyes_downside','s13/divider/legA','s13/divider/legB','s13/divider/joint','s04/rh_open'): S.tex('assets/cut/'+n+'.png')
    S.pp['him']=F; S.pp['para']=S.tex('assets/cut/s14/parapet.png'); return F
def limb(sx,sy,tx,ty,l1,l2,sg):
    dx,dy=tx-sx,ty-sy; d=min(max(math.hypot(dx,dy),abs(l1-l2)+20),l1+l2-1); th=math.atan2(dy,dx); e=math.acos(max(-1,min(1,(l1*l1+d*d-l2*l2)/(2*l1*d)))); a1=th+sg*e; ex,ey=l1*math.cos(a1),l1*math.sin(a1); return math.degrees(a1),math.degrees(math.atan2(d*math.sin(th)-ey,d*math.cos(th)-ex))
def held(c,leg,d,s=None):
    x,y,g,cl=c; a=g+LEAN if leg=='A' else g+cl-LEAN; r=math.radians(a); px,py=x-math.sin(r)*d,y+math.cos(r)*d; s=s or (-1 if leg=='A' else 1); return px+s*FIST*math.cos(r),py+s*FIST*math.sin(r),a
def rig(F,q):
    a=F.rig['aim']; P=F.parts; ln=lambda k:math.hypot(*a[k]); w=q['rot']+q['torso']; o={k:q[k] for k in('torso','legL','shinL','legR','shinR','crest')}; c=(q['cx'],q['cy'],q['ct'],q['cc']); hL,hR,X=cl01(q['hL']),cl01(q['hR']),cl01(q['X']); mix=lambda a,b:tuple(lerp_(i,j,X) for i,j in zip(a,b))
    u,v,FL=mix(held(c,'A',q['dL']),held(c,'B',q['dL'],-1)); LX,LY=lerp_(q['LX'],u,hL),lerp_(q['LY'],v,hL); u,v,FR=mix(held(c,'B',q['dR']),held(c,'A',q['dR'],1)); RX,RY=lerp_(q['RX'],u,hR),lerp_(q['RY'],v,hR)
    a1,a2=limb(*P['armL']['at'],LX,LY,ln('armL'),ln('foreL'),q['LS']); b1,b2=limb(*P['armR']['at'],RX,RY,ln('armR'),ln('foreR'),q['RS'])
    al=a1-deg(a['armL']); fl=a2-al-90; ar=b1-deg(a['armR']); fr=b2-ar-90; wr=lambda v:(v+180)%360-180
    o.update(armL=wr(al),foreL=wr(fl),q_F=wr(FL-a2+90),handL=wr(q['OL']-a2+90-deg(a['handL'])),armR=wr(ar),foreR=wr(fr),handR=wr(FR-b2+90),q_O=wr(q['OH']-b2+90))
    o['k_A']=(c[2],c[0],c[1]); o['k_B']=c[3]; o['k_J']=c[3]*.5; o['mouth']=(0,0,0,q['mo'],q['mo']); hd=q['head']; u_=cl01(q['up']); o['head']=(hd,0,70*u_,-1,1); o['armR']=(o['armR'],-40*u_,-120*u_);          # up: an arm that is thrown up lifts its shoulder, and the head goes between the shoulders
    hang=(q['HT']-w-hd)*.8; o['tasR']=-hang; o['tasL']=-min(-14.,max(-150.,hang)); o['tasA']=q['HT']-w-al-fl; o['tasB']=q['HT']-w-ar-fr; o['tasC']=o['tasD']=(q['HT']-q['rot'])*.85; return o
HUG=dict(cx=520.,cy=-6.,ct=-6.,cc=12.)          # on his breast: its joint beside his chin
LOOK=dict(cx=600.,cy=64.,ct=4.,cc=8.)          # held a little away from him, where he can look at it
P0=dict(torso=0,head=0,crest=0,legL=62,shinL=-138,legR=30,shinR=-112,hL=1.,hR=1.,X=0.,dL=330.,dR=560.,LX=400.,LY=400.,OL=14.,LS=1,RX=815.,RY=330.,OH=0.,RS=-1,mo=1.,up=0.,rot=0.,HT=0.,**HUG)
INK_=(.42,.20,.09)          # the shadow of arms and Compass on his own body: narrow and brown like a pen line, so that it leaves no smear on the sun
def acts(A):
    """fill up a short list of beats: what is not named stays as it was"""
    o=[]; q=dict(P0)
    for d in A: q={**q,**{k:v for k,v in d.items() if k not in('mv','ant')}}; o.append({**q,**{k:d[k] for k in('mv','ant') if k in d}})
    return o
def solve(F,x,y,H,q,t):
    """x,y: where his knees rest"""
    kw=dict(rot=q['rot'],seed=13,t=t); po=rig(F,q); M=F.solve(x,y,H,po,jitter=0.,**kw); lo=max([F.point(M,s,150,1185)[1] for s in('shinL','shinR')]+[F.point(M,s,194,40)[1] for s in('shinL','shinR')]); return po,y+y-lo,kw
def draw(S,x,y,H,q,face,swap,t,lum=(1,1,1),glow=0.,only=None,jitter=.4):
    F=S.pp['him']; po,y,kw=solve(F,x,y,H,q,t); oL,oR=q['hL']<.5,q['hR']<.5; sh=dict(shadow=.42,shadow_off=(-1.2,2.4),shadow_blur=2.2,shadow_col=INK_); gold=dict(glint=.55+.45*glow,emit=.22+.30*glow,tint=(1.10,1.04,.86),sat=1.15,**sh)          # the Compass is the brightest thing on him
    for n,z,zo in(('armR',6,8.82),('foreR',7,8.88),('q_O',6.9,8.85)): F.parts[n]['z']=zo if oR else z          # an arm that reaches out lies over the Compass, not under it
    pf={**{k:sh for k in('armL','foreL','handL','q_F','handR','q_O','foreR')},**{k:gold for k in('k_A','k_B','k_J')}}; hide=[n for n in F.parts if only and n not in only]
    F.draw(x,y,H,pose=po,face=face,swap=swap,show=('crown','openL' if oL else 'fistL','openR' if oR else 'fistR'),hide=hide+(['tasB'] if oR else []),jitter=jitter,parts_fx=pf,tint=lum,shadow=0,rim=.42,**kw); return F.solve(x,y,H,po,jitter=jitter,**kw)
