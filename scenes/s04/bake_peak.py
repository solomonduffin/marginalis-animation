"""The close shot of the child (18.5 to 19.5): the same painted hand as bake_figs.py, twice the size, with open eyes; and the plaster behind it at 1:1. Writes only assets/cut/s04/pk_*.png and assets/plates/s04/pkwall.png"""
import re,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from bakelib import *
_s=open('scenes/s04/bake_figs.py',encoding='utf-8').read(); _a=_s.index('for kind,s,n in (('); exec(compile(_s[:_a].replace('from bakelib import *',''),'figs','exec'))      # brush, arms, bodies; none of its files are written
K=2
class Ink2(Ink):
    """the same brush on a canvas twice as large"""
    def __init__(s,seed,w=1400,h=H_): s.a=np.zeros((h*K,w*K,4),np.uint8); s.s=skia.Surface(s.a); s.c=s.s.getCanvas(); s.r=np.random.RandomState(seed); s.h,s.w=h,w; s.c.scale(K,K); s.c.translate(200,220) if h==H_ else None      # wide enough for a stretched arm
    def out(s,name,flake=.42,seed=7):
        a=s.a.astype(np.float32)/255
        if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]]
        al=a[...,3]; rgb=a[...,:3]/np.maximum(al[...,None],1e-3); h,w=al.shape
        dx=(noise(h,w,22,seed,3)-.5)*11; dy=(noise(h,w,22,seed+4,3)-.5)*11; yy,xx=np.mgrid[0:h,0:w].astype(np.float32); al=cv2.remap(al,xx+dx,yy+dy,cv2.INTER_LINEAR); rgb=cv2.remap(rgb,xx+dx,yy+dy,cv2.INTER_LINEAR)
        n=noise(h,w,20,seed+9,4); n2=noise(h,w,180,seed+2,3); keep=ss(flake-.10-.10*n2,flake+.02-.10*n2,n); al=np.clip(al*(.10+.90*keep)*(.80+.30*noise(h,w,60,seed+1,3)),0,1); wr(C+name+'.png',rgb,al)
def figp(name,kind,a,seed,n,l=(230,210)):
    k=Ink2(seed); c={'C':RD,'D':OC}[kind]; sx={'C':62,'D':82}[kind]; k.line([(GX,262),(GX,190)],c,34); body(k,kind); arm(k,GX-sx,300,a[0],a[1],c,n=n); arm(k,GX+sx,300,a[2],a[3],c,l[0],l[1],n=n,sp=150); k.out('pk_'+name,flake=.36,seed=seed)
def headp(name,kind,yaw,pit,eye,pup,mouth,brow,seed,lid=0.):
    """the head of bake_figs, with eyes that can open as wide as fear: eye = size, pup = size of the pupil"""
    k=Ink2(seed,300,300); r=96; g=150; c={'C':RD,'D':OC}[kind]; mx,my=g+yaw*r*.42,g+pit*r*.5
    rad=(lambda d:r*(.98+.17*abs(math.cos(math.radians((d-yaw*24)*4.5))))) if kind=='C' else (lambda d:r*(1.0+.06*math.cos(math.radians(2*d))))
    ed=lambda f:[(g+math.sin(math.radians(d))*rad(d)*f,g-math.cos(math.radians(d))*rad(d)*f) for d in range(0,360,4)]
    if kind=='D': k.line([(g+yaw*24,g-r),(g+yaw*24+10,g-r-34)],DK,15,11)
    k.shape(ed(1.),c); pp=ed(.965); k.line(pp+pp[:2],WH,6)
    if kind=='D':
        cap=[(g+math.sin(math.radians(d))*r*1.05,g-math.cos(math.radians(d))*r*1.06) for d in range(-60,61,8)]; low=[(g+x*r*.90,g-r*.50+(1-x*x)*r*.03+yaw*x*4) for x in np.linspace(1,-1,9)]; k.shape(cap+low,DK)
        for i in range(-3,4): k.line([(g+i*22+yaw*8,g-r*.54),(g+i*15+yaw*14,g-r*(.96-.02*i*i))],OC,5,4)
    if kind=='C':
        for d in range(0,360,40): a=math.radians(d+20+yaw*24); k.line([(g+math.sin(a)*r*.80,g-math.cos(a)*r*.80),(g+math.sin(a)*r*.98,g-math.cos(a)*r*.98)],WH,6,3)
    mc=DK if kind=='D' else WH; y0=my+62
    if mouth=='o': k.ell(mx,y0,13,16,mc)
    elif mouth=='wob': k.line([(mx-24,y0+5),(mx-12,y0-4),(mx,y0+3),(mx+12,y0-4),(mx+24,y0+5)],mc,8,7)
    else: k.line([(mx-22,y0+6),(mx-8,y0-2),(mx+8,y0-2),(mx+22,y0+6)],mc,8,7)
    for s in(-1,1):
        ex=mx+s*41*(1-abs(yaw)*.18); ey=my-2; sq=1-.32*max(0,s*yaw); R=28*eye
        k.ell(ex,ey,R*sq,R*1.05,WH); px,py=ex+yaw*R*.52*sq,ey+pit*R*.5; k.ell(px,py,12*pup*sq,13*pup,(.10,.08,.08)); k.dot(px-3.5*pup,py-4.5*pup,2.6*pup,WH); k.ell(ex,ey,R*sq,R*1.05,(.2,.14,.14),5)
        if brow: k.line([(ex+s*26,ey-R-3+brow),(ex,ey-R-12),(ex-s*22,ey-R-12-brow*.8)],mc if kind=='C' else (.2,.14,.14),7,5)
    k.out('pk_'+name,flake=.20,seed=seed)
if 'wall' not in sys.argv:
    figp('D_reach','D',(100,90,18,-12),40,9); figp('D_push','D',(103,88,8,-6),41,9); figp('D_hit','D',(106,100,2,-20),42,9); figp('D_drop','D',(100,94,72,84),43,9)
    figp('C_look','C',(108,96,66,-74),30,7,(170,120)); figp('C_reach','C',(116,120,40,-8),31,7,(150,95)); figp('C_hide','C',(118,-64,62,244),32,7)
    headp('hD_see','D',.62,.12,1.08,1.,'w',9,34); headp('hD_fear','D',.60,.06,1.24,.80,'wob',12,34); headp('hD_hit','D',.42,.0,1.36,.58,'o',14,34); headp('hD_still','D',.0,.04,1.36,.50,'o',12,34); headp('hD_ask','D',-.60,.10,1.22,.80,'wob',13,34)
    headp('hC_see','C',.60,.06,1.05,1.,'w',8,33); headp('hC_fear','C',.62,.14,1.26,.72,'o',12,33); headp('hC_hand','C',.40,.55,1.22,.8,'wob',13,33)
# the plaster, seen from near: hatching of the print, scale 1.5, old limewash, flakes that never lie on a face
W,H=2200,1300; b=lum(rd(P+'vault.png'))[560:560+867,560:560+1467]; b[:,564:586]=b[:,524:546]; b=cv2.resize(b,(W,H),interpolation=cv2.INTER_CUBIC); b[:,1300:]=b[:,400:1300][:,::-1]; hp=b-blur(b,16); hp/=max(1e-3,float(hp.std())); fine=noise(H,W,5,21,2)-.5
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); X,Y=xx-W/2,yy-H/2
keep=np.maximum.reduce([ss(330,210,np.hypot(X-x,Y-y)) for x,y in((-330,-130),(-790,-60),(-790,230),(-330,120),(-330,330),(-330,500))]+[ss(120,60,np.abs(Y-40))*ss(-420,-300,X)*ss(330,230,X)])      # both faces and the stretched arm stay clean
nn=noise(H,W,120,77,4)+.22*(noise(H,W,300,5,2)-.5)-.24*keep; chip=ss(.665,.682,nn)
top=-452+46*(noise(H,W,190,9,4)-.5)*2+30*np.sin(X/310.); rockm=ss(4,-4,Y-top)      # upper edge of the plaster, raw stone above
pl=.72+.060*hp+.13*(noise(H,W,420,15,4)-.5)+.16*(noise(H,W,60,16,4)-.5)+.10*fine; st=.30+.105*hp+.05*fine
m=np.clip(chip+rockm,0,1); e=blur(m,1.6); sh=np.roll(np.roll(e,5,0),6,1)-e; g=pl*(1-m)+st*m; g=g-.62*np.clip(sh*(1-m),0,1)+.30*np.clip(-sh,0,1)*(1-m)
wr(P+'pkwall.png',np.clip(g,0.02,1)); 
