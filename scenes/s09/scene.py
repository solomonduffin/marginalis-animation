"""s09 THE RITUAL, version 5. Film time: 0-8.125 the wheels of heaven, the point is planted, the great circle; 8.125-9.875 his face, greed (act3.greed); 9.875-12.1 the circle closes, he leans on the point; 12.1-15.625 the point, the hole, the thread of light;
15.625-19.0 close: the gold cracks and falls out of his eyes, terror; 19.0-22.625 something is behind the page; 22.625-24.125 the sky; 24.125-25.0 burst(): the held breath. Clock 25.125 to 29.5 in act3.py is not shown any more.
shot1 and shot2 run on older clocks: v4(), old1(), oldc(), old2() at the end of this file."""
from kit import *
from kit.page import *
import numpy as np, math, sys, os, skia
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import world as Wd, macro, tear as Te, loose, king as Kg, acts, actor as Ac, star as St, act3
import importlib.util as _iu; _sp=_iu.spec_from_file_location('s08_nose',os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'s08','nose.py')); _m=_iu.module_from_spec(_sp); _sp.loader.exec_module(_m); soft_nose=_m.soft_nose          # the softer nose of the possessed king (scenes/s08/NOTES.md); loaded by its path, s08 has files with the same names as this folder
DUR=act3.DUR
TM=12.6                                                         # cut to the macro
TT=16.95                                                        # the clock of the old tearing (tear.py, star.py): burst() runs on it
WIDE=.452
RN=np.random.default_rng(9)
# wheel speed: slow, faster and faster while the circle is drawn, dead stop at 12
_t=np.arange(0,DUR,1/8); _v=np.interp(_t,[0,4.8,5.6,9.5,11.3,11.99,12.],[1,1,1.5,4.2,3.0,2.0,0]); _w=np.concatenate([[0],np.cumsum(_v)/8])
def wheel(t): w=float(np.interp(t,np.arange(len(_w))/8.,_w)); return w+(.35 if 12<=t<12.125 else -.12 if 12.125<=t<12.25 else 0)
CLK=[11.0,11.75,11.25,11.12,11.62,11.38]; TURN=[250,-190,140,-230,170,-150]
def pang(t,p=None):
    p=step(t) if p is None else p; o=[]
    for i in range(6): u=clamp((p-1.)/(CLK[i]-1.)); e=TURN[i]*(1-(.35*u+.65*u*u*(3-2*u))); o.append(e+(3.*(1 if TURN[i]<0 else -1) if CLK[i]<=p<CLK[i]+.125 else 0))
    return o
def setup(S):
    Wd.load(S); Wd.rodtex(S); Wd.glowtex(S); macro.prep(ROOT); S.hub=S.tex('assets/cut/s09/hub.jpg'); S.vel=S.tex('assets/cut/page/vellum.png'); S.nee=S.tex('assets/cut/s09/needle.png'); S.needs=S.tex('assets/cut/s09/needle_sh.png'); S.table=S.tex('research/raw/book/table_wood_worn.jpg'); S.tear=Te.Tear(S); S.sq=S.tex(np.full((8,8,4),255,np.uint8),key='sq'); act3.setup(S); soft_nose(S,S.fool,always=True)          # after every puppet is made: the close shots draw 'all parts but the eyes'
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# ------------------------------------------------ the pen
A0=-90.
SM=(118.,35.); SM0,SM1=6.25,5.2                                     # the gold ring that springs from the planted point: half axes; SM0: the leg begins to grow; SM1: the flash
def pen(t):
    """(radius, angle in degrees) of the drawing point round the compass point"""
    if t<SM0: return None
    r=keys(t,[(6.25,228.),(6.45,235.),(7.05,Wd.RB*1.012,ease_io),(7.2,Wd.RB)]); a=keys(t,[(6.25,-27.),(6.45,A0)]); return r,a
def penxy(t):
    """the drawing point on the picture. First the free leg swings round the hinge, from the lower right over the right up to the top, as long as it is; then it grows out of the picture"""
    q=pen(t)
    if q is None: return None
    C=Wd.CP
    if t<7.05:
        s=Wd.CS*1.08; b=Wd.HA+math.radians(-21.); L=math.hypot(855,2523)*s*Wd.HN; hx,hy=C[0]+L*math.cos(b),C[1]+L*math.sin(b); d0=math.hypot(2502,862)*s*.965; f0=math.degrees(b)+180-42; X,Y=C[0]-hx,C[1]-Wd.RB*1.012-hy; f1,d1=math.degrees(math.atan2(Y,X)),math.hypot(X,Y); f=math.radians(keys(t,[(SM0,f0),(6.45,f1,ease_io)])); d=keys(t,[(6.47,d0),(7.05,d1,ease_in)]); return hx+d*math.cos(f),hy+d*math.sin(f)
    a=math.radians(q[1]+sweep(t)); return C[0]+q[0]*math.cos(a),C[1]+q[0]*math.sin(a)
def small_ring(S,t):
    """it springs out of the point when that is planted (two poses), and stays on the floor, thin and gold"""
    if t<5.: return
    k=keys(step(t),[(5.,.34),(5.125,.76),(5.25,1.)]); C=Wd.CP
    S.draw2d(lambda c:(c.drawOval(skia.Rect.MakeXYWH(-SM[0],-SM[1],2*SM[0],2*SM[1]),skia.Paint(Color4f=skia.Color4f(.30,.12,.02,.75),Style=skia.Paint.kStroke_Style,StrokeWidth=5.5,AntiAlias=True)),c.drawOval(skia.Rect.MakeXYWH(-SM[0],-SM[1],2*SM[0],2*SM[1]),skia.Paint(Color4f=skia.Color4f(1.,.78,.30,1.),Style=skia.Paint.kStroke_Style,StrokeWidth=3.,AntiAlias=True))),key='smallring',w=300,h=110,x=C[0],y=C[1],sx=k,sy=k,emit=1.1*(1-.75*smooth(prog(t,6.0,7.2)))+1.6*math.exp(-abs(t-SM1)*9),opacity=1.)
def sweep(t): u=prog(t,7.35,12.0); return 360*(.42*u+.58*u*u*(3-2*u))
def view(t):
    z=keys(t,[(0,1.),(2.6,1.0),(4.7,1.50),(6.15,1.56),(8.3,.80,ease_io),(10.5,WIDE,ease_out),(12.12,WIDE),(12.62,1.62,smoother),(13.35,1.69)]); y=keys(t,[(0,0),(2.6,0),(4.7,-52),(6.15,-58),(8.3,20),(9.5,80),(12.12,80),(12.62,-50,smoother),(13.35,-46)]); return 0.,y,z
def glow_at(S,x,y,r,col,a=1.,z=0): S.points([[x,y]],r*2,(*[c*a for c in col],a),z=z,blend='add')
def star(S,t,P,k):
    """the drawing point burns as a cut gold star with engraved rays, not as a soft ball"""
    def fn(c):
        q=skia.Path()
        for i in range(32): r=(30. if i%4==0 else 20. if i%4==2 else 7.5); a=math.pi*i/16; (q.moveTo if i==0 else q.lineTo)(r*math.sin(a),-r*math.cos(a))
        q.close(); c.drawPath(q,skia.Paint(Color4f=skia.Color4f(1.,.80,.34,1.),AntiAlias=True)); c.drawPath(q,skia.Paint(Color4f=skia.Color4f(.34,.15,.03,1.),Style=skia.Paint.kStroke_Style,StrokeWidth=1.6,AntiAlias=True)); c.drawCircle(0,0,6.,skia.Paint(Color4f=skia.Color4f(1.,.97,.82,1.),AntiAlias=True))
        for i in range(16): a=math.pi*i/8; r=24. if i%2==0 else 15.; c.drawLine(7*math.sin(a),-7*math.cos(a),r*math.sin(a),-r*math.cos(a),skia.Paint(Color4f=skia.Color4f(.45,.20,.04,.9),StrokeWidth=1.,AntiAlias=True))
    p=step(t); S.draw2d(fn,key='tipstar',w=70,h=70,res=3,x=P[0],y=P[1],rot=(int(p*8)*11)%45,emit=.55,shadow=.3,sx=k,sy=k)
def sparks(S,t,t0,t1,rate,pos,grav=130,col=(1.6,1.0,.35),size=5.,life=1.1,seed=1,spread=60):
    """gold dust that falls from a moving point"""
    i=np.arange(int(max(0,(t-life-t0)*rate)),int(max(0,(min(t,t1)-t0)*rate)))
    if not len(i): return
    b=t0+i/rate; a=t-b; g=np.random.default_rng(seed).random((int((t1-t0)*rate)+2,4))[i]; P=np.array([pos(v) for v in b]); L=life*(.35+.65*g[:,2]); k=np.clip(1-a/L,0,1); P=P+np.stack([(g[:,0]-.5)*spread*a*2,(g[:,1]-.6)*spread*a*2+grav*a*a],1); m=k>0; S.points(P[m],size*(.4+g[m,3]),np.concatenate([np.array(col)[None]*k[m,None]*1.,k[m,None]],1),blend='add')
# ------------------------------------------------ shot 1: from the wheels to the whole page
def aligned(S,t,q,p):
    """the wheels click: each planet flashes as it falls into the line; when the circle closes a thread of gold runs through them all"""
    if not 11.<=t<12.6: return
    pa=pang(t,p)
    for n,rr,r,i in Wd.PLAN:
        k=clamp(1-(t-CLK[i])/.5) if t>=CLK[i] else 0; k=max(k,clamp(1-(t-12.)/.6) if t>=12 else 0)
        if k>0: a=math.radians(pa[i]); s=1 if rr>0 else -1; glow_at(S,q[0]+rr*math.cos(a),q[1]+s*0+rr*math.sin(a),r*2.1,(1.5,.95,.35),.75*k)
    if t>=12:
        k=clamp(1-(t-12.)/.6); S.draw2d(lambda c:c.drawRect(skia.Rect.MakeXYWH(-960,-4,1920,8),skia.Paint(Color4f=skia.Color4f(1.,.86,.45,1.))),key='s09axis',w=1920,h=16,x=q[0],y=q[1],emit=1.4,opacity=k)
def world_pic(S,t,dim=1.,silent=0.,fool=True,p=None):
    p=step(t) if p is None else p; w=wheel(p); q=(0.,keys(t,[(0,0.),(1.5,0.),(4.5,-190.)],smoother)); ang=dict(stars=w*1.0,hours=8-w*1.9,sun=w*3.6,band=-w*2.6,dragon=205+w*5.,black=w*.8,face=2.*math.sin(p*1.1) if t<12 else 0.)
    ecl=.42*smooth(prog(t,3.0,4.6)); Wd.sky(S,t,q,ang,dim=dim,ecl=ecl); Wd.planets(S,t,q,pang(t,p),dim); aligned(S,t,q,p); dy=ramp(t,1.7,4.5,860,0,smoother); Wd.city(S,t,dy*.62,dim); Wd.tower(S,t,dy,dim,'back',0.)
    return q,dy
def night(S,t,q,a=1.):
    """evening the light: dark outside, warm behind the Fool"""
    S.shader('uniform vec2 q; uniform float zm,a; uniform vec2 c; vec4 image(vec2 p){ vec2 w=vec2(p.x*540.,-p.y*540.)/zm+c; float r=length((w-q)*vec2(.80,1.)); float k=smoothstep(260.,1000.,r); float b=smoothstep(180.,560.,w.y); return vec4(.045,.022,.05,clamp(k*.56+b*.22,0.,.70)*a); }',dict(q=q,zm=S.cam[3],c=(S.cam[0],S.cam[1]),a=a))
def lift_(t): return keys(step(t),[(0,34),(3.9,34),(4.35,86),(4.85,92),(5.0,0,ease_in)])
def fool_here(S,t,dy=0,dim=(1.,.95,.88),wind=1.,tn=None):
    tn=t if tn is None else tn; p=old1(step(tn)); lf=lift_(t); pn=pen(t); lean=-21+keys(p,[(0,-2),(4.0,-2),(4.85,-8),(5.0,0,ease_in)]); C=(Wd.CP[0],Wd.CP[1]+dy+keys(p,[(12.75,0.),(12.875,5.),(13.,5.),(13.125,11.)]))          # he leans, and it goes in
    a=0. if pn is None else math.radians(pn[1]+sweep(t)); W=penxy(t); behind=t>6.3 and W is not None and math.cos(a)<-.02          # on his side the drawing leg passes behind him, never across his face
    q,f,sw,hand=acts.circle_act(p,a if 7.35<p<12. else None); x=q['x']; Wd.contact(S,x-4,113+dy,200,30,.55)
    for d in 'LR': Wd.contact(S,x+q['f'+d][0],115+dy+q['f'+d][1],46,11,.6)
    if lf<2: Wd.contact(S,C[0]+14,C[1]+5,60,12,.6)
    small_ring(S,t); wv=.7+.3*wind if t<12.1 else .25
    acts.circle(S,tn,q,C,lean,hand,behind=behind,y=114.+dy,pen=W,gl=.5,sc=1.08,lift=lf if pn is None else 0.,open_=42,act=dict(face=f,swap=sw,dim=dim,wind=.8*wv,wave=wv,eyes=.55,light=(.94,.34),lit=.42,shade=.42,hot=(1.10,.62,.22),cool=(.50,.36,.46)))
def shot1(S,tn):
    t=old1(tn); tc=oldc(tn); ps=oldc(step(tn)); x,y,z=view(tc); hit=math.exp(-(tn-5)*7) if tn>5 else 0; clo=math.exp(-(t-12)*6) if t>12 else 0
    S.shake=(5*hit*math.sin(t*70)*z,7*hit*math.cos(t*61)*z); S.camera(x,y,0,z); full=z<(1.35 if t>12 else .997)
    pn=pen(t); sw=sweep(t); C=Wd.CP; pp=penxy
    if pn: X,Y=S.project(*pp(t)); S.sun=(X/1920+.5,Y/1080+.5)
    dim=1.-.05*smooth(prog(t,12.05,12.4)); 
    pd=1-.20*smooth(prog(t,7.5,11.5))
    if full:
        S.sprite(S.table,0,80,w=5200,bright=.34,tint=(1.,.9,.85)); page(S,'ivy',0,0,1.,shadow=.75,paper=None,glint=.55+.5*clo,tint=(.96*dim*pd,.92*dim*pd,.88*dim*pd))
        with S.group(keep=True) as m: S.sprite(S.sq,0,0,sx=1920/8,sy=1080/8)
        with S.group(keep=True) as g: q,dy=world_pic(S,tc,dim,p=ps); night(S,t,q,.9)
        S.layer(g,mask=m['tex'])
        with S.group(mask=m['tex']): S.shader('uniform float zm; uniform vec2 c; vec4 image(vec2 p){ vec2 w=vec2(p.x*540.,-p.y*540.)/zm+c; vec2 d=vec2(960.,540.)-abs(w); float e=min(d.x-(w.x<0.?-6.:6.)*0.,d.y); return vec4(.03,.01,.02,.72*exp(-max(e-(w.y<0.?6.:0.),0.)/(w.y<0.||w.x<0.?17.:7.))); }',dict(zm=z,c=(x,y)))
        frame(S,0,0,1.,0,1.,.5)
    else: q,dy=world_pic(S,tc,p=ps); night(S,t,q,ramp(t,2.6,4.6,.55,.9))
    fool_here(S,t,dy,dim=(1.*dim,.95*dim,.88*dim),tn=tn); Wd.tower(S,t,dy,dim,'front')
    # opening: the light grows out of the ring
    if t<3.4:
        rv=keys(t,[(0,0.),(.25,0.),(1.1,292.),(1.6,306.),(3.4,1700.,ease_in)]); S.shader('uniform float r,f; uniform vec2 q; vec4 image(vec2 p){ vec2 w=vec2(p.x*540.,-p.y*540.)-q; float d=length(w); float k=smoothstep(r*f-60.*f,r*1.02+4.,d+0.); float m=clamp(k,0.,1.); return vec4(vec3(.004,.002,.003)+vec3(.9,.42,.08)*.25*exp(-abs(d-r)/40.)*step(20.,r)*m,m); }',dict(r=max(rv,.01),f=.82,q=q))
        Wd.ring(S,np.array(q),300.,-90,270.,5.,ramp(t,1.6,3.2,1.6,.0),ramp(t,1.7,3.2,1,0))
    if 5<tn<5.7: glow_at(S,C[0],C[1],130*(1+hit),(1.3,.75,.25),.9*hit); a=tn-5; g=np.random.default_rng(4).random((46,3)); an=g[:,0]*6.283; d=(1-np.exp(-a*5))*(60+150*g[:,1]); k=clamp(1-a/.65); S.points(np.stack([C[0]+np.cos(an)*d,C[1]+np.sin(an)*d*.32-90*a*g[:,2]+160*a*a],1),4+7*g[:,1],(.62*k,.50*k,.36*k,.8*k))
    if pn:
        P=pp(t); fl=.8+.2*math.sin(t*41)*math.sin(t*23)
        if t>7.3: Wd.ring(S,np.array(C),Wd.RB,A0,A0+max(sw,.1) if t<12 else A0+360,6.2,1.45+2.4*clo,1.)
        if t<12.05: glow_at(S,*P,95 if t>6.3 else 40,(1.5,.95,.35),(.95 if t>6.3 else .5)*fl); star(S,t,P,1+.9*prog(t,7.,9.)); sparks(S,t,6.25,12.,46,pp,size=11 if t>6.4 else 6,spread=120)
        if clo>.02: glow_at(S,C[0],C[1]-Wd.RB,420,(1.6,1.05,.45),clo)
    S.post.update(vig=.42,vcol=(.30,.20,.20),bloom=.42+.9*clo,sat=1.02-.10*smooth(prog(t,12.1,12.5)))
# ------------------------------------------------ shot 2: the point on the skin
def shot2(S,t):
    p=step(t); u=t-TM; press=keys(p,[(12.6,.05),(13.0,.06),(13.25,.30,ease_out),(13.5,.34),(13.75,.58,ease_out),(14.0,.63),(14.25,.93,ease_out),(14.5,1.)]) if t<14.5 else keys(p,[(14.5,.42),(14.62,.20),(14.75,.31),(15.,.27)])
    hair=0 if t<13.7 else pick(p,[(13.7,.25),(13.875,.5),(14.25,.8),(14.5,1.)]); li=keys(t,[(15.75,0),(15.8,.3),(16.0,.8),(16.15,.66),(16.375,.85)]); rip=0.; rw=0.; r=0.; hr=0 if t<14.5 else 17.
    zm=keys(t,[(12.6,.98),(14.45,1.18),(14.5,1.21),(15.4,1.24)]); pan=(0.,keys(t,[(12.6,-34.),(14.5,20.),(14.9,20.),(15.4,-40.)])); q=math.exp(-(t-14.5)*9) if t>14.5 else 0; S.shake=(7*q*math.sin(t*80),12*q*math.cos(t*66)); S.camera(0,0,0,1)
    a=(150*press*.6-pan[1])*zm; ty=a/(1+.2*a/540); tx=-pan[0]*zm; drawn=S.vel
    S.shader(macro.SRC,dict(hub=S.hub,vel=S.vel,drawn=drawn,press=press,hr=hr,hair=hair,rip=rip,rw=rw,li=li,zm=zm,pan=pan,dk=.62*clamp(li)))
    # the needle
    if t<15.0:
        dr=0 if t<14.5 else keys(t,[(14.5,64),(14.56,86),(14.66,70),(15.0,-1500,ease_in)]); tr=rnds(-2,2,'n',p)*(1 if 13<t<14.5 else 0); ns=.92*zm/1.18; ro=-6+3*press+tr*.12; f=max(0,-dr)
        S.sprite(S.needs,tx+f*.75,ty+min(dr,0)*.15+4,scale=6*ns*.98,rot=ro+44,anchor=((40+26/6)/460,(40+3829/6)/722),sy=.80,opacity=.62*clamp(1-f/900),sharp=.5)
        if dr>0:
            with S.group(keep=True) as k: S.sprite(S.sq,0,(ty-540)/2,sx=250,sy=(540+ty)/8)
            with S.group(mask=k['tex']): S.sprite(S.nee,tx+tr*.3,ty+dr,scale=ns,rot=ro,anchor=(26/2280,3829/3849),glint=.05,contrast=.92,sat=.85,tint=(.95,.90,.80))
        else: S.sprite(S.nee,tx+tr*.3+f*.18,ty+dr,scale=ns,rot=ro,anchor=(26/2280,3829/3849),glint=.05,contrast=.92,sat=.85,tint=(.95,.90,.80))
    # paper dust thrown up when it breaks
    if 14.5<=t<15.3: b=t-14.5; g=np.random.default_rng(8).random((34,4)); an=g[:,0]*6.283; d=(1-np.exp(-b*6))*(40+230*g[:,1]); S.points(np.stack([tx+np.cos(an)*d,ty+np.sin(an)*d*.7-120*b*g[:,2]+240*b*b],1),3+8*g[:,3]**2,(*[c*clamp(1.2-b/.6) for c in(.80,.70,.52)],clamp(1.2-b/.6)),rot=g[:,2]*360+b*400)
    # the Fool bends to look
    if t>=15.0: peek(S,t,p,li,tx,ty)
    if li>0:                                                     # a blade of light stands up out of the hole
        k=clamp((t-15.75)/.12); S.shader('uniform vec2 h; uniform float k,wd,g; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-h.x,-p.y*540.-h.y); float y=-q.y; float w=wd*(1.+y*.0016*(1.+3.*g)); float a=exp(-pow(abs(q.x+y*.10*0.)/w,1.5))*smoothstep(-6.,26.,y); float s=.5+.5*sin(q.x/w*9.+T*9.)*sin(y*.013-T*11.); vec3 c=mix(vec3(.52,.28,1.),vec3(.12,.9,1.),smoothstep(.3,.9,s)); c=mix(c,vec3(1.,.25,.7),smoothstep(.55,1.,.5+.5*sin(y*.006+T*5.+q.x/w*2.))); float cr=exp(-pow(abs(q.x)/(w*.30),2.))*smoothstep(-6.,26.,y); return vec4(c*a*1.0+vec3(.95,.9,1.1)*cr,0.)*k; }'.replace('return vec4(c*a*1.0+vec3(.95,.9,1.1)*cr,0.)*k;','return vec4((c*a+vec3(.95,.9,1.1)*cr)*k,1.);'),dict(h=(tx,ty),k=k*(.42-.10*r),wd=keys(t,[(15.75,2.),(15.95,7.),(16.375,9.)]),g=0.),blend='add')
    S.post.update(vig=.5,vcol=(.24,.15,.16),bloom=.45,sat=1.,paper=.35)
def peek(S,t,p,li,tx,ty):
    x=keys(p,[(15.0,-1250),(15.125,-960),(15.375,-500,ease_out)]); y=keys(p,[(15.0,-250),(15.125,-150),(15.375,34)]); ro=keys(p,[(15.0,14),(15.375,30)]); h=4000.; s=h/3130.; hd=('armL','foreL','handL','tasA')
    # the head pivot is at the neck: place the puppet so that the face lands at (x,y)
    r=math.radians(ro); nx,ny=0.,-(3130-610)*s; X=x-(math.cos(r)*nx-math.sin(r)*ny); Y=y-(math.sin(r)*nx+math.cos(r)*ny); pose=dict(crest=keys(p,[(15.0,-28),(15.25,24),(15.5,12),(15.625,16)]),head=6,earL=0,earR=0)
    with S.group(keep=True) as g: S.fool.draw(X,Y,h,t=t,pose=add(pose,dangle(t,.6)),face='mad',flip=True,rot=ro,show=('robe','crown'),hide=hd,seed=5,rim=0.,edge=1.,tint=tuple(c*(1-.55*clamp(li)) for c in(.86,.76,.68)),parts_fx=dict(eyes=dict(emit=.8)))
    # shadow on the skin, then the head
    g['tex'].build_mipmaps(); S.layer_sprite(g,44,58,w=1920*1.12,flat=1.,flatcol=(.05,.02,.04),opacity=.50,sharp=4.2); S.shader(Ac.INK,dict(g=g['tex'],px=(1/S.RW,1/S.RH),Ld=(.85,.52),w=3.2*S.ss,lit=0.,sh=.22,hot=(1.,.8,.6),cool=(.55,.42,.50),inkc=(.085,.045,.05),mul=(1.,1.,1.)))
    if li>0:
        with S.group(mask=g['tex'],blend='add'): S.shader('uniform vec2 h; uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-h.x,-p.y*540.-h.y); float r=length(q); vec3 c=mix(vec3(.50,.26,1.),vec3(.10,.8,1.),smoothstep(.3,.9,.5+.5*sin(r*.012-T*6.))); c=mix(c,vec3(1.,.25,.7),smoothstep(.4,1.,.5+.5*sin(r*.007+T*4.))); return vec4(c*k*exp(-r/420.)*1.25,1.); }',dict(h=(tx,ty),k=li))
# ------------------------------------------------ shot 3: the page tears
def tear_state(t):          # first the peel, then the flames, then the leaves; every flap is open at 20.2, the open hole is held until 22.2
    j=np.arange(Te.NJ); st0=TT+np.array([.50,.34,.10,-.17,-.11,.14,.38,.56]); L=np.array([1000*ease_io(prog(t,a,a+.62),1.6) for a in st0]); L=L*(1+.02*np.sin(j*3)); w=np.array([keys(t,[(a,5.),(a+.5,18.),(a+1.6,48.)]) for a in st0]); g=np.array([330*ease_out(prog(t,a+.55,a+1.5),2) for a in st0]); sH=TT+.62+.72*np.array([1.15,.66,.22,.0,.34,.78,1.35]); H=np.array([1000*ease_io(prog(t,a,a+1.66),1.7) for a in sH]); cu=np.array([.35+.65*smooth(prog(t,a,a+1.4)) for a in sH])
    return dict(lip=1-.45*smooth(prog(t,TT+2.6,TT+4.)),glo=.30+.70*smooth(prog(t,TT+.7,TT+2.2)),L=L,w=w,g=g,H=H,curl=cu,buck=smooth(prog(t,TT+1.4,TT+4.)),amb=.86-.44*smooth(prog(t,TT+.1,TT+3.2)),rift=.42+.44*smooth(prog(t,TT+.5,TT+3.)),r0=keys(t,[(TT,26),(TT+1.4,70),(TT+3,150)]),wr=8+13*prog(t,TT+.8,TT+2.2),flood=smooth(prog(t,22.28,22.80)),pow=keys(t,[(TT,.80),(18.8,.80),(19.7,1.04),(22.2,1.0),(22.7,1.35)]),rr=keys(t,[(TT,470.),(20.4,540.),(22.15,600.),(22.8,2600.,ease_in)]),halo=keys(t,[(TT,0.),(18.2,0.),(19.0,.45),(20.6,.62),(21.4,.90)]))
def burst(S,T):
    """the held breath, the last .875 s: the column of light shoots up, he is thrown back, and then nothing gives: the light swells, the thing behind the sky leans harder, the tremor grows from 3 to 6 px. The page still holds; s26 begins with the hit. T: scene time; t: the clock of the rips, which run up in a quarter of a second and then only creep"""
    a=T-act3.TB; hold=clamp((a-.125)/.75); t=TT+keys(a,[(0,.02),(.25,.25,ease_out),(.875,.36)]); st=tear_state(t); C=Wd.CP; pp=step(T); n=round((pp-act3.TB)*8); p=17.0 if n<2 else 17.125+.125*(n%2)
    if not hasattr(S,'loose'):
        S.camera(0,80,0,Te.VK)
        with S.group(): V=page(S,'ivy',0,0,1.,paper=None)
        S.loose=loose.Loose(V,C,1000.,TT+1.35)
    tl=TT+1.35+(t-18.72)*1.92; st['hsc']=1+.24*smooth(prog(t,20.0,21.2)); st['H']=st['H']*st['hsc']; still,fl,u=S.loose.split(tl)          # the border is gone when the hole stands open
    # the painted page as one texture
    cx,cy,z=act3.sky_cam(T); vk=max(Te.VK,.92*z) if t<18.45 else Te.VK; o_=prog(vk,Te.VK,.95); st['pv']=(cx*o_,(cy-80)*o_,vk)          # near him the page is painted as large as it is seen
    S.camera(cx*o_,80+(cy-80)*o_,0,vk); S.sun=(.5,.5)
    with S.group(keep=True) as pg:
        page(S,'bare',0,0,1.,paper=None); still.S=S; still.draw(1.,0,0,1.)
        with S.group(keep=True) as m: S.sprite(S.sq,0,0,sx=1920/8,sy=1080/8)
        with S.group(keep=True) as g: q,dy=world_pic(S,12.7,1.); night(S,12.7,q,.9)
        S.layer(g,mask=m['tex']); frame(S,0,0,1.,0,1.,.5)
        Wd.tower(S,12.7,0,1.,'front')
    sh=5*math.exp(-a*9)+3+3*hold**1.5; shake=(sh*math.sin(T*67),sh*math.cos(T*59)); cam=(cx,cy,z,shake); st['hc']=(-128.-cx,-62.-cy)
    S.camera(cx,cy,0,z); S.shake=shake; S.sprite(S.table,0,80,w=5200,bright=.30*(1-.4*st['buck']),tint=(.9,.85,1.))
    S.tear.draw(S,pg,cam,st); S.camera(cx,cy,0,z); S.shake=shake; St.throw(S,t,cam,1.-.12*hold); lb=1.
    gr=clamp((pp-act3.TB)/.75)          # what pushes at the sky does not fall back: it comes nearer, pose by pose
    S.camera(cx,cy,0,z); S.shake=shake
    with S.group(keep=True) as gp: act3.pushers(S,pp,grow=gr)
    with S.group(keep=True) as gi: act3.pushers(S,pp,True,grow=gr)
    act3.Rl.relief(S,gp,gi,1.,height=1.25+.25*gr,crack=.8+.2*gr,pal=(.78+.10*hold,.55+.06*hold,.66+.09*hold),pale=.60,wrinkle=1.4,detail=.8,strch=.16,bg=(.62,.55,.66),inkc=(.09,.03,.08),few=.66,ctr=.25)
    # what stands on the tower stays in front of the light
    k=smooth(prog(t,TT+.3,TT+2.6)); d=1-.46*k; S.tear.add_rays(S,.05+.17*k); S.camera(cx,cy,0,z); S.shake=shake; 
    with S.group(keep=True) as gb: Wd.tower(S,12.7,0,d*(1-.30*lb),'back',0.,shaft=False,inner=max(.85*k,.75*lb))
    S.layer(gb); St.floor(S,t,cam,gb); St.beam(S,t,cam,26.+20.*math.exp(-a*12)+30.*hold**1.3,lines=1-.55*hold)
    S.loose.fly(S,tl,fl,u,dark=.42*k,clear=(-40.,-60.,330.,260.) if t>18.6 else None,rib=1-smooth(prog(t,19.35,20.3)))
    S.points([[C[0],C[1]]],[[330.,110.]],(.26,.17,.32,1.),blend='add')
    q,kind,fa,sw,wi=acts.tear_act(p); x=q['x']; g_=1-.5*smooth(prog(t,19.,20.6)); Wd.contact(S,x+10,113,210,30,.42*g_)
    for f_ in 'LR':
        if q['f'+f_][1]>-12: Wd.contact(S,x+q['f'+f_][0],115+min(q['f'+f_][1],3),50,11,.62*g_)
    if 19.125<=p<20.675 and (p-19.125)%.5<.3:             # his heel scrapes over the floor
        g=np.random.default_rng(int(p*8)).random((22,4)); S.points(np.stack([x+q['fL'][0]-10-90*g[:,0],118-26*g[:,1]**2],1),3+6*g[:,2],(.80,.66,.55,.7))
    lt=1.; up=smooth(prog(t,19.05,20.15)); L=np.array([.95*(1-up)+.80*up,-.30*(1-up)+.60*up]); L/=np.hypot(*L); d2=1.04-.10*k
    act3.lying(S,act3.LIE,-104.,act3.LS)
    Ac.actor(S,t,x,114.,q,front='L',capes=((q['c1'],1.,.90),(q['c2'],.76,.76)),face=fa,swap=sw,wind=wi,wave=wi,eyes=.3,dim=(d2,d2*.95,d2),light=tuple(L),lit=(.55+.75*k)*max(lt,lb)+(.9+.5*hold)*lb,shade=min(.95,.30+.50*k+.50*lb),hot=(1.35,.72,1.30),cool=(.40,.30,.60))
    with S.group(keep=True) as gt: Wd.tower(S,12.7,0,d,'front')
    St.front(S,gt,cam,max(.92*k,.80*lb))
    S.tear.add_rays(S,0.,.45*st['flood'])
    S.post.update(vig=.4*(1-st['flood']),vcol=(.22,.14,.24),bloom=.38+.16*hold**1.5,paper=(.45-.17*k)*(1-st['flood'])*(1-.75*lb),grain=.022*(1-prog(t,22.4,22.8)),fade=smooth(prog(t,22.42,22.87)),fcol=(0xED/255,0xE3/255,1.),sharpen=.12,expo=1+.40*math.exp(-a*10)+.20*hold**1.6)
# version 5. The clocks: v4() turns film time into the time of version 4, old1() into the older clock of shot1. The point is planted at 5.0; no small circle is drawn any more: the leg grows at once (1.5 s less); G0 to G1 is his face (act3.greed), the great circle waits for it
G0,G1=8.125,9.875
JOIN=7.2; CUT2=12.1                                                  # CUT2: the point on the skin
FAST=1.5
def v4(t): return t-.25 if t>=G1 else t+1.5
def _o(t): return t if t<=8. else t+FAST*((t-8.)/2.5)**1.6 if t<10.5 else t+FAST
_J=_o(JOIN+1.5)
def old1(t): return t if t<5.375-1e-6 else float(np.interp(t,[5.375,5.75,6.1,6.2,JOIN],[6.25,6.45,7.05,7.35,_J])) if t<JOIN else _o(v4(t))
def oldc(t):
    """the same clock for the heavens and the camera, without the jump: they only run faster and faster from 4.5 to JOIN"""
    if t<4.5 or t>=JOIN: return old1(t)
    d=JOIN-4.5; u=(t-4.5)/d; return 4.5+(_J-4.5)*u*u*(3-2*u)+d*(u**3-2*u*u+u)+1.45*d*(u**3-u*u)
def old2(t): o=t-CUT2+TM; return o if o<15.5-1e-6 else o+.125                    # one pose of waiting less before the light
def draw(S,t):
    if G0<=t<G1: act3.greed(S,t-G0,globals())
    elif t<CUT2: shot1(S,t)
    elif t<act3.T1: shot2(S,old2(t))
    elif t<act3.TB: act3.draw(S,t,globals())
    elif t<act3.T4: burst(S,t)
    else: act3.draw(S,t,globals())
