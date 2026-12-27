"""The running jokes of the chaos as ONE cast (research/pass3/chaos_plan.md, sections 2 and 3). Every one of them is the same person in every scene and has an ending in s18 or s19.

    from kit import gags
    gags.setup(S,'knitter goose')            # in setup(): loads the pictures before the first frame (without names: all; without the call: loaded when first drawn)
    gags.knitter(S,x,y,h,t,'knit',rows=9)    # in draw()

THE SAME FOR ALL
  x,y   where the feet stand (or the seat, the hem, the nail: said at each one).  h = height of the figure in stage units, as in the tables of the plan.
  t     scene time. Everybody moves at 8 poses a second by themselves.
  flip  False: looks to the RIGHT. True: to the left. For everybody, whatever the old picture did.
  rot   degrees, clockwise.  z depth.  seed: other small tremble.
  u     0..1, how far a small story inside a state has gone (lift the hem, sink, open). Without u the state runs in a loop.
  **fx  goes to Stage.sprite: opacity tint sat bright contrast flat flatcol shadow ... For haze use flat and flatcol. Ribbons (scarf, rope, goose neck, door leaf, sinking cloth) follow opacity, tint, bright, flat only; red threads only opacity.
  Each function returns a dict of points in stage units (hands, needles ...), to hang something on.
The dict of points comes back in the same units you gave, so the next thing can hang on it.
They are at work. Nobody looks into the lens, nobody laughs.

knitter(S,x,y,h,t,state,rows=8,to=None,line=None)     y = the seat. h = seat to crown of the head
  'knit'   sits and knits; rows = how much scarf hangs from the needles (in stitches of the needle's thickness; 0 to 60)
  'fly'    A3: upside down through the air, knits, looks at his stitches; scarf and ball stream away along wind=(dx,dy)
  'slide'  V7: leans back and slides, knitting; give line=[points] for the scarf behind him (round the spire: gags.wound)
  'hold'   R13: holds the scarf out in both hands, towards the long neck
  'pull'   P3: knits with a red thread that comes from to=(x,y), the Fool's cuff; it jerks at every stitch
  'empty'  P3, before: no wool left, he looks at the bare needles
  'lap'    last page: hands in the lap, needles stuck in the ball beside him
scarf(S,line,w,t,length=None,wave=0)      the red knitting as a ribbon along any line of points; length cuts it off; w = width. hang(x,y,L,t) makes a line that hangs down
wound(S,axis,r,w,turns,k=1)               scarf wound round a neck, a spire, a pole: axis = [points] from below to above, r = half thickness (number or list)
longneck(S,x,y,h,t,state,scarf=0..1)      'shiver' R13 | 'warm' last page, scarf wound from bottom to top. scarf = how far it reaches
wool(S,x,y,d,t,roll=0)                    the ball. thread: kit.page.thread(S,points,width=)  (the same red silk as in s17 to s19)

official(S,x,y,h,t,state,u=None)
  'stop'   staff held across, the next one has to wait | 'let' staff up, one may pass | 'count' stop, let, stop: one passes every 2 s
  'stand'  staff on the ground | 'point' to the end of the queue | 'walk' | 'look' looks back over his shoulder | 'shoes' bows and moves the shoes with his staff | 'roll' u: rolls up his rope, coil over the arm
queue(S,line,h,t,state,n=None,ropes=True,move=0,shoes=None,look=None,first=0,gap=.62)      line = [points] FROM THE FRONT to the end
  'stand'  waiting, shifting from foot to foot | 'turn' u 0..1: all turn round, one after another from the front | 'walk' they go forward in order, v units a second counted from t=0 (give the time since they set off), and are gone at the front of the line
  move     moved up by so many places (1.0 = one place; animate it 0 to 1) | shoes=k: at place k stand the empty shoes (their man is missing); shoes_u 0..1 = pushed up one place, by official(...,'shoes') | look=x: all turn to that x
rope(S,a,b,h,t)   two posts and the red rope between them.   shoes(S,x,y,w,t)

umbrella(S,x,y,h,t,state,u=None)          h = height when shut; open it is .67 h high and .72 h wide
  'fly'    A6 first: eye wide open | 'drop' eye shut, falls like a stone (you move it) | 'stand' shut, blinks | 'hop' hops on its one leg (you move x with gags.hop_x)
  'feel'   Y10: puts out its hand to feel for rain, looks up | 'under' R14: under its toadstool | 'dry' P11: hand out, nothing | 'open' u 0..1 opens: shut, half, open | 'turn' open and turning | 'hold' last page: open, trembles, does it anyway
goose(S,x,y,h,t,state)                    h = standing height with the neck up
  'graze'  V3 | 'hiss' neck up, beak open, at the sky | 'stand' | 'walk' K1, unimpressed | 'run' Y14, R22: chases, neck low | 'swim' y = water line | 'family' swims with three goslings and a very small devil behind
  water=(r,g,b) colour of the river for the rings round them; water=None: no rings (on bare paper: the last page)
  goslings alone: gosling(S,x,y,h,t,'walk'|'swim')
door(S,x,y,h,t,state,u=None)              the porter with the door. h = his height; the door is 1.12 h
  'lift'   V8: u lifts it out of the wall | 'try' opens it, shuts it, is pleased | 'carry' walks off with it on his back | 'run' R16 | 'hang' tries to put it back in | 'hold' P10: holds it open for others | 'down' K6: puts it down
doorpiece(S,x,y,h,t,open=0..1,eye=0..1,rot=0,frame=True)     the door alone (x,y = middle of the sill). K6 eye at the keyhole: eye=1, h large enough. s18: rot=-9, leaning
house(S,x,y,h,t,door=False)               the crooked house of s02 with a black hole for a door, or whole.  Its door is at gags.HOUSE_DOOR (fractions of the picture)
nest(S,x,y,h,t,state,u=None)
  'sit'    Y3: the one with horns, sits as the others sit (h = the bird) | 'look' turns its head | 'eggs' Y11: wings spread over the eggs in the nest | 'ark' R18: on the roof of the dovecote, wings against the sparks (h = tower with bird)
  'crack'  K2: u 0..1 the egg cracks, a chick with two small horns looks out | 'chick' alone | 'house' last page: at the door of the little house, the chick beside it (x,y = where the thread holds the house, h = house)
cloth(S,x,y,h,t,state,u=None)
  'walk'   A8, V12, Y12, R23: step by step, at its own pace (you move x with gags.cloth_x) | 'stand' | 'lift' P12: u lifts the hem at the front; nobody inside | 'sink' K10: u, sinks and lies flat | 'flat'
  'line'   last page: freshly washed on the line, two claws below (x,y = middle of the line, h = cloth with claws)
child(S,x,y,h,t,state)                    the painted child of s04, grey.  'stand' A12 | 'turned' V10, head turned | 'near' K11, looks at him (to the right, or flip) | 'reach' | red=True: its own colour

washerman(S,x,y,h,t,state)                'hang' pegs something on, arms up | 'feel' S1: feels the sheet, waits | 'take' takes it down | 'carry' with the basket
washing(S,a,b,h,t,items,k=1)              the line from a to b with items from 'shirt sheet cap robe imp cloth none' ; 'imp' = a small devil pegged by the ears, content. h = height of a sheet
painter(S,x,y,h,t,state,canvas,sitter=None)     canvas 'valley' | 'fire' V11 | 'sitter' R17 | 'healed' s18, with the hairy one in the corner.  state 'paint' | 'chin' R17: one finger, please lift your chin | 'look'
  easel(S,x,y,h,canvas) alone.   sitter(S,x,y,h,t,state) on his tub: 'pose' | 'chin' lifts it | holds in both bellies
broom(S,x,y,h,t,state,heap=None)          'sweep' (heap 'gold'|'stars'|'straw') | 'wait' P6 waits for the other half to lift its foot | 'look' R24 looks at his broom | 'left' 'right' K3 looks round | 'under' K3: u, lifts the edge of the page and sweeps the star under it
sun(S,x,y,h,t,state,u=None)               x,y = its middle, h = the face without rays.  'up' | 'hide' V1: u pulls the cloud over its face like a blanket | 'patch' S2: round patch of fresher blue, and the nail | 'crooked' s18: on its nail again, a little crooked, eyes shut | 'dizzy' R1
fish(S,x,y,h,t,state,u=None)              'walk' A10, with the bucket on its head | 'file' three of them, the last with the bucket | 'toe' R5: tries the water | 'pour' u: empties the bucket | 'sit' floats off in the bucket (y = water line, water= as at the goose) | 'bucket' s18: the bucket alone
sow(S,x,y,h,t,state,u=None,riders=1)      h = the sow without rider.  'run' 3e, R4 (riders=2) | 'stand' | 'turn' K7: u, the rider turns his head, very slowly | rider(S,x,y,h,t,'vine') last page: he sits in the vine, faces forwards and does not like it
rabbits(S,x,y,h,t,state,u=None)           R21: two play cards behind a window by candlelight; x,y = foot of the window, h = its height.  'play' | 'look' one looks out | 'curtain' u: draws the curtain.   card(S,x,y,h,t) K4: turns in the air
Best sizes: 25 to 400. Limits: the horned bird 250, sow 250, the ones in the queue 170 (small pictures).
Pictures: assets/cut/gags/ (made by scenes/t_gags/bake.py). Look at docs/cast/gags.jpg and research/pass3/img/gags_test.mp4. Real pictures behind all of them; needles, scarf, door, umbrella's eye and arm, broom, window and nest are drawn by us."""
import json,math,os
import numpy as np
from .motion import step,clamp,lerp,smooth,prog,pick,keys,add,rnd,rnds,back_out,ease_in,ease_out,walk
from .puppet import Puppet,mat
from .page import thread
A='assets/cut/gags/'; CA='assets/cut/cast/'; TAU=2*math.pi; sin,cos=math.sin,math.cos
HOUSE_DOOR=(225/1098,560/838,60/1098,280/838)          # middle x, middle y, width, height of the hole, as fractions of the house picture
RIGS=dict(knitter=[A+'knitter'],longneck=[CA+'neck'],official=[A+'official'],door=[A+'porter'],goose=[A+'goose'],cloth=[CA+'cloak_one'],washerman=[CA+'laundry',CA+'sulker'],painter=['assets/cut/s02/cast4/painter',CA+'sitter'],broom=[CA+'stocking'],fish=[A+'fish'],sow=[A+'sow',A+'rider'],rabbits=[CA+'rabbit',CA+'rabbit_horn'])
# ================================================================ helpers
def _P(S,path):
    c=S.__dict__.setdefault('gags_',{})
    if path not in c: c[path]=Puppet(S,path)
    return c[path]
def setup(S,names=None):
    names=list(RIGS)+['queue','umbrella','nest','child','sun'] if names is None else names.split() if isinstance(names,str) else names
    for n in names:
        for p in RIGS.get(n,[]): _P(S,p)
        d=dict(washerman='cloth',broom='',knitter='',official='',painter='easel',rabbits='window').get(n,n); d=os.path.join(A,d) if d else A
        if os.path.isdir(d): [S.tex(f'{d}/{f}'.replace('\\','/')) for f in os.listdir(d) if f.endswith('.png') and f[0]!='_']
def _fx(h,fx,**kw):
    """paper shadow that fits the size"""
    k=clamp(h/420,.12,2.4); return {**dict(shadow=.38,shadow_off=(5*k,8*k),shadow_blur=max(2.,9*k),edge=.85),**kw,**fx}
def _tint(fx): b=fx.get('bright',1.); return tuple(max(0.,a*b) for a in fx.get('tint',(1,1,1)))
def _mesh(S,fx,img,G,shade=None,**k):
    """a warped picture that understands bright, tint, opacity and the haze of flat/flatcol"""
    o=fx.get('opacity',1.); f=fx.get('flat',0.); S.mesh(img,G,shade,tint=_tint(fx),opacity=o,**k)
    if f>0:
        key='gags_white_'+str(img)
        if key not in S.__dict__.setdefault('gags_w',{}): from PIL import Image; a=np.asarray(Image.open(img).convert('RGBA')).copy(); a[...,:3]=255; S.gags_w[key]=S.tex(a,key=key)
        S.mesh(S.gags_w[key],G,None,tint=tuple(fx.get('flatcol',(0,0,0))),opacity=f*o,**k)
def _strip(S,img,P,w,per,z,fx,u0=0.,shade=None,shadow=None,rows=2,v=(0.,1.)):
    """a ribbon along points P (n,2). w: width (number or n values). per: how many units along the line one whole picture covers"""
    P=np.asarray(P,float)
    if len(P)<2: return
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]
    if s[-1]>per and len(P)>2 and u0==0 and shade is None and np.ndim(w)==0:          # longer than the picture: begin it again
        i=0
        while i<len(P)-1: j=min(len(P)-1,max(i+1,int(np.searchsorted(s,s[i]+per*.985)))); _strip(S,img,P[i:j+1],w,per,z,fx,1e-6,None,shadow,rows,v); i=j
        return
    T=np.gradient(P,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); w=np.broadcast_to(np.asarray(w,float),(len(P),)); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]/per+u0; V=np.linspace(-.5,.5,rows)
    G=P[None]+N[None]*(V[:,None]*w[None])[...,None]; uv=np.stack([np.broadcast_to(s[None],(rows,len(P))),np.broadcast_to(np.linspace(*v,rows)[:,None],(rows,len(P)))],-1); k=fx.get('opacity',1.); sh=fx.get('shadow',.3) if shadow is None else shadow; o=fx.get('shadow_off',(4,7))
    if sh>0:
        for a_,m_ in((.55,.6),(1.,.4)): S.mesh(img,G+np.array(o)*a_,z=z,uv=uv,tint=(.02,.01,.02),opacity=sh*k*m_)
    _mesh(S,fx,img,G,None if shade is None else np.broadcast_to(np.asarray(shade,float)[None],(rows,len(P))),z=z,uv=uv)
def line_(P,d=6.,smoothing=True):
    """points -> an even, smooth line"""
    from .page import resample
    return np.asarray(resample([tuple(q) for q in P],d,smoothing),float)
def cut(P,L0,L1):
    """the part of a line between two lengths"""
    P=np.asarray(P,float); s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; L1=min(L1,s[-1]); 
    if L1<=L0: return P[:1]
    q=np.r_[L0,s[(s>L0)&(s<L1)],L1]; return np.stack([np.interp(q,s,P[:,i]) for i in(0,1)],1)
class _Board:
    """a prop drawn with its own px, standing at x,y"""
    def __init__(s,S,x,y,k,rot=0,flip=False,squash=1.,z=0,fx=None): s.S,s.z,s.fx,s.k=S,z,fx or {},k; s.M=mat(x,y,rot,k*(-1 if flip else 1)*(2-squash),k*squash)
    def put(s,img,X,Y,ax,ay,rot=0,sx=1.,sy=1.,**fx): s.S.sprite_m(s.S.tex(img),s.M@mat(X,Y,rot,sx,sy,ax,ay),z=s.z,**{**s.fx,**fx})
    def pt(s,X,Y): v=s.M@np.array([X,Y,1.]); return float(v[0]),float(v[1])
def _quad(S,img,Q,z,fx,shade=1.,n=5):
    """a picture on four corners (tl,tr,br,bl)"""
    tl,tr,br,bl=[np.array(q,float) for q in Q]; u=np.linspace(0,1,n)[None,:,None]; v=np.linspace(0,1,n)[:,None,None]; G=(tl*(1-u)+tr*u)*(1-v)+(bl*(1-u)+br*u)*v; o=np.array(fx.get('shadow_off',(4,7))); k=fx.get('opacity',1.)
    if fx.get('shadow',0)>0: S.mesh(img,G+o,z=z,tint=(.02,.01,.02),opacity=fx['shadow']*.7*k)
    _mesh(S,fx,img,G,np.full((n,n),shade),z=z)
def _solve(P,x,y,H,pose,**k): return P.solve(x,y,H,pose,**k)
def _blink(p,seed=0,every=3.1): return (p+seed*.77)%every<.13
# ================================================================ the knitter and his scarf
def hang(x,y,L,t,sway=.12,n=14,push=0.,seed=0):
    """a line that hangs down from x,y; push leans it (wind)"""
    p=step(t); u=np.linspace(0,1,n); return [(x+L*(push*v*v+sway*v**1.5*sin(p*2.1+seed-v*2.2)),y+L*v*(1-.28*abs(push)*v)) for v in u]
def scarf(S,line,w,t=0,length=None,start=0.,wave=0.,fringe=True,z=0,shade=True,**fx):
    fx=_fx(w*5,fx); P=line_(line,max(2.,w*.22))
    if wave: s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; T=np.gradient(P,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; P=P+np.stack([-T[:,1],T[:,0]],1)*(wave*np.clip(s/(w*4),0,1)*np.sin(s/(w*2.1)-step(t)*7))[:,None]
    P=cut(P,start,1e9 if length is None else start+length)
    if len(P)<3: return dict(end=tuple(P[-1]))
    d=P[-1]-P[-3]; a=math.degrees(math.atan2(d[1],d[0]))-90
    if fringe: S.sprite(A+'fringe.png',P[-1][0]-d[0]*.3,P[-1][1]-d[1]*.3,w=w*.98,rot=a,anchor=(.5,.03),z=z,**{**fx,'edge':0})
    s=np.r_[0,np.cumsum(np.hypot(*np.diff(P,axis=0).T))]; T=np.gradient(P,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; sd=1.0-.16*np.clip(-(T[:,0]*.5-T[:,1]*.1),0,1)+.05*np.sin(s/(w*1.7)) if shade else None; per=w*25.6; i=0; n=len(P)          # one picture = 25.6 widths; longer ones start again
    while i<n-1:
        j=int(np.searchsorted(s,s[i]+per*.985)); j=max(i+1,min(n-1,j)); _strip(S,A+'scarf.png',P[i:j+1],w,per,z,fx,shade=None if sd is None else sd[i:j+1]); i=j
    return dict(end=tuple(P[-1]))
def wool(S,x,y,d,t=0,roll=0.,z=0,**fx): S.sprite(A+'wool.png',x,y-d*.46,h=d,rot=roll,z=z,**_fx(d*2,fx,edge=0))
def wound(S,axis,r,w,turns,k=1.,t=0,z=0,slope=.55,tail=None,**fx):
    """bands across the front of something round; the hidden half behind it is simply not drawn. k = how much of it is on already"""
    X=line_(axis,4.); s=np.r_[0,np.cumsum(np.hypot(*np.diff(X,axis=0).T))]; L=s[-1]; R=np.interp(s/L,np.linspace(0,1,len(np.atleast_1d(r))),np.atleast_1d(r).astype(float)) if np.ndim(r) else np.full(len(s),float(r)); at=lambda q:np.array([np.interp(q,s,X[:,0]),np.interp(q,s,X[:,1])]); fx=_fx(w*5,fx)
    n=turns*clamp(k); i=0; end=tuple(at(0))
    while i<n-1e-6:
        f=min(1.,n-i); c=(i+.5)/turns*L; a=at(max(0,c-3)); b=at(min(L,c+3)); T=(b-a)/max(1e-6,np.hypot(*(b-a))); N=np.array([-T[1],T[0]]); N=N if N[0]>0 else -N; rr=float(np.interp(c,s,R)); q=np.linspace(-1,-1+2*f,12); C=at(c); bow=(1-q*q)*w*.28
        P=C[None]+N[None]*(q*rr*1.05)[:,None]+T[None]*((q*slope*w*.5)-bow)[:,None]; _strip(S,A+'scarf.png',P,w*(1-.34*np.abs(q)**3),w*25.6,z,fx,u0=.03*i+.02,shade=1.08-.42*np.abs(q)**2.2); end=tuple(P[-1]); i+=1
    if tail and n>0: scarf(S,[end,(end[0]+tail*.10,end[1]+tail*.4),(end[0]+tail*.04,end[1]+tail)],w,t,z=z,**fx)
    return dict(end=end)
def knitter(S,x,y,h,t,state='knit',rows=8,to=None,line=None,wind=(-1.,.35),flip=False,rot=0,z=0,seed=5,u=None,ball=True,**fx):
    P=_P(S,A+'knitter'); p=step(t); H=h*1.52; fx=_fx(h,fx); f=-1 if flip else 1; b=(p*2.)%1; k=1 if b<.5 else -1          # one stitch every half second
    ro=rot+(180 if state=='fly' else 0); lean=dict(slide=-16,fly=6,empty=4,lap=-3).get(state,4); calm=state in('lap','empty'); q=0 if calm else 1
    pose=dict(root=(lean*.5,0,0),torso=lean+1.2*sin(p*1.7),head=(16 if state!='hold' else 4)+(4*k*q),armL=-42,foreL=-48+5*k*q,armR=22,foreR=-88-6*k*q,thigh=4,shin=-4 if state!='fly' else 26*sin(p*3))
    if state=='fly': pose['thigh']=-10+6*sin(p*3.1)
    if state=='hold': pose.update(armL=-112,foreL=-2,armR=-76,foreR=-10+2*sin(p*2),head=-6,torso=6)
    if state=='slide': pose.update(shin=-34,thigh=-14)
    if state=='lap': pose.update(armL=-31,foreL=0,armR=34,foreR=-40,head=3+2*sin(p*.8))
    if state=='empty': pose.update(head=20+3*(int(p*2)%2),foreR=-96,foreL=-52)
    if state=='pull': pose['foreR']=-88-16*(b<.25); pose['torso']=lean-4*(b<.25)
    face=dict(hold='calm',empty='worry',lap='calm',slide='concentrate').get(state,'concentrate'); M=P.solve(x,y,H,pose,flip=flip,rot=ro,seed=seed,t=t); hR=P.point(M,'foreR',178,248); hL=P.point(M,'foreL',206,318); s=H/P.h; mx,my=(hR[0]+hL[0])/2,(hR[1]+hL[1])/2; w=max(2.,h*.115); st=h*.052          # width of the scarf, one row
    down=1.
    def ndl(front):
        for i,(hx,hy) in enumerate((hL,hR)):
            a=(-34+12*k*q if i==0 else 214-12*k*q); a=a if not flip else 180-a; a+=ro; L=h*.42; c=math.radians(a); S.sprite(A+'needle.png',hx-cos(c)*L*.42,hy-sin(c)*L*.42,w=L,rot=a,anchor=(.03,.5),z=z,**{**fx,'edge':0})
    pts=None
    if state in('knit','fly','slide','pull') and rows>0:
        L=rows*st; tip=(mx,my+h*.02)
        if state=='fly': wl=math.hypot(*wind); dx,dy=wind[0]/wl,wind[1]/wl; pts=[(tip[0]+dx*L*v-dy*L*.13*v*sin(p*5-v*5+seed),tip[1]+dy*L*v+dx*L*.13*v*sin(p*5-v*5+seed)) for v in np.linspace(0,1,12)]
        elif line is not None: pts=[tip]+[tuple(q_) for q_ in line]
        else: knee=(x+f*h*.52,y-h*.10); pts=[tip,(tip[0]+f*h*.03,my+(knee[1]-my)*.55),(knee[0],knee[1])]+hang(knee[0]+f*h*.07,knee[1]+h*.12,max(h*.1,L),t,.05,8,seed=seed)
    P.draw(x,y,H,t=t,pose=pose,face=face,flip=flip,rot=ro,z=z,seed=seed,hide=('armR','foreR','armL','foreL') ,**fx)
    out=dict(needles=(mx,my),handL=hL,handR=hR,seat=(x,y))
    if ball and state in('knit','fly','slide'):
        bx,by=(x-f*h*.52,y+h*.02) if state!='fly' else (x-wind[0]*h*.9,y-h*.5-wind[1]*h*.9); bx,by=out['ball']=(bx,by)
        thread(S,[(mx,my),((mx+bx)/2,max(my,by)+h*.10 if state!='fly' else (my+by)/2+h*.1),(bx,by-h*.10)],width=max(1.6,h*.018),z=z,shadow=.2,fray=False); wool(S,bx,by,h*.24,t,roll=(p*90 if state=='fly' else 8*k),z=z,**fx)
    if pts is not None: scarf(S,pts,w,t,length=rows*st,z=z,**fx)
    if state=='hold': L=max(h*.2,rows*st); out['end']=scarf(S,[(x+f*h*.10,y-h*.05),(x+f*h*.20,y-h*.30),(mx-f*h*.16,my+h*.10),(mx,my-h*.02),(mx+f*h*.13,my+h*.03)]+[(mx+f*h*(.18+.03*sin(p*2-v*2)),my+h*.08+L*.5*v) for v in(.3,.65,1.)],w,t,z=z,**fx)['end']
    if state=='pull' and to is not None:
        j=h*.03 if b<.25 else -h*.0; thread(S,[(mx,my),((mx+to[0])/2,(my+to[1])/2+h*(.03 if b<.25 else .16)),(to[0]+(j if to[0]<mx else -j),to[1])],width=max(1.8,h*.020),z=z,shadow=.3,fray=False)
    if state!='lap' and state!='hold': ndl(0)
    P.draw(x,y,H,t=t,pose=pose,face=face,flip=flip,rot=ro,z=z,seed=seed,hide=('pelvis','thigh','shin','torso','head'),**fx)
    if state=='lap':
        bx,by=x-f*h*.52,y+h*.02; wool(S,bx,by,h*.24,t,z=z,**fx); [S.sprite(A+'needle.png',bx,by-h*.14,w=h*.42,rot=a,anchor=(.92,.5),z=z,**{**fx,'edge':0}) for a in(68,112)]; out['ball']=(bx,by)
    return out
def longneck(S,x,y,h,t,state='shiver',scarf=0.,flip=False,z=0,seed=2,**fx):
    P=_P(S,CA+'neck'); p=step(t); fx=_fx(h,fx); n=int(p*8); j=(1 if n%2 else -1) if state=='shiver' else 0; H=h*1.0; pose=dict(neckB=-3+2.2*j,neckA=2-3.2*j,head=-4+4.5*j,legL=2.2*j,legR=-2.2*j,tail=12*j) if state!='warm' else dict(neckB=-3+1.2*sin(p*1.5),neckA=2,head=-6+2*sin(p*1.5),tail=6*sin(p*3))
    fl=not flip; M=P.draw(x+j*h*.004,y,H,t=t,pose=pose,face='sad' if state=='shiver' else 'happy',flip=fl,z=z,seed=seed,**fx); B=P.parts; a=P.point(M,'neckB',*B['neckB']['pivot']); m=P.point(M,'neckA',*B['neckA']['pivot']); q=P.point(M,'head',*B['head']['pivot']); ax=[a,((a[0]+m[0])/2,(a[1]+m[1])/2),m,((m[0]+q[0])/2+(q[1]-m[1])*0,(m[1]+q[1])/2),q]
    out=dict(axis=ax,head=q,r=[h*.045,h*.030,h*.026])
    if scarf>0: g=globals(); out['end']=wound(S,ax,[h*.050,h*.033,h*.029],h*.052,11,scarf,t,z=z,slope=.22,tail=h*.16 if scarf>.9 else None,**fx)['end']
    return out
# ================================================================ the queue and its official
def official(S,x,y,h,t,state='stand',u=None,flip=False,z=0,rot=0,seed=3,**fx):
    P=_P(S,A+'official'); p=step(t); fx=_fx(h,fx); f=-1 if flip else 1; H=h; arm=0.; sa=0.; pose=dict(head=2*sin(p*1.3),root=(0,0,0)); up=0.
    if state=='count': v=p%2.; state='stop' if v<1.25 else 'let'; pose['head']=8 if .9<v<1.25 else 0
    if state=='stop': arm,sa=14,84+2*sin(p*2)
    elif state=='let': arm,sa=-22,-6
    elif state=='stand': arm,sa=6,0
    elif state=='point': arm=-8+4*(int(p*4)%2); sa=None
    elif state=='walk': a=sin(p*1.6*TAU); pose['root']=(3*a,0,-abs(a)*14); arm,sa=4-5*a,4*a
    elif state=='look': arm,sa=6,0; pose['head']=(-6,0,0,-1,1)
    elif state=='shoes': v=(p*.5)%1 if u is None else u; pose['root']=(14,0,0); pose['head']=14; arm,sa=30,58-26*smooth(clamp((v-.4)/.3))
    elif state=='roll': arm,sa=10+12*sin(p*9),None
    pose['arm']=arm; M=P.solve(x,y,H,pose,flip=flip,rot=rot,seed=seed,t=t); hd=P.point(M,'arm',158,34); L=h*.98
    if sa is not None: c=dict(shoes=.44,stop=.34).get(state); S.sprite(A+'staff.png',hd[0],hd[1] if c else (hd[1]+(y-hd[1])*0),h=L,rot=f*sa+rot,anchor=(.5,c if c else clamp(1-(y-hd[1])/L,.2,.7)),z=z,**{**fx,'edge':0})
    P.draw(x,y,H,t=t,pose=pose,flip=flip,rot=rot,z=z,seed=seed,**fx)
    if state=='roll':
        v=(p*.25)%1 if u is None else u; n=int(2+5*v); w=max(1.5,h*.028)
        for i in range(n): r=h*(.050+.008*i); a=np.linspace(0,TAU,22); _strip(S,A+'rope.png',np.stack([hd[0]-f*h*.05+r*.62*np.cos(a),hd[1]+h*.07+r*np.sin(a)],1),w,w*25,z,fx,shadow=.15)
        if v<.97: _strip(S,A+'rope.png',line_([(hd[0]-f*h*.05,hd[1]+h*.14),(hd[0]+f*h*.05,y-h*.10),(hd[0]+f*h*(.25+.6*(1-v)),y+h*.01)],h*.03),w,w*25,z,fx)
    return dict(hand=hd,head=P.point(M,'head',95,180))
def rope(S,a,b,h,t=0,z=0,posts=(True,True),sag=.22,w=None,**fx):
    """h = height of a post"""
    fx=_fx(h*2,fx,edge=0); w=w or max(1.5,h*.085); T=lambda q:(q[0],q[1]-h*.86); A0,B0=T(a),T(b); u=np.linspace(0,1,12); d=math.hypot(b[0]-a[0],b[1]-a[1]); P=np.stack([A0[0]+(B0[0]-A0[0])*u,A0[1]+(B0[1]-A0[1])*u+4*min(sag*h,d*.22)*u*(1-u)*(1+.06*sin(step(t)*3))],1)
    for q,o in zip((a,b),posts):
        if o: S.sprite(A+'post.png',q[0],q[1],h=h,anchor=(.5,.99),z=z,**fx)
    _strip(S,A+'rope.png',P,w,w*25.6,z,fx)
def shoes(S,x,y,w,t=0,flip=False,z=0,**fx): S.sprite(A+'official/shoes.png' if os.path.exists(A+'official/shoes.png') else A+'shoes.png',x,y,w=w,anchor=(.5,.93),flip=flip,z=z,**_fx(w,fx))
_ORDER=[0,1,2,3,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23]
def queue(S,line,h,t,state='stand',n=None,ropes=True,move=0.,shoes=None,shoes_u=0.,look=None,first=0,gap=.62,u=None,v=None,z=0,seed=0,**fx):
    c=S.__dict__.setdefault('gags_',{}); c.setdefault('queue',json.load(open(A+'queue/queue.json'))) if 'queue' not in c else 0; Q=c['queue']; p=step(t); X=line_(line,max(2.,h*.1)); s=np.r_[0,np.cumsum(np.hypot(*np.diff(X,axis=0).T))]; L=s[-1]; g=gap*h; n=int(L/g)+1 if n is None else n; at=lambda q:(float(np.interp(q,s,X[:,0])),float(np.interp(q,s,X[:,1]))); sm=globals()['shoes']; F=_fx(h,fx); T=p if u is None else u; adv=(v or h*.55)*p if state=='walk' else move*g; put=[]
    for i in range(n):
        q=i*g-adv
        if q<-g*.05 or q>L+g*.6 and state=='walk': continue
        k=_ORDER[(i+first)%len(_ORDER)]; x,y=at(clamp(q,0,L)); a,b=at(max(0,q-g*.3)),at(min(L,q+g*.3)); left=a[0]<b[0]; put.append((y,i,k,x,left))
    PH=h*.62
    if ropes:
        T_=np.gradient(X,axis=0); m=max(1,int(L/(h*1.9))); ps=[at(L*i/m) for i in range(m+1)]; steep=abs(X[-1][1]-X[0][1])>abs(X[-1][0]-X[0][0])*1.2; d=(h*.42,0) if steep else (0,h*.17); [rope(S,(a[0]-d[0],a[1]-d[1]),(b[0]-d[0],b[1]-d[1]),PH,t,z,(True,i==m-1),**fx) for i,(a,b) in enumerate(zip(ps,ps[1:]))]
    for y,i,k,x,left in sorted(put):
        H=h*Q[k][0]; ax=Q[k][1]; sx=1.; fl=left
        if look is not None: fl=x>look
        if state=='turn': w=clamp((T*(n*.35+4)-i*.35)/4*2,0,2)-1; w=int((w+1)*2.99)/2.99-1; fl=left if w<0 else not left; sx=max(.18,abs(w))
        if shoes is not None and i==shoes: sm(S,x+(-1 if left else 1)*shoes_u*g,y,h*.42,t,flip=fl,z=z,**fx); continue
        r=1.6*sin(p*1.1+i*2.3); hop=0.
        if state=='walk' or 0<(move%1)<1 and move>0: a=sin(p*1.5*TAU+i*1.9); r=4*a; hop=abs(a)*h*.05
        elif rnd('qh',i,int(p*1.2))<.10: hop=h*.03
        S.sprite(A+f'queue/q{k:02d}.png',x,y-hop,h=H,rot=r,anchor=(ax if True else .5,.985),flip=fl,sx=sx,z=z,**F)
    if ropes: [rope(S,(a[0]+d[0],a[1]+d[1]),(b[0]+d[0],b[1]+d[1]),PH,t,z,(True,i==m-1),**fx) for i,(a,b) in enumerate(zip(ps,ps[1:]))]
    return dict(front=at(0),end=at(min(L,(n-1)*g)),place=lambda i:at(clamp(i*g-adv,0,L)))
# ================================================================ the umbrella that fears rain
def hop_x(t,rate=1.5,stride=60.): v=step(t)*rate; i=math.floor(v); return stride*(i+smooth(clamp((v-i)/.6)))
def umbrella(S,x,y,h,t,state='stand',u=None,flip=False,rot=0,z=0,seed=7,**fx):
    p=step(t); fx=_fx(h,fx); K=h/1373; V=A+'umbrella/'; j=rnds(-1,1,seed,p); sq=1.; dy=0.; eye='open'; op=0.; arm=None; ro=rot+.7*j; el=0.
    if state=='hop': v=(p*1.5)%1; dy=-sin(math.pi*min(1,v/.62))*h*.16 if v<.62 else 0; sq=.86 if v>=.62 else 1.05; ro+=6*(1 if v<.62 else -.3)
    if state=='fly': ro+=14*sin(p*3.4)
    if state=='drop': eye='shut'; ro=rot
    if state=='feel': arm=-6 if (p%2)<1.4 else 8; eye='worry'
    if state=='dry': arm=-4+3*(int(p*4)%2); eye='worry' if p%2<1 else 'open'
    if state in('turn','hold'): op=1.
    if state=='open': op=clamp(u if u is not None else (p%2.5)/1.); 
    if state=='hold': ro=rot+1.6*(1 if int(p*8)%2 else -1); eye='shut' if (p%4)<2.2 else 'worry'
    if state=='under': eye='worry' if (p%3)<2 else 'shut'; S.sprite(V+'toadstool.png',x+h*.10*(1 if flip else -1),y+h*.02,h=h*1.50,anchor=(.5,.99),z=z,**fx)
    if state in('stand','fly','turn','open','dry') and _blink(p,seed): eye='shut'
    B=_Board(S,x,y+dy,K,ro,flip,sq,z,fx); el=0
    B.put(V+'leg.png',0,0,120,418); fold=op<.34; half=.34<=op<.72; top=-405          # the pole goes up from the calf
    if fold: B.put(V+'pole.png',20,top+14,22,420,sx=.8,sy=.40); c=(20,-468)
    elif half: B.put(V+'pole.png',20,top+14,22,420,sy=.75); c=(20,-560)
    else: B.put(V+'pole.png',20,top+14,22,420,sy=.75); c=(20,-655)
    def hand():
        if arm is None: return
        B.put(V+'arm.png',26,c[1]-100,26,84,rot=arm,sx=1.25,sy=1.25,edge=0)
    if fold:
        hand(); B.put(V+'shut.png',c[0],c[1]+10,80,905); B.put(V+f'eye_{eye}.png',c[0]+4,c[1]-300,120,85,sx=.78,sy=.86,shadow=0,edge=0)
        if arm is not None and state!='x': B.put(V+'arm.png',36,c[1]-96,26,84,rot=arm,sx=1.25,sy=1.25,edge=0)
    elif half: B.put(V+'half.png',c[0],c[1]+130,389,560,sy=.98); B.put(V+f'eye_{eye}.png',c[0],c[1]-150,120,85,sx=1.0,sy=1.0,shadow=0,edge=0)
    else:
        v=cos(p*3.6) if state=='turn' else 1.; s_=(1 if v>=0 else -1)*max(.84,.84+.16*abs(v)) ; B.put(V+'open.png',c[0],c[1]+60,525,250,sx=s_,sy=1.14)
        e=sin(p*3.6)*250 if state=='turn' else 0.
        if state!='turn' or cos(p*3.6)>-.1: B.put(V+f'eye_{eye}.png',c[0]+e+30,c[1]-58,120,85,sx=.95*max(.25,abs(cos(e/330.))),sy=.95,shadow=0,edge=0)
    return dict(top=B.pt(*(c[0],c[1]-(890 if fold else 420 if half else 200))),hand=B.pt(400,c[1]-140),rim=(B.pt(-490,c[1]+20),B.pt(480,c[1]+20)))
# ================================================================ the goose
_GN={'stand':((104,-232),-2,(-.32,-.9),(.10,-1.)),'walk':((92,-228),-2,(-.32,-.9),(.08,-1.)),'graze':((-176,338),-72,(-1.05,-.10),(-.9,.25)),'hiss':((24,-262),32,(-.40,-.9),(.40,-.95)),'run':((-216,2),-4,(-1.05,-.10),(-.62,-.55)),'swim':((106,-206),-2,(-.35,-.9),(.12,-1.))}          # where the head sits, how it is turned, how the neck leaves the body and enters the head
def goose(S,x,y,h,t,state='stand',flip=False,rot=0,z=0,seed=1,kid=False,u=None,rate=1.,water=(.30,.42,.50),**fx):
    if state=='family': return _family(S,x,y,h,t,flip,z,seed,water,**fx)
    P=_P(S,A+'goose'); p=step(t)*rate+seed*.37; H=h*.86; fx=_fx(h,fx,edge=.5); (hx,hy),hr,k0,k1=_GN[state]; pose={}; face=None; sg=-1 if flip else 1          # the painted one looks left; so flip is turned round here
    if state=='walk': a=sin(p*1.25*TAU); pose=dict(root=(3.2*a,0,-8*abs(a)),legN=22*a,legF=-22*a); q=((p*1.25*2)%1); hx-=26*(1-2*abs(q-.5)); hr+=2*a
    elif state=='run': a=sin(p*2.6*TAU); pose=dict(root=(-5+4*a,0,-20*abs(a)),legN=34*a,legF=-34*a); hx+=12*a; face='hiss'
    elif state=='graze': v=(p*1.1)%1; hy-=26*(1 if v<.25 else 0); hx+=14*sin(int(p*1.1)*2.1); hr+=6*(v<.25); pose=dict(root=(-3,0,0))
    elif state=='hiss': v=int(p*8)%2; hx-=10*v; hy-=6*v; hr+=3*v; face='hiss'; pose=dict(root=(4,0,0))
    elif state=='swim': pose=dict(root=(1.2*sin(p*2),0,3*sin(p*2.2))); hx-=8*(.5+.5*sin(p*2.6))
    else: hr+=4*(1 if p%3<1.2 else -1)*(p%3>.6); hx+=3*sin(p*1.3)
    if kid: hy=hy*.42+(30 if state!='graze' else 150); hx=hx*.8+18; pose['root']=(*(tuple(pose.get('root',(0,0,0)))+(0,0,0))[:3],.80,1.06)
    yy=y if state!='swim' else y+h*.31; ms=dict(flip=not flip,rot=rot,seed=seed,t=t); M=P.solve(x,yy,H,pose,**{**ms,'flip':flip is False}); o=json.load(open(A+'goose/rig.json')) if 0 else P.rig; bM=M['body']; W=lambda X,Y:(float(bM[0]@[X,Y,1.]),float(bM[1]@[X,Y,1.])); s=H/P.h; low=state in('graze','run'); b0=np.array([170.,130.] if low else [116.,66.]); h0=np.array([hx,hy],float); L=np.hypot(*(h0-b0)); u_=np.linspace(0,1,22)[:,None]; c0=b0+np.array(k0)*L*.42; c1=h0-np.array(k1)*L*.36
    C=(1-u_)**3*b0+3*(1-u_)**2*u_*c0+3*(1-u_)*u_*u_*c1+u_**3*h0; N=np.array([W(*q) for q in C]); wd=np.interp(u_[:,0],[0,.12,.35,.75,1],[190,170,128,102,92] if low else [176,150,116,96,92])*(1.12 if kid else 1.)*s
    if state=='swim': cr=(0,0,1,.72); hide=('legN','legF','head')
    else: cr=None; hide=('head',)
    pf=dict(body=dict(crop=cr)) if cr else None
    def nk():          # the strip: head end = top of the picture. v runs across, so turn it
        T=np.gradient(N,axis=0); T/=np.maximum(np.hypot(*T.T),1e-6)[:,None]; Q=np.stack([-T[:,1],T[:,0]],1); R=np.linspace(-.5,.5,5); sd=1 if flip is False else -1; G=N[:,None]+Q[:,None]*(R[None,:,None]*wd[:,None,None])*sd; uv=np.stack(np.meshgrid(np.linspace(.0,1.,5),1-u_[:,0]*.99),-1); _mesh(S,fx,A+'goose/neck.png',G,np.broadcast_to(np.array([.90,1.,1.03,1.,.86])[None],(22,5)),z=z,uv=uv)
    if fx.get('shadow',0)>0 and state!='swim': _strip(S,A+'goose/neck.png',N+np.array(fx['shadow_off']),wd*.8,1e6,z,{**fx,'tint':(.03,.02,.02),'bright':1,'flat':0,'opacity':fx['shadow']*.6*fx.get('opacity',1)},shadow=0,v=(.4,.6))
    (nk() if low else None); P.draw(x,yy,H,t=t,pose=pose,flip=flip is False,rot=rot,z=z,seed=seed,hide=hide,parts_fx=pf,**(fx if state!='swim' else {**fx,'shadow':0})); (None if low else nk()); d=(N[-1]-N[-3]); hd=P.rig['parts']['head']; piv=hd['pivot']; kk=s*(1.28 if kid else 1.); f=-1 if flip is False else 1; S.sprite_m(S.tex(A+f"goose/{'head_hiss' if face else 'head'}.png"),mat(N[-1][0],N[-1][1],(hr+(pose.get('root',(0,))[0]))*f+rot,kk*f,kk,piv[0],piv[1]),z=z,**{**fx,'shadow':fx.get('shadow',0)*.5})
    if state=='swim': _ripple(S,x,y,h*1.0,t,z,water,fx,seed)
    return dict(head=tuple(N[-1]))
def _ripple(S,x,y,w,t,z,water,fx,seed=0):
    """the water in front of a swimmer: a few painted strokes in its colour. water=None: draw your own"""
    if water is None: return
    p=step(t); k=fx.get('opacity',1.); n=9; q=p*.8+seed
    for j,(dy,g,a) in enumerate(((0.,.72,1.),(.022,1.75,.9),(.075,1.45,.7),(.13,1.6,.5))):          # a dark line under it, then light rings that run outward
        m=16; v=np.linspace(-1,1,m); e=1.+.16*j+.05*sin(q*3+j); X=x+v*w*.60*e; Y=y+w*dy+w*.014*np.sin(v*9+q*5+j*2)-w*.05*j*v*v*.5; S.mesh(_dot(S),np.stack([np.stack([X,Y-w*.010],1),np.stack([X,Y+w*.010],1)]),z=z,uv=np.stack([np.stack([(v+1)/2,np.full(m,.12)],1),np.stack([(v+1)/2,np.full(m,.88)],1)]),tint=tuple(min(1.,c*g) for c in water),opacity=a*k)
YEL=dict(tint=(1.22,1.02,.50),sat=1.)
def gosling(S,x,y,h,t,state='walk',flip=False,z=0,seed=1,**fx): return goose(S,x,y,h*1.35,t,state,flip=flip,z=z,seed=seed,kid=True,rate=1.7,**{**YEL,**fx})
def _family(S,x,y,h,t,flip,z,seed,water,**fx):
    b=1 if flip else -1; g=[]          # b: behind her
    for i in(4,3,2,1):
        X=x+b*h*(.62+.46*i)
        if i<4: gosling(S,X,y+h*.02*i,h*.46,t+i*.31,'swim',flip=flip,z=z,seed=seed+i,water=water,**fx)
        else:
            p=step(t); F=_fx(h*.4,fx); S.sprite(A+'queue/q13.png',X,y+h*(.02*i+.012*sin(p*2.6)),h=h*.50,rot=2*sin(p*2.2),anchor=(.45,.42),crop=(0,0,1,.44),flip=flip,z=z,**F); _ripple(S,X,y+h*.02*i,h*.30,t,z,water,F,seed+9)
        g.append(X)
    r=goose(S,x,y,h,t,'swim',flip=flip,z=z,seed=seed,water=water,**fx); r['places']=g; return r
# ================================================================ the door
def doorpiece(S,x,y,h,t=0,open=0.,eye=0.,rot=0.,frame=True,flip=False,z=0,look=0.,inside=None,**fx):
    """x,y = middle of the sill, h = the frame. The hinge is on the left (flip: right). inside=(r,g,b): colour behind the open leaf, else one sees through"""
    fx=_fx(h,fx,edge=0); K=h/760; f=-1 if flip else 1; B=mat(x,y,rot,K*f,K); W=lambda X,Y:tuple((B@np.array([X,Y,1.]))[:2]); o=clamp(open)
    if inside is not None: S.sprite_m(S.tex(A+'door/leaf.png'),B@mat(-166,-712,0,1,1),z=z,flat=1,flatcol=inside,opacity=fx.get('opacity',1.))
    if eye>0 and o<.05: pass
    if frame: S.sprite_m(S.tex(A+'door/frame.png'),B@mat(-210,-760,0,1,1),z=z,**fx)
    a=o*math.radians(104); c,s_=cos(a),sin(a); w=332; x0=-166; X1=x0+w*c; d=s_*58; Q=[W(x0,-712),W(X1,-712-d*1.1),W(X1,0+d),W(x0,0)]; _quad(S,A+'door/leaf.png',Q,z,{**fx,'shadow':0 if o<.02 and frame else fx.get('shadow',.3)},shade=1.-.30*s_ if c>0 else .66)
    if eye>0:          # somebody behind the keyhole: white, a yellow ring, looks about
        ex,ey=x0+287*c,-712+388; v=pick(step(t)%3.,[(0,-1),(.9,0),(1.4,1),(2.2,0)]) if not look else look
        for dx,r_,col in((0,13,(.93,.86,.70,1)),(v*4.5,8.6,(.86,.55,.10,1)),(v*4.5,4.8,(.03,.02,.02,1))): X,Y=W(ex+dx,ey); S.points([(X,Y)],[(r_*2*K,r_*2*K)],(*col[:3],eye),z=z,img=_dot(S))
    return dict(hole=W(x0+287*c,-324),edge=(Q[1],Q[2]),hinge=(Q[0],Q[3]),top=W(0,-760),leaf=Q)
def _dot(S):
    y,x=np.mgrid[-1:1:64j,-1:1:64j]; a=np.clip((1-np.hypot(x,y))*16,0,1); return S.tex(np.dstack([np.full((64,64,3),255.),a*255]).astype(np.uint8),key='gags_dot')
def door(S,x,y,h,t,state='carry',u=None,flip=False,z=0,seed=4,rot=0,**fx):
    P=_P(S,A+'porter'); p=step(t); fx0=fx; fx=_fx(h,fx); f=-1 if flip else 1; D=h*1.12; pose={}; d=None; sw=0; U=lambda T:(p%T)/T if u is None else u; behind=True; X=x; Y=y
    if state in('carry','run'):
        r=1.15 if state=='carry' else 2.1; a=sin(p*r*TAU); am=13 if state=='carry' else 22; pose=dict(root=(6+2.5*a,0,-9*abs(a)),legB=am*a-6,legF=-am*a+8,arm=24+4*a,head=3*a+4); d=(x-f*h*(.17),y-h*.13-h*.016*abs(a),(-21+2.2*a)*f,0)          # on his back, higher than himself
    elif state=='lift': v=U(2.5); k=smooth(clamp(v/.7)); s_=2*sin(p*22)*(v<.7); pose=dict(root=(-9*k+s_,0,0),arm=10-10*k,head=-8*k,legF=-10*k); d=(x+f*h*(.46-.05*k),y-h*.12*k,(-9*k+s_*.6)*f,0); behind=False
    elif state=='try': v=U(3.); o=pick(v,[(0,0.),(.10,.25),(.16,.6),(.22,.9),(.50,.6),(.56,.25),(.62,0.)]); n=6*(1 if v>.7 and int(p*4)%2 else 0); pose=dict(arm=20-26*o,head=-6+n,root=(-2,0,0)); d=(x+f*h*.52,y,0,o); behind=False
    elif state=='hold': pose=dict(arm=6+1.5*sin(p*2),head=6*sin(p*1.1),root=(-3,0,0)); d=(x+f*h*.70,y,0,.62+.03*sin(p*1.3)); behind=True
    elif state=='hang': s_=sin(p*14); pose=dict(root=(5+1.5*s_,0,-5*abs(s_)),arm=4+5*s_,head=-6,legF=6*s_); d=(x+f*h*(.48+.03*s_),y-h*.05*abs(s_),(7*s_+3)*f,0); behind=False
    elif state=='down': v=U(2.); k=smooth(clamp(v/.6)); pose=dict(root=(10*(1-k),0,0),arm=16-10*k,head=6-10*k); d=(x+f*h*.52,y-h*.12*(1-k),(-10*(1-k))*f,0); behind=False
    M=P.solve(x,y,h,pose,flip=flip,rot=rot,seed=seed,t=t); r=None
    dr=lambda:doorpiece(S,d[0],d[1],D,t,open=d[3],rot=d[2]+rot,flip=flip,z=z,**fx0)
    if behind: r=dr()
    if behind: P.draw(x,y,h,t=t,pose=pose,flip=flip,rot=rot,z=z,seed=seed,**fx)
    else:          # he stands behind it, his hand comes round the edge
        P.draw(x,y,h,t=t,pose=pose,flip=flip,rot=rot,z=z,seed=seed,**fx); r=dr(); P.draw(x,y,h,t=t,pose=pose,flip=flip,rot=rot,z=z,seed=seed,hide=('body','legB','legF','head'),**{**fx,'shadow':fx['shadow']*.6})
    return dict(hand=P.point(M,'arm',178,22),door=r,sill=d[:2])
def house(S,x,y,h,t=0,door=False,flip=False,rot=0,z=0,**fx):
    """x,y = middle of its foot"""
    S.sprite('assets/plates/s02/house_done.png' if door else A+'door/house_nodoor.png',x,y,h=h,anchor=(.5,.97),flip=flip,rot=rot,z=z,**_fx(h,fx,edge=0)); w=h*1098/838; f=-1 if flip else 1; return dict(hole=(x+f*(HOUSE_DOOR[0]-.5)*w,y-(.97-HOUSE_DOOR[1])*h),size=(HOUSE_DOOR[2]*w,HOUSE_DOOR[3]*h))
# ================================================================ the nest
def _bird(S,B,X,Y,n,flip=False,k=1.,rot=0): B.put(A+f'nest/bird_{n}.png',X,Y,335 if n!='up' else 335,532 if n!='up' else 450,rot=rot,sx=k*(-1 if flip else 1),sy=k)
def _chick(S,x,y,h,t,z=0,rot=0,crop=None,flip=False,**fx): S.sprite(A+'nest/chick.png',x,y,h=h,anchor=(.5,.98),rot=rot,flip=flip,z=z,**({'crop':crop} if crop else {}),**_fx(h,fx,edge=0))
def nest(S,x,y,h,t,state='sit',u=None,flip=False,z=0,seed=2,rot=0,**fx):
    p=step(t); F=_fx(h,fx,edge=0); T=(p+seed)%4
    if state in('sit','look'): n='look' if state=='look' or 2.<T<2.7 else 'sit'; _Board(S,x,y,h/440,rot+(3 if 3.2<T<3.35 else 0),flip,1.,z,F).put(A+f'nest/bird_{n}.png',0,0,335,532); return {}
    if state=='eggs':
        B=_Board(S,x,y,h/520,rot,flip,1.,z,F); [B.put(A+'nest/egg.png',X,-70,85,200,rot=r,sx=.62,sy=.62) for X,r in((-150,-16),(-60,6),(40,-5),(140,14))]; B.put(A+'nest/nest.png',0,0,280,205,sx=.95,sy=.85); f=1 if int(p*3)%3 else 0; B.put(A+f"nest/bird_{'open' if f else 'up'}.png",0,-96,320,520 if f else 470,rot=-2); return {}
    if state=='ark':
        r=rot+3.2*sin(p*1.4); dy=h*.018*sin(p*1.8); B=_Board(S,x,y+dy,h/1020,r,flip,1.,z,F); B.put(A+'nest/dovecote.png',0,0,240,700,edge=.85); f=int(p*4)%2; [B.put(A+'nest/egg.png',X,-672,85,200,rot=q,sx=.42,sy=.42) for X,q in((-64,-10),(0,4),(60,12))]; B.put(A+f"nest/bird_{'open' if f else 'up'}.png",10,-700,320,520 if f else 470,sx=.72,sy=.72); return dict(top=B.pt(0,-1000))
    if state=='crack':
        v=(p%3)/3 if u is None else u; B=_Board(S,x,y,h/260,rot,flip,1.,z,F); w=3*(1 if int(p*8)%2 else -1) if v<.42 else 0
        if v<.30: B.put(A+'nest/egg.png',0,0,85,196,rot=w)
        elif v<.45: B.put(A+'nest/egg_crack.png',0,0,85,196,rot=w*1.4)
        else:
            k=back_out(clamp((v-.45)/.2)); S_=.46; S_=.56; B.put(A+'nest/chick.png',0,22-36*k,120,292,sx=S_,sy=S_,crop=(0,0,1,.80),rot=6*(1 if v>.8 else -.6)); B.put(A+'nest/egg_low.png',0,0,85,196); B.put(A+'nest/egg_top.png',-6,-112-36*k,85,120,rot=-14-6*(v>.7),sx=.86,sy=.86)
        return {}
    if state=='chick': _chick(S,x,y-(h*.05 if T<.4 and int(p*8)%2 else 0),h,t,z,rot,flip=flip,**fx); return {}
    if state=='house':
        r=rot+2.2*sin(p*TAU/4); S.sprite('assets/cut/s18/house0.png',x,y,h=h,rot=r,anchor=(.52,.06),z=z,**F); q=math.radians(r); W=lambda X,Y:(x+X*h*cos(q)-Y*h*sin(q),y+X*h*sin(q)+Y*h*cos(q)); a=W(-.10,.735); _Board(S,*a,h*.42/440,r,flip,1.,z,_fx(h*.42,fx,edge=0)).put(A+f"nest/bird_{'look' if 1<T<2.2 else 'sit'}.png",0,0,335,532); b=W(.02,.80); _chick(S,b[0],b[1]-(h*.02 if T<.5 and int(p*8)%2 else 0),h*.21,t,z,r,**fx); return dict(door=a)
# ================================================================ the one under the cloth
def cloth_x(t,rate=.8,stride=70.): v=step(t)*rate*2; i=math.floor(v); return stride*(i+smooth(clamp((v-i)/.75)))
def cloth(S,x,y,h,t,state='walk',u=None,flip=False,z=0,seed=6,rot=0,**fx):
    P=_P(S,CA+'cloak_one'); p=step(t); fx=_fx(h,fx); fl=not flip; f=-1 if flip else 1          # the scroll shows it looking left
    if state in('walk','stand'):
        a=sin(p*.8*TAU) if state=='walk' else 0; b=1.5*sin(p*1.1); M=P.draw(x,y,h,t=t,pose=dict(root=(1.8*a,0,-10*abs(a)),body=1.6*a,hood=5*a+b,clawL=15*a,foot=-15*a,clawR=8*a,train=9*sin(p*.8*TAU-.8)),flip=fl,rot=rot,z=z,seed=seed,**fx); return dict(M=M)
    img=A+'cloth/empty.png'; W,Hh,fx0,fy0=801.,1265.,366.,1300.; K=h/1290; ny,nx=22,16; U,V=np.meshgrid(np.linspace(0,1,nx),np.linspace(0,1,ny)); X=(U*W-fx0)*K; Y=(V*Hh-fy0+26)*K; sh=np.ones((ny,nx)); g=1 if fl is False else -1
    if state in('sink','flat'):
        k=1. if state=='flat' else clamp(u if u is not None else (p%4)/2.6); e=smooth(k); hgt=-Y/h; Y2=Y*(1-.84*e); wob=np.sin(V*9+seed)*np.sin(U*6)*.05*h*sin(math.pi*min(1,e*1.1)); X2=X*(1+.34*e)-g*0+.10*h*e*np.sin(V*3.2)+wob*1.0+np.sin(hgt*11)*.05*h*e; Y2+=np.sin(U*8+V*5)*.012*h*e; sh=1-.22*e*np.sin(V*20+U*4)**2-.05*e; X,Y=X2,Y2
    if state=='lift':
        k=clamp(u if u is not None else .5-.5*cos(p*1.6)); k=smooth(k); w=np.clip((V-.42)/.58,0,1)**1.3; s_=np.clip(1-U*1.25,0,1)**.8          # the hem at the front (the side it looks to) goes up
        bk=np.stack([x+g*X*.90,y+np.minimum(Y,0)*.97],-1); _mesh(S,fx,img,bk,np.full((ny,nx),.20),z=z); Y=Y-h*.52*k*w*s_; X=X+h*.10*k*w*s_*(1.-U); sh=1-.30*k*w*s_+.0
    G=np.stack([x+g*X,y+Y],-1)
    if rot: r=math.radians(rot); G=np.stack([x+(G[...,0]-x)*cos(r)-(G[...,1]-y)*sin(r),y+(G[...,0]-x)*sin(r)+(G[...,1]-y)*cos(r)],-1)
    if state=='line':
        H=h*.80; w=H*.97; s_=1.8*sin(p*TAU/4); 
        for d,q in((-1,0),(1,.4)): S.sprite(CA+('cloak_one/clawL.png'),x+d*w*.17,y+H*.90+h*.02,h=h*.21,rot=(26 if d<0 else -26),flip=d>0,anchor=(.8 if d<0 else .8,.12) if 0 else (.86,.1),z=z,**fx)
        S.sprite(A+'cloth/washed.png',x,y,h=H,rot=s_,anchor=(.5,.03),wave=(H*.018,H*.9,p*TAU/4*2,1),wave_pin='top',z=z,**{**dict(sat=.62,bright=.96),**fx,'edge':0}); [_peg(S,x+d*w*.44,y+H*.02,h*.07,z,fx) for d in(-1,1)]; return {}
    if fx.get('shadow',0)>0: S.mesh(img,G+np.array(fx['shadow_off'])*(1 if state!='flat' else .4),z=z,tint=(.02,.01,.02),opacity=fx['shadow']*.7*fx.get('opacity',1.))
    _mesh(S,fx,img,G,sh,z=z); return dict(hem=(float(G[-3,2,0]),float(G[-3,2,1])))
# ================================================================ the grey child
def child(S,x,y,h,t,state='stand',red=False,flip=False,z=0,seed=8,**fx):
    B='assets/cut/s18/wall_'; c='r' if red else 'g'; p=step(t); s=h/1330.; fx=_fx(h,fx,edge=0); bo,hd,hf,ti,ln=dict(stand=('still','o',0,0,0),turned=('still','see',1,-5,0),near=('awe','see',0,5,1.5),reach=('reach','see',0,4,-1)).get(state,('still','o',0,0,0)); fw=bool(hf)^flip
    if state=='near': bo='still'
    if _blink(p,seed,3.7): hd='shut'
    f=-1 if flip else 1; a=math.radians(ln*f); n=955*s; S.sprite(f'{B}{bo}_{c}.png',x,y,h=1400*s,anchor=(.5,1350/1400),rot=ln*f,flip=flip,sx=1.22,z=z,**fx); S.sprite(f'{B}h{hd}_{c}.png',x+sin(a)*n,y-cos(a)*n,h=630*s,anchor=(.5,.82),rot=(ln*.5+ti)*f,flip=not fw if hd=='see' and 0 else fw,z=z,**fx); return dict(head=(x+sin(a)*n,y-cos(a)*(n+300*s)))
# ================================================================ washing
def _peg(S,x,y,h,z,fx): S.sprite('assets/cut/s18/card0.png',x,y,w=h*.28,sy=1.7,tint=(.72,.50,.30),sat=0,z=z,**{k:v for k,v in fx.items() if k in('opacity','shadow','shadow_off','shadow_blur','flat','flatcol')})
def washerman(S,x,y,h,t,state='hang',u=None,flip=False,z=0,seed=3,thing='sheet',**fx):
    P=_P(S,CA+'laundry'); p=step(t); fx=_fx(h,fx); fl=not flip; a=sin(p*TAU/2); H=h*.94; q=dict(tail=9*sin(p*3.4),head=3*a,armL=3*a,armR=3*a); show=(); face='concentrate'
    if state=='feel': q=dict(tail=4*sin(p*1.4),head=-10,armL=-46+7*(int(p*2)%2),armR=0); face='worry'
    if state=='take': v=(p%1.5)/1.5; q['armL']=-46*smooth(clamp(v/.6)); q['armR']=-52*smooth(clamp(v/.6)); q['head']=4; face='tired'
    if state=='carry': b=sin(p*1.2*TAU); q=dict(legL=10*b,legR=-10*b,tail=12*sin(p*4),root=(0,0,-6*abs(b))); show=('basket',); face='tired'
    M=P.draw(x,y,H,t=t,pose=q,face=face,flip=fl,z=z,seed=seed,show=show,**fx); return dict(hands=(P.point(M,'armL',60,40),P.point(M,'armR',90,40)))
ITEMS=dict(sheet=('assets/cut/s18/sheet.png',1.),robe=('assets/cut/s18/robe_s.png',1.45),cap=('assets/cut/cast/hat_grey.png',.42),straw=('assets/cut/cast/hat_straw.png',.36))
def washing(S,a,b,h,t,items='shirt cap sheet imp robe',k=1.,z=0,sag=None,wind=1.,seed=0,**fx):
    p=step(t); fx=_fx(h,fx); L=math.hypot(b[0]-a[0],b[1]-a[1]); sag=L*.045 if sag is None else sag; Q=lambda v:(a[0]+(b[0]-a[0])*v,a[1]+(b[1]-a[1])*v+4*(sag+sag*.12*sin(p*1.6))*v*(1-v)); S.mesh(A+'rope.png',np.stack([np.array([Q(i/16) for i in range(17)])+[0,o*h*.010] for o in(-1,1)]),z=z,tint=(.80,.82,.74),opacity=fx.get('opacity',1.)); I=items.split() if isinstance(items,str) else items; n=len(I); out=[]; ww=np.array([dict(sheet=1.0,shirt=.80,cap=.5,straw=.5,robe=.8,imp=.62,cloth=1.1,none=.6).get(q,.8) for q in I]); vc=(np.cumsum(ww)-ww/2)/ww.sum()
    for i,q in enumerate(I):
        v=float(vc[i]); X,Y=Q(v); out.append((X,Y)); w_=2.6*wind*sin(p*TAU/4*2-i*.9+seed)
        if q=='none' or i>=n*k+1e-6: continue
        if q=='imp':          # pegged by both ears, content
            P=_P(S,CA+'sulker'); H=h*1.35; M0=P.solve(0,0,H,{},jitter=0); e=[P.point(M0,'earL',90,40),P.point(M0,'earR',150,40)]; hx=(e[0][0]+e[1][0])/2; hy=min(e[0][1],e[1][1]); r=w_*1.2; c,s_=cos(math.radians(r)),sin(math.radians(r)); P.draw(X-(hx*c-hy*s_),Y-(hx*s_+hy*c),H,t=t,pose=dict(earL=22,earR=-22,head=4,legs=0),face='happy',rot=r,z=z,seed=4,jitter=.3,**fx); [_peg(S,X+(ex-hx)*.9,Y+h*.02,h*.12,z,fx) for ex,_ in e]; continue
        if q=='cloth': cloth(S,X,Y,h*1.15,t,'line',z=z,**fx); continue
        img,s=('assets/cut/s18/sheet.png',.62) if q=='shirt' else ITEMS[q]; g=dict(tint=(1.7,1.25,.95),sat=.25) if q=='shirt' else {}
        S.sprite(img,X,Y-h*.02,h=h*s,rot=w_,anchor=(.5,.02),wave=(h*.022,h*1.2,p*TAU/2+i,1),wave_pin='top',z=z,**{**fx,**g}); wd=h*s*S.tex(img).size[0]/S.tex(img).size[1]
        if q=='shirt': [S.sprite(img,X+d*wd*.42,Y+h*.06,h=h*.36,w=None,rot=w_-d*24,anchor=(.5,.05),sx=.62,z=z,**{**fx,**g}) for d in(-1,1)]
        [_peg(S,X+d*wd*(.40 if q in('sheet','shirt') else .12),Y+h*.02,h*.12,z,fx) for d in(-1,1)]
    return dict(places=out)
# ================================================================ the painter and her sitter
def easel(S,x,y,h,canvas='valley',flip=False,z=0,**fx):
    """x,y = foot between its legs"""
    S.sprite('assets/cut/s02/easel_4.png' if canvas=='valley' else A+f'easel/{canvas}.png',x,y,h=h,anchor=(.62,.985),flip=flip,z=z,**_fx(h,fx))
def painter(S,x,y,h,t,state='paint',canvas='valley',sitter=None,flip=False,z=0,seed=3,**fx):
    P=_P(S,'assets/cut/s02/cast4/painter'); p=step(t); F=_fx(h,fx); f=-1 if flip else 1; easel(S,x+f*h*.44,y+h*.02,h*1.04,canvas,flip,z,**fx); q=dict(torso=1.2*sin(p*1.05),head=3*sin(p*1.05),pot=1.5*sin(p*2)); v=(p*1.)%1
    if state=='paint': q['foreR']=-24+(18*v if v<.5 else 18*(1-v)); q['head']+=4*(v<.5)
    if state=='chin': q['foreR']=-44-14*(1 if (p%1.)<.5 else 0); q['head']-=10
    if state=='look': q['foreR']=22; q['torso']-=4; q['head']=-9-5*(int(p*2)%2)
    if sitter is not None: sitter_(S,x+f*h*sitter,y,h*.92,t,'chin' if state=='chin' else 'pose',flip=not flip,z=z,**fx)
    M=P.draw(x,y,h,t=t,pose=q,flip=flip,z=z,seed=seed,**F); hd=P.point(M,'foreR',318,42)
    if state!='chin':
        a=math.radians(-20); L=h*.10; T=lambda k:(hd[0]+f*cos(a)*L*k,hd[1]+sin(a)*L*k); S.sprite(A+'needle.png',*T(-.5),w=L*1.6,rot=-20 if not flip else 200,anchor=(.0,.5),tint=(.62,.42,.28),z=z,shadow=0)
    return dict(hand=hd)
def sitter_(S,x,y,h,t,state='pose',flip=False,z=0,seed=1,**fx):
    P=_P(S,CA+'sitter'); p=step(t); F=_fx(h,fx); S.sprite(CA+'tub.png',x,y+h*.012,w=h*.29,anchor=(.5,1),z=z,**F); br=(p%3.); hold=br<2.4; q=dict(armL=-4,foreL=-10,armR=2,foreR=4,head=2*sin(p*.9),torso=(0,0,0 if hold else 6,1. if hold else 1.035,1. if hold else .99))
    if state=='chin': k=1 if (p%2.)>.7 else 0; q['head']=(-9*k,0,-14*k)
    P.draw(x,y,h,t=t,pose=q,face='vain' if hold else 'waiting',flip=flip,z=z,seed=seed,**F)
sitter=sitter_
# ================================================================ the broom
def heap_(S,x,y,w,t,kind='gold',k=1.,z=0,**fx):
    n=int(26*clamp(k)); r=[(rnds(-1,1,'hx',i),rnd('hy',i)) for i in range(n)]; fx=_fx(w,fx,edge=0)
    if kind=='stars': [S.sprite(f'assets/cut/s10/star{i%14:02d}.png',x+a*w*.5*(1-b*.6),y-b*w*.34,w=w*.34,rot=i*47,z=z,**fx) for i,(a,b) in enumerate(r[:14])]; return
    c=dict(gold=((.95,.68,.18),(1.15,.86,.32),(.72,.46,.10)),straw=((.80,.62,.28),(.92,.76,.40),(.60,.44,.20)))[kind]; S.points([(x+a*w*.5*(1-b*.7),y-b*w*.30) for a,b in r]*2,[(w*(.05+.07*rnd('hs',i)),w*.045) for i in range(n)]*2,[(*c[i%3],1) for i in range(n)]*2,rot=[rnds(-50,50,'hr',i) for i in range(n)]*2,z=z,img=_dot(S))
def broom(S,x,y,h,t,state='sweep',heap=None,u=None,flip=False,z=0,seed=9,**fx):
    P=_P(S,CA+'stocking'); p=step(t); F=_fx(h,fx); fl=not flip; f=-1 if flip else 1; v=(p*1.)%1; H=h*.95; q=dict(tail=10*sin(p*2.2),head=0); face='effort'; ba=0.; st=0.; star=None
    if state=='sweep': k=smooth(v/.45) if v<.45 else 1-smooth((v-.45)/.55); st=k; q.update(torso=0,arms=8-18*k,head=4+4*k,root=(3-3*k,0,0)); ba=-18+46*k
    if state=='wait': q.update(arms=2,head=3,legL=(5*(1 if v<.13 else 0))); ba=8; face='worry'
    if state=='look': q.update(arms=-12,head=8); ba=170; face='worry'
    if state in('left','right'): q.update(arms=4,head=-6 if state=='right' else (4,0,0,-1,1)); ba=14; face='worry'
    if state=='under': w=(p%4)/4 if u is None else u; q.update(arms=6-16*smooth(clamp((w-.35)/.3)),head=6,root=(5,0,0)); ba=-20+50*smooth(clamp((w-.35)/.3)); face='effort'
    hf=(state=='left'); M=P.solve(x,y,H,q,flip=fl,seed=seed,t=t); fist=P.point(M,'arms',50,67)
    def br():
        L=h*.86; a=ba*f*-1; S.sprite(A+'broom.png',fist[0],fist[1],h=L,rot=a,anchor=(.5,.40 if state!='look' else .30),z=z,**{**F,'edge':0}); c=math.radians(a); d=L*(.60 if state!='look' else .70); return fist[0]-sin(c)*d,fist[1]+cos(c)*d
    if state=='under':
        w=(p%4)/4 if u is None else u; lift=smooth(clamp(w/.25))*(1-smooth(clamp((w-.85)/.12))); fx_=x+f*h*.62; sx=lerp(fx_-f*h*.12,fx_+f*h*.40,smooth(clamp((w-.38)/.3)))
        if w<.86: S.sprite('assets/cut/s10/star05.png',sx,y-h*.03,w=h*.17,rot=90*smooth(clamp((w-.38)/.3)),z=z,**{**F,'edge':0})
        if lift>.02: S.sprite(A+'flap.png',fx_+f*h*.05,y+h*.05,h=h*.30*max(.12,lift),anchor=(.0,.95),flip=flip,z=z,**{**F,'edge':0})
    tip=br() if state!='look' else None; P.draw(x,y,H,t=t,pose=q,face=face,flip=fl if state!='left' else not fl if 0 else fl,z=z,seed=seed,**F); fist=P.point(M,'arms',50,67)
    if state=='look': tip=br()
    P.draw(x,y,H,t=t,pose=q,face=face,flip=fl,z=z,seed=seed,hide=tuple(k for k in P.parts if k!='arms'),**{**F,'shadow':0})
    if heap: heap_(S,x+f*h*(.60+.05*st),y+h*.02,h*.34,t,heap,1.,z,**fx)
    return dict(fist=fist,tip=tip)
# ================================================================ the sun and its nail
def sun(S,x,y,h,t,state='up',u=None,z=0,rays=True,rot=0,**fx):
    p=step(t); F=_fx(h,fx,edge=0); B='assets/cut/s05/'; r=rot
    if state=='patch': S.sprite(A+'sun/patch.png',x,y,h=h*1.10,z=z,**{**F,'shadow':0}); S.sprite(A+'sun/nail.png',x,y-h*.34,h=h*.20,anchor=(.4,.4),z=z,**F); return dict(nail=(x,y-h*.34))
    if state=='crooked': r=rot+11+1.6*sin(p*TAU/4); q=math.radians(r); nx,ny=x,y-h*.66; x,y=nx-sin(q)*h*.60,ny+cos(q)*h*.60
    if state=='dizzy': r=p*150
    face='asleep' if state=='crooked' or (state=='hide' and (u or 0)>.8) else 'awake'
    if rays: S.sprite(B+'sun2_rays.png',x,y,w=h*1.60,rot=r+(11.25*(int(p*2)%2) if state!='crooked' else 0),z=z,**F)
    S.sprite(B+f'sun2_{face}.png',x,y,h=h*.98,rot=r,z=z,**F)
    if state=='crooked': S.sprite(A+'sun/nail.png',nx,ny,h=h*.18,anchor=(.4,.4),z=z,**F); return dict(nail=(nx,ny))
    if state=='hide': k=smooth(clamp(u if u is not None else (p%3)/1.2)); S.sprite(A+'sun/cloud.png',x-h*.06*(1-k),y+h*(1.0-.98*k),h=h*.92,z=z,**F)
    return {}
# ================================================================ fish on legs
def _bucket(S,x,y,h,z,F,part='',rot=0): S.sprite(A+f'fish/bucket{part}.png',x,y,h=h,anchor=(.5,.98),rot=rot,z=z,**{**F,'edge':0})
def fish(S,x,y,h,t,state='walk',u=None,flip=False,z=0,seed=1,bucket=True,rate=1.,**fx):
    P=_P(S,A+'fish'); p=step(t)*rate+seed*.21; F=_fx(h,fx); fl=not flip; f=-1 if flip else 1; H=h*(.80 if bucket and state in('walk','toe') else 1.)
    if state=='bucket': _bucket(S,x,y,h,z,F); return {}
    if state=='file':
        for i in(0,1,2): fish(S,x+f*h*1.05*(1-i),y,h*(1.,.86,.94)[i]*(.82 if i<2 else 1.),t+i*.13,'walk',flip=flip,z=z,seed=i+2,bucket=i==2,**fx)
        return {}
    if state in('walk','toe','pour'):
        a=sin(p*1.3*TAU); q=dict(legF=17*a,legB=-19*a,root=(2.4*a,0,-10*abs(a)))
        if state=='toe': v=.5-.5*cos(p*2.4); q=dict(legF=(24+14*v,0,0),legB=-2,root=(3,0,0)) 
        if state=='pour': q=dict(root=(3,0,0),legF=0)
        M=P.draw(x,y,H,t=t,pose=q,flip=fl,z=z,seed=seed,**F); top=P.point(M,'body',235,96)
        if bucket and state!='pour': _bucket(S,top[0]-f*h*0,top[1]+h*.03,h*.30,z,F,rot=(2.4*a*f if state=='walk' else 3*f))          # not a drop is spilled
        if state=='pour':
            v=(p%2)/2 if u is None else u; k=smooth(clamp(v/.3)); X,Y=x+f*h*.44,y-h*(.55+.12*k); r=f*118*k; _bucket(S,X,Y+h*.14,h*.30,z,F,rot=r)
            if k>.8: n=26; tt=np.array([(p*1.8+rnd('w',i))%1 for i in range(n)]); S.points(np.stack([X+f*h*(.16+.10*tt)+[h*.03*rnds(-1,1,'wx',i) for i in range(n)],Y+h*.10+h*.62*tt**1.7],1),np.stack([h*(.02+.02*tt),h*(.05+.03*tt)],1),(.30,.50,.66,.9),z=z)
        return dict(top=top)
    if state=='sit':
        b=2.5*sin(p*2.1); yy=y+h*.02*sin(p*2.4); bh=h*.66; W=(.30,.42,.50) if 'water' not in fx else fx['water']; F={k:v for k,v in F.items() if k!='water'}; _bucket(S,x,yy+h*.20,bh,z,{**F,'shadow':0},rot=b)
        P.draw(x+f*h*.20,yy+h*.42,h*1.02,t=t,pose=dict(root=(30,0,0)),flip=fl,rot=b,z=z,seed=seed,hide=('legF','legB'),parts_fx=dict(body=dict(crop=(0,0,.54,1))),**{**F,'shadow':0}); _bucket(S,x,yy+h*.20,bh,z,{**F,'shadow':0},'_front',rot=b); _ripple(S,x,y+h*.10,h*.75,t,z,W,F,seed); return {}
# ================================================================ the sow and the one who sits backwards
def rider(S,x,y,h,t,state='back',u=None,flip=False,z=0,seed=2,rot=0,hold=0.,**fx):
    """x,y = where he sits. flip False: he looks to the right"""
    P=_P(S,A+'rider'); p=step(t); F=_fx(h,fx); fl=not flip; H=h*.98; q=dict(head=2*sin(p*2)+hold)
    if state=='vine': q=dict(head=4+2*sin(p*1.3),root=(-8,0,0))
    M=P.draw(x,y+h*.05,H,t=t,pose=q,flip=fl,rot=rot,z=z,seed=seed,**F); return dict(M=M)
def sow(S,x,y,h,t,state='run',u=None,riders=1,flip=False,z=0,seed=4,rot=0,**fx):
    P=_P(S,A+'sow'); R=_P(S,A+'rider'); p=step(t); F=_fx(h,fx); f=-1 if flip else 1; H=h*.98; a=sin(p*2.1*TAU); b=sin(p*2.1*TAU-1.1); q=dict(root=(5*a,0,-34*max(0,b)),f1=30*a,f2=34*b,b1=-32*a,b2=-30*b) if state=='run' else dict(root=(.6*sin(p*1.7),0,0))
    M=P.solve(x,y,H,q,flip=flip,rot=rot,seed=seed,t=t); P.draw(x,y,H,t=t,pose=q,flip=flip,rot=rot,z=z,seed=seed,**F); out={}
    for i in range(riders):
        sx,sy=P.point(M,'body',(330 if riders==1 else (430,215)[i]),62+(8 if i else 0)); r=(q['root'][0]*1.3)*f+rot; rh=h*(1.02 if riders==1 else .86); jp=-h*.05*max(0,-b) if state=='run' else 0; hq=dict(head=4*b if state=='run' else 0.)
        if state=='turn':          # he looks where he always looks; then he sees their faces; then the head goes round
            k=clamp(u if u is not None else (p%4)/3.); w=cos(math.pi*smooth(clamp((k-.25)/.6))); hq['head']=(0,60*(1-w)*.5,0,(1 if w>=0 else -1)*max(.30,abs(w)),1.)
        R.draw(sx,sy+rh*.20+jp,rh,t=t,pose=hq,flip=flip,rot=r,z=z,seed=seed+i,**F); out['seat']=(sx,sy)
    return out
# ================================================================ two rabbits with cards
def card(S,x,y,h,t,z=0,turn=1.,i=1,**fx): p=step(t); a=cos(p*5.2*turn); S.sprite(f"assets/cut/s18/{'card%d'%i if a>0 else 'cardback'}.png",x,y,h=h,rot=22*sin(p*2.3*turn),sx=max(.08,abs(a)),z=z,**_fx(h*2,fx))
def rabbits(S,x,y,h,t,state='play',u=None,flip=False,z=0,**fx):
    """drawn on the wall: window with light behind it. Clipping: what stands outside the opening is covered by the stone, so keep it on a wall"""
    p=step(t); F=_fx(h,fx,edge=0); K=h/760; W=A+'window/'; k=clamp(u if u is not None else (p%4)/1.5) if state=='curtain' else 0.; B=_Board(S,x,y,K,0,flip,1.,z,F); B.put(W+'back.png',0,0,300,742); fl=int(p*8)%2; f=-1 if flip else 1; G={**{q:v for q,v in F.items() if q in('opacity','flat','flatcol','tint')},'shadow':.25,'shadow_off':(3*K,5*K),'shadow_blur':6*K}
    RA,RB=_P(S,CA+'rabbit'),_P(S,CA+'rabbit_horn'); ls=state in('look','curtain'); rh=h*.60; ya=y+h*.115
    crp=dict(legL=dict(opacity=0),legR=dict(opacity=0)); ear=5*sin(p*3); v=p%2.; pa=dict(armR=-8+9*(v<.4),head=4+3*(v<.6),earL=ear,earR=-ear); pb=dict(armR=-6+9*(1<v<1.4),head=3*(1<v<1.6),earL=-ear,earR=ear)
    if ls: pb.update(head=-4,armR=-10)
    for P,X,q,g,fc in((RA,-106,pa,False,'calm' if not _blink(p) else 'blink'),(RB,106,pb,ls,'calm' if not ls else 'shock')):
        M=P.draw(x+f*X*K,ya,rh,t=t,pose=q,face=fc,flip=g ^ flip if X<0 else (not flip),z=z,seed=3+(X>0),hide=('legL','legR','horn'),**G); im=P.S.tex(os.path.join(P.dir,P.parts['armR']['img'])).size; hx,hy=P.point(M,'armR',im[0]*.86,im[1]*.16); s_=1 if X<0 else -1
        [S.sprite('assets/cut/s18/cardback.png' if X>0 else f'assets/cut/s18/card{(i*2+1)%5}.png',hx,hy,h=h*.135,rot=(a)*1.,anchor=(.5,.95),z=z,**{**G,'edge':0}) for i,a in enumerate((-26,-4,18))]
    B.put(W+'candle.png',0,-62,60,250); B.put(W+'flame.png',0,-250,40,122,sx=1.-.1*fl,sy=1.+.1*fl,emit=.5,shadow=0)
    if k>0: B.put(W+f'curtain{int(clamp(1+k*7.99,1,8))}.png',0,0,300,742,shadow=0,edge=0)
    B.put(W+'front.png',0,0,300,742); return dict(sill=B.pt(0,-60))
