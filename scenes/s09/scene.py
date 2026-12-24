"""s09 THE RITUAL. 0-12.6 the wheels of heaven, the Fool, the circle that is too big; 12.6-16.9 the point and the hole, close; 16.9-23 the page tears."""
from kit import *
from kit.page import *
import numpy as np, math, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import world as Wd, macro, tear as Te, loose, king as Kg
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
    ecl=smooth(prog(t,3.3,4.1))*(1-.62*smooth(prog(t,7.2,9.2))); Wd.sky(S,t,q,ang,dim=dim,ecl=ecl); Wd.planets(S,t,q,pang(t),dim); dy=ramp(t,1.7,4.5,860,0,smoother); Wd.city(S,t,dy*.62,dim); Wd.tower(S,t,dy,dim,'back',0.)
    return q,dy
def night(S,t,q,a=1.):
    """evening the light: dark outside, warm behind the Fool"""
    S.shader('uniform vec2 q; uniform float zm,a; uniform vec2 c; vec4 image(vec2 p){ vec2 w=vec2(p.x*540.,-p.y*540.)/zm+c; float r=length((w-q)*vec2(.80,1.)); float k=smoothstep(260.,1000.,r); float b=smoothstep(180.,560.,w.y); return vec4(.045,.022,.05,clamp(k*.56+b*.22,0.,.70)*a); }',dict(q=q,zm=S.cam[3],c=(S.cam[0],S.cam[1]),a=a))
def fool_pose(t):
    """(free right arm and head, (shin, thigh, upper body))"""
    p=step(t)
    P=lambda **k:k
    up=P(armR=-112,foreRo=-34,head=12,crest=-12,b1=-3,b2=3,b3=-10); hold=P(armR=-34,foreRo=-46,head=0,b1=0,b2=0,b3=2); stab=P(armR=-92,foreRo=-24,head=-3,crest=16,b1=16,b2=-24,b3=11); push=P(armR=-104,foreRo=-34,head=10,crest=-14,b1=3,b2=-5,b3=-5)
    q=keys(p,[(0,hold),(3.6,hold),(4.0,add(hold,dict(b1=9,b2=-12,b3=12,head=-8))),(4.35,up),(4.85,add(up,dict(b3=-4,head=4))),(5.0,stab,ease_in),(5.5,stab),(5.9,hold),(6.25,add(hold,dict(b3=8,b1=6,b2=-7))),(6.6,push,ease_out),(7.4,push),(8.4,add(push,dict(b3=9))),(9.6,push),(10.8,add(push,dict(b3=-4,armR=-12))),(11.9,add(push,dict(b1=6,b2=-8,b3=10,armR=20,head=-6))),(12.0,add(push,dict(b3=-7,armR=-22,head=10)),ease_in)])
    if 7.35<p<12.: w=smooth(prog(p,7.35,8.))*(1-smooth(prog(p,11.6,12.))); c=math.radians(pen(p)[1]+sweep(p)); q=add(q,dict(b3=8*w*math.cos(c),b2=-3*w*math.cos(c),head=-8*w*math.cos(c),armR=26*w*math.sin(c)))     # he leans after the pen, the free arm conducts
    q=dict(add(q,dict(armR=4*math.sin(p*5),head=2*math.sin(p*3.1)) if t<12 else {})); return q,(q.pop('b1'),q.pop('b2'),q.pop('b3'))
def lift_(t): return keys(step(t),[(0,34),(3.9,34),(4.35,86),(4.85,92),(5.0,0,ease_in)])
def fool_here(S,t,dy=0,dim=(1.,.95,.88),wind=1.):
    f=pick(t,[(0,'power'),(4.35,'cruel'),(5.0,'concentrate'),(5.9,'power'),(7.0,'mad'),(11.3,'cruel'),(12.0,'power')]); Wd.contact(S,-108,112+dy,190,30,.75)
    lf=lift_(t); pn=pen(t); lean=-21+keys(step(t),[(0,-2),(4.0,-2),(4.85,-8),(5.0,0,ease_in)]); C=(Wd.CP[0],Wd.CP[1]+dy)
    if lf<2: Wd.contact(S,C[0]+14,C[1]+5,60,12,.6)
    a=0. if pn is None else math.radians(pn[1]+sweep(t)); W=None if pn is None else (C[0]+pn[0]*math.cos(a),C[1]+pn[0]*math.sin(a)); kw=dict(gl=.5,sc=1.08,lift=lf if pn is None else 0.,open_=42); behind=W is not None and math.cos(a)<-.02
    if behind: Wd.compass(S,t,C,lean,W,part='B',**kw)          # on his side the drawing leg passes behind him, never across his face
    q,bd=fool_pose(t); g,along=Kg.on_leg(C,lean,keys(step(t),[(0,.58),(4.0,.58),(4.35,.50),(4.85,.50),(5.0,.70),(5.5,.70),(5.9,.66)]),1.08,kw['lift']); sw=dict(eyes='gold') if f=='concentrate' else None
    (L,_),B=Kg.king(S,t,-96,114+dy,372,pose=q,face=f,swap=sw,bend=bd,capes=((-57,.9,.84),(-83,.70,.72)),wind=wind,dim=dim,eyes=.25,gl=g,gripL=True)
    Wd.compass(S,t,C,lean,W,part='A' if behind else 'AB',**kw); Kg.fist(S,L if np.hypot(L[0]-g[0],L[1]-g[1])>9 else g,dim=dim,along=along)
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
def tear_state(t):          # first the peel, then the flames, then the leaves; every flap is open at 20.2, the open hole is held until 22.2
    j=np.arange(Te.NJ); st0=TT+np.array([.55,.40,.18,.0,.05,.25,.45,.62]); L=np.array([1000*ease_io(prog(t,a,a+.62),1.6) for a in st0]); L=L*(1+.02*np.sin(j*3)); w=np.array([keys(t,[(a,5.),(a+.5,18.),(a+1.6,48.)]) for a in st0]); g=np.array([330*ease_out(prog(t,a+.55,a+1.5),2) for a in st0]); sH=TT+.62+.72*np.array([1.15,.66,.22,.0,.34,.78,1.35]); H=np.array([1000*ease_io(prog(t,a,a+1.66),1.7) for a in sH]); cu=np.array([.35+.65*smooth(prog(t,a,a+1.4)) for a in sH])
    return dict(lip=1-.45*smooth(prog(t,TT+2.6,TT+4.)),glo=.30+.70*smooth(prog(t,TT+.7,TT+2.2)),L=L,w=w,g=g,H=H,curl=cu,buck=smooth(prog(t,TT+1.4,TT+4.)),amb=.86-.44*smooth(prog(t,TT+.1,TT+3.2)),rift=.42+.44*smooth(prog(t,TT+.5,TT+3.)),r0=keys(t,[(TT,26),(TT+1.4,70),(TT+3,150)]),wr=8+13*prog(t,TT+.8,TT+2.2),flood=smooth(prog(t,22.28,22.80)),pow=keys(t,[(TT,.80),(18.8,.80),(19.7,1.04),(22.2,1.0),(22.7,1.35)]),rr=keys(t,[(TT,470.),(20.4,540.),(22.15,600.),(22.8,2600.,ease_in)]),halo=keys(t,[(TT,0.),(18.2,0.),(19.0,.45),(20.6,.62),(21.4,.90)]))
_zt=np.arange(TT,23.01,1/240); _zv=np.interp(_zt,[TT,17.2,17.55,18.1,18.5,19.,19.6,20.6,21.3,22.15,22.5,22.9],[-.16,-.42,-.80,-.42,0,.42,.53,.42,.13,.07,.5,1.3]); _zl=math.log(.94)+np.concatenate([[0],np.cumsum(_zv)[:-1]/240])
def zoom3(t): return math.exp(np.interp(t,_zt,_zl))          # near him; back with the running rips until the whole page is seen; then one long push that ends near him
def seq(p,L,tr=.25):
    """held poses: each stays until tr before the next begins"""
    k=[]
    for i,(a,q) in enumerate(L):
        k.append((a,q,ease_out) if i else (a,q))
        if i+1<len(L) and L[i+1][0]-tr>a+.01: k.append((L[i+1][0]-tr,q))
    return keys(p,k)
def act3(p):
    """bent over the hole; thrown back, the arm before his face; cowers; the pull has his cape, he braces his heels and holds the crown; it lets go; he straightens, opens his arms and lifts his chin"""
    K=lambda **k:k
    over =K(x=-112,b1=16,b2=-16,b3=36,head=-6,crest=20,lx=30,ly=-176,rx=-52,ry=-228,cl=52,c1=-34,c2=-50)
    fling=K(x=-150,b1=8,b2=-20,b3=-34,head=6,crest=-30,lx=58,ly=-318,rx=-104,ry=-262,cl=96,c1=-92,c2=-112)
    cower=K(x=-170,b1=27,b2=-44,b3=-8,head=-16,crest=16,lx=52,ly=-306,rx=-92,ry=-232,cl=74,c1=-66,c2=-84)
    tugA =K(x=-164,b1=-30,b2=-34,b3=12,head=-5,crest=-24,lx=12,ly=-378,rx=-112,ry=-262,cl=112,c1=74,c2=92)
    tugB =K(x=-140,b1=-22,b2=-46,b3=20,head=-12,crest=-34,lx=20,ly=-374,rx=-108,ry=-292,cl=124,c1=64,c2=84)
    tugC =K(x=-122,b1=-38,b2=-22,b3=2,head=1,crest=-28,lx=8,ly=-380,rx=-116,ry=-240,cl=104,c1=82,c2=100)
    drop =K(x=-124,b1=16,b2=-24,b3=14,head=-4,crest=6,lx=62,ly=-300,rx=-78,ry=-210,cl=66,c1=20,c2=34)
    rise =K(x=-128,b1=5,b2=-9,b3=3,head=8,crest=0,lx=86,ly=-268,rx=-84,ry=-214,cl=56,c1=-14,c2=-26)
    open_=K(x=-132,b1=6,b2=-12,b3=-13,head=20,crest=-16,lx=106,ly=-352,rx=-112,ry=-232,cl=70,c1=-34,c2=-54)
    q=seq(p,[(TT,over),(17.375,fling),(18.125,cower),(18.75,tugA),(19.25,tugB),(19.75,tugC),(20.375,drop),(20.75,rise),(21.25,open_),(22.25,add(open_,dict(b3=-3,head=3,ly=-6)))])
    tr=keys(p,[(TT,.4),(17.25,.4),(17.375,1.),(20.25,1.),(20.375,.12),(23,.12)]); f=pick(p,[(0,'wonder'),(17.25,'shock'),(18.125,'worry'),(18.75,'shock'),(20.375,'worry'),(20.75,'wonder')]); e=pick(p,[(0,'goldwide'),(18.125,'closed'),(18.75,'goldwide')])
    if abs(p-20.875)<.01: e='closed'                                # he blinks once before he looks up
    return add(q,dict(b3=2.4*tr*math.sin(p*11),b1=1.5*tr*math.sin(p*17),head=2.5*tr*math.sin(p*14+1),c1=5*tr*math.sin(p*9))),f,e,tr
def shot3(S,t):
    st=tear_state(t); C=Wd.CP; p=step(t); a=t-TT
    if not hasattr(S,'loose'):
        S.camera(0,80,0,Te.VK)
        with S.group(): V=page(S,'ivy',0,0,1.,paper=None)
        S.loose=loose.Loose(V,C,1000.,TT+1.35)
    tl=TT+1.35+(t-18.72)*1.92; still,fl,u=S.loose.split(tl)          # the border is gone when the hole stands open
    # the painted page as one texture
    S.camera(0,80,0,Te.VK); S.sun=(.5,.5)
    with S.group(keep=True) as pg:
        page(S,'bare',0,0,1.,paper=None); still.S=S; still.draw(1.,0,0,1.)
        with S.group(keep=True) as m: S.sprite(S.sq,0,0,sx=1920/8,sy=1080/8)
        with S.group(keep=True) as g: q,dy=world_pic(S,12.7,1.); night(S,12.7,q,.9)
        S.layer(g,mask=m['tex']); frame(S,0,0,1.,0,1.,.5)
        Wd.tower(S,12.7,0,1.,'front')
        Wd.ring(S,np.array(C),1000.,0,360,6.2,.50,1.)
    sh=11*math.exp(-a*2.2)+5*st['buck']*(1-st['flood']); shake=(sh*math.sin(t*67)*math.cos(t*23),sh*math.cos(t*59)*math.sin(t*31)); z=zoom3(t); u_=prog(math.log(z/WIDE),0,1.11); cy=80-152*u_; cx=-62*u_; cam=(cx,cy,z,shake); st['hc']=(-128.-cx,-62.-cy)
    S.camera(cx,cy,0,z); S.shake=shake; S.sprite(S.table,0,80,w=5200,bright=.30*(1-.4*st['buck']),tint=(.9,.85,1.))
    S.tear.draw(S,pg,cam,st); S.camera(cx,cy,0,z); S.shake=shake
    if t<18.1: Wd.ring(S,np.array(C),1000.,0,360,6.2,1.,1-smooth(prog(t,17.3,18.05)),col=(1.50,.86,.27))          # his own line still burns until the paper gives way along it
    # what stands on the tower stays in front of the light
    k=smooth(prog(t,TT+.3,TT+2.6)); d=1-.46*k; S.tear.add_rays(S,.05+.17*k); S.camera(cx,cy,0,z); S.shake=shake; Wd.tower(S,12.7,0,d,'back',0.,shaft=False)
    S.loose.fly(S,tl,fl,u,dark=.42*k)
    hl=st['r0']; S.points([[C[0],C[1]]],[[hl*3.0,hl*1.0]],(.8,.68,1.05,1.),blend='add') if a>0 else None
    q,fa,ey,pull=act3(p); x,y=q['x'],114.; Wd.contact(S,x-4,112,190,30,.6); d2=1-.26*k*(1-smooth(prog(t,18.8,20.8))); dm=(d2*.98,d2*.90,d2*.96)
    if 18.75<=p<20.3:                                 # his heels scrape over the floor
        g=np.random.default_rng(int(p*8)).random((14,4)); S.points(np.stack([x+20-70*g[:,0],y+4-16*g[:,1]],1),3+5*g[:,2],(.62,.50,.40,.55))
    with S.group(keep=True) as g:
        front=17.25<p<20.7; (Lh,Rh),B=Kg.king(S,t,x,y,372,pose=dict(head=q['head'],crest=q['crest']),face=fa,swap=dict(eyes=ey),bend=(q['b1'],q['b2'],q['b3']),capes=((q['c1'],.95,.88),(q['c2'],.72,.74)),wind=.35+.75*pull,wave=.5+.7*pull,dim=dm,eyes=.3,gl=Kg.Bend(x,y,372,q['b1'],q['b2'],q['b3'])((x+q['lx'],y+q['ly'])),gr=Kg.Bend(x,y,372,q['b1'],q['b2'],q['b3'])((x+q['rx'],y+q['ry'])),gripR=True,front=front)
        al=Kg.held(S,t,Rh,q['cl']-18.7,f=.80,sc=.72,open_=23); Kg.fist(S,Rh,dim=dm,along=al)
    S.layer(g)
    if k>.02:                                          # the light of the rift falls on him, from the point outwards
        with S.group(keep=True) as h: S.points([[C[0]-20,C[1]-20]],[[260,210]],(.30*k,.17*k,.40*k,1.),blend='add'); S.points([[C[0]+30,C[1]-230]],[[250,320]],(.12*k,.44*k,.66*k,1.),blend='add')
        S.layer(h,mask=g['tex'],blend='add')
    Wd.tower(S,12.7,0,d,'front'); S.tear.add_rays(S,0.,.45*st['flood'])
    S.post.update(vig=.4*(1-st['flood']),vcol=(.22,.14,.24),bloom=.38-.18*k+.3*st['flood'],paper=(.45-.17*k)*(1-st['flood']),grain=.022*(1-prog(t,22.4,22.8)),fade=smooth(prog(t,22.42,22.87)),fcol=(0xED/255,0xE3/255,1.),sharpen=.12,expo=1+.9*math.exp(-a*9))
def draw(S,t):
    if t<TM: shot1(S,t)
    elif t<TT: shot2(S,t)
    else: shot3(S,t)
