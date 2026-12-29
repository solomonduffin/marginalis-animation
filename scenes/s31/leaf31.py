"""The torn leaf of s31 (last order, 29 December): what closes over the hole is a PAGE and not skin. One leaf of the book (vellum, ruled lines, gold frame and ivy of the page of s09), torn in two along a crooked zigzag that leans.
  setup(S)                    paints the two halves once
  halves(S,gap,...)           the two halves, each gap units away from where they meet; 0 = shut
  ring(S,T,k,hot)             his golden circle on top of the leaf
All from cleared pictures of the project: assets/cut/page/vellum.png, assets/plates/tear/border.png."""
import os,math
import numpy as np
from PIL import Image,ImageFilter
from kit import tear as TR
R_=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..')
W_,H_=600.,800.; PX=2.; X0,Y0=0.,-100.          # the leaf in stage units, its picture is PX times as large; its middle on the stage
# the tear through the leaf: height from the middle of the leaf, how far the tooth stands out of the leaning line
TEETH=((-430,6),(-352,-40),(-316,36),(-248,-48),(-206,26),(-166,-20),(-128,44),(-60,-46),(-22,20),(20,-30),(58,48),(122,-44),(160,14),(196,-28),(238,42),(302,-38),(340,20),(430,-14))
def seam(y): y=np.asarray(y,float); return -20-.34*y+np.interp(y,*np.array(TEETH,float).T)
def _paint():
    w,h=int(W_*PX),int(H_*PX); P=lambda f:Image.open(os.path.join(R_,f)).convert('RGBA'); v=P('assets/cut/page/vellum.png').rotate(90,expand=True).resize((w,h),Image.LANCZOS)
    a=np.asarray(v).astype(np.float32)[...,:3]/255.; q=a.reshape(-1,3).mean(0); a=np.clip(q+(a-q)*1.5,0,1)
    b=P('assets/plates/tear/border.png').rotate(90,expand=True); s=w/b.width; b=b.resize((w,int(b.height*s)),Image.LANCZOS); m=h//2; bb=Image.new('RGBA',(w,h)); bb.paste(b.crop((0,0,w,m)),(0,0)); bb.paste(b.crop((0,b.height-(h-m),w,b.height)),(0,m)); b=np.asarray(bb).astype(np.float32)/255.
    Y,X=np.mgrid[0:h,0:w].astype(np.float32); x0,x1=.225*w,.712*w; y0,y1=.218*h,.782*h; r=np.random.default_rng(31)
    def line(d,wd,c,al):          # a ruled line of the scribe: thin, not quite even
        nonlocal a
        k=np.clip(wd-np.abs(d)+.5,0,1)*al; a=a*(1-k[...,None])+np.array(c)*k[...,None]
    n=int((y1-y0)/54); col=(.52,.20,.13)
    for i in range(1,n): yy=y0+(y1-y0)*i/n; line(np.where((X>x0+12)&(X<x1-12),Y-yy-1.2*np.sin(X*.011+i),99),1.7,col,.80*(.8+.2*r.random()))
    for xx in(x0+44,x0+54,x1-54,x1-44): line(np.where((Y>y0+6)&(Y<y1-6),X-xx,99),1.4,col,.7)
    al=b[...,3:]; a=a*(1-al)+b[...,:3]*al
    e=np.minimum(np.minimum(X,w-1-X),np.minimum(Y,h-1-Y)); a*=(.80+.20*np.clip(e/70,0,1))[...,None]
    # the outline: cut by hand, a little uneven; the tear: teeth, crumbs, a light raw core
    f=lambda u,k:sum(np.sin(u*c+j*1.7+k)*g for j,(c,g) in enumerate(((.013,2.4),(.041,1.5),(.13,.9),(.31,.6)))); out=np.minimum(np.minimum(X-6-f(Y,0),w-7-X-f(Y,2)),np.minimum(Y-6-f(X,4),h-7-Y-f(X,6))); body=np.clip(out+.5,0,1)
    ys=Y[:,0]/PX-H_/2; xs=(seam(ys)+W_/2)*PX; j=np.zeros(h)
    for c,g in((9,5.),(4,3.6),(1.6,2.4)): z=r.normal(size=h+80); k=np.exp(-(np.arange(-40,41)/c)**2/2); z=np.convolve(z,k/np.sqrt((k*k).sum()),'valid'); j+=g*z[:h]
    H=[]
    for sd in(-1,1):
        cut=np.clip(((xs+j)[:,None]-X)*-sd+.5+(24 if sd<0 else 0),0,1)          # the left half reaches a little over the right one
        im=Image.fromarray((cut*255).astype(np.uint8)); g1=np.asarray(im.filter(ImageFilter.GaussianBlur(13))).astype(np.float32)/255.; n2=np.asarray(Image.fromarray((r.random((h//6+1,w//6+1))*255).astype(np.uint8)).resize((w,h),Image.BICUBIC)).astype(np.float32)/255.
        core=np.clip((.86+.16*(n2-.5)-g1)*14,0,1)[...,None]; c=a*(1-core)+np.array((1.,.965,.87))*(.90+.10*n2[...,None])*core; brk=np.exp(-((g1-.87)/.030)**2)[...,None]; c=c*(1-.34*brk)
        H.append((np.concatenate([np.clip(c,0,1),(cut*body)[...,None]],-1)*255+.5).astype(np.uint8))
    return H
def setup(S): S.leaf31=[S.tex(a,key=f's31leaf{i}') for i,a in enumerate(_paint())]
def halves(S,gap=0.,bright=1.,rot=0.,lift=0.,tint=(.90,.75,.52)):
    """gap: how far each half still is from the seam. rot: how far they lean apart. The right half was put on a little too low and askew"""
    for i,sd in((1,1),(0,-1)):
        S.sprite(S.leaf31[i],X0+sd*gap+(5 if i else 0),Y0+(6 if i else 0)-lift,scale=1/PX,rot=sd*rot+(1.6 if i else -.5),bright=bright,tint=tint,shadow=.75,shadow_off=(7,9),shadow_blur=11,edge=.5)
def ring(S,T,k=1.,hot=0.):
    """the golden circle, whole, drawn on the leaf"""
    import skia
    q=[T.pt(TR.RING*math.sin(a),-TR.RING*math.cos(a)) for a in np.linspace(0,2*math.pi*k,181)]
    def fn(c):
        p=skia.Path(); [(p.moveTo if i==0 else p.lineTo)(x-X0,y-Y0) for i,(x,y) in enumerate(q)]
        for w,col in((10.,(.16,.07,.02,.85)),(6.4,(.93,.62,.14,1)),(2.2,(1,.86,.42,1))): c.drawPath(p,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*col),Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeJoin=skia.Paint.kRound_Join))
    S.draw2d(fn,key=f's31ring{k:.3f}',w=760,h=860,x=X0,y=Y0,res=2,bright=1.+.9*hot)
    S.points(q,34+26*hot,(1.0,.55,.12,.05+.13*hot),blend='add')
