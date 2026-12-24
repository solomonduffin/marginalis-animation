"""quick look without the GPU: python scenes/s15/soft.py out.png t,t,.. [cellwidth] [cols]"""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from geo import *; import skia; from PIL import Image
Image.MAX_IMAGE_PIXELS=None
T=[float(x) for x in sys.argv[2].split(',')]; W=int(sys.argv[3]) if len(sys.argv)>3 else 640; H=W*9//16; C=int(sys.argv[4]) if len(sys.argv)>4 else 4; K=W/1920
LT=unit(np.array([-.85,-.53,.29])); LD=np.asarray(Image.open(AP('scenes/s15/land_small.png')).convert('RGBA')) if os.path.exists(AP('scenes/s15/land_small.png')) else None
if LD is None: im=Image.open(AP('assets/plates/s15/land.jpg')).convert('RGBA').resize((2048,2048)); im.save(AP('scenes/s15/land_small.png')); LD=np.asarray(im)
land=skia.Image.fromarray(np.ascontiguousarray(LD),skia.kRGBA_8888_ColorType); _im={}
def tex(p):
    if p not in _im: a=np.asarray(Image.open(AP(p)).convert('RGBA')).astype(float); a[...,:3]*=a[...,3:]/255; _im[p]=skia.Image.fromarray(np.ascontiguousarray(a.astype('u1')),skia.kRGBA_8888_ColorType)
    return _im[p]
def col(c): return skia.Color4f(*[float(min(max(x,0),1)) for x in c],1).toColor()
S=skia.Surface(W*C,H*((len(T)+C-1)//C)); c=S.getCanvas(); sh=land.makeShader(skia.TileMode.kClamp,skia.TileMode.kClamp,skia.SamplingOptions(skia.FilterMode.kLinear))
for n,TF in enumerate(T):
    t=told(TF); CF=camF(TF); sh_=shot(TF)
    c.save(); c.translate((n%C)*W,(n//C)*H); c.clipRect(skia.Rect(0,0,W,H)); d=float(ss(t,15.2,18.9)); p,r,u,f,F=viewc(CF); hy=H/2+F*K*f[2]/math.hypot(f[0],f[1]); c.clear(col(np.array([.42,.5,.56])*(1-d)+.03)); c.drawRect(skia.Rect(0,hy,W,H),skia.Paint(Color=col(np.array([.66,.61,.52])*(1-d)+.03))); c.translate(W/2,H/2); c.scale(K,K)
    m=pxc(MOON,CF); c.drawCircle(float(m[0]),float(m[1]),F*MR/MD,skia.Paint(Color=col(np.array([.9,.87,.8])*(1-d)+.03),AntiAlias=True)) if m[2]>0 else None
    for k in sorted([k_ for k_ in range(10) if not (sh_=='B' and k_ in (2,5,7,8,9))],key=lambda k:-FLEET[k][1]):
        o,sc,e=ship(k,TF); M=T4(o)@rot('Z',e[2])@rot('X',e[0]); P=ap(M,SHIPV*sc); q=pxc(P,CF)
        for g in SHIPF:
            nn=np.cross(P[g[1]]-P[g[0]],P[g[2]]-P[g[0]]); nn=unit(nn); 
            if nn@(P[g[0]]-p)>0: continue
            pa=skia.Path(); pa.addPoly([skia.Point(float(a[0]),float(a[1])) for a in q[list(g)]],True); c.drawPath(pa,skia.Paint(Color=col(np.array([.12,.14,.17])*(1-d)+.35*max(nn@LT,0)*(1-d)+.02),AntiAlias=True))
    VV=paper(TF); X=ap(body(t),VV.reshape(-1,3)); q=pxc(X,CF); it=[]
    if t>=LN[0]:
        nn=unit(np.cross(X[TR[:,1]]-X[TR[:,0]],X[TR[:,2]]-X[TR[:,0]])); ce=X[TR].mean(1); back=((ce-p)*nn).sum(1)>0
        for k in range(len(TR)):
            if q[TR[k],2].min()>.5: it.append((q[TR[k],2].mean(),0,k))
    for I,M,k in place(t,tpeople(TF),VV,CF[0]):
        if M is None: continue
        w,h=I['w'],I['h']; Q=pxc(ap(M,[(-w/2,0,0),(w/2,0,0),(w/2,0,h),(-w/2,0,h)]),CF)
        if Q[:,2].min()>.5: it.append((Q[:,2].mean()-.3,1,(I,Q,k)))
    for z,ty,g in sorted(it,key=lambda a:-a[0]):
        if ty==0:
            l=.40+.75*max((nn[g]@LT)*(-1 if back[g] else 1),0); a=q[TR[g]]; pt=[skia.Point(float(x),float(y)) for x,y in a[:,:2]]
            if back[g]: pa=skia.Path(); pa.addPoly(pt,True); c.drawPath(pa,skia.Paint(Color=col(np.array([.83,.78,.67])*l),AntiAlias=True))
            else: vv=skia.Vertices(skia.Vertices.kTriangles_VertexMode,pt,[skia.Point(float(UV[i][0]*2047),float((1-UV[i][1])*2047)) for i in TR[g]],[col((l,l,l))]*3); c.drawVertices(vv,skia.Paint(Shader=sh),skia.BlendMode.kModulate)
        else:
            I,Q,k=g; im=tex(I['tex']%k if '%d' in I['tex'] else I['tex']); cr=I.get('crop',(0,0,1,1)); iw,ih=im.width(),im.height(); ts_=[(cr[0]*iw,(1-cr[1])*ih),(cr[2]*iw,(1-cr[1])*ih),(cr[2]*iw,(1-cr[3])*ih),(cr[0]*iw,(1-cr[3])*ih)]; P_=[skia.Point(float(a),float(b)) for a,b in Q[:,:2]]; X_=[skia.Point(float(a),float(b)) for a,b in ts_]; o=[0,1,2,0,2,3]
            c.drawVertices(skia.Vertices(skia.Vertices.kTriangles_VertexMode,[P_[i] for i in o],[X_[i] for i in o],[0xffffffff]*6),skia.Paint(Shader=im.makeShader(skia.TileMode.kDecal,skia.TileMode.kDecal,skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kNone))),skia.BlendMode.kModulate)
    if sh_ in 'AB':
        a_,b_=pxc([FOOL,FOOL+[0,0,FH]],CF); w_=abs(b_[1]-a_[1])*.2; c.drawRect(skia.Rect(a_[0]-w_,b_[1],a_[0]+w_,a_[1]),skia.Paint(Color=0xffcc3322,Style=skia.Paint.kStroke_Style,StrokeWidth=5))
    c.restore(); c.drawString('%.2f'%TF,(n%C)*W+6,(n//C)*H+16,skia.Font(None,14),skia.Paint(Color=0xffffffff))
S.makeImageSnapshot().save(sys.argv[1])
