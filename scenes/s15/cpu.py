"""round 1: stills without the GPU queue, on the CPU stage of scene 5 (read only): python scenes/s15/cpu.py out.jpg t,t,... [scale] [cols]. No tear light, no moon, no grade."""
import sys,os,importlib.util,time; sys.path[:0]=['scenes/s05','.','scenes/s15']
import numpy as np,cv2; from PIL import Image,ImageDraw
sp=importlib.util.spec_from_file_location('cpu05','scenes/s05/cpu.py'); C=importlib.util.module_from_spec(sp); a_=sys.argv; sys.argv=['x']; 
try: sp.loader.exec_module(C)
except SystemExit: pass
sys.argv=a_; os.chdir(C.R)
import skia,kit.tear as KT
def crack(S,P,t,open=1.,run=1.,width=8.,center=None,r=0,**k):
    P=np.asarray(P,float); n=max(int(len(P)*run),2); w=np.broadcast_to(width,(len(P),))
    def f(c):
        for i in range(n-1):
            for ww,co in ((2.7,0xffe8d8b8),(2.,0xffa030d0)): c.drawLine(*map(float,(*P[i],*P[i+1])),skia.Paint(AntiAlias=True,StrokeWidth=float(w[i]*ww*open),StrokeCap=skia.Paint.kRound_Cap,Color=co))
    S.draw2d(f,key=None)
KT.crack=crack
class St(C.Stage):
    def shader(s,*a,**k): pass
    def tex(s,img,key=None):
        if isinstance(img,dict): return img['tex']
        if key and not isinstance(img,(str,C.Tex)): s._t.pop(key,None)
        t=C.Stage.tex(s,img,key); 
        if key=='s15frame': t.write=lambda b,t=t:s._wr(t,b)
        return t
    def _wr(s,t,b): a=np.frombuffer(b,np.uint8).reshape(1080,1920,4).astype(np.float32)/255; t.lv=[a]
    def mesh(s,img,pts,shade=None,z=0,opacity=1.,tint=(1,1,1),uv=None,blend='over',screen=False,**k):
        t=s.tex(img); L=t.level(s.ss/2); h,w=L.shape[:2]; P=np.asarray(pts,float); n,m=P.shape[:2]; M=s.cammat(z,screen); q=P.reshape(-1,2)@M[:2,:2].T+M[:2,2]
        if uv is None: u,v=np.meshgrid(np.linspace(0,1,m),np.linspace(0,1,n)); T=np.stack([u*w,v*h],-1).reshape(-1,2)
        else: T=np.asarray(uv,float).reshape(-1,2)*[w,-h]+[0,h]
        I=[]
        for i in range(n-1):
            for j in range(m-1): a=i*m+j; I+=[a,a+1,a+m,a+1,a+m+1,a+m]
        if not hasattr(t,'sk') or t.skl is not L: t.sk=skia.Image.fromarray(np.ascontiguousarray((L.clip(0,1)*255).astype(np.uint8)),skia.kRGBA_8888_ColorType,skia.kPremul_AlphaType); t.skl=L
        a=np.zeros((s.RH,s.RW,4),np.uint8); c=skia.Surface(a).getCanvas(); V=skia.Vertices(skia.Vertices.VertexMode.kTriangles_VertexMode,[skia.Point(float(x),float(y)) for x,y in q],[skia.Point(float(x),float(y)) for x,y in T],None,I); c.drawVertices(V,skia.Paint(AntiAlias=True,Shader=t.sk.makeShader(skia.TileMode.kDecal,skia.TileMode.kDecal,skia.SamplingOptions(skia.FilterMode.kLinear))),skia.BlendMode.kSrcOver); del c
        a=(a[...,[2,1,0,3]] if skia.kN32_ColorType==skia.kBGRA_8888_ColorType else a).astype(np.float32)/255; s._bl(s.cv,a[...,:3]*np.array(tint,np.float32)*opacity,a[...,3:]*opacity,blend)
if __name__=='__main__':
    sp=importlib.util.spec_from_file_location('sc','scenes/s15/scene.py'); m=importlib.util.module_from_spec(sp); sp.loader.exec_module(m); K=float(sys.argv[3]) if len(sys.argv)>3 else .5; c=int(sys.argv[4]) if len(sys.argv)>4 else 2; S=St(K); m.setup(S)
    T=[float(x) for x in sys.argv[2].split(',')]; L=[]
    for t in T:
        q=time.time(); S.begin(t); m.draw(S,t); im=Image.fromarray((S.cv[...,:3].clip(0,1)*255).astype(np.uint8)); ImageDraw.Draw(im).text((8,6),f'{t:.3f}',fill='white'); L.append(im); print(t,round(time.time()-q,1),flush=True)
    W,H=L[0].size; Z=Image.new('RGB',(c*(W+4),-(-len(L)//c)*(H+4)))
    for i,im in enumerate(L): Z.paste(im,(i%c*(W+4),i//c*(H+4)))
    Z.save(sys.argv[1],quality=92)
