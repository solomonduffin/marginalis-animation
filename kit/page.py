"""THE PAGE: real vellum, real holes, real silk, and borders that grow. Used by scenes 01 09 10 17 18 19. Sources and recipes: docs/cast/page.md
    from kit.page import page, hole, hole_mask, punched, dimple, seam, thread, vine, Vine, Loose, FRAME, PAGE
Everything takes stage units (1080p pixels). A page is 3300 x 2320 units at scale 1 and (x,y) is the centre of its picture FRAME, which is exactly 1920 x 1080 at scale 1:
page(S,'ivy',0,0,1) puts the empty frame exactly over the screen; page(S,'ivy',0,-PAGE_DY*.4655,.4655) shows the whole page, filling the frame height."""
import json,math,os,contextlib
import numpy as np, cv2, moderngl
from PIL import Image
from .motion import *
from .motion import clamp,smooth,back_out,step,rnd,rnds
from .engine import ROOT
A='assets/cut/page/'; PAGE=(3300.,2320.); FRAME=(1920.,1080.); PAGE_DY=80.   # the page centre lies 80 units below the frame centre
CREAM=(.914,.867,.753)
# ---------------------------------------------------------------- atlas of painted leaves, drawn instanced
_VS='''#version 430
in vec2 uv; in vec4 a; in vec2 e; in vec4 b; in vec4 c; uniform mat3 N; uniform vec2 At; uniform vec2 off; uniform float grow; out vec2 v; out vec2 e2; out vec4 k; out vec2 sp; flat out vec4 bx;
void main(){ vec2 gw=vec2(grow)/b.zw; vec2 q=mix(-gw,vec2(1)+gw,uv); e2=(abs(q-.5)-.5)*b.zw; vec2 p=a.xy+vec2(a.z*q.x*b.z+e.x*q.y*b.w,a.w*q.x*b.z+e.y*q.y*b.w)+off*c.w; vec3 s=N*vec3(p,1); sp=p; v=(b.xy+q*b.zw)/At; bx=vec4(b.xy/At,(b.xy+b.zw)/At); k=c; gl_Position=vec4(s.x*2.-1.,1.-s.y*2.,0,1);} '''
_FS='''#version 430
in vec2 v; in vec2 e2; in vec4 k; in vec2 sp; flat in vec4 bx; out vec4 o; uniform sampler2D tex; uniform float sh; uniform float glint; uniform float T; uniform float lod; uniform vec2 sun; uniform vec3 tint; uniform float sat;
void main(){ if(sh>0.){ float a=0.; vec2 d=1./vec2(textureSize(tex,0))*exp2(lod); for(int i=0;i<9;i++) a+=textureLod(tex,v+d*(vec2(i%3,i/3)-1.)*1.3,lod).a; a*=sh*k.x/9.*smoothstep(13.,5.,max(e2.x,e2.y)); o=vec4(vec3(.10,.055,.04)*a,a); return; }
 vec4 c=texture(tex,v,-.6); if(v.x<bx.x||v.y<bx.y||v.x>bx.z||v.y>bx.w) discard; float a=c.a; if(a<.004) discard; vec3 r=c.rgb/a; float l=dot(r,vec3(.299,.587,.114));
 float g=smoothstep(.20,.34,r.r-r.b)*smoothstep(.52,.68,r.g/max(r.r,.01))*smoothstep(.30,.5,l); r=mix(vec3(l),r,sat)*tint*k.y;
 float ph=k.z*6.2832+dot(sp,vec2(.0031,.0023))+T*.55+sun.x*2.; float w=.5+.5*sin(ph); float s=pow(w,14.); float s2=pow(.5+.5*sin(ph*1.7+l*5.),5.);
 r=mix(r,r*vec3(1.12,1.05,.92)+vec3(1.,.80,.42)*(s*(.35+.85*l)+.10*s2),g*glint); o=vec4(r*a,a)*k.x; }'''
def _P(S):
    """everything loaded once per Stage"""
    if hasattr(S,'pagekit'): return S.pagekit
    P=S.pagekit={}; j=json.load(open(os.path.join(ROOT,A,'atlas.json'))); P['items']=j['items']; P['size']=j['size']; t=S.tex(A+'atlas.png'); P['atlas']=t; P['prog']=S._gl.program(vertex_shader=_VS,fragment_shader=_FS); P['vines']={}; P['white']=S.tex(np.full((4,4,4),255,np.uint8),key='pk_white')
    g=np.zeros((256,256,4),np.float32); u=np.linspace(0,1,256)                      # soft ramps: columns = across, rows = strength
    g[...,3]=((1-u)**2.2)[None]*u[:,None]*255; P['ramp']=S.tex(g.astype(np.uint8),key='pk_ramp')
    w=g.copy(); w[...,:3]=255; P['glow']=S.tex(w.astype(np.uint8),key='pk_glow')
    b=np.zeros((8,64,4),np.uint8); x=np.linspace(-1,1,64); b[...,3]=(np.exp(-(x*2.1)**2)*255)[None]; P['soft']=S.tex(b,key='pk_soft')
    c=np.zeros((8,64,4),np.float32); q=np.abs(x); c[...,:3]=np.where((q<.34)[None,:,None],np.array([34,22,20.]),np.array([250,243,224.])); c[...,3]=(np.clip((1-q)/.55,0,1)**1.4*np.where(q<.34,255,200))[None]; c=cv2.GaussianBlur(c,(5,1),0); P['crack']=S.tex(c.clip(0,255).astype(np.uint8),key='pk_crack'); return P
def _inst(S,arr,z=0,shadow=0.,off=(2.,3.5),blur=5.,glint=.5,tint=(1,1,1),sat=1.):
    """arr rows: x0,y0, ux,uy, vx,vy, box(4), opacity,shade,seed,lift. u,v = stage vectors of one atlas pixel."""
    if not len(arr): return
    P=_P(S); C=S.cammat(z)
    if C is None: return
    p=P['prog']; N=np.diag([1/S.RW,1/S.RH,1.])@C; k=math.sqrt(abs(np.linalg.det(C[:2,:2]))); q=arr[:,:2]@C[:2,:2].T+C[:2,2]; r=(np.abs(arr[:,2:4]).sum(1)+np.abs(arr[:,4:6]).sum(1))*np.maximum(arr[:,8],arr[:,9])*k; ok=(q[:,0]>-r)&(q[:,1]>-r)&(q[:,0]<S.RW+r)&(q[:,1]<S.RH+r)&(arr[:,10]>.004); arr=arr[ok]
    if not len(arr): return
    b=S._gl.buffer(arr.astype('f4').tobytes()); va=S._gl.vertex_array(p,[(S._quad,'2f','uv'),(b,'4f 2f 4f 4f/i','a','e','b','c')]); S._cur.use(); P['atlas'].use(0); p['N'].write(N.astype('f4').T.tobytes()); p['At']=tuple(P['size'])
    for a,v in dict(T=S.T,sun=tuple(S.sun),tint=tuple(tint),sat=sat,glint=glint).items():
        if a in p: p[a]=v
    S._gl.blend_func=(moderngl.ONE,moderngl.ONE_MINUS_SRC_ALPHA)
    if shadow>0: px=np.median(np.hypot(arr[:,2],arr[:,3])); p['sh']=shadow; p['off']=tuple(off); p['grow']=13.; p['lod']=float(min(2.6,max(0,math.log2(max(1.,blur*.5/max(px,1e-3)))))); va.render(moderngl.TRIANGLE_STRIP,instances=len(arr))
    p['sh']=0.; p['off']=(0,0); p['grow']=0.; va.render(moderngl.TRIANGLE_STRIP,instances=len(arr)); va.release(); b.release()
def _row(it,x,y,ang,s,flip=False,op=1.,shade=1.,seed=0.,lift=1.):
    """place an atlas item with its base at (x,y), pointing towards ang (radians)"""
    a0=math.radians(it['ang']); bx,by=it['base']; box=it['box']; f=-1. if flip else 1.; th=ang-(a0 if not flip else math.pi-a0); c,q=math.cos(th)*s,math.sin(th)*s; ux,uy=c*f,q*f; vx,vy=-q,c
    return (x-ux*bx-vx*by,y-uy*bx-vy*by,ux,uy,vx,vy,*box,op,shade,seed,lift)
# ---------------------------------------------------------------- ribbons: stems, threads, stitches
def _norm(P):
    T=np.gradient(P,axis=0) if len(P)>1 else np.array([[1.,0]]); T=T/np.maximum(np.hypot(T[:,0],T[:,1]),1e-6)[:,None]; return T,np.stack([-T[:,1],T[:,0]],1)
def resample(pts,ds=6.,smoothing=True):
    """a smooth curve through the given points, one sample every ds units"""
    P=np.asarray(pts,float)
    if smoothing and len(P)>2:
        Q=np.vstack([2*P[0]-P[1],P,2*P[-1]-P[-2]]); o=[]
        for i in range(1,len(Q)-2):
            a,b,c,d=Q[i-1:i+3]; n=max(4,int(np.hypot(*(c-b))/ds)); u=np.linspace(0,1,n,endpoint=False)[:,None]; o.append(.5*(2*b+(c-a)*u+(2*a-5*b+4*c-d)*u**2+(3*b-a-3*c+d)*u**3))
        P=np.vstack(o+[P[-1:]])
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; n=max(2,int(s[-1]/ds)+1); q=np.linspace(0,s[-1],n); return np.stack([np.interp(q,s,P[:,0]),np.interp(q,s,P[:,1])],1)
def _ribbons(S,tex,rib,scale=1.,z=0,opacity=1.,tint=(1,1,1),blend='over',off=(0,0)):
    """many ribbons in one mesh. rib: list of (points, half widths, v offset). The texture runs along v."""
    t=S.tex(tex); L=t.size[1]; W=t.size[0]; G=[];U=[]
    for P,w,v0 in rib:
        if len(P)<2: continue
        T,N=_norm(P); w=np.broadcast_to(np.asarray(w,float),(len(P),)); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; v=(s/max(1e-6,2*w.max()/W*scale)+v0*L)/L%2.; v=np.where(v>1,2-v,v)*.98+.01
        a=P-N*w[:,None]; b=P+N*w[:,None]; g=np.stack([a,b],1); u=np.stack([np.stack([np.zeros_like(v),v],1),np.stack([np.ones_like(v),v],1)],1); G+=[np.repeat(P[:1],2,0)[None],g,np.repeat(P[-1:],2,0)[None]]; U+=[u[:1],u,u[-1:]]
    if G: S.mesh(t,np.concatenate(G)+np.asarray(off,float),uv=np.concatenate(U),z=z,opacity=opacity,tint=tint,blend=blend)
# ---------------------------------------------------------------- the growing border
ST=dict(
 acanthus=dict(stem=('green','blue'),w=15.,wave=1.30,amp=.19,big=[('big',1.)],mid=[('leaf',1.),('flower',1.1),('bud',.7)],small=[('berry',1.),('flower',.8),('leaf',.6)],s=(.62,.30),fill='dot',turn=1.22),
 ivy=dict(stem=('ivypink','ivyblue'),w=7.6,wave=1.15,amp=.17,big=[],mid=[],small=[],s=(.60,.40),fill='bell',turn=1.42))
class Vine:
    """v=Vine(S,path,width=460,seed=1,style='acanthus'); v.draw(k). k 0..1 grows it: stem, scrolls, leaves, flowers, gold, squiggles. v.perches: where creatures may sit.
    path: points in stage units (or page units, then draw with x,y,scale). clip=(x0,y0,x1,y1) keep inside. avoid=[(x0,y0,x1,y1)] keep out. rooms: every n-th scroll keeps an empty middle for a creature (0 = never)."""
    def __init__(self,S,path,width=460.,seed=1,style='acanthus',clip=None,avoid=(),rooms=2,stemw=None,dense=1.,leafs=1.,fill=False,_P0=None):
        self.S=S; self.P=_P0 or _P(S); K=ST[style]; self.style=style; R=np.random.default_rng(seed); w=width; C=resample(path,6.); self.path=C; T,N=_norm(C); k=9; N=np.stack([np.convolve(np.pad(N[:,i],k,'edge'),np.ones(2*k+1)/(2*k+1),'valid') for i in(0,1)],1); N/=np.hypot(*N.T)[:,None]
        s=np.arange(len(C))*6.; L=s[-1]; n=max(1,round(L/(K['wave']*w/2))); lam2=L/n; sg0=1 if R.random()<.5 else -1; am=K['amp']*w*np.interp(s,np.arange(n+1)*lam2,R.uniform(.86,1.12,n+1)); env=np.clip(s/(lam2*.5),0,1); stem=C+N*(sg0*am*env*np.sin(np.pi*s/lam2))[:,None]; h=np.hanning(21)[1:-1]; h/=h.sum(); stem=np.stack([np.convolve(np.pad(stem[:,i],9,'reflect',reflect_type='odd'),h,'valid') for i in(0,1)],1); self.stem=stem; self.g=s; ST_,SN=_norm(stem)
        q=4.; pad=w*.62; lo=C.min(0)-pad; hi=C.max(0)+pad
        if clip and fill: lo=np.minimum(lo,np.array(clip[:2])-20.); hi=np.maximum(hi,np.array(clip[2:])+20.)
        gw,gh=int((hi[0]-lo[0])/q)+2,int((hi[1]-lo[1])/q)+2; M=np.zeros((gh,gw),np.uint8); px=lambda p:np.int32(np.round((np.asarray(p,float)-lo)/q))
        cv2.polylines(M,[px(C)],False,255,int(w/q),cv2.LINE_AA); M=(M>127).astype(np.uint8) if not (fill and clip) else np.ones_like(M)
        if clip: a,b=px(clip[:2]),px(clip[2:]); m=np.zeros_like(M); m[max(a[1],0):max(b[1],0),max(a[0],0):max(b[0],0)]=1; M&=m
        for v in avoid: a,b=np.maximum(px(v[:2]),0),np.maximum(px(v[2:]),0); M[a[1]:b[1],a[0]:b[0]]=0
        occ=1-M; out=cv2.erode(occ,np.ones((3,3),np.uint8)); sw=stemw or K['w']; rib=[]; self.perches=[]; ends=[]
        def ribbon(pts,g,w0,w1,tex,layer=1): rib.append(dict(p=pts,g=g,w=np.linspace(w0,w1,len(pts)),tex=tex,v=R.random(),l=layer)); cv2.polylines(occ,[px(pts)],False,1,max(1,int((w0+w1+7)/q)))
        def tex(i): return K['stem'][i%2]
        # the stem changes colour from scroll to scroll, like the real ones
        cut=np.r_[0,(np.arange(n)+1)*lam2]
        for j in range(n): i0,i1=int(cut[j]/6),min(len(stem),int(cut[j+1]/6)+2); ribbon(stem[i0:i1],s[i0:i1],sw*.62,sw*.62,tex(j) if style=='acanthus' and j%3==1 else K['stem'][0] if style=='acanthus' else tex(j//2))
        for j in range(n):
            sc=(j+.5)*lam2; sg=sg0*(1 if j%2==0 else -1); ic=min(len(C)-1,int(sc/6)); c=C[ic]-N[ic]*sg*(.115*w)*R.uniform(.85,1.15); i0=min(len(stem)-2,int((sc+lam2*.36)/6)); 
            if i0<3 or np.hypot(*(stem[i0]-c))<20: continue
            p0=stem[i0]; d=p0-c; r0=np.hypot(*d); f0=math.atan2(d[1],d[0]); cr=d[0]*ST_[i0][1]-d[1]*ST_[i0][0]; dr=1. if cr>0 else -1.; tot=K['turn']*2*math.pi*R.uniform(.92,1.06); u=np.linspace(0,1,90); re=w*.075; r1=min(.40*w,r0*.98); rr=r0+(r1-r0)*np.clip(u/.30,0,1)*(2-np.clip(u/.30,0,1)); rr=rr*(1-u**1.25)+re*u**1.25; f=f0+dr*tot*u; pts=c+np.stack([np.cos(f),np.sin(f)],1)*rr[:,None]
            pts=resample(pts,6.,False); gg=s[i0]+np.arange(len(pts))*6*.55; bad=np.array([1-M[tuple(np.clip(px(p)[::-1],0,[gh-1,gw-1]))] for p in pts])
            if bad.mean()>.30: continue
            ribbon(pts,gg,sw*.56,sw*.30,tex(j+1),0); room=rooms and j%rooms==rooms-1; ends.append((pts,gg,room,c,r1)); inner=np.hypot(*(pts-c).T)[len(pts)//3:].mean()
            if room: cv2.circle(occ,tuple(int(v) for v in px(c)),int(inner*.80/q),1,-1); low=c+np.array([0,inner*.92]); self.perches.append(dict(kind='scroll',x=float(low[0]),y=float(low[1]),cx=float(c[0]),cy=float(c[1]),r=float(inner*.85),rot=0.,g=float(gg[-1])))
        items=[]; I=self.P['items']; by={}
        for nm,it in I.items(): by.setdefault(it['kind'],[]).append(nm)
        at=np.asarray(Image.open(os.path.join(ROOT,A,'atlas.png')).getchannel('A')) if 'mask' not in self.P else None
        if at is not None: self.P['mask']={nm:cv2.resize(at[it['box'][1]:it['box'][1]+it['box'][3],it['box'][0]:it['box'][0]+it['box'][2]],None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA) for nm,it in I.items()}
        used={}
        def test(nm,p,ang,sc,flip,own=None):
            it=I[nm]; r=_row(it,p[0],p[1],ang,sc,flip); m=self.P['mask'][nm]; X=np.array([[r[2]*4,r[4]*4,r[0]],[r[3]*4,r[5]*4,r[1]]]); X[:,2]-=lo; X/=q; h,ww=m.shape; co=(X@np.array([[0,ww,0,ww],[0,0,h,h],[1,1,1,1.]])); x0,y0=np.floor(co.min(1)).astype(int)-1; x1,y1=np.ceil(co.max(1)).astype(int)+2
            if x0<0 or y0<0 or x1>gw or y1>gh: return 9.,None
            Y=X.copy(); Y[0,2]-=x0; Y[1,2]-=y0; a=cv2.warpAffine(m,Y,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR)>110; o=occ[y0:y1,x0:x1]>0; ar=max(1,a.sum()); b=px(p)
            if (a&(out[y0:y1,x0:x1]>0)).sum()>.006*ar: return 9.,None
            yy,xx=np.ogrid[y0:y1,x0:x1]; near=(xx-b[0])**2+(yy-b[1])**2<(sw*1.5/q+2)**2; return (a&o&~near).sum()/ar,(x0,y0,a,ar)
        def place(nm,p,ang,sc,flip,g,res,grow=3,layer=0):
            x0,y0,a,_=res; a=cv2.dilate(a.astype(np.uint8),np.ones((grow,grow),np.uint8)); occ[y0:y0+a.shape[0],x0:x0+a.shape[1]]|=a; items.append((_row(I[nm],p[0],p[1],ang,sc,flip,1.,R.uniform(.96,1.05),R.random()),g,p[0],p[1],layer)); used[nm]=used.get(nm,0)+1
        def choose(kinds,m=5):
            c=[(nm,f) for kd,f in kinds for nm in by.get(kd,())]; R.shuffle(c); c=sorted(c,key=lambda v:used.get(v[0],0)*.5/float(v[1])+R.random()*.6); return [v[0] for v in c[:m]]
        def attach(p,g,ang,kinds,s0,s1,m=5,spread=(0,),tol=.05,layer=0):
            best=None; sc=s0
            while sc>=s1 and best is None:
                for nm in choose(kinds,m):
                    for da in spread:
                        for fl in((False,True) if R.random()<.5 else (True,False)):
                            v,res=test(nm,p,ang+da,sc,fl)
                            if v<tol and (best is None or res[3]>best[0]): best=(res[3],nm,ang+da,sc,fl,res)
                sc*=.86
            if best: _,nm,an,sc,fl,res=best; place(nm,p,an,sc,fl,g,res,layer=layer); return nm
        allp=np.vstack([r['p'] for r in rib]); allg=np.concatenate([r['g'] for r in rib]); z=leafs*w/460.
        if style=='acanthus':
            for pts,gg,room,c,rr in ends:                      # the heart of each scroll
                a=math.atan2(*(pts[-1]-pts[-4])[::-1]); 
                if not room: attach(pts[-1],gg[-1],a,[('flower',1.),('leaf',.8)],.56*z,.26*z,7,(0,-.4,.4,.9,-.9),.10,1)
                else: attach(pts[-1],gg[-1],a+math.pi*.15,[('bud',1.),('leaf',.5)],.34*z,.16*z,5,(0,.5,-.5,1.,-1.),.22,1)
            for ph in(0,1):                                      # great curling leaves from the stem, then smaller ones from the scrolls
                src=[(stem,s,1.)]+[(p,g,.8) for p,g,_,_,_ in ends]
                for pts,gg,f in src:
                    T2,N2=_norm(pts); st=(130 if ph==0 else 74)*z**.6*(1 if f==1. else .8); i=int(R.uniform(.2,.7)*st/6)
                    while i<len(pts)-6:
                        for side in(1,-1):
                            t=T2[i]*math.cos(.85)+N2[i]*side*math.sin(.85); attach(pts[i],gg[i],math.atan2(t[1],t[0]),([('big',1.),('leaf',.8)] if ph==0 else [('leaf',1.),('flower',.7),('berry',.5),('bud',.6)]),(.62 if ph==0 else .46)*z*f,(.36 if ph==0 else .24)*z,6,(0,-.35,.35,.7),.035)
                        i+=int(st*R.uniform(.8,1.25)/6)
            dt=cv2.distanceTransform((1-occ).astype(np.uint8),cv2.DIST_L2,5); tries=0
            while tries<int(160*dense):                         # berries and flowers on their own stalks where room is left
                tries+=1; y,x=np.unravel_index(int(dt.argmax()),dt.shape); r=dt[y,x]*q
                if r<27*z: break
                c=lo+np.array([x,y])*q; d=np.hypot(*(allp-c).T); i=int(np.argmin(d+R.uniform(0,30,len(d)))); p0=allp[i]; L0=np.hypot(*(c-p0)); dn=(c-p0)/max(L0,1e-6); nm=choose([('berry',1.),('flower',1.),('bud',.7),('leaf',.45)],6); ok=False
                for m_ in nm:
                    it=I[m_]; ln=max(it['box'][2:]); sc=min(.60*z,1.9*r/ln); b=c-dn*ln*sc*.5; v,res=test(m_,b,math.atan2(dn[1],dn[0]),sc,R.random()<.5)
                    if v<.06 and L0<260*z+60:
                        e=np.hypot(*(b-p0)); 
                        if e>8: h=np.array([-dn[1],dn[0]])*R.uniform(-.16,.16)*e; st=resample([p0,p0+(b-p0)*.5+h,b+dn*4],6.); ribbon(st,allg[i]+np.arange(len(st))*4.,sw*.34,sw*.26,'green',0)
                        place(m_,b,math.atan2(dn[1],dn[0]),sc,False,allg[i]+e*.7+20,test(m_,b,math.atan2(dn[1],dn[0]),sc,False)[1] or res); ok=True; break
                if not ok: cv2.circle(occ,(int(x),int(y)),3,1,-1)
                dt=cv2.distanceTransform((1-occ).astype(np.uint8),cv2.DIST_L2,5)
        else:
            src=[(stem,s,1.)]+[(p,g,.92) for p,g,_,_,_ in ends]; col=['ivy_gold','ivy_gold','ivy_red','ivy_gold','ivy_blue','ivy_gold','ivy_pink']; j=0
            for pts,gg,f in src:
                T2,N2=_norm(pts); i=int(18*z); side=1
                while i<len(pts)-2:
                    ln=R.uniform(20,34)*z; t=T2[i]*.62+N2[i]*side*.78; e=pts[i]+t*ln+T2[i]*-6*0; h=pts[i]+T2[i]*ln*.45+N2[i]*side*ln*.18; st=resample([pts[i],h,e],4.); a=math.atan2(*(st[-1]-st[-3])[::-1]); c=col[j%len(col)]; nm=attach(st[-1],gg[i]+ln,a,[(c,1.)],K['s'][0]*z,K['s'][1]*z,6,(0,-.35,.35),.07,1); j+=1
                    ribbon(st if nm else st[:max(3,len(st)*2//3)],gg[i]+np.arange(len(st if nm else st[:max(3,len(st)*2//3)]))*4.,sw*.40,sw*.30,rib[0]['tex'] if f==1. else 'ivypink',0)
                    k_=min(len(pts)-1,i+int(23*z/6)); t=T2[k_]*.70+N2[k_]*side*.71; st=resample([pts[k_],pts[k_]+T2[k_]*8*z+N2[k_]*side*3*z,pts[k_]+t*20*z],4.); ribbon(st,gg[k_]+np.arange(len(st))*4.,sw*.40,sw*.32,'ivypink',0); side*=-1; i+=int(R.uniform(40,52)*z/6)
                nm=attach(pts[-1],gg[-1],math.atan2(*(pts[-1]-pts[-3])[::-1]),[('ivy_red',1.),('ivy_gold',1.)],.62*z,.4*z,4,(0,.5,-.5,1.),.12,1)
            dt=cv2.distanceTransform((1-occ).astype(np.uint8),cv2.DIST_L2,5)
            for _ in range(int(140*dense)):                     # gold filigree with little bell flowers
                y,x=np.unravel_index(int(dt.argmax()),dt.shape); r=dt[y,x]*q
                if r<25*z: break
                c=lo+np.array([x,y])*q; d=np.hypot(*(allp-c).T); p0=allp[int(np.argmin(d))]; g0=allg[int(np.argmin(d))]; dn=(c-p0)/max(1e-6,np.hypot(*(c-p0))); n2=np.array([-dn[1],dn[0]]); sd=1 if R.random()<.5 else -1; e=c+dn*r*.25; a=e-dn*min(r*1.7,95*z)-n2*sd*r*.55; st=resample([a,a+(e-a)*.35+n2*sd*r*.42,a+(e-a)*.75-n2*sd*r*.12,e],5.); gg=g0+60+np.arange(len(st))*4.; T2,N2=_norm(st); ribbon(st,gg,2.1*z,1.6*z,'gold',0); attach(st[-1],gg[-1],math.atan2(*(st[-1]-st[-3])[::-1]),[('bell',1.)],.50*z,.34*z,6,(0,.5,-.5,1.,-1.),.12,1)
                for i in range(3,len(st)-2,max(3,int(17*z/5))): s2=1 if (i//3)%2 else -1; tw=resample([st[i],st[i]+T2[i]*7*z+N2[i]*s2*4*z,st[i]+T2[i]*9*z+N2[i]*s2*12*z],3.); ribbon(tw,gg[i]+np.arange(len(tw))*4,1.7*z,1.2*z,'gold',0)
                cv2.circle(occ,(int(x),int(y)),int(r*.82/q),1,-1); dt=cv2.distanceTransform((1-occ).astype(np.uint8),cv2.DIST_L2,5)
        if K['fill']=='dot':                                     # gold with ink rays on hair-thin stalks, then squiggles and rings
            dt=cv2.distanceTransform((1-occ).astype(np.uint8),cv2.DIST_L2,5); f=z*.44
            for rmin,rmax,kind,cnt in((14.5*z,22*z,'dot',1300),(7.2*z,14*z,'squig',4200)):
                ys,xs=np.where(dt*q>rmin); o=R.permutation(len(ys))
                cntr=0
                for i in o:
                    y,x=ys[i],xs[i]; r=dt[y,x]*q
                    if r<rmin: continue
                    c=lo+(np.array([x,y])+R.uniform(-.4,.4,2))*q; a=R.uniform(0,6.283); nm=by[kind][int(R.integers(len(by[kind])))]; it=I[nm]; h=max(it['box'][2:]); sc=min(f*(1.02 if kind=='dot' else 1.05),2.1*r/h); d=np.hypot(*(allp-c).T); k_=int(np.argmin(d)); g=allg[k_]+d[k_]*.8+R.uniform(40,190)
                    items.append((_row(it,c[0],c[1],a,sc,False,1.,R.uniform(.95,1.06),R.random()),g,c[0],c[1],2)); rad=int((h*sc*.5+(5.5 if kind=='dot' else 3.6)*z)/q)+1
                    if kind=='dot' and R.random()<.75:           # a hair stalk with a curl
                        t=R.uniform(0,6.283); e=c+np.array([math.cos(t),math.sin(t)])*h*sc*.45; b=np.array([math.cos(t+.8),math.sin(t+.8)]); st=resample([e,e+(e-c)*.7+b*4*z,e+(e-c)*.9+b*15*z,e+(e-c)*.5+b*20*z],3.); q2=px(st[-1]); 
                        if 0<=q2[0]<gw and 0<=q2[1]<gh and not occ[q2[1],q2[0]]: rib.append(dict(p=st,g=g+np.arange(len(st))*3.,w=np.linspace(1.9*z,1.2*z,len(st)),tex='ink',v=R.random(),l=0)); cv2.polylines(occ,[px(st)],False,1,3)
                    y0,x0=max(0,y-40),max(0,x-40); yy,xx=np.ogrid[y0:min(gh,y+41),x0:min(gw,x+41)]; D=np.hypot(yy-y,xx-x)-rad; V=dt[y0:y0+D.shape[0],x0:x0+D.shape[1]]; np.minimum(V,np.maximum(D,0),out=V,casting='unsafe'); cntr+=1
                    if cntr>cnt*dense: break
        items.sort(key=lambda v:-v[4]); self.rib=rib; self.arr=np.array([v[0] for v in items],float).reshape(-1,14); self.ig=np.array([v[1] for v in items]); self.ip=np.array([(v[2],v[3]) for v in items]).reshape(-1,2); self.il=np.array([v[4] for v in items])
        T2=ST_; best=[i for i in range(4,len(stem)-4) if abs(T2[i][1])<.30 and stem[i][1]<=stem[max(0,i-8):i+9][:,1].min()+3]; last=-999
        for i in best:
            if s[i]-last>140: last=s[i]; self.perches.append(dict(kind='branch',x=float(stem[i][0]),y=float(stem[i][1]-sw*.6),r=float(w*.22),rot=float(math.degrees(math.atan2(T2[i][1],T2[i][0]))%180),g=float(s[i])))
        self.G=float(max(self.ig.max() if len(self.ig) else 0,max(r['g'][-1] for r in rib)))+90.
        for p in self.perches: p['k']=min(1.,(p['g']+120)/self.G); p['rot']=p['rot']-180 if p['rot']>90 else p['rot']
    def tip(self,k,x=0,y=0,scale=1.):
        """where the growing end of the main stem is at k (for the Marotte, a spark, the camera)"""
        i=min(len(self.stem)-1,int(k*self.G/6)); return x+self.stem[i][0]*scale,y+self.stem[i][1]*scale
    def perch(self,i,x=0,y=0,scale=1.): p=self.perches[i]; return dict(p,x=x+p['x']*scale,y=y+p['y']*scale,r=p['r']*scale)
    def draw(self,k=1.,x=0,y=0,scale=1.,z=0,glint=.55,shadow=0.,opacity=1.,suck=None,tint=(1,1,1),pop=70.,sat=1.,red=0.):
        """suck=(hx,hy,u): u 0..1 pulls everything off the page into the point (hx,hy) (stage units), nearest first; stems unravel like threads.
        red=length: the first part of the stem is still the red silk thread, twisting into the painted stem (scene 18)."""
        g=k*self.G; O=np.array([x,y],float); U=None
        if suck: H=(np.array(suck[:2],float)-O)/scale; dm=max(1.,np.hypot(*(self.stem-H).T).max()); U=lambda p,j=0.:np.clip((suck[2]*1.45-np.hypot(*(p-H).T)/dm-j)/.38,0,1)
        for l in(0,1):
            for t in sorted({r['tex'] for r in self.rib if r['l']==l}):
                L=[]
                for r in self.rib:
                    if r['tex']!=t or r['l']!=l or r['g'][0]>g: continue
                    n=int(np.searchsorted(r['g'],g)); p=r['p'][:n]
                    if n<2: continue
                    w=r['w'][:n]*(np.clip((g-r['g'][:n])/60.,.25,1) if n<len(r['p']) or g-r['g'][-1]<60 else 1.)
                    if U is not None:
                        u=U(p)
                        if u.min()>=.985: continue
                        a=u**2.2; f=a*2.2*np.sin(u*3.14); d=H-p; p=p+d*a[:,None]+np.stack([-d[:,1],d[:,0]],1)*(f*.10)[:,None]; w=w*(1-.75*a)
                        if (u>=.985).any(): i=np.where(u<.985)[0]; p=p[i[0]:i[-1]+1]; w=w[i[0]:i[-1]+1]
                        if len(p)<2: continue
                    L.append((O+p*scale,w*scale*1.45,r['v']))
                _ribbons(self.S,A+f'stem_{t}.png',L,1.,z,opacity,tint)
        if red>0 and U is None:
            n=min(len(self.stem),int(min(g,red)/6)+1)
            if n>2: p=self.stem[:n]; u=np.arange(n)*6./red; w=self.rib[0]['w'].max()*np.clip((1.-u)/.45,0,1)**.7*1.12*np.clip((g-np.arange(n)*6.)/40.,.3,1); _ribbons(self.S,_P(self.S)['soft'],[(O+p*scale,w*scale*1.9,0.)],1.,z,.30*opacity,(.16,.05,.05),off=(2.2*scale,4.5*scale)); _ribbons(self.S,A+'silk.png',[(O+p*scale,w*scale*1.45,0.)],1.,z,opacity)
        if not len(self.arr): return self
        a=self.arr.copy(); f=np.clip((g-self.ig)/pop,0,1); m=f>0; a=a[m]; f=f[m]; ip=self.ip[m]; v=f-1; f=np.where(f<1,v*v*(2.9*v+1.9)+1,1.); f=np.maximum(f,.0)
        lift=np.ones(len(a)); rot=np.zeros(len(a))
        if U is not None:
            u=U(ip,a[:,12]*.10-.05); e=u**1.9; d=H-ip; ip2=ip+d*e[:,None]+np.stack([-d[:,1],d[:,0]],1)*(np.sin(u*3.14)*.16*(a[:,12]-.3))[:,None]; ip2[:,1]-=np.sin(np.clip(u*2.,0,1)*3.14)*14; rot=(a[:,12]-.5)*14*u**1.5; f=f*(1-.72*u**3)*(u<.99); lift=1+u*4
        else: ip2=ip
        c,q=np.cos(rot)*f,np.sin(rot)*f; R2=lambda v:np.stack([c*v[:,0]-q*v[:,1],q*v[:,0]+c*v[:,1]],1); a[:,0:2]=O+(ip2+R2(a[:,0:2]-ip))*scale; a[:,2:4]=R2(a[:,2:4])*scale; a[:,4:6]=R2(a[:,4:6])*scale; a[:,10]*=opacity; a[:,13]=lift
        if U is None: _inst(self.S,a,z,shadow,glint=glint,tint=tint,sat=sat)
        else:
            fly=lift>1.02; _inst(self.S,a[~fly],z,shadow,glint=glint,tint=tint,sat=sat); _inst(self.S,a[fly],z,max(shadow,.30),(2.5*scale,4*scale),7*scale,glint,tint,sat)
        return self
def plan(S,path,seed=1,width=460.,style='acanthus',**build):
    """lay a vine out without drawing it (V.perches, V.G). Kept in memory and on disk. S=None works too: no GPU needed."""
    width=float(width); P=_P(S) if S is not None else dict(items=json.load(open(os.path.join(ROOT,A,'atlas.json')))['items'],vines={}); key=(tuple(map(tuple,np.round(np.asarray(path,float),1))),seed,width,style,repr(sorted(build.items())))
    if key not in P['vines']:
        import hashlib,pickle
        src=open(__file__,'rb').read(); src=src[src.index(b'class Vine'):src.index(b'    def tip')]; h=hashlib.md5(repr(key).encode()+src+json.dumps({a:(b['box'],b['base'],b['ang']) for a,b in P['items'].items()},sort_keys=True).encode()).hexdigest()[:16]; f=os.path.join(ROOT,A,'cache',h+'.pkl'); V=None
        if os.path.exists(f):
            try: V=Vine.__new__(Vine); V.__dict__.update(pickle.load(open(f,'rb'))); V.S=S; V.P=P
            except Exception: V=None
        if V is None:
            V=Vine(S,path,width,seed,style,_P0=P,**build); os.makedirs(os.path.dirname(f),exist_ok=True); tmp=f+f'.{os.getpid()}'; pickle.dump({a:b for a,b in V.__dict__.items() if a not in('S','P')},open(tmp,'wb')); os.replace(tmp,f)
        P['vines'][key]=V
    return P['vines'][key]
def vine(S,path,k=1.,seed=1,width=460.,style='acanthus',x=0,y=0,scale=1.,z=0,glint=.55,shadow=0.,opacity=1.,suck=None,red=0.,**build):
    """Draw (and on first use lay out) a border vine along path at growth k 0..1. Returns the Vine: use v.perches, v.perch(i,x,y,scale), v.tip(k). build: clip, avoid, rooms, dense, leafs, stemw."""
    return plan(S,path,seed,width,style,**build).draw(k,x,y,scale,z,glint,shadow,opacity,suck,red=red)
# ---------------------------------------------------------------- the sheet
CLIP=(-1650+92,-1080+92,1650-92,1240-104); INNER=(-960-30,-540-30,960+30,540+30)
def loop_path(start='bottom',cw=True):
    """the way round the margins, in page units, starting at the foot of the page"""
    X,Y0,Y1=1274,-778,852; c=200; o=[(-140,Y1),(-X+c,Y1),(-X+c*.3,Y1-c*.3),(-X,Y1-c),(-X,0),(-X,Y0+c),(-X+c*.3,Y0+c*.3),(-X+c,Y0),(0,Y0),(X-c,Y0),(X-c*.3,Y0+c*.3),(X,Y0+c),(X,0),(X,Y1-c),(X-c*.3,Y1-c*.3),(X-c,Y1),(40,Y1)]
    return o if cw else [(-a,b) for a,b in o]
def frame(S,x=0,y=0,scale=1.,z=0,k=1.,glint=.4,opacity=1.):
    """the painted frame round the picture: gold bar, blue and rose lines, black edges (from the Saint James leaf). k draws it round."""
    e=np.array([(-960,-540),(960,-540),(960,540),(-960,540)],float); sg=np.sign(e); O=np.array([x,y],float); t=S.tex(A+'bar.png')
    if k<=0: return
    for i in range(4):
        u=clamp(k*4-i); j=(i+1)%4
        if u<=0: continue
        q=np.linspace(0,u,24)[:,None]; o=(e[i]+sg[i]*30)*(1-q)+(e[j]+sg[j]*30)*q; n=(e[i]+sg[i]*2)*(1-q)+(e[j]+sg[j]*2)*q; L=1920 if i%2==0 else 1080; v=np.linspace(0,u*L/1900.*.98,24)+(.0 if i%2==0 else .43); v=np.where(v>1,2-v,v)
        S.mesh(t,O+np.stack([o,n],1)*scale,uv=np.stack([np.stack([np.zeros(24),v],1),np.stack([np.ones(24),v],1)],1),z=z,opacity=opacity)
def page(S,state='ivy',x=0,y=0,scale=1.,z=0,k=1.,suck=None,glint=.5,shadow=0.,sheet=True,framed=None,red=0.,seed=4,t=0.,paper=.18,**fx):
    """The vellum page. (x,y) = centre of the picture frame. state: 'bare' | 'ivy' (act 1, leaves only) | 'full' (the great acanthus border of scene 18, grown to k).
    suck=(hx,hy,u) pulls the border off into a hole. Returns the Vine (or None). fx goes to the sheet sprite (tint, bright, shadow...)."""
    if sheet and paper is not None: S.post['paper']=paper     # the sheet brings its own grain; do not lay the house paper over it twice
    if sheet: S.sprite(A+'vellum.png',x,y+PAGE_DY*scale,w=PAGE[0]*scale,z=z,shadow=shadow,shadow_off=(10,16),shadow_blur=26,**fx)
    fr=state!='bare' if framed is None else framed
    if fr: frame(S,x,y,scale,z,clamp(k*3.) if state=='full' else 1.,glint)
    if state=='bare': return None
    st,pa,o=_border(state,seed); return vine(S,pa,k,style=st,x=x,y=y,scale=scale,z=z,glint=glint,suck=suck,red=red,**o)
def _border(state,seed=4): st='acanthus' if state=='full' else 'ivy'; return st,loop_path(),dict(seed=seed,width=520. if st=='acanthus' else 500.,clip=CLIP,avoid=(INNER,),fill=True,rooms=2 if st=='acanthus' else 0)
def page_plan(S=None,state='full',seed=4):
    """the border's Vine without drawing it, for its perches"""
    st,pa,o=_border(state,seed); return plan(S,pa,style=st,**o)
# ---------------------------------------------------------------- holes in the page
def _outline(x,y,r,tear,seed,slit=0.,ang=0.,n=None):
    n=n or int(clamp(r*1.1,120,840)); n=n//8*8; R0=np.random.default_rng(seed); a=np.linspace(0,2*np.pi,n+1); f=np.zeros(n+1)
    for m in range(2,7): f+=np.sin(m*a+R0.uniform(0,6.28))*R0.uniform(.4,1.)/m
    q=np.zeros(n+1); jag=R0.normal(size=(5,)); 
    for m in(9,14,23,37,61): q+=np.sin(m*a+R0.uniform(0,6.28))*R0.uniform(.5,1.)/m*6
    notch=[]; o=np.zeros(n+1)
    for i in range(13):
        c=(i+R0.uniform(-.35,.35))/13*2*np.pi; w=R0.uniform(.05,.12); d=R0.uniform(.05,.20)*clamp(tear*1.6-i%4*.22); dd=np.abs((a-c+np.pi)%(2*np.pi)-np.pi)
        if d>.002: o+=d*np.clip(1-dd/w,0,1)**1.7; notch.append((c,d))
    rr=r*(1+f*(.045+.035*tear)+q*.020*tear**.8+o); u=rr*np.cos(a); v=rr*np.sin(a); L=r*1.22; u2=u*(1+.22*slit); v2=v*(1-.965*smooth(slit)); v2=v2+smooth(slit)*_bend(u2/L)*r; co,si=math.cos(math.radians(ang)),math.sin(math.radians(ang)); P=np.stack([x+u2*co-v2*si,y+u2*si+v2*co],1); P[-1]=P[0]; return P,a,notch
def _bend(u): return .10*np.sin(u*2.4+.4)+.035*np.sin(u*7.+1.)
def seam_points(x,y,r,ang=0.,n=24,over=1.04):
    """the line along which a hole(...,slit=1,ang=ang) has closed. Give it to seam()."""
    u=np.linspace(-over,over,n); L=r*1.22; a=u*L; v=_bend(u)*r; co,si=math.cos(math.radians(ang)),math.sin(math.radians(ang)); return np.stack([x+a*co-v*si,y+a*si+v*co],1)
def _fan(S,P,c,z,tex='white',**k):
    g=np.stack([np.repeat(np.array([c],float),len(P),0),P]); S.mesh(_P(S)[tex],g,uv=np.full(g.shape,.5),z=z,**k)
def _q(r): return clamp(r/200.,.24,1.)
def hole_mask(S,x,y,r,t=0,tear=0.,seed=3,slit=0.,ang=0.,z=0):
    """a kept group whose alpha is the opening. S.layer(g,mask=m['tex']) shows g only through the hole."""
    with S.group(keep=True) as m:
        for h in ([(x,y,r,tear,seed,slit,ang)] if np.isscalar(x) else x):
            P,a,_=_outline(*h[:3],*(tuple(h[3:])+(0.,3,0.,0.)[len(h)-3:])); T,N=_norm(P); c=P[:-1].mean(0); _fan(S,P-N*0+(P-c)/np.maximum(np.hypot(*(P-c).T),1e-3)[:,None]*min(13*_q(h[2]),h[2]*.2)*(1-.9*(h[5] if len(h)>5 else slit)),c,z)
    return m
@contextlib.contextmanager
def punched(S,holes,z=0):
    """with punched(S,[(x,y,r,tear,seed,slit,ang),...]): page(S,...)   draws the page with real openings, so whatever you drew before shows through. Then call hole(...,behind=False) with the same numbers for the lips."""
    m=hole_mask(S,holes,0,0,z=z)
    with S.group(mask=m['tex'],invert=True): yield m
def _lip(S,P,a,q,tex,z,shade,opacity=1.,inn=44,out=112,blend='over',tint=(1,1,1),c=None):
    """wrap a straight strip of real torn edge round a closed outline"""
    t=S.tex(tex) if isinstance(tex,str) else tex; W,Lt=t.size; T,N=_norm(P); T[0]=T[-1]=(T[0]+T[-1])/2; c=P[:-1].mean(0) if c is None else c; N=np.stack([-T[:,1],T[:,0]],1); N/=np.maximum(np.hypot(*N.T),1e-6)[:,None]
    if ((P-c)*N).sum()<0: N=-N
    N2=np.stack([np.convolve(np.pad(N[:-1,i],7,'wrap'),np.ones(9)/9,'same')[7:-7] for i in(0,1)],1); N=np.vstack([N2,N2[:1]]); N/=np.maximum(np.hypot(*N.T),.35)[:,None]
    s=np.hypot(*np.diff(P,axis=0).T).sum()/q; m=max(1,round(s/(2*Lt))); u=np.linspace(0,2*m,len(P)); v=np.abs((u+1)%2-1); v=v*min(1.,s/(2*m*Lt))*.985+.007; cols=np.array([-inn,-14,0,14,34,62,out],float) if inn>1 else np.linspace(0,out,5); g=P[:,None]+N[:,None]*(cols*q)[None,:,None]; uv=np.stack([np.broadcast_to((cols+inn)/(inn+out),(len(P),len(cols))),np.broadcast_to(v[:,None],(len(P),len(cols)))],-1); sh=np.broadcast_to(np.asarray(shade).reshape(-1,1) if np.ndim(shade) else np.full((1,1),shade),(len(P),len(cols))); S.mesh(t,g,shade=sh,uv=uv,z=z,opacity=opacity,blend=blend,tint=tint); return N
def _ramp(S,P,N,w0,w1,strength,z,tex='ramp',**k):
    """soft band beside an outline: dark (or light) at w0, gone at w1; strength 0..1 per point"""
    g=np.stack([P+N*w0,P+N*(w0*.6+w1*.4),P+N*w1],1); st=np.clip(np.broadcast_to(strength,(len(P),)),.004,.996); uv=np.stack([np.broadcast_to(np.array([.002,.4,.998]),(len(P),3)),np.broadcast_to(st[:,None],(len(P),3))],-1); S.mesh(_P(S)[tex],g,uv=uv,z=z,**k)
def hole(S,x,y,r,t=0.,tear=0.,light=None,behind=None,seed=3,z=0,slit=0.,ang=0.,curl=1.,part='all',power=1.):
    """A hole through the parchment. r 6..1100. tear 0 = small clean puncture, 1 = ripped open with curling tongues. slit 0..1 pulls it together to a wound along angle ang (then sew it with seam(seam_points(x,y,r,ang))).
    What is behind: behind=function (draws the world behind), a kept group / texture, None (darkness, or light if light is given), or False (you already drew it, see punched()).
    light=(r,g,b) lets that colour pour through: it lights the inside, the thin edge and the page around. power scales the spill. part: 'all', 'back' (opening only) or 'lip' (edges and curls only: draw creatures between the two)."""
    P,a,notch=_outline(x,y,r,tear,seed,slit,ang); q=_q(r)*(1-.45*slit); P_=_P(S); c=P[:-1].mean(0); d=P-c; d=d/np.maximum(np.hypot(*d.T),1e-3)[:,None]; lt=np.array([-.62,-.78]); ndl=d@lt
    if part!='lip' and behind is not False:
        m=hole_mask(S,x,y,r,t,tear,seed,slit,ang,z)
        if callable(behind) or behind is None:
            with S.group(keep=True) as g:
                if callable(behind): behind()
                elif light is None: _fan(S,P+d*30,c,z,tint=(.055,.040,.040))
                else:
                    L=np.array(light,float); m0=P+d*30; _fan(S,m0,c,z,tint=tuple(L*1.02)); S.points([c],r*2.9,(*(L*.62),1.),z=z,blend='screen')
            S.layer(g,mask=m['tex'])
        else: S.layer(behind,mask=m['tex'])
    if part=='back': return P
    T,N=_norm(P); N=np.where(((P-c)*N).sum()<0,-1,1)*N
    if light is None:                                            # the page's shadow on what lies behind
        _ramp(S,P,-N,-13*q,(.16*r+16*q)*(1-.7*slit),(.42+.50*np.clip(ndl,-.4,1))*(1-.4*slit),z)
    tex='edge_smooth.png' if tear<.16 else 'edge_torn.png'; sh=1.+(.05+.07*tear)*(-ndl)
    if light is not None: sh=sh*.93
    lift=tear*curl
    if r>14: _ramp(S,P,N,10*q,(70+60*tear)*q*(1-.7*slit),(.10+.26*lift)*(.75-.55*ndl)*(1-.75*slit),z)
    _lip(S,P,a,q,A+tex,z,sh,c=c)
    R0=np.random.default_rng(seed+77)
    for i,(cn,dn) in enumerate(notch):                              # rips running on into the page
        e=np.interp(cn%(2*np.pi),a,np.arange(len(a))); i0=int(e)%len(P); L=r*dn*R0.uniform(.8,2.)*(1-slit); 
        if L<8*q or r<20: continue
        p0=P[i0]-d[i0]*4*q; w=d[i0]; n=np.array([-w[1],w[0]]); u=np.linspace(0,1,14)[:,None]; wob=np.cumsum(R0.normal(size=14))*.055*L; st=p0+w*u*L+n*(wob-wob[0])[:,None]; _ribbons(S,P_['crack'],[(st,np.linspace(7.*q+1.,.8,14),0.)],1.,z,opacity=.95)
    if light is not None:                                        # light in the thickness of the skin and over the page
        L=np.array(light,float)*power; _ramp(S,P,N,-8*q,24*q,.9,z,'glow',blend='screen',tint=tuple(np.minimum(L*np.array([.95,.88,.80])*.95,.95))); ds=np.stack([np.convolve(np.pad((.35*N+.65*d)[:-1,i],24,'wrap'),np.ones(41)/41,'same')[24:-24] for i in(0,1)],1); ds=np.vstack([ds,ds[:1]]); w=min(460.,.60*r+110*q); _ramp(S,c+d*np.maximum(np.hypot(*(P-c).T),1.)[:,None],ds,2*q,w,.62+.06*math.sin(t*2.1),z,'glow',blend='screen',tint=tuple(np.minimum(L*.62,.9)))
    if lift>.12 and slit<.75 and r>16:                                       # tongues of skin curling back
        k=clamp((lift-.12)/.88)*(1-slit*1.3 if slit<.77 else 0); m=int(clamp(6+r/60,7,17)); 
        for i in range(m):
            cn=(i+R0.uniform(-.38,.38))/m*2*np.pi; wd=R0.uniform(.55,1.15)*2*np.pi/m*.62; ln=r*R0.uniform(.13,.42)*smooth(clamp(k*1.7-R0.uniform(0,.7))); fx=int(R0.integers(4)); bend=R0.uniform(1.7,4.3); lean=R0.uniform(-.35,.35); ph=R0.uniform(0,6.28)
            if ln<7*q: continue
            bend=bend*(.45+.55*k)+.16*math.sin(t*3.1+ph)+.07*math.sin(t*7.3+ph*2); nu,nv=15,9; aa=(cn+np.linspace(-.5,.5,nv)*wd)%(2*np.pi); idx=np.interp(aa,a,np.arange(len(a))); B=np.stack([np.interp(idx,np.arange(len(P)),P[:,j]) for j in(0,1)],1); D=np.stack([np.interp(idx,np.arange(len(P)),d[:,j]) for j in(0,1)],1); s=np.linspace(0,1,nu); th=s*bend; cr=ln/bend; ins=cr*np.sin(th); hg=cr*(1-np.cos(th)); mid=B.mean(0); dm=D.mean(0)/max(1e-6,np.hypot(*D.mean(0))); tn=np.array([-dm[1],dm[0]])
            B=B+D*11*q; g=B[None]-dm*(ins[:,None,None])+tn*(lean*(1-np.cos(th))*cr*.9)[:,None,None]+lt*(-hg*.10)[:,None,None]; wdn=1+.10*np.sin(th/2)[:,None,None]; g=mid+dm*11*q+(g-mid-dm*11*q)*np.array([1.,1.]); uv=np.stack(np.meshgrid(np.linspace(0,1,nv),s*.985+.004),-1); nz=np.cos(th); face=nz*.80+np.sin(th)*(dm@lt)*-.62; sd=np.where(nz>=0,.70+.36*np.clip(face,-.6,1),.76+.22*np.clip(-nz,0,1)+.16*np.sin(th)*(dm@-lt)); sd=np.clip(sd,.40,1.10)*(1. if light is None else .86)
            ft=A+f'flap{fx}.png'
            for o_,w_ in((.35,.34),(1.05,.34)): S.mesh(A+f'flapsh{fx}.png',g+np.array([.38,.68])*(hg*o_+7*q*o_)[:,None,None],uv=uv,z=z,opacity=w_*(1. if light is None else .55))
            S.mesh(ft,g,shade=np.broadcast_to(sd[:,None],(nu,nv)),uv=uv,z=z,tint=(1,1,1) if light is None else tuple(.86+.22*np.array(light,float)/max(light)))
    return P
def dimple(S,x,y,r,k,z=0):
    """the skin giving way under a point, before it breaks. k 0..1"""
    P=_P(S)
    if 'dimple' not in P:
        u=np.linspace(-1,1,384); X,Y=np.meshgrid(u,u); d=np.hypot(X,Y); th=np.arctan2(Y,X); fold=(np.sin(th*5+1.3*np.sin(th*2+1))+.5*np.sin(th*9+2.))*np.exp(-((d-.40)/.20)**2)*.030*np.clip(d/.2,0,1)
        h=-np.exp(-(d/.36)**1.5)*.75+fold; gy,gx=np.gradient(cv2.GaussianBlur(h,(0,0),3),u,u); l=(gx*.62+gy*.78)*.30; w=np.clip((1-d)/.6,0,1)**1.5; l=np.clip(l,-.5,.5)-.16*np.exp(-(d/.055)**2); rgb=np.where(l[...,None]>0,np.array([255,250,236.]),np.array([104,66,38.])); al=np.abs(l)*w; P['dimple']=S.tex(np.dstack([rgb,al*255]).clip(0,255).astype(np.uint8),key='pk_dimple3')
    S.sprite(P['dimple'],x,y,w=r*2,opacity=clamp(k),z=z)
# ---------------------------------------------------------------- red silk
def thread(S,points,k=1.,width=12.,z=0,shadow=.38,lift=1.,fray=True,smoothing=True,v0=.0,tint=(1,1,1),opacity=1.):
    """A red silk thread along any curve, drawn up to k of its length. lift = how high it floats over the page (moves the shadow). Returns the point where it ends and its angle."""
    p=resample(points,max(3.,width*.35),smoothing); n=max(2,int(round(len(p)*clamp(k)))); 
    if k<=0: return (*p[0],0.)
    p=p[:n]; w=np.full(n,width*.72); 
    if shadow>0: _ribbons(S,_P(S)['soft'],[(p,w*1.45,0.)],1.,z,shadow,(.16,.05,.05),off=(width*.22*lift,width*.42*lift))
    _ribbons(S,A+'silk.png',[(p,w,v0)],1.,z,opacity,tint); a=math.atan2(*(p[-1]-p[max(0,n-4)])[::-1])
    if fray:
        for i,da in enumerate((-.42,.05,.50)): u=np.linspace(0,1,6)[:,None]; L=width*(1.5+.4*i%.9); e=p[-1]+np.hstack([np.cos(a+da*u),np.sin(a+da*u)])*u*L; _ribbons(S,A+'silk.png',[(e,np.linspace(width*.34,width*.10,6),.3*i)],1.,z,opacity,tint)
    return (float(p[-1][0]),float(p[-1][1]),math.degrees(a))
def seam(S,points,k=1.,width=11.,gap=38.,size=44.,seed=2,z=0,wound=False,tail=True):
    """Big crooked red stitches sewn one after another along a curve. gap = distance between stitches, size = half their length. Each one is laid loose, then pulled taut.
    Returns dict(end=(x,y) where the thread is now, n=stitches, i=stitches done, f=progress of this one)."""
    C=resample(points,4.); s=np.arange(len(C))*4.; T,N=_norm(C); n=max(1,int((s[-1]-gap*.3)/gap)); R=np.random.default_rng(seed); P=_P(S); st=[]
    for i in range(n):
        j=min(len(C)-1,int(((i+.5)*gap+R.uniform(-.16,.16)*gap+gap*.15)/4)); l=R.uniform(.62,1.28,2)*size; sl=R.uniform(.05,.75)*(1 if R.random()>.18 else -.5); e=np.sin(np.pi*np.clip((i+.7)/(n+.4),0,1))**.5*.45+.55; a=C[j]-N[j]*l[0]*e-T[j]*sl*l[0]*.7; b=C[j]+N[j]*l[1]*e+T[j]*sl*l[1]*.7; st.append((a,b))
    if wound: u=np.linspace(0,1,len(C)); _ribbons(S,P['crack'],[(C,np.sin(np.pi*u)**.5*width*.62+.6,0.)],1.,z)
    f=clamp(k)*n; d=min(n,int(f)); f=f-d; pr=[]
    for i,(a,b) in enumerate(st[:d+1]):
        if i<d or f>.06: pr.append(a)
        if i<d or f>.5: pr.append(b)
    for p in pr: S.sprite(A+'prick.png',p[0],p[1],w=width*3.6,rot=float(p[0]*7%360),z=z)
    under=[(np.linspace(st[i][1],st[i+1][0],8)*1.,width*.50,.37*i%1) for i in range(min(d,n-1))]; T0=st[0][0]
    if under: _ribbons(S,P['soft'],[(p,w*1.5,0.) for p,w,v in under],1.,z,.30,(.16,.05,.05),off=(1.5,3.)); _ribbons(S,A+'silk.png',under,1.,z,1.,(.70,.62,.64))
    def st_curve(a,b,sag,m=14): u=np.linspace(0,1,m)[:,None]; v=b-a; nn=np.array([v[1],-v[0]]); return a+v*u+nn*np.sin(np.pi*u)*sag+np.array([0,1.])*np.sin(np.pi*u)*abs(sag)*40
    top=[]
    for i,(a,b) in enumerate(st[:d]): top.append((st_curve(a,b,.03*(1 if i%2 else -1)),width*.76,.29*i%1))
    end=st[d-1][1] if d else T0
    if d<n and f>.02:
        a,b=st[d]; 
        if d: e=st[d-1][1]
        if f<.5: g=smooth(f/.5); top.append((st_curve(a,a+(b-a)*g,.34*(1-g*.35)),width*.74,.29*d%1)); end=a+(b-a)*g
        else: g=1-back_out((f-.5)/.5); top.append((st_curve(a,b,.03+.20*g),width*.75,.29*d%1)); end=b
    if top: _ribbons(S,P['soft'],[(p,w*1.5,0.) for p,w,v in top],1.,z,.42,(.16,.05,.05),off=(width*.2,width*.42)); _ribbons(S,A+'silk.png',top,1.,z)
    return dict(end=(float(end[0]),float(end[1])),n=n,i=d,f=f)
# ---------------------------------------------------------------- loose leaves
def names(kind,S=None):
    """atlas names of a kind: ivy_gold ivy_red ivy_blue ivy_pink bell | leaf big flower berry bud dot squig. 'ivy' = all ivy leaves."""
    j=json.load(open(os.path.join(ROOT,A,'atlas.json')))['items'] if S is None else _P(S)['items']; return [k for k,v in j.items() if v['kind']==kind or (kind=='ivy' and v['kind'].startswith('ivy_'))]
def leaves(S,rows,z=0,shadow=.3,off=(4,8),blur=9,glint=.5,tint=(1,1,1),sat=1.):
    """Draw loose leaves. rows: (name, x, y, angle in degrees, length in units[, flip[, opacity]])  (x,y) = the foot of the stalk, angle 0 points right, -90 up."""
    I=_P(S)['items']; o=[]
    for i,r in enumerate(rows): it=I[r[0]]; o.append(_row(it,r[1],r[2],math.radians(r[3]),r[4]/max(it['box'][2:]),bool(r[5]) if len(r)>5 else False,r[6] if len(r)>6 else 1.,1.,(i*.377)%1,1.))
    _inst(S,np.array(o,float).reshape(-1,14),z,shadow,off,blur,glint,tint,sat)

# ---------------------------------------------------------------- for scene 09 and 17: light and wind
_RAYS="""uniform vec2 c; uniform float r; uniform vec3 col; uniform float k;
vec4 image(vec2 p){ vec2 d=p-c; float l=length(d)+1e-4; vec2 u=d/l; float t=T*.22; float n=vnoise3(vec3(u*2.6,t))*.45+vnoise3(vec3(u*7.,t*1.7+5.))*.33+vnoise3(vec3(u*17.,t*2.3+9.))*.22; float ws=smoothstep(.44,.80,n);
 float f=exp(-max(l-r,0.)*(2.6-1.5*k))*smoothstep(r*.90,r*1.03,l); float core=exp(-max(l-r,0.)*6./(.4+r)); vec3 q=col*(ws*f*.62+core*.16*smoothstep(r*.9,r,l)+.10*ws*smoothstep(r,r*.6,l)*smoothstep(r*.25,r*.8,l))*k; return vec4(q,1.); }"""
def rays(S,x,y,r,light=(.93,.89,1.),k=1.,z=0,res=.5):
    """shafts of light standing up out of the hole. Smooth time: it comes from outside the page."""
    a=S.project(x,y,z); b=S.project(x+r,y,z); S.shader(_RAYS,dict(c=(a[0]/540.,-a[1]/540.),r=max(.01,math.hypot(b[0]-a[0],b[1]-a[1])/540.),col=tuple(np.minimum(light,1.)),k=k),blend='add',res=res)
def buckle(S,g,x=0,y=0,k=1.,t=0.,r=300.,wind=0.):
    """Draw a kept group (a whole rendered page) so that the skin buckles towards (x,y) and shivers. with S.group(keep=True) as g: page(...); hole(...)   then   buckle(S,g,hx,hy,k,t,r). wind lifts it in slow waves (scene 17)."""
    nx,ny=97,55; X,Y=np.meshgrid(np.linspace(-960,960,nx),np.linspace(-540,540,ny)); u=np.stack([(X+960)/1920,(540-Y)/1080],-1); dx,dy=X-x,Y-y; d=np.hypot(dx,dy)+1e-3; a=np.arctan2(dy,dx); e=np.exp(-np.maximum(d-r,0)/(420+300*k)); q=np.clip((d-r*.92)/(r*.35+20),0,1); e=e*q*q*(3-2*q)
    fold=np.sin(a*9+1.3)*.6+np.sin(a*17+t*1.1)*.4; h=k*e*(fold*20+np.sin(d*.021-t*7.)*9)+wind*(np.sin(X*.0042+Y*.0026-t*1.5)*13+np.sin(X*.0093-t*2.3)*4); gy,gx=np.gradient(h,20.,20.); pull=k*e*16; edge=np.clip(np.minimum(960-np.abs(X),540-np.abs(Y))/90,0,1); px=X-(dx/d*pull+gx*26)*edge; py=Y-(dy/d*pull+gy*26)*edge
    S.mesh(g['tex'] if isinstance(g,dict) else g,np.stack([px,py],-1),shade=np.clip(1-(gx*.62+gy*.78)*.42,.55,1.3),uv=u,screen=True)

__all__=['PAGE','FRAME','PAGE_DY','CLIP','INNER','page','frame','loop_path','vine','Vine','plan','page_plan','hole','hole_mask','punched','dimple','seam','seam_points','thread','leaves','names','rays','buckle','resample']
import sys as _s,types as _t
class _M(_t.ModuleType):          # `from kit import *` can hand you this module under the name page: let it be called all the same
    def __call__(self,*a,**k): return page(*a,**k)
_s.modules[__name__].__class__=_M
