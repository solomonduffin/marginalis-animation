"""Pen and brush for s28: a soft or small scan is painted over, stroke by stroke, in the size in which it is shown. Colours come from the scan, the strokes follow its forms (structure tensor), then thin hatching, then ink lines by hand."""
import numpy as np,cv2,skia,math
cv2.setNumThreads(4)
def field(im,s1=2.,s2=14.):
    """direction of the painted forms at every point (radians, along the edges)"""
    g=cv2.GaussianBlur(im.mean(-1).astype(np.float32),(0,0),s1); x,y=cv2.Sobel(g,cv2.CV_32F,1,0),cv2.Sobel(g,cv2.CV_32F,0,1); a,b,c=[cv2.GaussianBlur(q,(0,0),s2) for q in(x*x,x*y,y*y)]; return .5*np.arctan2(2*b,a-c)+math.pi/2
def canvas(w,h): a=np.zeros((h,w,4),np.uint8); s=skia.Surface(a,colorType=skia.kRGBA_8888_ColorType,alphaType=skia.kPremul_AlphaType); return a,s.getCanvas(),s
def get(a,s):
    s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; f=a.astype(np.float32)/255; al=f[...,3:]; return f[...,:3]/np.maximum(al,1e-3),al
def on(base,a,s):
    c,al=get(a,s); return base*(1-al)+c*al
def strokes(im,mask,ang,passes,seed=0):
    """im rgb 0..1, mask 0..1; passes: (spacing, width, length, alpha, blur of the colour, jitter of light, hatch): hatch 0 = paint, >0 = that much darker or lighter than the ground"""
    h,w=im.shape[:2]; r=np.random.RandomState(seed); out=im.copy()
    for sp,wd,ln,al,bl,ji,ha in passes:
        src=cv2.GaussianBlur(im.astype(np.float32),(0,0),bl) if bl else im; ys,xs=np.mgrid[0:h:sp,0:w:sp]; xs=(xs+r.uniform(-.6,.6,xs.shape)*sp).ravel(); ys=(ys+r.uniform(-.6,.6,ys.shape)*sp).ravel(); ix,iy=np.clip(xs,0,w-1).astype(int),np.clip(ys,0,h-1).astype(int); k=mask[iy,ix]>.3; xs,ys,ix,iy=xs[k],ys[k],ix[k],iy[k]; o=r.permutation(len(xs)); a,c,s=canvas(w,h)
        col=src[iy,ix]*(1+r.normal(0,ji,(len(xs),1)))+r.normal(0,ji*.35,(len(xs),3))
        if ha: sg=np.where(r.uniform(size=len(xs))<.62,-1.,.8)[:,None]; col=col*(1+sg*ha)+(sg>0)*np.array([.05,.035,.0])*ha*3
        col=np.clip(col,0,1); t=ang[iy,ix]+r.normal(0,.10,len(xs)); L=ln*r.uniform(.55,1.25,len(xs)); W=wd*r.uniform(.6,1.3,len(xs)); P=skia.Paint(AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeCap=skia.Paint.kRound_Cap); bend=r.normal(0,.09,len(xs))
        for i in o:
            dx,dy=math.cos(t[i])*L[i]/2,math.sin(t[i])*L[i]/2; q=skia.Path(); q.moveTo(xs[i]-dx,ys[i]-dy); q.quadTo(xs[i]-dy*bend[i]*2,ys[i]+dx*bend[i]*2,xs[i]+dx,ys[i]+dy); P.setStrokeWidth(float(W[i])); P.setColor4f(skia.Color4f(float(col[i,0]),float(col[i,1]),float(col[i,2]),al)); c.drawPath(q,P)
        out=on(out,a,s)
    return out
def spl(P,n=16):
    P=np.array(P,float); o=[]
    for i in range(len(P)-1):
        a,b,c,d=P[max(0,i-1)],P[i],P[i+1],P[min(len(P)-1,i+2)]
        for k in range(n): u=k/n; o.append(.5*((2*b)+(-a+c)*u+(2*a-5*b+4*c-d)*u*u+(-a+3*b-3*c+d)*u**3))
    return np.array(o+[P[-1]])
def ink(c,P,wd,col=(.13,.07,.05),al=.9,seed=0,ends=(.12,.12),n=14):
    """one stroke of the pen: swells in the middle, thin at the ends, not quite even"""
    L=spl(P,n); t=np.gradient(L,axis=0); t/=np.maximum(np.linalg.norm(t,axis=1)[:,None],1e-6); N=np.stack([-t[:,1],t[:,0]],-1); m=len(L); u=np.linspace(0,1,m); r=np.random.RandomState(seed+m); z=cv2.GaussianBlur(r.randn(1,m).astype(np.float32),(0,0),5)[0]*1.2; w=wd*(.75+.5*np.clip(z,-1,1)*.5)*np.clip(np.minimum(u/max(ends[0],1e-3),(1-u)/max(ends[1],1e-3)),.12,1)/1.; A,B=L+N*w[:,None]/2,L-N*w[:,None]/2; q=skia.Path(); q.addPoly([skia.Point(*map(float,p)) for p in np.r_[A,B[::-1]]],True); c.drawPath(q,skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*map(float,col),al)))
def poly(c,P,col,al=1.,sp=True,blur=0,n=10):
    L=spl(list(P)+[P[0]],n) if sp else P; q=skia.Path(); q.addPoly([skia.Point(*map(float,p)) for p in L],True); p=skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*map(float,col),al))
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    c.drawPath(q,p); return q
def mask(w,h,P,soft=1.2,sp=True):
    a,c,s=canvas(w,h); poly(c,P,(1,1,1),1.,sp); s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; m=a[...,3].astype(np.float32)/255; return cv2.GaussianBlur(m,(0,0),soft) if soft else m
def save(f,rgb,a,rim=None):
    """rim: (width px, rgb) an aged paper edge outside the form"""
    if rim:
        k=int(rim[0]*2+1); b=cv2.GaussianBlur(cv2.dilate((a>.5).astype(np.float32),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(k,k))),(0,0),.8); rgb=rgb*a[...,None]+np.array(rim[1])*(1-a[...,None]); a=np.maximum(a,b)
    o=np.dstack([np.clip(rgb[...,::-1],0,1),a])*255; ys,xs=np.where(a>.01); y0,y1,x0,x1=max(0,ys.min()-2),ys.max()+3,max(0,xs.min()-2),xs.max()+3; cv2.imwrite(f,o[y0:y1,x0:x1].astype(np.uint8)); return [int(x0),int(y0),int(x1-x0),int(y1-y0)]
