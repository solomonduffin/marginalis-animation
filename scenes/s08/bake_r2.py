"""round 2: the city's roof becomes a fool's cap (no gold dome), the palace wall is the city's own hatched masonry with one open arch, an arched mirror, lids that look shut."""
import sys,math; sys.path[:0]=['.','scenes/s08']; import cv2,numpy as np,skia; from PIL import Image; cv2.setNumThreads(4); C='assets/cut/s08/'
from bake_city import ss,noise
def load(p): return np.asarray(Image.open(p).convert('RGBA')).copy()
def lay(h,w):
    b=np.zeros((h,w,4),np.uint8); s=skia.Surface(b,colorType=skia.kRGBA_8888_ColorType); return b,s,s.getCanvas()
def pt(c,st=None): return skia.Paint(AntiAlias=True,Color4f=skia.Color4f(*c),**({} if st is None else dict(Style=skia.Paint.kStroke_Style,StrokeWidth=st,StrokeCap=skia.Paint.kRound_Cap,StrokeJoin=skia.Paint.kRound_Join)))
def over(a,b):
    A=a.astype(np.float32)/255; B=b.astype(np.float32)/255; al=B[...,3:]+A[...,3:]*(1-B[...,3:]); c=B[...,:3]+A[...,:3]*A[...,3:]*(1-B[...,3:]); return (np.clip(np.dstack([c/np.maximum(al,1e-4),al]),0,1)*255).round().astype(np.uint8)
def save(n,a): Image.fromarray(a).save(C+n,compress_level=2)
def city():
    a=load(C+'city.png'); h,w=a.shape[:2]; f=a[...,:3].astype(np.float32); y,x=np.mgrid[0:h,0:w]; gold=((f[...,0]-f[...,2])>38)&(f[...,1]>f[...,0]*.52)
    top=(y<232)&(x>1165)&(x<1535); a[top,3]=0
    m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.array([(1066,596),(1125,492),(1343,474),(1580,492),(1642,596),(1351,566)])],255); mm=cv2.GaussianBlur(m.astype(np.float32)/255,(0,0),2)[...,None]; L=(f@np.array([.299,.587,.114],np.float32))[...,None]/255; tile=.94+.10*((np.sin(x*.19+(y//17)%2*3.14)>.0)&(y%17>3))[...,None]; red=np.array([150,22,14],np.float32)*(.35+1.25*L)*tile; f=f*(1-mm)+red*mm; a[...,:3]=np.clip(f,0,255)
    cv2.polylines(a,[np.array([(1066,596),(1125,492),(1343,474),(1580,492),(1642,596)])],False,(12,6,6,255),6,cv2.LINE_AA)
    U=170; a=np.concatenate([np.zeros((U,w,4),np.uint8),a],0); h+=U; b,s,c=lay(h,w); c.translate(0,U); ink=(.045,.02,.022,1); X0=1350
    def horn(base0,base1,ctl,tip,wd,cols,n=9):
        t=np.linspace(0,1,80)[:,None]; P0=np.array([(base0[0]+base1[0])/2,(base0[1]+base1[1])/2]); q=(1-t)**3*P0+3*t*(1-t)**2*np.array(ctl[0])+3*t*t*(1-t)*np.array(ctl[1])+t**3*np.array(tip); d=np.gradient(q,axis=0); nn=np.stack([-d[:,1],d[:,0]],1); nn/=np.linalg.norm(nn,axis=1)[:,None]; w_=(wd*(1-t[:,0])**.75*(1+.25*np.sin(t[:,0]*3.1))+7)[:,None]; l,r=q+nn*w_/2,q-nn*w_/2
        for i in range(n):
            i0,i1=int(i*79/n),int((i+1)*79/n)+1; p=skia.Path(); p.addPoly([skia.Point(*v) for v in np.concatenate([l[i0:i1+1],r[i0:i1+1][::-1]])],True); c.drawPath(p,pt(cols[i%2]))
        p=skia.Path(); p.addPoly([skia.Point(*v) for v in np.concatenate([l,r[::-1]])],True); c.save(); c.clipPath(p,skia.ClipOp.kIntersect,True); g=np.random.default_rng(int(tip[0]))
        for i in range(2,78,2): a0=q[i]-nn[i]*w_[i]*.02*g.random(); a1=r[i]; c.drawLine(*a0,*(a1+d[i]*2.5),pt(ink,2.6))
        for i in range(0,n): i0=int(i*79/n); c.drawLine(*l[i0],*r[i0],pt(ink,3.2))
        c.restore(); c.drawPath(p,pt(ink,8.)); c.drawCircle(*tip,21,pt((.80,.52,.14,1))); c.drawCircle(*tip,21,pt(ink,6)); c.drawLine(tip[0]-12,tip[1]+4,tip[0]+12,tip[1]+4,pt(ink,4)); c.drawCircle(tip[0]-6,tip[1]-8,4,pt((1,.86,.5,1)))
    R_=(.52,.065,.045,1); O=(.60,.35,.11,1); K_=(.16,.05,.045,1)
    horn((1190,236),(1330,236),((1210,60),(1080,-10)),(1010,150),150,(R_,O)); horn((1370,236),(1512,236),((1500,60),(1640,0)),(1704,160),150,(O,K_)); horn((1240,240),(1460,240),((1250,20),(1330,-150)),(1500,10),190,(O,R_),10)
    r=skia.Rect.MakeLTRB(1172,214,1530,250); c.drawRect(r,pt((.62,.38,.13,1))); c.drawRect(r,pt(ink,7)); [c.drawLine(x_,218,x_+10,246,pt(ink,3)) for x_ in range(1184,1524,15)]; s.flushAndSubmit()
    n=noise(h,w,46,9); bb=b.astype(np.float32); bb[...,:3]*=(.72+.5*n)[...,None]; a=over(a,np.clip(bb,0,255).astype(np.uint8)); save('city2.png',a)
def window():
    lo=load(C+'low.png'); print(lo.shape); s=.84; W,H=3400,2200; q=cv2.resize(lo,None,fx=s,fy=s,interpolation=cv2.INTER_AREA); q=np.clip(q.astype(np.float32)*1.7-cv2.GaussianBlur(q,(0,0),1.6).astype(np.float32)*.7,0,255).astype(np.uint8); px,py=W-q.shape[1],560; q=cv2.copyMakeBorder(q,py,H-q.shape[0]-py if H-q.shape[0]-py>0 else 0,px//2,px-px//2,cv2.BORDER_REFLECT)[:H];      # the woodcut at its own size (it was 1.42: thick soft lines); only the middle is ever seen
    al=q[...,3:].astype(np.float32)/255; w=q[...,:3].astype(np.float32)/255*al+np.array([.06,.022,.025],np.float32)*(1-al); cx=W/2; OY=340; o=load(C+'window.png').astype(np.float32)/255
    def lancet(a0,a1,top,bot): r=a1-a0; return [(a0,bot)]+[(a1-r*math.cos(v),top+r*.88-r*math.sin(v)) for v in np.linspace(0,math.pi/3,20)]+[(a0+r*math.cos(v),top+r*.88-r*math.sin(v)) for v in np.linspace(math.pi/3,0,20)]+[(a1,bot)]
    def pm(P,b=.8): m=np.zeros((H,W),np.uint8); cv2.fillPoly(m,[np.round(np.array(P)*8).astype(np.int32)],255,cv2.LINE_AA,3); return cv2.GaussianBlur(m,(0,0),b).astype(np.float32)/255
    big=pm(lancet(cx-330,cx+330,150+OY,1290+OY)); d=cv2.distanceTransform((big<.5).astype(np.uint8),cv2.DIST_L2,5)
    # a surround of long cut stones round the arch, inked like the city
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); an=np.arctan2(yy-(OY+800),xx-cx); ring=(d>0)&(d<96); k=np.where(yy<OY+800,np.floor((an+math.pi)*7.),np.floor(yy/112)); g=np.random.default_rng(4).random(400)[(np.abs(k).astype(int)*2+(xx>cx))%400]; st=np.array([.56,.32,.17],np.float32)*(.72+.42*g+.22*(noise(H,W,60,3)-.5))[...,None]; kk=np.where(yy<OY+800,((an+math.pi)*7.)%1,(yy/112)%1); jl=np.where(yy<OY+800,.022,.05); joint=(kk<jl)|(kk>1-jl); hat=(((xx+yy)*.095)%1<.30)&(xx>cx)&(d>26+26*noise(H,W,26,6)); st[joint|(d<9)|(d>87)]=(.045,.02,.022); st[hat]*=.32
    m=cv2.GaussianBlur(ring.astype(np.float32),(0,0),.8)[...,None]; w*=(1-.55*np.exp(-np.maximum(d-96,0)/36.))[...,None]; w=w*(1-m)+st*m; w*=(.62+.55*np.exp(-d/420.))[...,None]; warm=np.exp(-d/70.)[...,None]*(1-big[...,None]); w+=np.array([.16,.06,.012],np.float32)*warm*.55
    B=big[...,None]; w=w*(1-B)+o[...,:3]*B; sill=o[1268+OY:1340+OY,int(cx-390):int(cx+390),:3]; w[1268+OY:1340+OY,int(cx-390):int(cx+390)]=sill; hole=np.zeros((H,W),np.float32)
    op=pm(lancet(cx-262,cx+262,232+OY,1262+OY),.9); hole=np.maximum(hole,op); e=cv2.GaussianBlur(op,(0,0),4)*(1-op); w+=np.array([.9,.5,.15],np.float32)*(e*.9)[...,None]*B
    save('window2.png',(np.clip(np.dstack([w,1-hole]),0,1)*255).round().astype(np.uint8))
def mirror():
    a=load(C+'frame.png'); t=a[52:1418,30:326,:3]; t=np.concatenate([t,t[::-1]],0); W,H,b=1100,1500,176; r=(W-b)/2; P=[(b/2,H-b/2+30)]+[(b/2,y) for y in np.linspace(H-b/2,W/2,60)]+[(W/2-r*math.cos(v),W/2-r*math.sin(v)) for v in np.linspace(0,math.pi,120)[1:-1]]+[(W-b/2,y) for y in np.linspace(W/2,H-b/2,60)]+[(W-b/2,H-b/2+30)]
    def sweep(P,b,v0=0):
        P=np.array(P,float); d=np.gradient(P,axis=0); n=np.stack([-d[:,1],d[:,0]],1); n/=np.linalg.norm(n,axis=1)[:,None]; L,R=P+n*b/2,P-n*b/2; ln=np.concatenate([[0],np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))])*(t.shape[1]/b)+v0; bf,s,c=lay(H,W); im=skia.Image.fromarray(np.ascontiguousarray(np.dstack([t,np.full(t.shape[:2],255,np.uint8)])),colorType=skia.kRGBA_8888_ColorType); sh=im.makeShader(skia.TileMode.kClamp,skia.TileMode.kRepeat,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)); pos=[];uv=[]; cc=[]
        for i in range(len(P)): pos+=[skia.Point(*L[i]),skia.Point(*R[i])]; uv+=[skia.Point(1,ln[i]),skia.Point(t.shape[1]-1,ln[i])]; cc+=[0xFFFFFFFF]*2
        c.drawVertices(skia.Vertices(skia.Vertices.kTriangleStrip_VertexMode,pos,uv,cc),skia.Paint(Shader=sh,AntiAlias=True),skia.BlendMode.kModulate); s.flushAndSubmit(); return bf
    A=sweep(P,b); B=sweep([(x,H-b/2) for x in np.linspace(0,W,40)],b,300); sh=cv2.GaussianBlur(B[...,3].astype(np.float32)/255,(0,0),9); f=A.astype(np.float32); f[...,:3]*=(1-.55*sh)[...,None]; m=B[...,3:].astype(np.float32)/255; f=f*(1-m)+B.astype(np.float32)*m; al=f[...,3]/255; din=cv2.distanceTransform((al>.5).astype(np.uint8),cv2.DIST_L2,5); q=f[...,:3]/255; q=q*.72+cv2.GaussianBlur(q,(0,0),7)*.28; pr=np.clip(din/26,0,1); q*=(.42+.62*np.sin(pr*math.pi/2))[...,None]; ln=np.exp(-((din-30)/3.)**2)+np.exp(-((din-3)/3.5)**2); q*=(1-.72*np.clip(ln,0,1))[...,None]; y,x=np.mgrid[0:H,0:W]; q*=(1.08-.30*(x/W*.5+y/H*.5))[...,None]; g=np.array([1.,.93,.80],np.float32); save('mirror2.png',(np.clip(np.dstack([q*g,al]),0,1)*255).round().astype(np.uint8))
    gl=np.zeros((H,W),np.uint8); cv2.fillPoly(gl,[np.array([(b-6,H-b+6)]+[(W/2-(W/2-b+6)*math.cos(v),W/2-(W/2-b+6)*math.sin(v)) for v in np.linspace(0,math.pi,80)]+[(W-b+6,H-b+6)]).astype(np.int32)],255,cv2.LINE_AA); save('glass2.png',np.dstack([np.full((H,W,3),255,np.uint8),gl]))
def lids():
    k=2.4; b,s,c=lay(int(72*k),int(112*k)); c.translate(56*k,36*k); c.scale(k,k); ink=(.055,.022,.022,1); q=lambda p0,p1,p2,w,cc=ink:(lambda p:(p.moveTo(*p0),p.quadTo(*p1,*p2),c.drawPath(p,pt(cc,w))))(skia.Path())
    p=skia.Path(); p.moveTo(-46,2); p.quadTo(0,-34,46,0); p.quadTo(0,40,-46,2); c.drawPath(p,pt((.33,.16,.09,.62))); p=skia.Path(); p.moveTo(-38,2); p.quadTo(0,-20,38,1); p.quadTo(0,12,-38,2); c.drawPath(p,pt((.62,.34,.18,.45)))
    q((-49,-1),(0,34),(49,-3),5.6); q((-40,-13),(0,-30),(40,-14),1.8,(.10,.04,.035,.8)); q((-30,-6),(0,-17),(30,-7),1.2,(.10,.04,.035,.55)); [q((x,16.5-(x/49)**2*17),(x*1.06,22-(x/49)**2*14),(x*1.16,28-(x/49)**2*13),2.5) for x in(-37,-26,-14,-3,9,20,31,40)]; s.flushAndSubmit(); f=b.astype(np.float32); al=np.maximum(f[...,3:]/255,1e-3); f[...,:3]=np.clip(f[...,:3]/al,0,255); save('eye_shut2.png',f.astype(np.uint8))
for j in (sys.argv[1].split(',') if len(sys.argv)>1 else ['city','window','mirror','lids']): globals()[j]()
