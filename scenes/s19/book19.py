"""scene 19's own copy of scenes/s01/book2d.py (24 December, last round). New: pool (a warm light on one place: the snail), sway (the flame moves while the 3D frame is held), nod (the horns move a little in the same time), knee (nothing on the leather burns out)."""
import os,math,sys
import numpy as np, moderngl, cv2
sys.path.insert(1,os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'s01'))
import path as PT, slime
from kit import *
SRC='''
uniform sampler2D RGB; uniform sampler2D PG; uniform sampler2D PGT; uniform sampler2D MIN; uniform vec4 minr; uniform float hasmin; uniform float EX; uniform float flat_; uniform float flatm; uniform vec4 ana; uniform vec4 flamep; uniform float night; uniform vec3 candle; uniform vec3 eyep; uniform float gold; uniform float KP; uniform vec3 win; uniform float scr; uniform float grp; uniform vec4 spot; uniform vec4 pool; uniform vec3 poolc; uniform vec2 sway; uniform vec4 nod; uniform float emb; uniform float wk; uniform sampler2D WD; uniform vec4 wbox; uniform float haswd; uniform sampler2D SNT; uniform vec4 snm; uniform vec4 snp; uniform float snl; uniform float hassn; uniform float SNGA; uniform vec4 sne; uniform float sng_; uniform float red_;
vec3 toL(vec3 c){ return pow(max(c,0.),vec3(2.2)); }
vec3 curve(vec3 L){ L*=EX; L*=vec3(.93,1.01,1.10); float l=dot(L,vec3(.3,.6,.1)); vec3 c=1.-exp(-L*1.55); c=pow(c,vec3(1./2.2)); float g=dot(c,vec3(.3,.6,.1)); c=mix(vec3(g),c,.97); c=mix(c,c*c*(3.-2.*c),.42); return c; }
vec3 unclip(vec3 c){ return mix(c,.8-log(max(1.-(min(c,.9985)-.8)/.2,.002))/3.,step(vec3(.8),c)); }
vec4 pageat(vec2 q,vec2 gx,vec2 gy){ vec2 u=vec2(q.x,1.-q.y); vec4 c=grp>.5?textureGrad(PGT,vec2(.5+(u.x-.5)*.8,1.-u.y),gx*.8,gy*vec2(1.,-1.)):textureGrad(PGT,u,gx,gy); vec2 m=(u-minr.xy)/(minr.zw-minr.xy); if(hasmin>.5&&abs(m.x-.5)<.5016&&abs(m.y-.5)<.5028){ m=clamp(m,.0008,.9992); vec2 k=1./(minr.zw-minr.xy); vec4 z=textureGrad(MIN,m,gx*k,gy*k); c=z; } return c; }
vec4 image(vec2 p){ vec2 s=p/vec2(R.x/R.y,1.)*.5+.5; vec2 u=vec2(s.x,1.-s.y); if(scr>.5) u=win.xy+(u-.5)*win.z; vec2 A_=vec2(R.x/R.y,1.);
 if(abs(sway.x)+abs(sway.y)>1e-5){ vec2 e=(u-flamep.xy)*A_; float hh=clamp((.012-e.y)/.075,0.,1.3); float w=exp(-pow(abs(e.x)/.034,3.))*smoothstep(.0,.25,hh)*(1.-smoothstep(.075,.115,-e.y)); u.x-=sway.x*hh*hh*w; u.y+=sway.y*hh*w; }
 if(abs(nod.w)>1e-5){ vec2 e=(u-nod.xy)*A_; float w=1.-smoothstep(.45,1.,length(e)/nod.z); float hh=clamp(.5-e.y/nod.z,0.,1.); u.x-=nod.w*w*hh; }
 vec3 L=texture(RGB,u).rgb; vec3 h=texture(PG,u).rgb; if(red_>0.){ float g_=exp(-pow(length((u-flamep.xy-vec2(0.,.012))*A_)/.030,4.)); float b_=max(L.r,max(L.g,L.b)); L=mix(L,vec3(1.,.10,.02)*min(b_,.9),red_*g_*smoothstep(.12,.5,b_)); } vec2 u2=u; if(scr>.5&&h.b<.004){ u2=win.xy+(vec2(s.x,1.-s.y)-.5)*win.z*wk; if(texture(PG,u2).b<.004) L=texture(RGB,vec2(u2.x,u2.y>.998?1.996-u2.y:u2.y)).rgb; else u2=u; if(haswd>.5){ vec2 q=(u2-wbox.xy)/(wbox.zw-wbox.xy); float m=smoothstep(0.,.04,q.x)*smoothstep(0.,.04,1.-q.x)*smoothstep(0.,.03,q.y)*step(q.y,.999); if(m>0.) L=mix(L,texture(WD,q).rgb,m); } }
 // the living snail: K how much of the ground it leaves (body and shadow), SL its own light. Under the line snl only: above it the same snail is still paper
 float K=1.; vec3 SL=vec3(0.); if(hassn>.5){ vec2 q=snm.xy+p*snm.zw; if(q.x>0.&&q.x<1.&&q.y>0.&&q.y<1.){ vec4 z=texture(SNT,q); vec2 Q=snp.xy+p*snp.zw; vec2 n_=sne.zw,g_=vec2(-n_.y,n_.x),d_=Q-sne.xy; float v_=dot(d_,g_); float y=snl<-1e5?999.:dot(d_,n_)+snl-3.*sin(v_*.021)-2.*sin(v_*.057+1.); float w=smoothstep(-12.,9.,y); float body=smoothstep(.0,.05,dot(z.rgb,vec3(1.))); float wo=snl<-1e5?1.:smoothstep(-12.,9.,Q.y-sng_-3.*sin(Q.x*.021)-2.*sin(Q.x*.057+1.)); K=1.-z.a*max(wo,w*body); SL=z.rgb*SNGA*w*(1.+.8*exp(-max(y,0.)*max(y,0.)/260.))+w*body*vec3(1.,.62,.24)*.16*exp(-max(y,0.)/7.); } }
 float far_=smoothstep(.07,.15,length((vec2(s.x,1.-s.y)-flamep.xy-vec2(0.,.05))*A_*vec2(1.3,.75))); if(scr<.5){ float m=max(max(L.r,L.g),L.b)*EX,k0=.62,k1=.48; if(m>k0){ float n=k0+k1*(1.-exp(-(m-k0)/k1)); L*=mix(1.,n/m,far_); } }
 if(pool.w>0.){ vec2 e=(vec2(s.x,1.-s.y)-pool.xy)*A_*vec2(1.,1.55); L*=1.+pool.w*poolc*exp(-pow(length(e)/pool.z,2.4)); } vec3 disp;
 vec2 qa=ana.xy+p*ana.zw; vec2 q=h.b>.004?h.rg/h.b:vec2(.5); q=mix(q,qa,KP); vec2 gx=dFdx(q),gy=dFdy(q); float lim=.02; gx=clamp(gx,-lim,lim); gy=clamp(gy,-lim,lim); if(h.b<.98){ gx=vec2(.0008,0.); gy=vec2(0.,.0011);} 
 if(h.b>.004){ vec4 pc=scr>.5?texture(PGT,s):pageat(q,gx,gy); pc.rgb/=max(pc.a,.01); vec3 pl=toL(pc.rgb); vec3 S=L/.75;
  if(gold>0.){ float gm=smoothstep(.33,.50,pc.r-pc.b)*smoothstep(.50,.66,pc.g/max(pc.r,.01))*smoothstep(.34,.55,pc.g); if(gm>.01){ vec3 P=vec3(q.x*1.4224,q.y-.5,.262); vec2 w=q*vec2(1.4224,1.)*38.; vec2 e=vec2(.4,0.); vec2 n=vec2(fbm(w+e.xy)-fbm(w-e.xy),fbm(w+e.yx)-fbm(w-e.yx)); vec3 N=normalize(vec3(n*1.5,1.)); vec3 V=normalize(eyep-P),l=normalize(candle-P); float sp=pow(max(dot(N,normalize(V+l)),0.),26.); pl+=gm*gold*vec3(1.,.74,.34)*sp*3.2; } }
  vec3 lit=curve(mix(L,S*pl,h.b)*K+SL); vec3 raw=pc.rgb; disp=mix(lit,raw,flat_*h.b*K*K); } else { disp=curve(L*K+SL); if(scr>.5&&flat_>.002){ vec4 o=texture(PGT,s); disp=mix(disp,o.rgb/max(o.a,.01),flat_*K*K); } }
 float vis=smoothstep(.6,3.,max(texture(RGB,flamep.xy).r,texture(RGB,flamep.xy+vec2(0.,.012)).r))*flamep.w; vec2 f=vec2(flamep.x*2.-1.,1.-flamep.y*2.)*vec2(R.x/R.y,1.); float d=length((p-f)*vec2(1.,.82)); vec3 gl=vec3(1.,.56,.20)*(.34*exp(-d*13.)+.085*exp(-d*3.6))*vis*flamep.z; disp=1.-(1.-clamp(disp,0.,1.))*(1.-gl);
 disp=mix(unclip(disp),disp,scr*flat_); disp+=smoothstep(3.,9.,L.r)*vec3(.9,.55,.2); vec2 sp_=(vec2(s.x,1.-s.y)-spot.xy)*vec2(R.x/R.y,1.); float ng=max(night,spot.w*exp(-pow(length(sp_*vec2(1.,1.15))/max(spot.z,.001),1.9))); ng=max(ng,min(1.,spot.w*1.4)*emb*exp(-pow(length((vec2(s.x,1.-s.y)-flamep.xy-vec2(0.,.012))*vec2(R.x/R.y,.62))/.036,2.))); return vec4(disp*ng,1.); }
'''
class Book:
    def __init__(b,S,folders,page,mini=None):
        b.S=S; b.dirs=[d for d in folders if os.path.isdir(d)]; b.page=S.tex(page); b.mini=S.tex(mini) if mini else None; b.cache={}
        r=np.random.default_rng(11); n=420; b.m0=np.stack([r.uniform(-2.2,2.2,n),r.uniform(-1.6,1.7,n),r.uniform(.05,1.7,n)],1); b.mv=r.normal(0,1,(n,3))*np.array([.030,.030,.022]); b.mp=r.uniform(0,6.28,(n,6)); b.ms=r.uniform(.5,1.6,n)**2
        k=700; b.k0=np.zeros((k,3)); u=r.uniform(0,1,k); side=r.integers(0,3,k); X0=PT.HX-PT.BW; b.k0[:,0]=np.where(side==0,X0+r.normal(0,.01,k),X0*u); b.k0[:,1]=np.where(side==0,(u-.5)*1.06,np.where(side==1,-.53,.53)); b.k0[:,2]=.02; o=np.zeros((k,3)); o[:,0]=np.where(side==0,-1.,r.normal(0,.35,k)); o[:,1]=np.where(side==0,r.normal(0,.35,k),np.where(side==1,-1.,1.)); o[:,2]=r.uniform(.05,.9,k); b.kv=o*r.uniform(.25,1.5,k)[:,None]; b.ks=r.uniform(.4,1.5,k)
    def raw(b,f):
        """rgb and page of 3D frame f (whole number). From 1000 on: a frame of the film; where only a part of it was rendered (box), or where the new set takes over (10.9 to 12.4 s), it is laid over the older frame with the same camera (b.old)"""
        if f>=1000:
            z=np.load(f'{b.film}/{f:05d}.npz'); part='box' in z.files; n=f-1000; new=slime.apply(z['rgb'].astype(np.float32),n)
            if not part and n>=298: return new.astype(np.float16),z['page']
            o,pg=b.raw(b.old(n)); k=0. if part else float(np.clip((n-262)/36,0,1)); k=k*k*(3-2*k); x0,x1,y0,y1=z['box'] if part else (0.,.60,.50,1.); h,w=new.shape[:2]; o=o.astype(np.float32); o=o if o.shape[:2]==(h,w) else np.maximum(cv2.resize(o,(w,h),interpolation=cv2.INTER_LINEAR),0); X=np.arange(w)/w; Y=np.arange(h)/h; fe=.035
            m=(np.clip((x1-X)/fe,0,1)[None]*np.clip((Y-y0)/(fe*1.6),0,1)[:,None]).astype(np.float32); m=m*m*(3-2*m)*min(1.,(n-202)/7.); m=(m+(1-m)*k)[...,None]; return (o*(1-m)+new*m).astype(np.float16),(z['page'] if not part else pg)
        for d in b.dirs:
            for g in((f,) if 'rough' not in d else (f,f-1,f+1)):
                p=f'{d}/{g:05d}.npz'
                if os.path.exists(p): z=np.load(p); return z['rgb'],z['page']
        q=[np.load(next(f'{d}/{g:05d}.npz' for d in b.dirs if os.path.exists(f'{d}/{g:05d}.npz'))) for g in(f-1,f+1) if any(os.path.exists(f'{d}/{g:05d}.npz') for d in b.dirs)]          # in the quiet moments every second frame is enough: the mean of its neighbours
        if len(q)==2: return ((q[0]['rgb'].astype(np.float32)+q[1]['rgb'])*.5).astype(np.float16),((q[0]['page'].astype(np.uint32)+q[1]['page'])//2).astype(np.uint16)
        if q: return q[0]['rgb'],q[0]['page']
        raise SystemExit(f'no 3D frame {f} in {b.dirs}')
    def frame(b,f):
        """f may be a broken number: then the mix of its two neighbours"""
        if f in b.cache: return b.cache[f]
        n=int(math.floor(f+1e-6)); w=f-n
        if w<.03: a,g=b.raw(n)
        else: (a,g),(a2,g2)=b.raw(n),b.raw(n+1); a=(a.astype(np.float32)*(1-w)+a2.astype(np.float32)*w).astype(np.float16); g=np.round(g.astype(np.float32)*(1-w)+g2.astype(np.float32)*w).astype(np.uint16)
        z=dict(rgb=a,page=g)
        c=b.S._gl; a=z['rgb']; g=z['page']; h,w=a.shape[:2]; t1=c.texture((w,h),3,a.tobytes(),dtype='f2',alignment=2); t2=c.texture((g.shape[1],g.shape[0]),3,g.tobytes(),dtype='nu2',alignment=2)
        for t in(t1,t2): t.repeat_x=t.repeat_y=False
        for k in list(b.cache): 
            for t in b.cache.pop(k): t.release()
        b.cache[f]=(t1,t2); return b.cache[f]
    def load(b,p):
        z=np.load(p); a=z['rgb']; g=z['page']; h,w=a.shape[:2]; c=b.S._gl; T=(c.texture((w,h),3,a.tobytes(),dtype='f2',alignment=2),c.texture((w,h),3,g.tobytes(),dtype='nu2',alignment=2))
        for t in T: t.repeat_x=t.repeat_y=False
        return T
    def smoke(b,t,P,t0,k,life=.9,em=1.6):
        """a thread of smoke from the wick, and the ember"""
        fp=PT.flame_pos(P); q=PT.project(P,(fp[0],fp[1],fp[2]-.02)); u=q[2]; px=2666.7/u; d=t-t0
        if d<=0 or k<=0: return
        S=b.S; n=260; h=np.linspace(0,1,n)**1.15; rise=min(.95,d*.62); H=h*rise; a=d-H/.62; am=.012+.10*H; x=am*(np.sin(H*9-d*3.1)+.6*np.sin(H*17-d*4.7+1))*np.clip(H/.12,0,1); w=.011+.12*H**1.3; xs=q[0]+x*px; ys=q[1]-H*px
        den=.30*np.exp(-H*2.1)*(.62+.38*np.sin(H*21-d*5.3)*np.sin(H*8.3+d*1.9+1.))*np.clip((rise-H)/.12,0,1)*np.exp(-np.maximum(0,d-life)*1.1*(1-.5*h))
        for s_,o in((-1,.7),(1,.7),(0,1.)): S.points(np.stack([xs+s_*w*px*.35*np.sin(H*13+d*2),ys],1),w*px*2.0,np.stack([.40+.75*np.exp(-H*26)*math.exp(-d*.7),.385+.16*np.exp(-H*26)*math.exp(-d*.7),np.full(n,.385),den*o*k*.095*np.minimum(1.,.011/w+.35)],1),blend='add')
        e=math.exp(-d*em)*k*(1+.18*math.sin(d*9.)*math.sin(d*4.1)); S.points([(q[0],q[1]+2)],[16],(2.2,.55,.10,e),blend='add'); S.points([(q[0],q[1]+2)],[90],(1.,.30,.06,.20*e),blend='add')
    def breath(b,t,P,m,t0):
        """what the snail blows: a few pale wisps from its mouth to the flame"""
        d=t-t0; k=math.exp(-max(0,d-.16)*9.)*min(1,d*25)
        if k<.02: return
        r=np.random.default_rng(3); F=np.array(PT.flame_pos(P)); M=np.array(m); u=np.clip(d/.17,0,1.15)*r.uniform(.15,1.,90)**.6; Q=M+(F-M)*u[:,None]+r.normal(0,1,(90,3))*(.012+.05*u)[:,None]; q=[PT.project(P,tuple(v)) for v in Q]; px=2666.7/np.array([v[2] for v in q]); S=b.S
        S.points(np.array([(v[0],v[1]) for v in q]),(.05+.10*u)*px,np.stack([np.full(90,.62),np.full(90,.50),np.full(90,.36),.05*k*(1.1-.6*u)],1),blend='add')
    def draw(b,t,P,f=None,page=None,mini=True,ex=1.,flat=0.,ana=0.,night=1.,gold=.8,dust=1.,thud=None,glow=1.,win=None,scr=0.,grp=0.,side=0.,spot=(0.,0.,.1,0.),pool=(0.,0.,.1,0.),poolc=(1.,.72,.42),sway=(0.,0.),nod=(0.,0.,.1,0.),emb=1.,red=0.,wk=1.,wood=None,sn=None,sng=1.):
        """t: smooth time. P: the pose from path.py. page: a texture that replaces the painted page."""
        S=b.S; rgb,pg=f if isinstance(f,tuple) else b.frame(int(round(t*24)) if f is None else f); fp=PT.flame_pos(P); q=PT.project(P,(fp[0],fp[1],fp[2]-.01)); fx,fy=(q[0]/1920+.5,q[1]/1080+.5) if q else (-9,-9); ins=1. if q and -.1<fx<1.1 and -.15<fy<1.1 else 0.
        sc=P['dist']/(P['lens']/36*1920)*540; T=P['target']; an=(T[0]/PT.PW,T[1]+.5,sc/PT.PW,sc); m0=(PT.FC[0]-PT.FW/2)/PT.PW; m1=.5-PT.FC[1]-1080/2320/2; c=PT.eye(P)[0]; pt=page if page is not None else b.page
        S.shader(SRC,dict(RGB=rgb,PG=pg,PGT=pt,MIN=b.mini if b.mini else pt,minr=(m0,m1,1-m0,m1+1080/2320),hasmin=1. if (mini and b.mini) else 0.,EX=ex,flat_=flat,ana=an,KP=ana,flamep=(fx,fy,P['flame']*glow*min(1.5,(4.6/P['dist'])),ins),night=night,win=win or (.5,.5,1.),scr=scr,grp=grp if page is not None else 0.,candle=fp,eyep=c,gold=gold,spot=tuple(float(v) for v in spot),pool=tuple(float(v) for v in pool),poolc=tuple(float(v) for v in poolc),sway=tuple(float(v) for v in sway),nod=tuple(float(v) for v in nod),emb=float(emb),red_=float(red),wk=float(wk),WD=wood[0] if wood else pt,wbox=wood[1] if wood else (0.,0.,1.,1.),haswd=1. if wood else 0.,SNT=sn[0] if sn else pt,snm=sn[1] if sn else (0.,0.,0.,0.),snp=sn[2] if sn else (0.,0.,0.,0.),snl=float(sn[3][4]) if sn and sn[3] else -1e6,sne=tuple(float(v) for v in sn[3][:4]) if sn and sn[3] else (0.,0.,0.,1.),sng_=float(sn[4]) if sn else 0.,hassn=1. if sn else 0.,SNGA=float(sng)))
        if dust>0: b.dust(t,P,fp,dust*ex*night,thud)
        S.post.update(paper=0.,bloom=.45,vig=.25,grain=.020,sharpen=.10,thresh=1.02,vcol=(.30,.24,.20))
    def dust(b,t,P,fp,k,thud):
        p=b.m0+b.mv*t+.05*np.sin(b.mp[:,:3]+t*(.35+.25*np.sin(b.mp[:,3:]))); s=b.ms.copy(); kk=np.full(len(p),1.)
        if thud is not None and 0<t-thud<3.2:
            d=t-thud; q=b.k0+b.kv*(.42*(1-math.exp(-d*3.2)))+np.stack([.03*np.sin(d*2+b.ks*20),.03*np.cos(d*1.7+b.ks*31),.05*d*b.ks-.03*d*d],1); q[:,2]=np.maximum(q[:,2],.01); p=np.vstack([p,q]); s=np.r_[s,b.ks*1.5]; kk=np.r_[kk,np.full(len(q),1.6*min(1,d*8)*math.exp(-d*1.25))]
        c,r,u,bb=PT.eye(P); q=p-np.array(c); z=-(q@np.array(bb)); f=P['lens']/36*1920; z=np.maximum(z,1e-3); x=f*(q@np.array(r))/z; y=-f*(q@np.array(u))/z; dl=np.linalg.norm(p-np.array(fp),axis=1); L=np.array(fp)-p; V=np.array(c)-p; ct=-(L*V).sum(1)/(np.linalg.norm(L,axis=1)*np.linalg.norm(V,axis=1)+1e-6); ph=.35+1.6*np.clip(ct,0,1)**4     # dust scatters light forward
        foc=P['dist']; co=np.abs(1/z-1/foc)*foc; sz=(1.6+5.*co*1.4)*s**.5*1.35; a=k*kk*ph*np.minimum(1.,.55/(dl**2+.10))*.62*np.minimum(1.,(1.9/sz)**1.6)*(.65+.35*np.sin(t*1.3+np.arange(len(p))*2.4)); ok=(z>.35)&(np.abs(x)<1000)&(np.abs(y)<580)&(a>.006); n=ok.sum()
        if n: b.S.points(np.stack([x,y],1)[ok],sz[ok]*2.2,np.concatenate([np.tile([1.,.70,.38],(n,1)),a[ok][:,None]],1),blend='add')
