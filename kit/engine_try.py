"""Cut-paper compositor on the GPU. Coordinates: stage units = pixels at 1080p, origin at screen centre, x right, y DOWN.
z = depth (0 = focus plane, >0 further, <0 nearer). Positions and sizes are given AS SEEN WITH THE CAMERA AT REST; parallax appears when the camera moves.
Things are painted in the order you call them. See docs/KIT.md."""
import os,math,ctypes,contextlib,sys,struct
for _d in('nvapi64.dll',):
    try: ctypes.WinDLL(_d)          # puts OpenGL on the NVIDIA GPU
    except OSError: pass
import numpy as np, moderngl, skia
from PIL import Image
from .motion import step,clamp
Image.MAX_IMAGE_PIXELS=None
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); W,H=1920,1080; F=1600.
LIB=open(os.path.join(ROOT,'kit','lib.glsl'),encoding='utf-8').read()
VS='''#version 430
in vec2 uv; uniform mat3 M; uniform vec2 px; uniform vec2 pad; uniform vec4 crop; uniform vec4 wave; uniform vec4 wave2; out vec2 v; out vec2 sp;
void main(){ vec2 q=mix(-pad,vec2(1)+pad,uv); v=mix(crop.xy,crop.zw,q); vec2 l=v*px;
 if(wave.x!=0.) l+= (wave.w<.5?vec2(0,1):vec2(1,0))*wave.x*sin((wave.w<.5?l.x:l.y)/wave.y*6.28318+wave.z)*(wave2.x>0.?smoothstep(0.,1.,wave2.y>0.?1.-v.y:v.y):1.);
 vec3 s=M*vec3(l,1); sp=s.xy; gl_Position=vec4(s.x*2.-1.,1.-s.y*2.,0,1);} '''
FS='''#version 430
'''+LIB+'''
in vec2 v; in vec2 sp; out vec4 o; uniform sampler2D tex; uniform vec2 px; uniform vec3 tint; uniform vec3 addc; uniform float edge,opacity,sat,bright,contrast,gild,glint,rim,dissolve,T,emit,flatc,lodb; uniform vec3 flatcol; uniform vec3 dcol; uniform vec2 L; uniform vec2 sun; uniform float scl; uniform sampler2D mtex; uniform int hasm;
float A(vec2 u){ return (u.x<0.||u.y<0.||u.x>1.||u.y>1.)?0.:texture(tex,u,lodb).a; }
void main(){ vec4 c=(v.x<0.||v.y<0.||v.x>1.||v.y>1.)?vec4(0):texture(tex,v,lodb); float a=c.a; vec3 r=a>1e-4?c.rgb/a:vec3(0);
 float l=dot(r,vec3(.299,.587,.114)); float hue=smoothstep(.27,.42,min(r.r,r.g*1.25)-r.b)*smoothstep(.16,.36,l);
 r=mix(vec3(l),r,sat); r=(r-.5)*contrast+.5; r*=bright*tint; r=mix(r,flatcol,flatc);
 float g=clamp(gild+glint*hue,0.,1.);
 if(g>0.){ vec2 q=v*px*.045; float n=fbm(q)*.7+.3*vnoise(q*7.); vec2 e=vec2(.35,0); vec2 gr=vec2(fbm(q*.8+e.xy)-fbm(q*.8-e.xy),fbm(q*.8+e.yx)-fbm(q*.8-e.yx)); vec2 mic=(hash22(floor(v*px*.5))-.5)*.10;
  vec3 N=normalize(vec3(gr*1.1+mic*1.6,1.)); vec3 Lq=normalize(vec3((sun-sp)*vec2(1.6,1.)*1.1,.55)); vec3 Hq=normalize(Lq+vec3(0,0,1)); float s=pow(max(dot(N,Hq),0.),38.); float br=pow(max(dot(N,Hq),0.),7.);
  float ll=pow(clamp(l*1.12,0.,1.),.72); vec3 G=mix(vec3(.13,.055,.01),vec3(.78,.50,.11),smoothstep(.12,.66,ll)); G=mix(G,vec3(1.,.86,.50),smoothstep(.62,1.,ll)*.85); G*=.80+.18*n+.22*br; G+=vec3(1.,.82,.45)*s*(.12+.75*ll*ll); 
  vec3 K=r*(1.+.55*br*hue)+vec3(1.,.82,.45)*s*hue*glint*.95; r=mix(r,mix(K,G,clamp(gild,0.,1.)),max(gild,step(.001,glint*hue))); }
 if(edge>0.&&a>.02){ vec2 q=v*px; float tp=max(length(dFdx(q)),length(dFdy(q))); float w=clamp(7.,2.6*tp,13.*tp); vec2 e=w/px, f=e*.707; float n=min(min(min(A(v+vec2(e.x,0)),A(v-vec2(e.x,0))),min(A(v+vec2(0,e.y)),A(v-vec2(0,e.y)))),min(min(A(v+f),A(v-f)),min(A(v+vec2(f.x,-f.y)),A(v+vec2(-f.x,f.y)))));
  float mx=max(r.r,max(r.g,r.b)),mn=min(r.r,min(r.g,r.b)); float pale=smoothstep(.42,.66,dot(r,vec3(.299,.587,.114))/max(.35,dot(tint,vec3(.333))*bright))*(1.-smoothstep(.34,.62,(mx-mn)/max(mx,1e-3))); r*=mix(vec3(1),vec3(.50,.385,.29),edge*pale*(1.-smoothstep(.05,.95,n))); }
 r+=addc; if(rim>0.){ vec2 d=L/px; float e=A(v)-A(v+d); float e2=A(v)-A(v-d); r+=rim*.55*clamp(e,0.,1.); r*=1.-rim*.75*clamp(e2,0.,1.);} 
 if(dissolve>0.){ float n=fbm(v*px*.012)*.8+.2*vnoise(v*px*.11); float k=smoothstep(dissolve*1.25-.12,dissolve*1.25,n+.02); float ed=k*(1.-smoothstep(dissolve*1.25,dissolve*1.25+.07,n)); r=mix(r,dcol,ed); a*=k; }
 r*=1.+emit; float m=1.; if(hasm>0) m=texture(mtex,vec2(sp.x,1.-sp.y)).a; a*=opacity*m; o=vec4(r*a,a);} '''
SH='''#version 430
'''+LIB+'''
in vec2 v; out vec4 o; uniform sampler2D tex; uniform vec2 px; uniform float blur,k; uniform vec3 scol;
float A(vec2 u,float l){ vec2 b=smoothstep(vec2(-.002),vec2(.002),u)*smoothstep(vec2(-.002),vec2(.002),1.-u); return textureLod(tex,clamp(u,0.,1.),l).a*b.x*b.y; }
void main(){ float s=0.; float l=max(0.,log2(max(1.,blur*.5))); float j=hash12(gl_FragCoord.xy)*6.283; for(int i=0;i<20;i++){ float r=sqrt((float(i)+.5)/20.)*blur; float a=float(i)*2.39996+j; s+=A(v+vec2(cos(a),sin(a))*r/px,l);} s=s/20.*k; o=vec4(scol*s,s);} '''
FULL='''#version 430
in vec2 uv; out vec2 v; void main(){ v=uv; gl_Position=vec4(uv*2.-1.,0,1);} '''
COMP='''#version 430
in vec2 v; out vec4 o; uniform sampler2D tex; uniform sampler2D mtex; uniform int hasm; uniform float inv; uniform float opacity; uniform vec3 tint; void main(){ vec4 c=texture(tex,v); float m=1.; if(hasm>0){ m=texture(mtex,v).a; m=mix(m,1.-m,inv);} o=vec4(c.rgb*tint,c.a)*opacity*m; }'''
SHH='''#version 430
'''+LIB+'''
in vec2 v; out vec4 o; uniform vec2 R; uniform float T; uniform float opacity_; uniform vec3 CAM;
//BODY
void main(){ vec2 p=(v*2.-1.)*vec2(R.x/R.y,1.); vec4 c=image(p); c.a=clamp(c.a,0.,1.); o=vec4(max(c.rgb,0.)*c.a,c.a)*opacity_; }'''
BR='''#version 430
in vec2 v; out vec4 o; uniform sampler2D tex; uniform float th; void main(){ vec3 c=texture(tex,v).rgb; float l=max(c.r,max(c.g,c.b)); o=vec4(c*smoothstep(th,th+.6,l),1);} '''
POST='''#version 430
'''+LIB+'''
in vec2 v; out vec4 o; uniform sampler2D tex,blm,pap; uniform vec2 R; uniform float bloom,vig,grain,paper,expo,sat,contrast,sharpen,fade,T,ca; uniform vec3 lift,gain,vcol,fcol; uniform vec4 pa; uniform float haspap;
vec4 cub(float x){ vec4 n=vec4(1,2,3,4)-x; vec4 s=n*n*n; float a=s.x,b=s.y-4.*s.x,c=s.z-4.*s.y+6.*s.x; return vec4(a,b,c,6.-a-b-c)/6.; }
vec3 bic(sampler2D t,vec2 u,float l){ vec2 z=vec2(textureSize(t,int(l))); u=u*z-.5; vec2 f=fract(u); u-=f; vec4 x=cub(f.x),y=cub(f.y); vec4 c=u.xxyy+vec4(-.5,1.5,-.5,1.5); vec4 s=vec4(x.xz+x.yw,y.xz+y.yw); vec4 q=c+vec4(x.yw,y.yw)/s; q/=z.xxyy; vec3 a=textureLod(t,q.xz,l).rgb,b=textureLod(t,q.yz,l).rgb,d=textureLod(t,q.xw,l).rgb,e=textureLod(t,q.yw,l).rgb; float sx=s.x/(s.x+s.y),sy=s.z/(s.z+s.w); return mix(mix(e,d,sx),mix(b,a,sx),sy); }
void main(){ vec2 u=v; vec3 c=texture(tex,u).rgb; if(ca>0.){ vec2 d=(u-.5)*ca/R.x; c.r=texture(tex,u+d).r; c.b=texture(tex,u-d).b; }
 if(sharpen>0.){ vec2 e=1./R; vec3 b=(texture(tex,u+vec2(e.x,0)).rgb+texture(tex,u-vec2(e.x,0)).rgb+texture(tex,u+vec2(0,e.y)).rgb+texture(tex,u-vec2(0,e.y)).rgb)*.25; c=max(c+(c-b)*sharpen,0.); }
 if(bloom>0.){ vec3 b=vec3(0); b+=bic(blm,u,1.)*.30+bic(blm,u,2.)*.28+bic(blm,u,3.)*.24+bic(blm,u,4.)*.2+bic(blm,u,5.)*.16+bic(blm,u,6.)*.12; c+=b*bloom; }
 c*=expo; c=mix(c,.8+(1.-exp(-(c-.8)*3.))*.2,step(vec3(.8),c));
 if(paper>0.){ vec2 q=vec2((v.x-.5)*R.x/R.y*1080.,(.5-v.y)*1080.); q=(q*pa.z+pa.xy)/pa.w; float p=haspap>0.?texture(pap,q).r*2.:1.+.25*(fbm(q*9.)-.5); c*=mix(1.,p,paper); }
 float l=dot(c,vec3(.299,.587,.114)); c=mix(vec3(l),c,sat); c=(c-.5)*contrast+.5; c=c*gain+lift*(1.-c);
 vec2 w=(v-.5)*vec2(1.05,1.); float vg=smoothstep(.35,.95,length(w)*1.25); c=mix(c,c*vcol,vg*vig);
 c+=(hash13(vec3(gl_FragCoord.xy,floor(T*12.)))-.5)*grain; c=mix(c,fcol,fade); o=vec4(clamp(c+(hash12(gl_FragCoord.xy+T)-.5)/255.,0.,1.),1);} '''
PV='''#version 430
in vec2 uv; in vec2 ipos; in vec3 isz; in vec4 icol; uniform vec2 R; out vec2 v; out vec4 c; void main(){ v=uv; c=icol; vec2 q=(uv-.5)*isz.xy; float a=isz.z; q=mat2(cos(a),sin(a),-sin(a),cos(a))*q; vec2 s=(ipos+q)/R; gl_Position=vec4(s.x*2.-1.,1.-s.y*2.,0,1);} '''
PF='''#version 430
in vec2 v; in vec4 c; out vec4 o; uniform sampler2D tex; uniform int hast; void main(){ vec4 t; if(hast>0){ t=texture(tex,v); t=vec4(t.rgb*c.rgb*c.a,t.a*c.a);} else { float d=length(v-.5)*2.; float a=exp(-d*d*4.)*smoothstep(1.,.8,d); t=vec4(c.rgb*c.a*a,c.a*a);} o=t; }'''
MV='''#version 430
in vec2 pos; in vec2 uv; in float shade; uniform vec2 R; out vec2 v; out float s; void main(){ v=uv; s=shade; vec2 q=pos/R; gl_Position=vec4(q.x*2.-1.,1.-q.y*2.,0,1);} '''
MF='''#version 430
in vec2 v; in float s; out vec4 o; uniform sampler2D tex; uniform float opacity; uniform vec3 tint; void main(){ vec4 c=texture(tex,v,-.3); o=vec4(c.rgb*max(s,0.)*tint,c.a)*opacity; }'''
BL={'over':(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA),'add':(moderngl.ONE,moderngl.ONE),'screen':(moderngl.ONE,moderngl.ONE_MINUS_SRC_COLOR),'mul':(moderngl.DST_COLOR,moderngl.ONE_MINUS_SRC_ALPHA)}
USED=[]
def warm(sid):
    """while waiting for the GPU: make sure the textures this scene used last time are decoded and ready on disk"""
    import shutil
    f=os.path.join(ROOT,'out','texcache',sid+'.txt')
    if not os.path.exists(f): return
    for p in open(f,encoding='utf-8').read().split('\n'):
        try:
            if p and os.path.getsize(p)>5e4: _premul_file(p,only_make=True)
        except OSError: pass
def remember(sid):
    d=os.path.join(ROOT,'out','texcache'); os.makedirs(d,exist_ok=True); open(os.path.join(d,sid+'.txt'),'w',encoding='utf-8').write('\n'.join(dict.fromkeys(USED)))
def _premul(a): a=a.astype(np.uint16); al=a[...,3:4]; rgb=(a[...,:3]*al+127)//255; return np.concatenate([rgb,al],-1).astype(np.uint8)
def _premul_file(p,only_make=False):
    """decoded, premultiplied pixels of an image file, kept ready on disk (out/texcache) so jobs hold the GPU for as short as possible"""
    import hashlib,shutil
    st=os.stat(p); d=os.path.join(ROOT,'out','texcache'); f=os.path.join(d,hashlib.md5(f'{os.path.normcase(os.path.abspath(p))}|{st.st_mtime_ns}|{st.st_size}'.encode()).hexdigest()+'.npy')
    if only_make and os.path.exists(f): return
    try: return np.ascontiguousarray(np.load(f))
    except (OSError,ValueError,EOFError): pass
    a=np.ascontiguousarray(_premul(np.asarray(Image.open(p).convert('RGBA'))))
    try:
        if a.nbytes>4e5 and shutil.disk_usage(ROOT).free>80e9:
            os.makedirs(d,exist_ok=True); tmp=f'{f}.{os.getpid()}.tmp'
            with open(tmp,'wb') as g: np.save(g,a)
            os.replace(tmp,f)
    except OSError: pass
    return a
class _Uni:
    """sets shader values, but only those that changed since the last draw (thousands of sprites a frame)"""
    __slots__=('o','v')
    def __init__(s,p): s.o={k:p[k] for k in p if isinstance(p[k],moderngl.Uniform)}; s.v={}
    def __call__(s,k,v):
        if k in s.v and s.v[k]==v: return
        o=s.o.get(k)
        if o is not None: o.value=v
        s.v[k]=v
class Stage:
    def __init__(self,ss=1,w=W,h=H):
        self._gl=moderngl.create_standalone_context(require=430)
        if 'NVIDIA' not in self._gl.info['GL_VENDOR']: print('WARNING: not on the NVIDIA GPU:',self._gl.info['GL_RENDERER'],file=sys.stderr)
        self.w,self.h,self.ss=w,h,ss; self.RW,self.RH=int(w*ss),int(h*ss); c=self._gl; c.enable(moderngl.BLEND)
        q=c.buffer(np.array([0,0,1,0,0,1,1,1],'f4').tobytes()); self._quad=q
        n=49; g=np.stack(np.meshgrid(np.linspace(0,1,n),np.linspace(0,1,n)),-1).reshape(-1,2).astype('f4'); idx=[]
        for j in range(n-1):
            for i in range(n-1): a=j*n+i; idx+=[a,a+1,a+n,a+1,a+n+1,a+n]
        self._gv=c.buffer(g.tobytes()); self._gi=c.buffer(np.array(idx,'i4').tobytes())
        mk=lambda v,f:c.program(vertex_shader=v,fragment_shader=f)
        self._prog=dict(sp=mk(VS,FS),sh=mk(VS,SH),comp=mk(FULL,COMP),br=mk(FULL,BR),post=mk(FULL,POST),pt=mk(PV,PF),mesh=mk(MV,MF)); self._va={}; self._u={k:_Uni(self._prog[k]) for k in('sp','sh')}
        for k in('sp','sh'): self._va[k]=c.simple_vertex_array(self._prog[k],q,'uv'); self._va[k+'g']=c.vertex_array(self._prog[k],[(self._gv,'2f','uv')],self._gi)
        for k in('comp','br','post'): self._va[k]=c.simple_vertex_array(self._prog[k],q,'uv')
        self.edge=.85        # Puppet.draw ages the pale cut edge of its paper to brown by this much (0 = off); single sprites: edge=.85
        self._cams={}; self._texs={}; self._shp={}; self._pool=[]; self._stack=[]; self._base=self._fbo(); self._cur=self._base
        self._blm=c.texture((self.RW//2,self.RH//2),4,dtype='f2'); self._blf=c.framebuffer([self._blm]); self._out=c.framebuffer([c.texture((w,h),3)])
        self._white=c.texture((1,1),4,b'\xff'*4); self._d2={}
        pp=os.path.join(ROOT,'assets','tex','vellum_mul.png'); self._pap=None
        if os.path.exists(pp):
            im=Image.open(pp).convert('L'); self._pap=c.texture(im.size,1,im.tobytes()); self._pap.build_mipmaps(); self._pap.repeat_x=self._pap.repeat_y=True; self._papw=im.size[0]
        self.reset()
    # ---------- frame ----------
    def reset(self):
        self.post=dict(bloom=.55,thresh=1.02,vig=.35,vcol=(.42,.30,.22),grain=.022,paper=.55,expo=1.,sat=1.,contrast=1.,sharpen=.12,lift=(0,0,0),gain=(1,1,1),fade=0.,fcol=(0,0,0),ca=0.); self.cam=[0.,0.,0.,1.,0.]; self.shake=(0.,0.); self.sun=(1.,.6); self.light=(-1.6,-2.0); self.T=0.
    def begin(self,t,bg=(0,0,0)):
        self.reset(); self.T=t; self._cur=self._base; self._base.use(); self._gl.clear(*bg,1.)
    def camera(self,x=0,y=0,z=0,zoom=1,rot=0): self.cam=[float(x),float(y),float(z),float(zoom),float(rot)]
    def _fbo(self): t=self._gl.texture((self.RW,self.RH),4,dtype='f2'); t.repeat_x=t.repeat_y=False; return self._gl.framebuffer([t])
    def cammat(self,z=0,screen=False):
        """stage units at depth z -> render pixels"""
        s=self.ss
        if screen: return np.array([[s,0,self.RW/2],[0,s,self.RH/2],[0,0,1.]])
        cx,cy,cz,zm,r=self.cam; f0=F/(F+z); d=F+z-cz
        if d<=60: return None
        f=F/d; a=math.radians(r); co,si=math.cos(a)*zm*s,math.sin(a)*zm*s
        return np.array([[co,-si,self.RW/2+self.shake[0]*s],[si,co,self.RH/2+self.shake[1]*s],[0,0,1.]])@np.array([[f/f0,0,-cx*f],[0,f/f0,-cy*f],[0,0,1.]])
    def _camf(self,z,screen):
        k=(z,screen,*self.cam,*self.shake); v=self._cams.get(k,0)
        if v==0:
            if len(self._cams)>4000: self._cams.clear()
            C=self.cammat(z,screen); v=self._cams[k]=None if C is None else (tuple(C[0].tolist()),tuple(C[1].tolist()))
        return v
    def project(self,x,y,z=0):
        """where a stage point lands on the 1080p screen (centre origin)"""
        v=self.cammat(z)@np.array([x,y,1.]); return (v[0]-self.RW/2)/self.ss,(v[1]-self.RH/2)/self.ss
    # ---------- textures ----------
    def tex(self,img,key=None):
        """path, PIL image, numpy RGBA uint8, or an existing texture"""
        if isinstance(img,moderngl.Texture): return img
        if isinstance(img,str):
            p=img if os.path.isabs(img) else os.path.join(ROOT,img); k=os.path.normpath(p)
            if k in self._texs: return self._texs[k]
            a=_premul_file(p); USED.append(p)
            t=self._gl.texture((a.shape[1],a.shape[0]),4,a); t.build_mipmaps(); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; self._texs[k]=t; return t
        else:
            k=key or id(img)
            if k in self._texs: return self._texs[k]
            a=np.asarray(img.convert('RGBA') if isinstance(img,Image.Image) else img)
        a=_premul(a)
        t=self._gl.texture((a.shape[1],a.shape[0]),4,np.ascontiguousarray(a).tobytes()); t.build_mipmaps(); t.anisotropy=8.; t.repeat_x=t.repeat_y=False; self._texs[k]=t; return t
    # ---------- sprites ----------
    def sprite(self,img,x=0,y=0,scale=None,w=None,h=None,rot=0,anchor=(.5,.5),flip=False,z=0,sx=1,sy=1,**fx):
        """Give ONE of scale, w or h (stage units). anchor in 0..1 of the image."""
        t=self.tex(img); tw,th=t.size; s=scale if scale is not None else (w/tw if w else (h/th if h else 1.)); r=math.radians(rot); c,q=math.cos(r),math.sin(r); a=s*sx*(-1 if flip else 1); b=s*sy; ax,ay=anchor[0]*tw,anchor[1]*th
        self.sprite_m(t,np.array([[c*a,-q*b,x-(c*a*ax-q*b*ay)],[q*a,c*b,y-(q*a*ax+c*b*ay)],[0,0,1.]]),z=z,**fx)
    def sprite_m(self,img,M,z=0,opacity=1.,tint=(1,1,1),add=(0,0,0),sat=1.,bright=1.,contrast=1.,gild=0.,glint=0.,shadow=.0,shadow_off=(5,9),shadow_blur=10,shadow_col=(.06,.03,.05),rim=0.,dissolve=0.,dissolve_col=(1.8,1.3,.5),emit=0.,flat=0.,flatcol=(0,0,0),blend='over',wave=None,wave_pin=None,crop=(0,0,1,1),mask=None,screen=False,sharp=-.5,edge=0.):
        if opacity<=0: return
        t=self.tex(img); C=self._camf(z,screen)
        if C is None: return
        (m00,m01,m02),(m10,m11,m12)=M[0].tolist(),M[1].tolist(); (c00,c01,c02),(c10,c11,c12)=C
        a00=c00*m00+c01*m10; a01=c00*m01+c01*m11; a02=c00*m02+c01*m12+c02; a10=c10*m00+c11*m10; a11=c10*m01+c11*m11; a12=c10*m02+c11*m12+c12
        tw,th=t.size; x0,y0,x1,y1=crop[0]*tw,crop[1]*th,crop[2]*tw,crop[3]*th; m=80*self.ss; RW,RH=self.RW,self.RH
        px=(a00*x0+a01*y0,a00*x1+a01*y0,a00*x0+a01*y1,a00*x1+a01*y1); py=(a10*x0+a11*y0,a10*x1+a11*y0,a10*x0+a11*y1,a10*x1+a11*y1)
        if max(px)+a02<-m or max(py)+a12<-m or min(px)+a02>RW+m or min(py)+a12>RH+m: return
        sc=math.sqrt(abs(a00*a11-a01*a10))
        if sc<1e-6: return
        g='g' if wave else ''; wv=(*(wave or (0,1,0,0)),0,0,0)[:4]; wp=(0,0,0,0) if wave_pin is None else (1,1 if wave_pin=='bottom' else 0,0,0); pk=struct.pack
        self._cur.use(); t.use(0)
        if shadow>0:
            k=sc/self.ss; zf=k/max(1e-6,math.sqrt(abs(m00*m11-m01*m10))); bl=shadow_blur*zf/k; ox,oy=shadow_off[0]*zf*self.ss,shadow_off[1]*zf*self.ss
            u=self._u['sh']; u.o['M'].write(pk('9f',a00/RW,a10/RH,0,a01/RW,a11/RH,0,(a02+ox)/RW,(a12+oy)/RH,1)); u('px',(tw,th)); cw,ch=(crop[2]-crop[0])*tw,(crop[3]-crop[1])*th; u('pad',(bl*1.1/cw,bl*1.1/ch)); u('crop',tuple(crop)); u('wave',wv); u('wave2',wp); u('blur',bl); u('k',shadow*opacity); u('scol',tuple(shadow_col)); self._gl.blend_func=BL['over']; self._dr('sh',g)
        u=self._u['sp']; u.o['M'].write(pk('9f',a00/RW,a10/RH,0,a01/RW,a11/RH,0,a02/RW,a12/RH,1))
        u('px',(tw,th)); u('pad',(0,0)); u('crop',tuple(crop)); u('wave',wv); u('wave2',wp); u('tint',tuple(tint)); u('addc',tuple(add)); u('opacity',opacity); u('sat',sat); u('bright',bright); u('contrast',contrast); u('gild',gild); u('glint',glint); u('rim',rim); u('edge',edge); u('dissolve',dissolve); u('dcol',tuple(dissolve_col)); u('emit',emit); u('T',self.T); u('flatc',flat); u('flatcol',tuple(flatcol)); u('lodb',sharp)
        a,b,cc,d=a00,a01,a10,a11; dt=a*d-b*cc; lx,ly=self.light[0]*self.ss,self.light[1]*self.ss; u('L',((d*lx-b*ly)/dt,(-cc*lx+a*ly)/dt)); u('sun',tuple(self.sun)); u('tex',0); u('mtex',1); u('hasm',1 if mask is not None else 0)
        if mask is not None: mask.use(1)
        self._gl.blend_func=BL[blend]; self._dr('sp',g)
    def _dr(self,k,g): self._va[k+g].render(moderngl.TRIANGLES if g else moderngl.TRIANGLE_STRIP)
    def mesh(self,img,pts,shade=None,z=0,opacity=1.,tint=(1,1,1),uv=None,blend='over',screen=False):
        """Warp an image over a grid. pts: array (rows,cols,2) of stage positions; shade: (rows,cols) brightness. For page turns, folds, perspective."""
        t=self.tex(img); C=self.cammat(z,screen); pts=np.asarray(pts,float); r,c=pts.shape[:2]; q=pts.reshape(-1,2)@C[:2,:2].T+C[:2,2]
        if uv is None: uv=np.stack(np.meshgrid(np.linspace(0,1,c),np.linspace(0,1,r)),-1)
        sh=np.ones(r*c) if shade is None else np.asarray(shade,float).reshape(-1); d=np.concatenate([q,np.asarray(uv,float).reshape(-1,2),sh[:,None]],1).astype('f4'); i,j=np.meshgrid(np.arange(c-1),np.arange(r-1)); a=(j*c+i).ravel(); ix=np.stack([a,a+1,a+c,a+1,a+c+1,a+c],1).astype('i4')
        vb,ib=self._gl.buffer(d.tobytes()),self._gl.buffer(ix.tobytes()); p=self._prog['mesh']; va=self._gl.vertex_array(p,[(vb,'2f 2f 1f','pos','uv','shade')],ib); self._cur.use(); t.use(0); p['R']=(self.RW,self.RH); p['opacity']=opacity; p['tint']=tuple(tint); self._gl.blend_func=BL[blend]; va.render(); va.release(); vb.release(); ib.release()
    def points(self,xy,size,color=(1,1,1,1),rot=0,img=None,z=0,blend='over',screen=False):
        """Many small sprites at once: xy (N,2); size scalar, (N,) or (N,2); color (4,) or (N,4), may exceed 1 to glow; img None = soft dot."""
        xy=np.asarray(xy,float).reshape(-1,2); n=len(xy)
        if not n: return
        C=self.cammat(z,screen)
        if C is None: return
        q=xy@C[:2,:2].T+C[:2,2]; k=math.sqrt(abs(np.linalg.det(C[:2,:2]))); sz=np.asarray(size,float); sz=np.broadcast_to(sz.reshape(-1,1) if sz.ndim==1 else sz,(n,2))*k; col=np.broadcast_to(np.asarray(color,float),(n,4)); ro=np.radians(np.broadcast_to(np.asarray(rot,float),(n,)))[:,None]
        if img is not None: t=self.tex(img); t.use(0); sz=sz*np.array([1.,t.size[1]/t.size[0]])
        b=self._gl.buffer(np.concatenate([q,sz,ro,col],1).astype('f4').tobytes()); p=self._prog['pt']; va=self._gl.vertex_array(p,[(self._quad,'2f','uv'),(b,'2f 3f 4f/i','ipos','isz','icol')]); self._cur.use(); p['R']=(self.RW,self.RH); p['hast']=0 if img is None else 1; self._gl.blend_func=BL[blend]; va.render(moderngl.TRIANGLE_STRIP,instances=n); va.release(); b.release()
    # ---------- drawing ----------
    def draw2d(self,fn,key=None,w=W,h=H,x=0,y=0,z=0,res=None,**fx):
        """Vector drawing with Skia. fn(canvas): origin at centre, stage units. Give a key when the drawing does not change, so it is reused."""
        r=res or self.ss; k=('d2',key,w,h,r)
        if key is None or k not in self._d2:
            a=np.zeros((int(h*r),int(w*r),4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.translate(w*r/2,h*r/2); c.scale(r,r); fn(c); s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; a=np.ascontiguousarray(a)
            if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]].copy()
            t=self._gl.texture((a.shape[1],a.shape[0]),4,a.tobytes()); t.repeat_x=t.repeat_y=False; t.build_mipmaps()
            if key is not None: self._d2[k]=t
        else: t=self._d2[k]
        self.sprite(t,x,y,scale=1/r,z=z,**fx)
        if key is None: t.release()
    def shader(self,src,uniforms=None,opacity=1.,blend='over',res=1.):
        """Full-screen GLSL. src defines: vec4 image(vec2 p){...}  p.y runs -1..1 upwards, aspect-corrected; T=time. Return straight RGBA, may exceed 1 to glow. kit/lib.glsl is included."""
        k=hash(src)
        if k not in self._shp:
            p=self._gl.program(vertex_shader=FULL,fragment_shader=SHH.replace('//BODY',src)); self._shp[k]=(p,self._gl.simple_vertex_array(p,self._quad,'uv'))
        p,va=self._shp[k]; n=2
        for a,v in {**dict(R=(self.RW,self.RH),T=self.T,opacity_=opacity,CAM=(self.cam[0],self.cam[1],self.cam[2])),**(uniforms or {})}.items():
            if a not in p: continue
            if isinstance(v,(moderngl.Texture,str)): self.tex(v).use(n); p[a]=n; n+=1
            else: p[a]=v
        if res>=1: self._cur.use(); self._gl.blend_func=BL[blend]; va.render(moderngl.TRIANGLE_STRIP); return
        sz=(int(self.RW*res),int(self.RH*res)); kk=('low',sz)
        if kk not in self._texs: tt=self._gl.texture(sz,4,dtype='f2'); tt.repeat_x=tt.repeat_y=False; self._texs[kk]=self._gl.framebuffer([tt])
        f=self._texs[kk]; f.use(); f.clear(); self._gl.blend_func=(moderngl.ONE,moderngl.ZERO); va.render(moderngl.TRIANGLE_STRIP); self._cur.use(); self._comp(f.color_attachments[0],blend=blend)
    @contextlib.contextmanager
    def group(self,mask=None,invert=False,opacity=1.,tint=(1,1,1),blend='over',keep=False):
        """Draw into a separate layer, then composite it. mask: texture from another group(keep=True). with S.group(keep=True) as g: ... ; g['tex'] can be a mask, a shader input or a sprite (w=1920)."""
        f=self._pool.pop() if self._pool else self._fbo(); prev=self._cur; self._cur=f; f.use(); self._gl.clear(0,0,0,0); g=dict(tex=f.color_attachments[0],fbo=f)
        yield g
        self._cur=prev; prev.use()
        if keep: self._stack.append(f)
        else: self._comp(g['tex'],mask,invert,opacity,tint,blend); self._pool.append(f)
    def _comp(self,t,mask=None,invert=False,opacity=1.,tint=(1,1,1),blend='over'):
        p=self._prog['comp']; t.use(0); p['tex']=0; p['mtex']=1; p['hasm']=0 if mask is None else 1; p['inv']=1. if invert else 0.; p['opacity']=opacity; p['tint']=tuple(tint)
        if mask is not None: mask.use(1)
        self._gl.blend_func=BL[blend]; self._va['comp'].render(moderngl.TRIANGLE_STRIP)
    def layer(self,g,**k): """composite a kept group""" ; self._cur.use(); self._comp(g['tex'] if isinstance(g,dict) else g,**k)
    def layer_sprite(self,g,x=0,y=0,w=1920,**fx):
        """use a kept group (a whole rendered picture) as a sprite. Handles the upside-down storage of render targets."""
        t=g['tex'] if isinstance(g,dict) else g; s=w/t.size[0]; self.sprite_m(t,np.array([[s,0,x-w/2],[0,-s,y+s*t.size[1]/2],[0,0,1.]]),**fx)
    # ---------- output ----------
    def finish(self):
        """Post-process and return the frame as uint8 (h,w,3)"""
        c=self._gl; o=self.post; t=self._base.color_attachments[0]; c.disable(moderngl.BLEND)
        self._blf.use(); t.use(0); self._prog['br']['tex']=0; self._prog['br']['th']=o['thresh']; self._va['br'].render(moderngl.TRIANGLE_STRIP); self._blm.build_mipmaps(); self._out.use(); p=self._prog['post']; t.use(0); self._blm.use(1); (self._pap or self._white).use(2)
        cx,cy,_,zm,_=self.cam; v=dict(tex=0,blm=1,pap=2,R=(self.RW,self.RH),T=self.T,haspap=1. if self._pap else 0.,pa=(cx,cy,1/max(zm,1e-3),(self._papw if self._pap else 900.)*.6))
        for a in('bloom','vig','grain','paper','expo','sat','contrast','sharpen','lift','gain','vcol','fade','fcol','ca'): v[a]=o[a]
        for a,b in v.items():
            if a in p: p[a]=b
        self._va['post'].render(moderngl.TRIANGLE_STRIP); a=np.frombuffer(self._out.read(components=3,alignment=1),np.uint8).reshape(self.h,self.w,3)[::-1]; c.enable(moderngl.BLEND); self._pool+=self._stack; self._stack=[]; return a
