"""s17, the hug (21.375 to 26.1 s): both arms drawn new, each as ONE arm, in the pen and cloth of the rest of him. Coordinates = the pixels of torso.png (look_peak.py shows them).
  hugR  the near arm: shoulder, bent elbow, fore-arm, gold band, back of the hand, four separate fingers over the neck of the stick that go round its far edge
  hugT  its thumb, a part of its own: it strokes the little one's hood
  hugL  the far arm: shoulder, bent elbow, fore-arm, gold band (behind the stick)
  hugF  its hand, closed round the foot of the stick
python scenes/s17/build_peak.py"""
import sys,os; sys.path.insert(0,os.getcwd()); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import json,math
import build_hug as H
from build_hug import *
from build_turn import tube
O='assets/cut/s17/'; BOX=(-330,40,740,720); F_='assets/cut/fool/motley/'
W_,H_=BOX[2]-BOX[0],BOX[3]-BOX[1]; YY,XX=np.mgrid[0:H_,0:W_]; XX=XX+BOX[0]; YY=YY+BOX[1]
def sheet(seed): d=Pen(BOX); d.seed=seed; return d
def tex(d,pig,to=None): t=d.tex(pig); return t if to is None else np.clip(t*(np.array(to,np.float32)/np.median(t,(0,1)))**.9,0,255)
def shade(d,m,a,col=(.75,1.,1.12)): d.col=d.col*(1-(np.clip(a,0,1)*m)[...,None]*np.array(col,np.float32))
def side(p,wd):
    """1 at the line p, 0 wd pixels from it"""
    z=np.ones((H_,W_),np.uint8)*255; cv2.polylines(z,[np.round((spl(p)-[BOX[0],BOX[1]])*16).astype(np.int32)],False,0,3,cv2.LINE_AA,4); return np.clip(1-cv2.distanceTransform((z>90).astype(np.uint8),cv2.DIST_L2,5)/wd,0,1)
def cloth_(d,to,seed):
    """the card's ochre, worn: the paint ran thin in places and the skin of the page shows through"""
    t=tex(d,'ochreC',to); u=np.clip((nz(H_,W_,42,seed)+.8*nz(H_,W_,11,seed+1)-.62)/1.0,0,1)[...,None]*.60; v=np.clip((nz(H_,W_,60,seed+2)-.3)/1.2,0,1)[...,None]*.48; t=t*(1-v)+t*np.array([.90,.80,.66],np.float32)*v; return t*(1-u)+np.array([238,206,152],np.float32)*(t/np.maximum(G(t,6),1))*u
def pin(d,x,y):
    a=np.asarray(Image.open(F_+'armR_v3.png' if os.path.exists(F_+'armR_v3.png') else O+'emb_col/armR.png').convert('RGBA')).astype(np.float32); r=json.load(open(O+'emb_col/rig.json'))['parts']['armR']['pivot']; a=np.asarray(Image.open(O+'emb_col/armR.png').convert('RGBA')).astype(np.float32); cx,cy=int(r[0]),int(r[1]); R=27; c=a[cy-R:cy+R,cx-R:cx+R,:3]; Y,X=np.mgrid[-R:R,-R:R]; m=np.clip(24.5-np.hypot(X,Y),0,1)[...,None]; j,i=int(y-BOX[1]-R),int(x-BOX[0]-R); d.col[j:j+2*R,i:i+2*R]=d.col[j:j+2*R,i:i+2*R]*(1-m)+c*m; d.ink[j:j+2*R,i:i+2*R]*=1-m[...,0]
    t=np.linspace(0,6.6,14); q=Pen(BOX); q.seed=5; q.line([(x+23*np.cos(k),y+23*np.sin(k)) for k in t],6,.9); q.line([(x-3,y-9),(x+4,y),(x-2,y+9)],4.5,.9); d.own=np.maximum(d.own,q.ink)
def band(d,p,seed):
    """a gold band: two rims and a row of small beads, no zigzag (nothing that could be read)"""
    m=d.poly(np.array(p,float)); m=np.clip((G(m,2.)-.5)*2.4+.5,0,1); g=PG['gold']; t=g[mi(np.arange(H_)+90)][:,mi(np.arange(W_)+40)]; t=t*.40+np.array([214,162,62],np.float32)*(d.tex('ochreC')/np.median(d.tex('ochreC'),(0,1)))*.62; form(d,m,'ochreC',7.5,seed=seed,tex=np.clip(t,0,255),shade=.35)
def flesh(d,m,seed,w=7.5): form(d,m,'fleshC',w,seed=seed,shade=.12,tex=np.clip(d.tex('fleshC')*SKN,0,255))
def blush(d,m,pts,r=17,a=.42):
    b=sum(np.exp(-((XX-x)**2+(YY-y)**2)/(2.*(r*.62)**2)) for x,y in pts)*a*m; d.col=d.col*(1-b[...,None])+np.array([222,112,82],np.float32)*b[...,None]
def fingers(d,palm,F,seed,extra=()):
    """palm and fingers under one contour; what lies between the fingers stays open"""
    m=d.poly(spl(palm,closed=True))
    for p,r in F: m=np.maximum(m,tube(d,p,r))
    m=np.clip((G(m,1.4)-.5)*3+.5,0,1); flesh(d,m,seed); return m
def across(p,u,k,bow=4.):
    """a short crease across a finger at u of its length"""
    c=spl(p); i=int(u*(len(c)-1)); q=c[i]; t=c[min(i+3,len(c)-1)]-c[max(i-3,0)]; t=t/np.hypot(*t); n=np.array([-t[1],t[0]]); return [tuple(q+n*k),tuple(q+t*bow),tuple(q-n*k)]
SKN=np.array([1.0,.905,.80],np.float32); PINR=(565.,195.); PINL=(55.,188.); THB=(168.,226.); FC_=(108.,583.)
def near():
    d=sheet(311)
    # the sleeve, one outline from the shoulder round the elbow to the wrist
    o=[(548,132),(500,146),(470,192),(454,238),(449,266),(438,292),(431,328),(424,346),(414,374),(396,383),(372,376),(346,368),(322,349),(292,331),(262,305),(216,268),(196,298),(172,338),(206,372),(236,390),(264,418),(298,440),(328,468),(362,486),(394,514),(428,526),(460,545),(494,546),(524,553),(556,543),(578,522),(592,492),(605,460),(607,428),(614,392),(611,352),(616,314),(609,272),(608,232),(592,168)]
    s=d.poly(spl(o,closed=True)); form(d,s,'ochreC',9.2,seed=12,shade=.20,tex=cloth_(d,(226,164,96),61))
    shade(d,s,.24*side([(196,370),(262,420),(326,470),(396,518),(462,548),(528,557),(578,532)],46)**1.3+.18*side([(612,240),(617,316),(614,396),(600,480)],30)**1.3)          # lower side and back of the arm lie in shade
    shade(d,s,.30*side([(408,378),(446,398),(486,404)],40)**1.6)                                          # the crook of the elbow
    L=lambda *p,w=6.5,a=.8,t=.18,sd=0:d.line(p,w*1.3,min(1.,a*1.15),t,seed=sd)
    # the cloth is pulled into the crook and bends round the elbow
    L((404,374),(440,398),(488,408),(524,400),w=8,a=.95); L((396,384),(424,424),(470,452),(520,452),(546,430),w=7); L((380,384),(396,430),(436,480),(488,502),w=6.5,a=.75); L((356,376),(364,416),(388,458),w=5.5,a=.65)
    L((436,322),(470,346),(508,350),w=6.5,a=.75); L((448,270),(484,300),(512,306),(520,296),w=5.5,a=.6)
    L((590,236),(590,310),(576,384),(552,430),w=6,a=.62); L((546,226),(540,288),(552,330),(546,352),w=5.5,a=.5)
    L((250,312),(262,344),(256,376),w=5.5,a=.62); L((290,340),(306,374),(300,410),w=5,a=.5); L((226,290),(230,318),(218,348),w=5,a=.6)
    d.hatch([(570,530),(520,549),(458,541),(394,511),(322,462),(250,404)],36,11,64,seed=14,al=.75); d.hatch([(613,280),(611,396),(600,474),(572,530)],32,12,66,seed=15,al=.66); d.hatch([(520,398),(486,410),(446,400)],22,10,-70,seed=18,al=.6)
    pin(d,556,186)
    # the gold band
    b=[(236,262),(206,240),(150,336),(180,358)]; band(d,b,21)
    for k,(x,y) in enumerate(((214,264),(201,286),(188,307),(175,328))): d.line([(x-5,y),(x,y-5),(x+5,y),(x,y+5),(x-5,y)],4.,.85,.6,seed=k)
    # the hand: back, and four fingers that go over the neck of the stick and round its far edge
    F=[([(120,160),(66,122),(4,98)],[21,19,17]),([(104,196),(50,164),(-10,148)],[21,19.5,17.5]),([(106,236),(54,211),(-2,199)],[20,18.5,16.5]),([(124,272),(78,254),(28,247)],[18,16.5,14.5])]
    palm=[(204,254),(176,214),(146,152),(118,142),(94,176),(84,212),(90,250),(112,290),(146,316),(166,328),(184,306)]
    m=fingers(d,palm,F,31); shade(d,m,.34*side([(164,330),(124,296),(84,266),(28,262)],30)**1.4,(.55,1.,1.15))
    for p,_ in F:          # they bend away over the edge: a little shade there, a crease at each joint
        e=np.array(p[-1],float); q=np.array(p[1],float); t=(e-q)/np.hypot(*(e-q)); v=(XX-e[0])*t[0]+(YY-e[1])*t[1]; w_=np.exp(-((XX-e[0])**2+(YY-e[1])**2)/(2*24.**2)); shade(d,m,.36*np.clip((v+10)/22,0,1)*w_,(.5,1.,1.2)); d.line(across(p,.90,9,5),4.6,.72,.15); d.line(across(p,.80,7,4),3.8,.5,.15)
    blush(d,m,[(116,160),(98,196),(100,235),(120,270)],19,.36)
    for x,y in((116,158),(97,195),(99,235),(119,270)): d.line([(x-1,y-11),(x-9,y-1),(x-3,y+10)],5,.72,.15)          # knuckles
    d.line([(186,262),(160,232),(140,206)],4.2,.42,.1); d.line([(176,292),(148,268),(134,252)],4.2,.38,.1)
    return d
def thumb():
    d=sheet(331); m=fingers(d,[(192,252),(178,214),(156,196),(140,214),(150,244),(174,268)],[([(164,226),(120,146),(90,62)],[24,19.5,15.5])],41); shade(d,m,.30*side([(190,240),(142,150),(106,62)],26)**1.4,(.55,1.,1.15)); blush(d,m,[(116,136)],16,.3)
    d.line([(97,112),(105,105),(116,107)],4.6,.7,.15); d.line([(83,66),(80,54),(88,48),(97,53),(100,65)],4.4,.66,.15); return d
def far():
    d=sheet(351)
    o=[(66,136),(22,150),(-16,206),(-60,290),(-108,376),(-156,456),(-186,520),(-184,578),(-146,616),(-90,628),(-30,624),(20,622),(34,574),(40,524),(8,512),(-34,496),(-58,474),(-40,424),(4,352),(48,282),(84,232),(98,180)]
    s=d.poly(spl(o,closed=True)); form(d,s,'blueC',9.2,seed=16,shade=.22)
    shade(d,s,.42*side([(-190,540),(-176,594),(-120,628),(-40,630),(20,628)],50)**1.4+.40*side([(-58,474),(-90,488),(-124,488)],34)**1.6,(1.,.85,.6))
    L=lambda *p,w=6.5,a=.8,t=.18,sd=0:d.line(p,w*1.3,min(1.,a*1.15),t,seed=sd)
    L((-52,478),(-86,494),(-126,492),(-150,476),w=8,a=.95); L((-48,484),(-72,522),(-112,542),(-150,534),w=6.5,a=.8); L((-30,494),(-44,536),(-78,572),w=5.5,a=.7); L((-44,426),(-84,440),(-116,430),w=6,a=.75); L((-14,376),(-54,392),(-78,380),w=5.5,a=.6); L((2,514),(-4,548),(-18,578),w=5,a=.6); L((-22,232),(-60,318),(-98,384),w=5,a=.45)
    d.hatch([(-176,590),(-124,624),(-40,622),(14,616)],24,12,-62,seed=17,al=.6)
    band(d,[(16,508),(50,512),(46,632),(10,630)],23)
    for k,(x,y) in enumerate(((32,535),(31,558),(30,581),(28,604))): d.line([(x-5,y),(x,y-5),(x+5,y),(x,y+5),(x-5,y)],4.,.85,.6,seed=k)
    return d
def fist_():
    d=sheet(371); cx,cy=FC_; a=math.radians(-8); T=lambda x,y:(cx+x*math.cos(a)-y*math.sin(a),cy+x*math.sin(a)+y*math.cos(a))
    F=[([T(-34,60),T(8,66),T(42,62)],[18,17.5,15.5]),([T(-26,24),T(16,28),T(53,24)],[20,19,17]),([T(-24,-14),T(18,-12),T(57,-16)],[20.5,19.5,17.5]),([T(-30,-52),T(14,-53),T(50,-58)],[20,19,17])]
    m=d.poly(spl([T(*q) for q in((-74,-40),(-52,-62),(-26,-70),(-8,-40),(-4,10),(-14,62),(-38,78),(-66,56),(-78,30))],closed=True)); m=np.clip((G(m,1.4)-.5)*3+.5,0,1); flesh(d,m,43); tot=m.copy()
    for i,(p,r) in enumerate(F):          # each finger with its own contour, open towards the back of the hand
        f=tube(d,p,r); flesh(d,f,44+i,6.8); tot=np.maximum(tot,f); e=np.array(p[-1],float); w_=np.exp(-((XX-e[0])**2+(YY-e[1])**2)/(2*22.**2)); shade(d,f,.42*np.clip((XX-e[0]+12)/22,0,1)*w_,(.5,1.,1.2)); d.line(across(p,.82,8,5),4.6,.7,.15); d.line(across(p,.70,6,4),3.6,.45,.15)
    back=d.poly(spl([T(*q) for q in((-74,-36),(-52,-58),(-32,-62),(-22,-34),(-20,10),(-28,56),(-42,70),(-64,52),(-76,28))],closed=True)); back=G(back,3.); keep=d.ink.copy(); t=np.clip(d.tex('fleshC')*SKN,0,255); d.col=d.col*(1-back[...,None])+t*back[...,None]; d.ink=np.maximum(keep*(1-back),0)
    kn=[T(-24,-52),T(-18,-14),T(-20,24),T(-30,58)]; blush(d,tot,kn,18,.36)
    for x,y in kn: d.line([(x-2,y-10),(x+6,y),(x-1,y+10)],5,.75,.15)
    d.line([T(-66,-8),T(-46,-14),T(-34,-18)],4,.4,.1); d.line([T(-66,18),T(-48,20),T(-36,22)],4,.36,.1); shade(d,tot,.30*side([T(-60,62),T(-20,86),T(42,82)],26)**1.4,(.55,1.,1.15))
    ct=d.ink*0; q=Pen(BOX); q.seed=9; q.line([T(-78,30),T(-64,56),T(-44,76)],7,.9); q.line([T(-76,-40),T(-58,-58)],7,.9); d.ink=np.maximum(d.ink,q.ink)
    k0=d.ink.copy(); h=np.clip((G(np.maximum(d.poly(spl([T(*q) for q in((-76,-34),(-72,-52),(-54,-70),(-36,-66),(-38,-44),(-56,-26))],closed=True)),tube(d,[T(-62,-46),T(-26,-84),T(26,-92)],[19,18.5,15])),1.4)-.5)*3+.5,0,1); flesh(d,h,49,7); b_=T(-62,-30); e_=np.clip(1.5-np.hypot(XX-b_[0],YY-b_[1])/26.,0,1); d.ink*=1-e_; q=Pen(BOX); q.seed=19; q.line([T(-79,-22),T(-77,-44),T(-62,-65),T(-46,-76)],7.5,.9); d.ink=np.maximum(d.ink,q.ink); tot=np.maximum(tot,h); blush(d,h,[T(-22,-84)],15,.3); d.line(across([T(-62,-46),T(-26,-84),T(26,-92)],.62,8,4),4.4,.65,.15); x=T(18,-91); d.line([T(12,-99),T(30,-101),T(36,-92),T(30,-84),T(14,-84)],4.2,.62,.15)          # the thumb lies over the top
    return d
def arrive(pts):
    """when the colour gets there: values along a path"""
    p=np.array([q[:2] for q in pts],float); v=[q[2] for q in pts]; best=np.full((H_,W_),1e9,np.float32); out=np.zeros((H_,W_),np.float32)
    for i in range(len(p)-1):
        e=p[i+1]-p[i]; u=np.clip(((XX-p[i][0])*e[0]+(YY-p[i][1])*e[1])/(e@e),0,1); D=np.hypot(XX-p[i][0]-u*e[0],YY-p[i][1]-u*e[1]); k=D<best; best=np.where(k,D,best); out=np.where(k,v[i]+(v[i+1]-v[i])*u,out)
    return (G(out.astype(np.float32),14)+.012*nz(H_,W_,30,9)).clip(0,1)*255
def build():
    AR=arrive([(0,180,0.),(200,300,.03),(520,500,.19),(556,186,.38)]); AL=arrive([(110,580,0.),(30,570,.03),(-140,550,.19),(55,188,.36)]); R={}
    for n,f,pv,z,par,ar in(('hugL',far,PINL,9.0,'torso',AL),('hugT',thumb,THB,9.28,'hugR',AR),('hugR',near,PINR,9.3,'torso',AR),('hugF',fist_,FC_,9.65,'torso',AL)):
        d=f(); line,col,al=d.done(); ys,xs=np.where(al>.01); x0,y0,x1,y1=max(0,xs.min()-4),max(0,ys.min()-4),xs.max()+5,ys.max()+5; R[n]=dict(img=n+'.png',pivot=[pv[0]-BOX[0]-x0,pv[1]-BOX[1]-y0],scale=1.,z=z,parent=par,at=list(pv)); A=np.clip(al*255,0,255)
        for k,c in(('line',line),('col',col),('arr',np.repeat(ar[...,None],3,2))): Image.fromarray(np.dstack([c,A])[y0:y1,x0:x1].clip(0,255).astype(np.uint8)).save(f'{O}emb_{k}/{n}.png')
    R['hugT']['at']=[R['hugR']['pivot'][0]+THB[0]-PINR[0],R['hugR']['pivot'][1]+THB[1]-PINR[1]]
    for k in('line','col','arr'): f=f'{O}emb_{k}/rig.json'; r=json.load(open(f)); r['parts'].update(R); json.dump(r,open(f,'w'))
    print('ok',{n:q['pivot'] for n,q in R.items()})
def seam():
    """the bare paper along the cut right edge of his jacket (a white sliver beside the elbow) takes the colour of the shadowed cloth. Only the rig of these shots, not the one of the last second"""
    f=O+'emb_col/torso.png'; bk=O+'emb_col/torso_0.png'; a=np.asarray(Image.open(bk if os.path.exists(bk) else f).convert('RGBA')).astype(np.float32); (None if os.path.exists(bk) else Image.fromarray(a.astype(np.uint8)).save(bk)); h,w=a.shape[:2]; m=np.pad((a[...,3]>128).astype(np.uint8),1); dd=cv2.distanceTransform(m,cv2.DIST_L2,5)[1:-1,1:-1]; X=np.arange(w)[None,:]; Y=np.arange(h)[:,None]; L=a[...,:3].mean(-1); sat=a[...,2]-a[...,0]
    k=np.clip((16-dd)/5,0,1)*np.clip((X-330)/30.,0,1)*np.clip((Y-300)/40.,0,1)*np.clip((L-95)/40,0,1)*np.clip((40-sat)/30,0,1); k=G(k.astype(np.float32),.8)[...,None]; a[...,:3]=a[...,:3]*(1-k)+np.array([66,62,66],np.float32)*(.7+.35*(L/160.).clip(0,1))[...,None]*k; Image.fromarray(a.clip(0,255).astype(np.uint8)).save(f)
if __name__=='__main__': build(); seam()
