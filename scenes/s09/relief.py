"""what pushes through the page, drawn like a print (version 3, repair 1). The height map is that of kit/tear.py bulge(); only the last pass is different: no airbrushed black.
Shade is ink hatching that rides over the form, the outline is a firm dark line, the paper stays pale where the thing is and gets quieter round it (bg), the printed lines are hardly stretched. ink: a kept group with the drawing of the thing (engraved(), hand_ink()).
  relief(S, shape, ink, amount, height, crack, ...)"""
import numpy as np, math, moderngl, skia
from kit import *
from kit import tear as TR
RE='''#version 430
'''+TR.LIB+'''
in vec2 v; out vec4 o; uniform sampler2D under,ht,ink; uniform float strch,ctr,amt,hgt,crk,seed,pxs,few,hat,pale; uniform vec2 LD,O; uniform vec3 papr,bg,inkc,amb;
vec2 GR(vec2 px,int k,float e){ vec4 a=texture(ht,v+vec2(e*px.x,0.)),b=texture(ht,v-vec2(e*px.x,0.)),c=texture(ht,v-vec2(0.,e*px.y)),d=texture(ht,v+vec2(0.,e*px.y)); return (k==0?vec2(a.x-b.x,c.x-d.x):k==1?vec2(a.y-b.y,c.y-d.y):vec2(a.z-b.z,c.z-d.z))/(2.*e); }
float hatch(float c,float w,float fw){ return smoothstep(w+fw,w-fw,abs(fract(c)-.5)*2.); }
void main(){ vec2 px=vec2(1./1920.,1./1080.); vec4 H=texture(ht,v); vec2 q=vec2(v.x*1920.,(1.-v.y)*1080.)-O;
 if(H.x<.003){ vec4 c=textureLod(under,v,0.); vec3 k=c.rgb; float L=dot(k,vec3(.3,.59,.11)); o=vec4(mix(vec3(L),k,.86)*bg,c.a); return; }
 float K=hgt*amt; vec2 g=GR(px,0,1.6)*K,g0=GR(px,1,3.)*K; vec2 sh=g0*K*strch; sh*=min(1.,170.*strch/max(length(sh),1e-3)); vec4 c=textureLod(under,v+vec2(sh.x,-sh.y)*px,0.); float al=c.a; vec3 k=c.rgb/max(al,1e-3);
 vec3 key=normalize(vec3(LD,.86)); vec3 N=normalize(vec3(-g*1.05,1.)),N0=normalize(vec3(-g0*1.05,1.)); float l=max(dot(N,key),0.)/key.z,l0=max(dot(N0,key),0.)/key.z; float in_=smoothstep(.36,.62,H.z); float near_=smoothstep(.003,.05,H.x);
 float L=dot(k,vec3(.3,.59,.11)); vec3 out_=mix(vec3(L),k,.86)*bg; vec3 pk=mix(k,papr*(.62+.55*smoothstep(.02,.42,L)),pale); vec3 x=mix(out_,pk,in_);
 float cs=0.; for(int i=1;i<=9;i++){ float f=float(i)*7.; float hh=texture(ht,v+vec2(LD.x,-LD.y)*px*f).y; cs=max(cs,(hh-H.y)*K-f*.60); } cs=smoothstep(0.,12.,cs);
 float lm=mix(l,l0,.35); float sd=clamp(1.02-lm,0.,1.);
 x*=mix(vec3(1.),vec3(.70,.60,.66),smoothstep(.12,.85,sd)*mix(.75,.85,in_)); x*=1.-.40*cs*(1.-.5*in_); x*=1.+.22*clamp(lm-1.,0.,1.);
 // the shade is hatched: one set of lines over the form, a second one across it where it is deepest
 float t1=smoothstep(.16,.86,max(sd,cs*.62)),t2=smoothstep(.50,.98,max(sd,cs*.74)); float n1=vnoise(q*.02),n2=vnoise(q*.12);
 float h1=hatch(dot(q,vec2(.52,.85))*.150+H.y*K*.050+.6*n1,mix(-.20,.60,t1)*(.82+.36*n2),.150*pxs*1.7+.03), h2=hatch(dot(q,vec2(.90,-.43))*.150-H.y*K*.03+.5*n1,mix(-.24,.46,t2)*(.82+.36*n2),.150*pxs*1.7+.03);
 x=mix(x,inkc,max(h1,h2*.9)*hat*.88);
 // a firm outline, heavier on the side turned from the light
 vec2 gz=GR(px,2,1.2); float m=length(gz); float dp=(H.z-.46)/max(m,.004); float sidee=dot(gz/max(m,1e-4),vec2(LD.x,LD.y)); float w=(3.4*smoothstep(-.55,.7,sidee))*(.75+.5*vnoise(q*.05)); x=mix(x,inkc,smoothstep(.2,1.2,w)*smoothstep(w+.8,w-.8,abs(dp))*smoothstep(.006,.02,m)*ctr);
 x=mix(x,inkc,texture(ink,v).a);
 // where it pushes hardest the skin breaks: a few, small
 if(crk>.001){ vec3 V=mix(vec3(.36,.16,1.05),vec3(.86,.18,.92),smoothstep(.42,.72,vnoise(q*.006+seed))); vec2 s=q+14.*vec2(vnoise(q*.045+seed)-.5,vnoise(q*.045+40.)-.5)+5.*vec2(vnoise(q*.16+seed)-.5,vnoise(q*.16+40.)-.5); float r=abs(vnoise(s*.0125+seed*3.)-.5+.55*sin(dot(s,vec2(.83,.56))*.0125+seed*2.))+.05*abs(vnoise(s*.05+seed)-.5); float gr=.0195; float ten=smoothstep(.45,.95,H.z)*smoothstep(few,few+.30,vnoise(s*.0065+seed*7.+3.)+.12*crk); float wd=crk*.060*ten*(.55+.9*vnoise(s*.03+2.)); float d=(r-wd)/gr,hw=wd/gr; float aa=pxs*.7; if(hw>.35){ float lw=min(hw*.75,4.)*(.6+.7*vnoise(q*.10)); float lip=smoothstep(lw+aa,lw-aa,d); x=mix(x,vec3(.94,.86,.73)*amb,lip*.95); x=mix(x,inkc,smoothstep(1.1,.3,abs(d-lw))*.7); float op=smoothstep(aa,-aa,d); float st=abs(fract(dot(q,vec2(.80,-.60))*.16+.8*vnoise(q*.04))-.5)*2.; vec3 fl=mix(V*1.1,vec3(1.02,.985,1.09),smoothstep(.45,1.,-d/9.)); fl=mix(fl,fl*vec3(.34,.26,.56),smoothstep(.42,.22,st)*.85*smoothstep(1.2,2.4,-d)); x=mix(x,fl,op); x=mix(x,vec3(.08,.03,.12),smoothstep(1.2+aa,.4,abs(d))*.9); } }
 o=vec4(x*al,al); }'''
def relief(S,shape,ink,amount=1.,height=1.,crack=0.,wrinkle=.6,detail=1.2,light=(-.62,-.78),pal=(.80,.62,.43),pale=.62,bg=(1.,1.,1.),inkc=(.10,.045,.04),few=.50,hat=1.,ctr=1.,strch=.13,amb=(1.,.96,.90),seed=0.):
    P=TR._P(S); shape['tex'].build_mipmaps(); cur=S._cur; gl=S._gl; gl.disable(moderngl.BLEND); k0=math.log2(S.ss)
    for i,(w,hh,lod) in enumerate(((960,540,1.),(480,270,2.),(240,135,3.),(120,68,4.))):
        a,b=TR._rt(S,f'bA{i}',w,hh),TR._rt(S,f'bB{i}',w,hh); sp=(.95,1.25,1.7,2.5)[i]; p,va=TR._prog(S,'gb',TR.GB)
        a.use(); shape['tex'].use(0); p['tex']=0; p['dir']=(sp/w,0.); p['lod']=float(max(0,lod+k0-.5)); p['src']=1.; va.render(moderngl.TRIANGLE_STRIP); b.use(); a.color_attachments[0].use(0); p['dir']=(0.,sp/hh); p['lod']=0.; p['src']=0.; va.render(moderngl.TRIANGLE_STRIP)
    c0=S.project(0,0,0); O=(c0[0]+S.w/2,c0[1]+S.h/2); H=TR._rt(S,'bH',S.w,S.h); H.use(); p,va=TR._prog(S,'ht',TR.HT); TR._set(S,p,dict({f'b{i}':P[f'bB{i}'].color_attachments[0] for i in range(4)},seed=float(seed),wr=float(wrinkle),det=float(detail),O=O)); va.render(moderngl.TRIANGLE_STRIP); gl.enable(moderngl.BLEND)
    S._cur=cur; un=TR.grab(S); ld=np.array(light,float); ld/=np.hypot(*ld)
    TR._pass(S,'relief09',RE,dict(under=un,ht=H.color_attachments[0],ink=ink['tex'],amt=float(amount),hgt=92.*height,crk=float(crack),seed=float(seed),pxs=1/S.ss,few=float(few),hat=float(hat),ctr=float(ctr),strch=float(strch),pale=float(pale),LD=tuple(map(float,ld)),O=O,papr=tuple(pal),bg=tuple(bg),inkc=tuple(inkc),amb=tuple(amb)))
def engraved(S,path):
    """the painted devil as a line drawing: only what is darker than its surroundings stays, as ink. The horns, which are black in the painting, become paper with their streaks"""
    import cv2
    a=cv2.imread(path,-1).astype(np.float32)/255; A=a[...,3]; L=a[...,0]*.11+a[...,1]*.59+a[...,2]*.30; bl=lambda v,s:cv2.GaussianBlur(v,(0,0),s); m=bl(L*A,9)/np.maximum(bl(A,9),1e-3); sg=np.sqrt(np.maximum(bl(((L-m)**2)*A,14)/np.maximum(bl(A,14),1e-3),1e-5)); z=(m-L)/np.maximum(sg,.030); ln=np.clip((z-.45)/.75,0,1)
    H,W=L.shape; yy,xx=np.mgrid[0:H,0:W]; face=np.clip((yy-395)/40.,0,1)*np.clip((160-np.abs(xx-215))/25.,0,1); ln=np.maximum(ln,face*np.clip((.21-L)/.05,0,1)); ln*=np.clip((cv2.erode(A,np.ones((9,9)))-.5)*2,0,1); In=cv2.erode(A,np.ones((5,5))); ln=np.maximum(ln,np.clip((In-cv2.erode(In,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(7,7))))*1.6,0,1)); big=cv2.resize(ln,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC); big=np.clip((bl(big,1.)-.36)/.28,0,1); nc,lb,st,_=cv2.connectedComponentsWithStats((big>.4).astype(np.uint8)); big*=cv2.dilate((np.r_[0,(st[1:,4]>=70).astype(np.uint8)][lb]).astype(np.uint8),np.ones((3,3)))          # no specks
    c=skia.Surface(W*2,H*2); k=c.getCanvas(); k.scale(2,2); B=skia.Paint(Color=skia.ColorWHITE,AntiAlias=True); N=skia.Paint(Color=skia.ColorBLACK,AntiAlias=True); hole=np.ones((H*2,W*2),np.float32)
    def lay(fn):
        k.clear(0); fn(); return c.toarray(colorType=skia.kRGBA_8888_ColorType).astype(np.float32)[...,(0,3)]/255.
    def eyes():
        for ex,ey in((157,475),(282,468)): k.drawOval(skia.Rect.MakeXYWH(ex-31,ey-25,62,50),B); k.drawCircle(ex,ey,18.5,N); k.drawCircle(ex+1,ey+1,8.5,B)
    def maw():
        q=skia.Path(); q.moveTo(112,578); q.quadTo(215,632,318,574); q.quadTo(300,630,215,634); q.quadTo(136,632,112,578); k.drawPath(q,B)
        for x_,y0,y1 in((146,592,616),(180,604,632),(214,606,630),(248,604,632),(286,590,614)): q=skia.Path(); q.moveTo(x_-9,y0-8); q.lineTo(x_+9,y0-8); q.lineTo(x_,y1); q.close(); k.drawPath(q,N)
    for fn in(eyes,maw): v=lay(fn); big=big*(1-v[...,1])+v[...,0]*v[...,1]
    o=np.zeros((H*2,W*2,4),np.uint8); o[...,3]=(big*255).astype(np.uint8); return S.tex(np.ascontiguousarray(o),key='s09engr')
def hand_ink(S,x,y,h,n=5,spread=1.,claw=1.,rot=0.,wrist=1.,flip=False,**fx):
    """the drawing of kit/tear.py hand(): its outline, the creases of the joints, the nails, the sinews. Same numbers as hand()"""
    k=h/1000.; q=lambda v,m:round(v*m)/m; spread,claw=q(spread,12),q(claw,4)
    def fn(c):
        c.scale(k,k); P=[]; J=[]; N=[]
        def cap(a,b,r0,r1):
            a,b=np.array(a,float),np.array(b,float); d=b-a; d/=max(np.hypot(*d),1e-3); e=np.array([-d[1],d[0]]); p=skia.Path(); p.moveTo(*(a+e*r0)); p.lineTo(*(b+e*r1)); p.lineTo(*(b-e*r1)); p.lineTo(*(a-e*r0)); p.close(); P.append(p)
            for z,r in((a,r0),(b,r1)): p=skia.Path(); p.addCircle(*map(float,z),r); P.append(p)
        ink=lambda w,a=1.: skia.Paint(Color4f=skia.Color4f(0,0,0,a),Style=skia.Paint.kStroke_Style,StrokeWidth=w/k,StrokeCap=skia.Paint.kRound_Cap,AntiAlias=True)
        def line(pts,w,a=1.):
            p=skia.Path(); p.moveTo(*map(float,pts[0])); p.quadTo(*map(float,pts[1]),*map(float,pts[2])); c.drawPath(p,ink(w,a))
        cap((0,120),(0,120+560*wrist),118,150); cap((-60,60),(70,60),150,140); cap((-70,-30),(90,-40),120,105)
        for i in range(n):
            th=n>=5 and i==0; u=(i-(n-1)/2)/max((n-1)/2,1); a=math.radians((-72 if th else 12+u*34)*(.35+.65*spread)-8); L=(300 if th else 430*(1-.16*u*u-.05*u)); b=np.array([-120.,40.]) if th else np.array([u*150+14,-90+30*u*u]); d=np.array([math.sin(a),-math.cos(a)]); r=50 if th else 44; j=(.0,.42,.74,1.); bend=math.radians(10 if u<0 else -8); q0=b; d0=d
            if not th: line((q0-d*20,q0-d*110+np.array([u*20,0]),(u*70,150)),1.6,.8)                   # sinews over the back of the hand
            for m in range(3):
                q1=q0+d*L*(j[m+1]-j[m]); cap(q0,q1,r*(1-.10*m),r*(.90-.10*m)); e=np.array([-d[1],d[0]]); rr=r*(1-.10*m)
                for s_,ww in((-14,2.2),(2,2.6),(18,1.8)): line((q0+e*rr*.72+d*s_,q0+d*(s_+16),q0-e*rr*.72+d*s_),ww)
                line((q0+e*rr*.35+d*46,(q0+q1)/2+e*rr*.30,q1+e*rr*.28-d*30),1.3,.8); co,si=math.cos(bend),math.sin(bend); d=np.array([d[0]*co-d[1]*si,d[0]*si+d[1]*co]); q0=q1
            if claw>0: e=np.array([-d[1],d[0]]); p=skia.Path(); p.moveTo(*(q0+e*r*.66)); p.quadTo(*(q0+d*r*1.6+e*r*.7),*(q0+d*(r*1.2+150*claw)-e*r*.2)); p.quadTo(*(q0+d*r-e*r*.7),*(q0-e*r*.66)); p.close(); P.append(p); N.append(p)
        for p in N: c.drawPath(p,skia.Paint(Color4f=skia.Color4f(0,0,0,.62),AntiAlias=True))
        U=P[0]
        for p in P[1:]: U=skia.Op(U,p,skia.kUnion_PathOp)
        for y_ in(215,240,268): line(((-104,y_),(0,y_+34),(106,y_-4)),2.)
        g=np.random.default_rng(3); Uh=skia.Path(U)                                                    # a pelt of short strokes, as on the head: thick at the sides, thin in the middle; it stops at the wrist creases
        c.save(); c.clipPath(Uh,True)
        for i in range(int(330*wrist)):
            y_=300+g.random()*560*wrist; u=1-abs(g.random()-g.random())*1.1; u=u*(1 if g.random()<.5 else -1); r_=118+32*(y_-120)/(560*wrist); L_=34+44*g.random(); x_=u*r_; dx=u*16+7*(g.random()-.5); line(((x_,y_),(x_+dx*.2,y_+L_*.55),(x_+dx,y_+L_)),1.0+1.9*abs(u)*g.random()+.3)
        for i in range(90):
            an=g.random()*2*math.pi; r_=(.62+.40*g.random())*148; x_,y_=r_*math.cos(an),60+r_*.95*math.sin(an)
            if y_<-20: continue
            line(((x_,y_),(x_*1.02,y_+14),(x_*1.05,y_+24+22*g.random())),1.+1.3*g.random())
        c.restore()
        fx_=ink(3.2); fx_.setPathEffect(skia.DiscretePathEffect.Make(26,5)); c.drawPath(U,fx_)
    S.draw2d(fn,key=('s09handink',n,spread,claw,round(wrist,1),round(h)),w=int(h*1.7),h=int(h*1.9),x=x,y=y,rot=rot,flip=flip,**fx)
