"""s09 THE RITUAL. 0-12.6 the wheels of heaven, the Fool, the circle that is too big; 12.6-16.9 the point and the hole, close; 16.9-23 the page tears."""
from kit import *
from kit.page import *
import numpy as np, math, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import world as Wd, macro, tear as Te, loose
DUR=23.0
TM,TT=12.6,16.95                                                # cut to the macro, cut to the tearing page
WIDE=.452
RN=np.random.default_rng(9)
# wheel speed: slow, faster and faster while the circle is drawn, dead stop at 12
_t=np.arange(0,DUR,1/8); _v=np.interp(_t,[0,4.8,5.6,9.5,11.3,11.99,12.],[1,1,1.5,4.2,3.0,2.0,0]); _w=np.concatenate([[0],np.cumsum(_v)/8])
def wheel(t): i=int(t*8+1e-6); w=_w[min(i,len(_w)-1)]; return w+(.35 if 12<=t<12.125 else -.12 if 12.125<=t<12.25 else 0)
CLK=[11.0,11.75,11.25,11.12,11.62,11.38]; TURN=[250,-190,140,-230,170,-150]
def pang(t):
    p=step(t); o=[]
    for i in range(6): u=clamp((p-1.)/(CLK[i]-1.)); e=TURN[i]*(1-(.35*u+.65*u*u*(3-2*u))); o.append(e+(3.*(1 if TURN[i]<0 else -1) if CLK[i]<=p<CLK[i]+.125 else 0))
    return o
def setup(S):
    Wd.load(S); Wd.rodtex(S); Wd.glowtex(S); macro.prep(ROOT); S.hub=S.tex('assets/cut/s09/hub.jpg'); S.vel=S.tex('assets/cut/page/vellum.png'); S.nee=S.tex('assets/cut/s09/needle.png'); S.needs=S.tex('assets/cut/s09/needle_sh.png'); S.table=S.tex('research/raw/book/table_wood_worn.jpg'); S.tear=Te.Tear(S); S.sq=S.tex(np.full((8,8,4),255,np.uint8),key='sq')
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# ------------------------------------------------ the pen
A0=-90.
def pen(t):
    """(radius, angle in degrees) of the drawing point round the compass point"""
    if t<5.5: return None
    r=keys(t,[(5.5,150.),(6.05,215.),(6.35,235.),(7.05,Wd.RB*1.012,ease_io),(7.2,Wd.RB)]); a=keys(t,[(5.5,6.),(6.0,2.),(6.45,A0)]); return r,a
def sweep(t): u=prog(t,7.35,12.0); return 360*(.42*u+.58*u*u*(3-2*u))
def view(t):
    z=keys(t,[(0,1.),(2.6,1.0),(4.7,1.50),(6.15,1.56),(8.3,.80,ease_io),(10.9,WIDE,ease_out)]); y=keys(t,[(0,0),(2.6,0),(4.7,-52),(6.15,-58),(8.3,20),(10.9,80)]); return 0.,y,z
def glow_at(S,x,y,r,col,a=1.,z=0): S.points([[x,y]],r*2,(*[c*a for c in col],a),z=z,blend='add')
def sparks(S,t,t0,t1,rate,pos,grav=130,col=(1.6,1.0,.35),size=5.,life=1.1,seed=1,spread=60):
    """gold dust that falls from a moving point"""
    i=np.arange(int(max(0,(t-life-t0)*rate)),int(max(0,(min(t,t1)-t0)*rate)))
    if not len(i): return
    b=t0+i/rate; a=t-b; g=np.random.default_rng(seed).random((int((t1-t0)*rate)+2,4))[i]; P=np.array([pos(v) for v in b]); L=life*(.35+.65*g[:,2]); k=np.clip(1-a/L,0,1); P=P+np.stack([(g[:,0]-.5)*spread*a*2,(g[:,1]-.6)*spread*a*2+grav*a*a],1); m=k>0; S.points(P[m],size*(.4+g[m,3]),np.concatenate([np.array(col)[None]*k[m,None]*1.,k[m,None]],1),blend='add')
# ------------------------------------------------ shot 1: from the wheels to the whole page
def world_pic(S,t,dim=1.,silent=0.,fool=True):
    p=step(t); w=wheel(p); q=(0.,keys(t,[(0,0.),(1.5,0.),(4.5,-190.)],smoother)); ang=dict(stars=w*1.0,hours=8-w*1.9,sun=w*3.6,band=-w*2.6,dragon=205+w*5.,black=w*.8,face=2.*math.sin(p*1.1) if t<12 else 0.)
    Wd.sky(S,t,q,ang,dim=dim); Wd.planets(S,t,q,pang(t),dim); dy=ramp(t,1.7,4.5,860,0,smoother); Wd.city(S,t,dy*.62,dim); Wd.tower(S,t,dy,dim,'back',0.)
    return q,dy
def night(S,t,q,a=1.):
    """evening the light: dark outside, warm behind the Fool"""
    S.shader('uniform vec2 q; uniform float zm,a; uniform vec2 c; vec4 image(vec2 p){ vec2 w=vec2(p.x*540.,-p.y*540.)/zm+c; float r=length((w-q)*vec2(.80,1.)); float k=smoothstep(260.,1000.,r); float b=smoothstep(180.,560.,w.y); return vec4(.045,.022,.05,clamp(k*.56+b*.22,0.,.70)*a); }',dict(q=q,zm=S.cam[3],c=(S.cam[0],S.cam[1]),a=a))
def fool_pose(t):
    p=step(t)
    P=lambda **k:k
    up=P(armL=128,foreL=16,armR=-96,foreR=-40,torso=6,head=9,crest=-12); hold=P(armL=84,foreL=22,armR=-28,foreR=-50,torso=-2,head=-2); stab=P(armL=70,foreL=16,armR=-70,foreR=-30,torso=-14,head=-10,crest=16); push=P(armL=88,foreL=10,armR=-104,foreR=-30,torso=5,head=12,crest=-14)
    q=keys(p,[(0,hold),(3.6,hold),(4.0,add(hold,dict(torso=-6,head=-4,armL=-10))),(4.35,up),(4.85,add(up,dict(torso=4,head=3))),(5.0,stab,ease_in),(5.35,stab),(5.9,hold),(6.25,add(hold,dict(torso=-6))),(6.6,push,ease_out),(7.4,push),(8.4,add(push,dict(torso=-9,armL=-10))),(9.6,push),(10.8,add(push,dict(torso=3,armR=-20))),(11.9,add(push,dict(torso=-7,armR=14,head=-8))),(12.0,add(push,dict(torso=7,armR=-26,head=8)),ease_in)])
    if 7.35<p<12.: w=smooth(prog(p,7.35,8.))*(1-smooth(prog(p,11.6,12.))); c=math.radians(pen(p)[1]+sweep(p)); q=add(q,dict(torso=-7*w*math.cos(c),head=-8*w*math.cos(c),armR=26*w*math.sin(c)))     # he leans after the pen, the free arm conducts
    return add(q,dict(armR=4*math.sin(p*5),head=2*math.sin(p*3.1)) if t<12 else {})
def lift_(t): return keys(step(t),[(0,34),(3.9,34),(4.35,86),(4.85,92),(5.0,0,ease_in)])
def fool_here(S,t,dy=0,dim=(1.,.95,.88),wind=1.):
    f=pick(t,[(0,'power'),(4.35,'cruel'),(5.0,'concentrate'),(5.9,'power'),(7.0,'mad'),(11.3,'cruel'),(12.0,'power')]); hop=0.; Wd.contact(S,-108,112+dy,190,30,.75)
    lf=lift_(t); pn=pen(t); lean=-21+keys(step(t),[(0,-2),(4.0,-2),(4.85,-8),(5.0,0,ease_in)]); C=(Wd.CP[0],Wd.CP[1]+dy)
    if lf<2: Wd.contact(S,C[0]+14,C[1]+5,60,12,.6)
    Wd.fool(S,t,-96,114+dy,372,pose=fool_pose(t),face=f,wind=wind,dim=dim,eyes=.25)
    if pn is None: Wd.compass(S,t,C,lean,None,gl=.5,sc=1.08,lift=lf,open_=42)
    else:
        a=math.radians(pn[1]+sweep(t)); Wd.compass(S,t,C,lean,(C[0]+pn[0]*math.cos(a),C[1]+pn[0]*math.sin(a)),gl=.55,sc=1.08)
def shot1(S,t):
    x,y,z=view(t); hit=math.exp(-(t-5)*7) if t>5 else 0; clo=math.exp(-(t-12)*6) if t>12 else 0
    S.shake=(5*hit*math.sin(t*70)*z,7*hit*math.cos(t*61)*z); S.camera(x,y,0,z); full=z<.997
    pn=pen(t); sw=sweep(t); C=Wd.CP; pp=lambda v:(C[0]+pen(v)[0]*math.cos(math.radians(pen(v)[1]+sweep(v))),C[1]+pen(v)[0]*math.sin(math.radians(pen(v)[1]+sweep(v))))
    if pn: X,Y=S.project(*pp(t)); S.sun=(X/1920+.5,Y/1080+.5)
    dim=1.-.16*smooth(prog(t,12.05,12.4)); 
    pd=1-.20*smooth(prog(t,7.5,11.5))
    if full:
        S.sprite(S.table,0,80,w=5200,bright=.34,tint=(1.,.9,.85)); page(S,'ivy',0,0,1.,shadow=.75,paper=None,glint=.55+.5*clo,tint=(.96*dim*pd,.92*dim*pd,.88*dim*pd))
        with S.group(keep=True) as m: S.sprite(S.sq,0,0,sx=1920/8,sy=1080/8)
        with S.group(keep=True) as g: q,dy=world_pic(S,t,dim); night(S,t,q,.9)
        S.layer(g,mask=m['tex'])
        with S.group(mask=m['tex']): S.shader('uniform float zm; uniform vec2 c; vec4 image(vec2 p){ vec2 w=vec2(p.x*540.,-p.y*540.)/zm+c; vec2 d=vec2(960.,540.)-abs(w); float e=min(d.x-(w.x<0.?-6.:6.)*0.,d.y); return vec4(.03,.01,.02,.72*exp(-max(e-(w.y<0.?6.:0.),0.)/(w.y<0.||w.x<0.?17.:7.))); }',dict(zm=z,c=(x,y)))
        frame(S,0,0,1.,0,1.,.5)
    else: q,dy=world_pic(S,t); night(S,t,q,ramp(t,2.6,4.6,.55,.9))
    fool_here(S,t,dy,dim=(1.*dim,.95*dim,.88*dim)); Wd.tower(S,t,dy,dim,'front')
    # opening: the light grows out of the ring
    if t<3.4:
        rv=keys(t,[(0,0.),(.55,0.),(1.25,292.),(1.6,306.),(3.4,1700.,ease_in)]); S.shader('uniform float r,f; uniform vec2 q; vec4 image(vec2 p){ vec2 w=vec2(p.x*540.,-p.y*540.)-q; float d=length(w); float k=smoothstep(r*f-60.*f,r*1.02+4.,d+0.); float m=clamp(k,0.,1.); return vec4(vec3(.004,.002,.003)+vec3(.9,.42,.08)*.25*exp(-abs(d-r)/40.)*step(20.,r)*m,m); }',dict(r=max(rv,.01),f=.82,q=q))
        Wd.ring(S,np.array(q),300.,-90,270.,5.,ramp(t,1.6,3.2,1.6,.0),ramp(t,1.7,3.2,1,0))
    if 5<t<5.7: glow_at(S,C[0],C[1],130*(1+hit),(1.3,.75,.25),.9*hit); a=t-5; g=np.random.default_rng(4).random((46,3)); an=g[:,0]*6.283; d=(1-np.exp(-a*5))*(60+150*g[:,1]); k=clamp(1-a/.65); S.points(np.stack([C[0]+np.cos(an)*d,C[1]+np.sin(an)*d*.32-90*a*g[:,2]+160*a*a],1),4+7*g[:,1],(.62*k,.50*k,.36*k,.8*k))
    if pn:
        P=pp(t); fl=.8+.2*math.sin(t*41)*math.sin(t*23)
        if t>7.3: Wd.ring(S,np.array(C),Wd.RB,A0,A0+max(sw,.1) if t<12 else A0+360,6.2,1.45+2.4*clo,1.)
        if t<12.05: glow_at(S,*P,95 if t>6.3 else 46,(1.5,.95,.35),.95*fl); glow_at(S,*P,24,(2.2,1.8,1.1),1.); sparks(S,t,5.5,12.,46,pp,size=11 if t>6.4 else 6,spread=120)
        if clo>.02: glow_at(S,C[0],C[1]-Wd.RB,420,(1.6,1.05,.45),clo)
    S.post.update(vig=.42,vcol=(.30,.20,.20),bloom=.42+.9*clo,sat=1.02-.30*smooth(prog(t,12.1,12.5)))
# ------------------------------------------------ shot 2: the point on the skin
def shot2(S,t):
    p=step(t); u=t-TM; press=keys(p,[(12.6,.05),(13.0,.06),(13.25,.30,ease_out),(13.5,.34),(13.75,.58,ease_out),(14.0,.63),(14.25,.93,ease_out),(14.5,1.)]) if t<14.5 else keys(p,[(14.5,.42),(14.62,.20),(14.75,.31),(15.,.27)])
    hair=0 if t<13.7 else pick(p,[(13.7,.25),(13.875,.5),(14.25,.8),(14.5,1.)]); li=keys(t,[(15.95,0),(16.0,.25),(16.25,.8),(16.4,.62),(16.6,1.1),(16.95,1.6)]); rip=keys(t,[(16.45,0),(16.6,.30,ease_out),(16.72,.36),(16.95,1.25,ease_in)]); rw=keys(t,[(16.45,0),(16.6,13.),(16.95,74.,ease_in)]); hr=0 if t<14.5 else keys(t,[(14.5,17.),(16.2,17.),(16.45,24.),(16.95,60.,ease_in)])
    zm=keys(t,[(12.6,.98),(14.45,1.18),(14.5,1.21),(15.6,1.24),(16.95,1.34)]); pan=(0.,keys(t,[(12.6,-34.),(14.5,20.),(15.4,20.),(15.95,-40.)])); q=math.exp(-(t-14.5)*9) if t>14.5 else 0; r=max(0.,min(1.,(t-16.4)/.5)); S.shake=(7*q*math.sin(t*80)+9*r*math.sin(t*73),12*q*math.cos(t*66)+9*r*math.cos(t*59)); S.camera(0,0,0,1)
    a=(150*press*.6-pan[1])*zm; ty=a/(1+.2*a/540); tx=-pan[0]*zm; drawn=S.vel
    if rip>0:                                                    # what is seen through the rips is the drawn light of kit/riftlight.py
        with S.group(keep=True) as lg: S.shader(Te.SKY,dict(c=(tx,ty),hr=9e3,r=keys(t,[(16.45,64.),(16.95,300.,ease_in)])*zm,white=0.,pw=1.,side=1.,N=30.,sp=.55,ink=.85,px=1.))
        drawn=lg['tex']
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
    if t>15.2: peek(S,t,p,li,tx,ty)
    if li>0:                                                     # a blade of light stands up out of the hole
        k=clamp((t-15.95)/.12)*(1-.0*r); S.shader('uniform vec2 h; uniform float k,wd,g; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-h.x,-p.y*540.-h.y); float y=-q.y; float w=wd*(1.+y*.0016*(1.+3.*g)); float a=exp(-pow(abs(q.x+y*.10*0.)/w,1.5))*smoothstep(-6.,26.,y); float s=.5+.5*sin(q.x/w*9.+T*9.)*sin(y*.013-T*11.); vec3 c=mix(vec3(.52,.28,1.),vec3(.12,.9,1.),smoothstep(.3,.9,s)); c=mix(c,vec3(1.,.25,.7),smoothstep(.55,1.,.5+.5*sin(y*.006+T*5.+q.x/w*2.))); float cr=exp(-pow(abs(q.x)/(w*.30),2.))*smoothstep(-6.,26.,y); return vec4(c*a*1.0+vec3(.95,.9,1.1)*cr,0.)*k; }'.replace('return vec4(c*a*1.0+vec3(.95,.9,1.1)*cr,0.)*k;','return vec4((c*a+vec3(.95,.9,1.1)*cr)*k,1.);'),dict(h=(tx,ty),k=k*(.42-.10*r),wd=keys(t,[(15.95,2.),(16.15,7.),(16.4,10.),(16.95,30.,ease_in)]),g=r),blend='add')
    S.post.update(vig=.5,vcol=(.24,.15,.16),bloom=.45-.10*r,sat=1.,paper=.35*(1-.92*smooth(prog(t,16.45,16.85)))); w=smooth(prog(t,16.78,16.95)); S.post.update(expo=1+w*.9)
def peek(S,t,p,li,tx,ty):
    rec=p>=16.375
    x=keys(p,[(15.2,-1250),(15.375,-860),(15.5,-860),(15.75,-500,ease_out),(15.875,-520)]) if not rec else keys(p,[(16.375,-560),(16.5,-760,ease_out),(16.75,-900)]); y=keys(p,[(15.2,-250),(15.375,-150),(15.5,-150),(15.75,40),(15.875,26)]) if not rec else keys(p,[(16.375,-20),(16.5,-150),(16.75,-190)])
    ro=keys(p,[(15.2,16),(15.75,31),(15.875,29)]) if not rec else 6; h=4000.; s=h/3130.; f=pick(p,[(0,'wonder'),(16.375,'shock')]); hd=('armL','foreL','tasA'); sw=dict(eyes='goldwide',brows='up' if p<16.375 else 'wild',mouth='flat' if p<15.875 else 'o') if not rec else dict(eyes='goldwide',brows='wild',mouth='o')
    if abs(p-15.875)<.01: sw['eyes']='closed'
    # the head pivot is at the neck: place the puppet so that the face lands at (x,y)
    r=math.radians(ro); nx,ny=0.,-(3130-610)*s; X=x-(math.cos(r)*nx-math.sin(r)*ny); Y=y-(math.sin(r)*nx+math.cos(r)*ny); pose=dict(crest=keys(p,[(15.2,-28),(15.375,26),(15.625,10),(15.875,16)]) if not rec else -30,head=6 if not rec else -8,earL=0,earR=0)
    with S.group(keep=True) as g: S.fool.draw(X,Y,h,t=t,pose=add(pose,dangle(t,1.4 if rec else .7)),swap=sw,face=f,flip=True,rot=ro,show=('robe','crown'),hide=hd,seed=5,rim=.35,tint=tuple(c*(1-.55*clamp(li)) for c in(.86,.76,.68)),parts_fx=dict(eyes=dict(emit=.5)))
    # shadow on the skin, then the head
    g['tex'].build_mipmaps(); S.layer_sprite(g,44,58,w=1920*1.12,flat=1.,flatcol=(.05,.02,.04),opacity=.50,sharp=4.2); S.layer(g)
    if li>0:
        with S.group(mask=g['tex'],blend='add'): S.shader('uniform vec2 h; uniform float k; vec4 image(vec2 p){ vec2 q=vec2(p.x*540.-h.x,-p.y*540.-h.y); float r=length(q); vec3 c=mix(vec3(.50,.26,1.),vec3(.10,.8,1.),smoothstep(.3,.9,.5+.5*sin(r*.012-T*6.))); c=mix(c,vec3(1.,.25,.7),smoothstep(.4,1.,.5+.5*sin(r*.007+T*4.))); return vec4(c*k*exp(-r/420.)*1.25,1.); }',dict(h=(tx,ty),k=li))
# ------------------------------------------------ shot 3: the page tears
def tear_state(t):          # every flap is open at 20.45, then the open hole is held until 22.0
    j=np.arange(Te.NJ); st0=TT+np.array([.55,.40,.18,.0,.05,.25,.45,.62]); L=np.array([1000*ease_io(prog(t,a,a+.62),1.6) for a in st0]); L=L*(1+.02*np.sin(j*3)); w=np.array([keys(t,[(a,5.),(a+.5,18.),(a+1.6,48.)]) for a in st0]); g=np.array([330*ease_out(prog(t,a+.55,a+1.5),2) for a in st0]); sH=TT+.62+.72*np.array([1.15,.66,.22,.0,.34,.78,1.35]); H=np.array([1000*ease_io(prog(t,a,a+1.95),1.7) for a in sH]); cu=np.array([.35+.65*smooth(prog(t,a,a+1.5)) for a in sH])
    return dict(lip=1-.45*smooth(prog(t,TT+2.6,TT+4.)),glo=.30+.70*smooth(prog(t,TT+.7,TT+2.2)),L=L,w=w,g=g,H=H,curl=cu,buck=smooth(prog(t,TT+.7,TT+3.8)),amb=.86-.56*smooth(prog(t,TT+.1,TT+3.2)),rift=.42+.48*smooth(prog(t,TT+.5,TT+3.)),r0=keys(t,[(TT,26),(TT+1.4,70),(TT+3,150)]),wr=8+13*prog(t,TT+.8,TT+2.2),flood=smooth(prog(t,22.02,22.72)),pow=1.+.35*smooth(prog(t,21.95,22.6)),rr=keys(t,[(TT,470.),(20.4,540.),(21.95,600.),(22.75,2600.,ease_in)]))
_zt=np.arange(TT+.9,23.01,1/240); _zv=np.interp(_zt,[TT+.9,19.,20.4,22.,22.4,22.9],[0,.10,.19,.20,.62,1.5]); _zl=np.concatenate([[0],np.cumsum(_zv)[:-1]/240])
def zoom3(t): return keys(t,[(TT,.52),(TT+.9,WIDE,ease_out)]) if t<TT+.9 else WIDE*math.exp(np.interp(t,_zt,_zl))          # one long push that never stops
def act3(p):
    """thrown back; he hides behind his arm; the arm sinks, he looks up into the wonder (20.5-21.6); it takes him off his feet"""
    K=lambda **k:k
    crouch=K(torso=-26,head=-16,armL=30,armR=-30); fling=K(torso=26,head=18,armL=140,foreL=24,armR=-125,foreR=-40,crest=-30); back=K(torso=20,head=13,armL=118,foreL=34,armR=-112,foreR=-46,crest=-26)
    hide=K(torso=15,head=-15,armL=98,foreL=118,armR=-34,foreR=-30,crest=12); peep=K(torso=9,head=2,armL=88,foreL=66,armR=-34,foreR=-26,crest=4); awe=K(torso=-3,head=17,armL=112,foreL=6,armR=-10,foreR=-16,crest=-14); gone=K(torso=24,head=16,armL=146,foreL=20,armR=-118,foreR=-34,crest=-34)
    q=keys(p,[(TT,crouch),(TT+.12,crouch),(TT+.3,fling,ease_out),(TT+.8,back),(19.375,back),(19.625,hide),(20.125,hide),(20.375,peep),(20.625,awe),(21.625,add(awe,dict(torso=3,head=2))),(21.75,add(awe,dict(torso=-9,head=-6,armL=-14,armR=12))),(22.,gone,ease_out)])
    tr=keys(p,[(TT,1.),(19.5,1.),(20.625,.25),(21.6,.25),(21.75,1.)]); f=pick(p,[(0,'shock'),(19.625,'worry'),(20.375,'wonder'),(21.75,'shock')]); e=pick(p,[(0,'goldwide'),(19.625,'closed'),(20.375,'goldwide')])
    return add(q,dict(armL=9*tr*math.sin(p*15),armR=9*tr*math.sin(p*13+1),torso=3*tr*math.sin(p*11))),f,e
def shot3(S,t):
    st=tear_state(t); C=Wd.CP; p=step(t); a=t-TT
    if not hasattr(S,'loose'):
        S.camera(0,80,0,Te.VK)
        with S.group(): V=page(S,'ivy',0,0,1.,paper=None)
        S.loose=loose.Loose(V,C,1000.,TT+1.35)
    tl=TT+1.35+(t-TT-1.35)*1.42 if t>TT+1.35 else t; still,fl,u=S.loose.split(tl)          # the border is gone when the hole stands open
    # the painted page as one texture
    S.camera(0,80,0,Te.VK); S.sun=(.5,.5)
    with S.group(keep=True) as pg:
        page(S,'bare',0,0,1.,paper=None); still.S=S; still.draw(1.,0,0,1.)
        with S.group(keep=True) as m: S.sprite(S.sq,0,0,sx=1920/8,sy=1080/8)
        with S.group(keep=True) as g: q,dy=world_pic(S,12.7,1.); night(S,12.7,q,.9)
        S.layer(g,mask=m['tex']); frame(S,0,0,1.,0,1.,.5)
        Wd.tower(S,12.7,0,1.,'front')
        Wd.ring(S,np.array(C),1000.,0,360,6.2,1.2,1.)
    sh=11*math.exp(-a*2.2)+5*st['buck']*(1-st['flood']); shake=(sh*math.sin(t*67)*math.cos(t*23),sh*math.cos(t*59)*math.sin(t*31)); z=zoom3(t); cy=keys(t,[(TT,80),(TT+3.4,60),(22.0,8),(22.9,-10)]); cam=(0.,cy,z,shake)
    S.camera(0,cy,0,z); S.shake=shake; S.sprite(S.table,0,80,w=5200,bright=.30*(1-.4*st['buck']),tint=(.9,.85,1.))
    S.tear.draw(S,pg,cam,st); 
    # what stands on the tower stays in front of the light
    k=smooth(prog(t,TT+.3,TT+2.6)); d=1-.60*k; S.tear.add_rays(S,.05+.17*k); S.camera(0,cy,0,z); S.shake=shake; Wd.tower(S,12.7,0,d,'back',0.,shaft=False)
    S.loose.fly(S,tl,fl,u,dark=.42*k)
    hl=st['r0']; S.points([[C[0],C[1]]],[[hl*3.0,hl*1.0]],(.8,.68,1.05,1.),blend='add') if a>0 else None
    q,fa,ey=act3(p); w=.75+.42*k; up=smooth(prog(p,21.75,22.6)); Wd.contact(S,-150,112,190*(1+.3*up),30,.6*(1-.7*up)); d2=1-(.42-.32*smooth(prog(t,19.6,20.6)))*k
    with S.group(keep=True) as g: Wd.fool(S,t,keys(p,[(TT+.12,-112),(TT+.35,-160,ease_out),(20.375,-160),(20.625,-142)]),114+3*math.sin(p*17)*k-58*up,372,pose=q,face=fa,swap=dict(eyes=ey),sleeves='front' if 19.6<p<20.6 else 'behind',wind=w,dim=(d2*.95,d2*.84,d2*.98),eyes=.3,rot=keys(p,[(TT+.12,4),(TT+.35,-9),(20.375,-9),(20.625,-3)])-14*up)
    S.layer(g)
    if k>.02:                                          # the light of the rift falls on him, from the point outwards
        with S.group(keep=True) as h: S.points([[C[0]-20,C[1]-30]],[[330,330]],(.95*k,.42*k,1.15*k,1.),blend='add'); S.points([[C[0]+10,C[1]-190]],[[260,300]],(.12*k,.62*k,.95*k,1.),blend='add')
        S.layer(h,mask=g['tex'],blend='add')
    Wd.compass(S,t,C,-21+20*k+2*math.sin(p*13)*k,None,gl=.8,sc=1.08,open_=42)
    Wd.tower(S,12.7,0,d,'front'); S.tear.add_rays(S,0.,.45*st['flood'])
    S.post.update(vig=.4*(1-st['flood']),vcol=(.22,.14,.24),bloom=.38-.18*k+.3*st['flood'],paper=(.45-.27*k)*(1-st['flood']),grain=.022*(1-prog(t,22.4,22.8)),fade=smooth(prog(t,22.3,22.86)),fcol=(0xED/255,0xE3/255,1.),sharpen=.12,expo=1+.9*math.exp(-a*9))
def draw(S,t):
    if t<TM: shot1(S,t)
    elif t<TT: shot2(S,t)
    else: shot3(S,t)
