"""The close shot of the child, last round: flower and child hold hands, the line parts them, the grey child looks at its own hand and then up at him. Same brush as bake_peak.py. Writes only assets/cut/s04/pg_*.png"""
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
_t=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'bake_peak.py'),encoding='utf-8').read(); exec(compile(_t[:_t.index("if 'wall' not in sys.argv")].replace('ey+pit*R*.5','ey+(pit if PP is None else PP)*R*.5'),'peak','exec'))
PP=None      # pupils up or down apart from the tilt of the face
S_=.95; FOOT={'C':(-800.,900.),'D':(-330.,846.)}; SX={'C':62,'D':82}      # as in scene.py: scale and place on the screen
def aim(kind,side,ln,dx,J,bend,short=0.):
    """two angles and lengths so that the wrist ends on the screen point J; bend = degrees the elbow leaves the straight line; short = stops that many units before J"""
    x,y=(J[0]-FOOT[kind][0]-dx)/S_,(J[1]-FOOT[kind][1])/S_; a=math.radians(ln); u,v=x*math.cos(a)+y*math.sin(a),-x*math.sin(a)+y*math.cos(a)
    dx_,dy_=u-side*SX[kind],v-(300-GY); d=math.hypot(dx_,dy_)-short; m=math.degrees(math.atan2(dy_,dx_)); l=d/2/math.cos(math.radians(bend)); return (m+bend,m-bend),(l,l)
def fig2(name,kind,L,Rr,seed,n,spL=138,spR=150):
    k=Ink2(seed); c={'C':RD,'D':OC}[kind]; sx=SX[kind]; k.line([(GX,262),(GX,190)],c,34); body(k,kind)
    for s,(a,l),sp in((-1,L,spL),(1,Rr,spR)): arm(k,GX+s*sx,300,a[0],a[1],c,l[0],l[1],n=n,sp=sp)
    k.out('pg_'+name,flake=.36,seed=seed)
J0,J1,J2=(-556,306),(-550,308),(-560,302); F=(230,210)      # where the two hands are joined
if 'heads' not in sys.argv:
    fig2('D_reach','D',aim('D',-1,-2,0,J0,-20,26),((18,-12),F),40,9); fig2('D_fear','D',aim('D',-1,2,8,J0,-18,26),((18,-12),F),40,9); fig2('D_push','D',aim('D',-1,4,14,J1,-12,26),((8,-6),F),41,9); fig2('D_hit','D',aim('D',-1,-3,-3,J2,-18,26),((2,-20),F),42,9); fig2('D_cut','D',aim('D',-1,0,0,J2,-18,26),((6,-18),(225,200)),42,9)
    fig2('D_see','D',((98,94),(168,150)),aim('D',1,0,0,(-104,22),56),43,9); fig2('D_sink','D',((101,95),(170,155)),((74,22),(150,135)),43,9)
    fig2('C_hold','C',((108,96),F),aim('C',1,0,0,J0,26,30),30,7); fig2('C_pull','C',((112,100),F),aim('C',1,-1,-2,J1,16,30),30,7); fig2('C_fear','C',((116,110),F),aim('C',1,1,2,J2,24,30),31,7); fig2('C_lost','C',((112,104),F),aim('C',1,0,0,(-668,268),34),32,7)
headp('hD_hand','D',.60,.30,1.26,.92,'wob',15,34); PP=-.62; headp('hD_up','D',.52,.17,1.20,1.02,'w',15,34); PP=None; headp('hD_us','D',.06,-.02,1.28,.92,'wob',15,34)
