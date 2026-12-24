"""Old forearms (top row, t<1) against new ones (t>=1), same poses."""
from kit import *
import json,os
DUR=4.
def v3(S,path):
    P=Puppet(S,path); r=json.load(open(path+'/rig_v3.json')); P.rig=r; P.parts=r['parts']
    for v in P.parts.values():
        for f in [v['img']]+list(v.get('faces',{}).values()): S.tex(os.path.join(path,f))
    return P
def v2(S,path):
    return v3(S,path)
def v4(S,path):
    P=Puppet(S,path); r=json.load(open(path+'/rig_v4.json')); P.rig=r; P.parts=r['parts']
    for v in P.parts.values():
        for f in [v['img']]+list(v.get('faces',{}).values()): S.tex(os.path.join(path,f))
    return P
def v2old(S,path):
    P=Puppet(S,path); f=path+'/rig_v2.json'; r=json.load(open(f if os.path.exists(f) else path+'/rig.json')); P.rig=r; P.parts=r['parts']; return P
def setup(S):
    d='assets/cut/fool/'; S.a=v2(S,d+'motley'); S.b=v4(S,d+'motley'); S.la=v2(S,d+'outline'); S.lb=v4(S,d+'outline'); S.bg=S.tex('research/raw/book/vellum_ljs225_endleaf.jpg')
def draw(S,t):
    S.sprite(S.bg,0,0,w=2600); k=dict(shadow=.4,rim=.4); P=S.a if int(t)%2==0 else S.b; L=S.la if int(t)%2==0 else S.lb
    if t<2:
        P.draw(-760,500,900,t=t,face='calm',show=('marotte',),mface='smug',**k)
        P.draw(-370,500,900,t=t,pose=add(walk(.15),dict(foreR=-20)),face='happy',show=('marotte',),mface='laugh',seed=1,**k)
        P.draw(20,500,900,t=t,pose=dict(armR=-75,foreR=-55,armL=60,foreL=20,h_compass=70),face='wonder',show=('compass',),seed=2,**k)
        P.draw(400,500,900,t=t,pose=dict(armL=30,foreL=60),face='blank',show=('robe','crown','compass'),seed=3,**k)
        L.draw(770,500,900,t=t,pose=dict(armL=20,foreL=-10,armR=-30,foreR=-60),face='sad',seed=4,**k)
    else: P.draw(0,1350,2300,t=t,pose=dict(armR=-60,foreR=-70,armL=50,foreL=55,h_compass=70),face='wonder',show=('compass',),seed=2,**k)
