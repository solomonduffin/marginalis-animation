"""THE FALL, 5.0 to 8.0: the window falls into itself, again and again, each time faster and larger. window - red room - window - green room - window - blue room - ... then a storm of glass; at 8.0 the scene cuts it to black.
Every room is the real red room (film pictures 80 to 143, cut out by roomgeo.py, so its walls pass us in true perspective); its glass gets another colour, its gold and its white beasts stay. Behind its open far door hangs the next window, out of the middle of that window comes the next room, and so on without an end.
One number drives all: X(u), how deep we have fallen (natural log of the size of the door). Room k is at X - SK[k]. No level is ever faded over another; only the first door changes from the filmed window to the nested one, 5.0 to 5.4."""
import numpy as np, math, cv2
T0,T1=5.0,8.0; PL='assets/plates/s40/fall/'; G='out/frames3d/s40/g/'
_z=np.load(PL+'fall.npz'); DR,FR,VA,R1,R2=[_z[k] for k in('DR','FR','VA','R1','R2')]; A0=80; XS=np.log(DR); X0=float(XS[120-A0])
def ss(a,b,x): u=min(1.,max(0.,(x-a)/(b-a))); return u*u*(3-2*u)
_u=np.linspace(0,3.2,3201); _v=1/(1/(.55*np.exp(1.42*_u))+1/8.2); _X=X0+np.concatenate([[0],np.cumsum((_v[1:]+_v[:-1])/2*.001)])
def X(u): return float(np.interp(u,_u,_X))
def V(u): return float(np.interp(u,_u,_v))
LA=[2.05,1.85,1.65,1.5,1.4]+[1.32]*20; SK=np.concatenate([[0],np.cumsum(LA)])      # how much smaller every next room is than the one before
_w=np.concatenate([[0],np.cumsum(np.interp(_u[1:],[0,.5,1.2,2,2.6,3.2],[0,12,50,105,150,165])*.001)])
def spin(u): return float(np.interp(u,_u,_w))
SRC='''
uniform sampler2D rm0,rm1,rm2,rm3,win,win2,src; uniform float va[4],r1[4],r2[4],vv,om,seed; uniform float rs[4],ra[4],rf[4],rc[4],ws[4],wa[4],mixs[4]; uniform float fade0,swirl,glow,gain,calm;
const float AS=16./9.;
vec2 rot(vec2 p,float a){ float c=cos(a),s=sin(a); return vec2(c*p.x-s*p.y,s*p.x+c*p.y); }
vec3 pal(float i){ i=mod(i+.5,5.); return i<1.?vec3(1.,.05,.09):i<2.?vec3(.04,.66,.20):i<3.?vec3(.09,.27,1.15):i<4.?vec3(.95,.50,.03):vec3(.58,.10,.98); }
vec2 mir(vec2 u){ return 1.-abs(mod(u,2.)-1.); }
vec4 room(int k,vec2 p){ vec2 q=rot(p,-ra[k])/rs[k]; vec2 u=vec2(q.x/AS*.5+.5,.5-q.y*.5); bool o=u.x<0.||u.x>1.||u.y<0.||u.y>1.; if(o&&length(q)>rf[k]) return vec4(0.);
  u=mir(u); float l=max(0.,log2(720./R.y*1./rs[k])); vec4 c=k==0?textureLod(rm0,u,l):k==1?textureLod(rm1,u,l):k==2?textureLod(rm2,u,l):textureLod(rm3,u,l);
  if(k==0&&fade0>0.){ vec4 s=textureLod(src,u,l); c=mix(c,c+s*(1.-c.a),0.); }
  float r=c.r,m=smoothstep(.50,.76,(r-c.g)/max(r,.02)); m=max(m,smoothstep(.12,.32,(r-c.g)/max(r,.02))*smoothstep(.62,.88,c.b/max(c.g,.01))); // in the storm every wall of a room has its own colour: the five walls round the door, and beyond their outer edge the next five
  float an=fract((atan(q.y,q.x)-va[k])/6.2831853)*5.; float sec=floor(an); float tr=1.-abs(fract(an)*2.-1.); if(length(q)>mix(r1[k],r2[k],tr)) sec=floor(mod(an+.5,5.))+1.; float ci=rc[k]+floor(mixs[k]+.5)*sec*2.; vec3 C=pal(ci); vec3 rest=vec3(c.g,c.g,c.g); float s=(r-c.g);
  vec3 n=mod(ci+.5,5.)<1.?c.rgb:rest+s*C; c.rgb=mix(c.rgb,n,m); return c; }
vec3 wind(int k,vec2 p){ vec2 q=rot(p,-wa[k])/ws[k]; float r=length(q); if(r>.992) return vec3(.012,.030,.17)*exp(-1.2*(r-1.)); vec2 u=vec2(q.x/AS*.5+.5,.5-q.y*.5); float l=max(0.,log2(720./R.y/ws[k])); vec3 c=textureLod(win,u,l).rgb;
  float z=150./49.; float e=smoothstep(.95,.7,r*z)*smoothstep(1.1,1.6,ws[k]); if(e>0.) c=mix(c,textureLod(win2,(u-.5)*z+.5,max(0.,l+log2(1./z))).rgb,e); return c; }
float hsh(vec2 p){ return fract(sin(dot(p,vec2(127.1,311.7))+seed*17.3)*43758.5453); }
vec4 image(vec2 p){ float jj=hsh(p)-.5; p=rot(p,om*jj)*exp(-vv*jj); float r0=length(p)+1e-4; p=rot(p,swirl*log(r0)); vec3 col=vec3(0.); float left=1.;
  for(int k=0;k<4;k++){
    vec4 c=room(k,p); vec2 q=rot(p,-ra[k])/rs[k]; col+=left*c.rgb; left*=1.-c.a; if(left<.004) break;
    // where the room is not: inside its door we go one level deeper, outside its front there is its own window
    bool inside=length(q)<rf[k]*.62;
    if(!inside){ col+=left*(k==0?vec3(0.):wind(k,p)); left=0.; break; }
    if(k==0&&fade0>0.){ vec2 u=mir(vec2(q.x/AS*.5+.5,.5-q.y*.5)); vec3 s=textureLod(src,u,0.).rgb; col+=left*fade0*s; left*=1.-fade0; }
  }
  col+=left*vec3(1.,.8,.5);
  float g=glow*(.9*exp(-r0*r0/.05)+.5*exp(-r0*1.9)); col*=gain;
  // no flashing (tools/flash.py): white beasts and gold bars that rush past may not light a whole region up and out again; their light is capped, the colours stay
  float L=pow(max(dot(col,vec3(.2126,.7152,.0722)),1e-4),2.2),cap=.25,hi=max(col.r,max(col.g,col.b)),pale=1.-(hi-min(col.r,min(col.g,col.b)))/max(hi,.02); col*=mix(1.,pow(cap*(1.-exp(-L/cap))/L,1./2.2),calm); col*=mix(vec3(1.),vec3(1.12,.95,.62),calm*pale*smoothstep(.10,.35,L)); col+=vec3(1.,.86,.62)*g;
  return vec4(col,1.); }
'''
def load(S):
    S._fr={}; S._sh=[S.tex(f'{PL}shard_{i:02d}.png') for i in range(15)]; S._fwin=S.tex(PL+'win_a.png'); S._fwin2=S.tex(PL+'win_b.png')
def rtex(S,f):
    if f not in S._fr:
        a=cv2.imread(f'{PL}room_{f:03d}.png',-1); b=cv2.GaussianBlur(a[...,:3],(0,0),1.1); a[...,:3]=cv2.addWeighted(a[...,:3],1.35,b,-.35,0); S._fr[f]=S.tex(np.ascontiguousarray(a[...,[2,1,0,3]]),key=('fall',f))
    return S._fr[f]
def nest(S,u,op=1.,dt=0.,i0=0):
    x=X(u); k0=0
    while x-SK[k0]>math.log(2.75): k0+=1      # its door has gone past the corners of the picture
    st=ss(1.7,2.5,u); D=[];un={}; rs,ra,rf,rc,ws,wa,mx,va,r1,r2=[[] for _ in range(10)]; a=spin(u)
    def door(k):      # size of the door of room k; a new room opens out of nothing in the first half second
        return math.exp(x-SK[k])*(ss(.06,.75,u) if k==1 else 1.)+1e-4
    for i in range(4):
        k=k0+i; d=door(k); z=1.+.75*ss(1.2,2.2,u); xk=math.log(d/z); f=int(round(np.interp(xk,XS,np.arange(len(XS))))); s=d/DR[f]
        un[f'rm{i}']=rtex(S,A0+f); rs.append(s); ra.append(math.radians(-a*(1+.0*k)+31*k)); rf.append(float(min(FR[f]*1.03,50.))); rc.append(float(k)); va.append(float(VA[f])); r1.append(float(R1[f])); r2.append(float(R2[f])); mx.append(1. if k>=4 else 0.)
        dp=door(k-1) if k else 1.; c=(1.94+(1.42-1.94)*ss(0,1.,u)) if k==1 else 1.42; ws.append(c*dp); wa.append(math.radians(-a+31*k-14))
    un.update(va=tuple(va),r1=tuple(r1),r2=tuple(r2),vv=V(u)*dt,om=math.radians(spin(u)-spin(u+dt)) if dt else 0.,seed=float(i0),rs=tuple(rs),ra=tuple(ra),rf=tuple(rf),rc=tuple(rc),ws=tuple(ws),wa=tuple(wa),mixs=tuple(mx),win=S._fwin,win2=S._fwin2,src=S.tex(f'{G}{A0+min(63,int(round(np.interp(math.log(door(0)),XS,np.arange(len(XS)))))):05d}.png') if u<.45 else S._fwin,
        fade0=(1-ss(.0,.4,u)) if k0==0 else 0.,swirl=.62*ss(1.3,2.9,u),glow=.05+.75*ss(1.9,3.0,u)**1.5 if u>1 else .05*ss(.3,1,u),gain=1.+.12*ss(1.,2.6,u),calm=ss(.75,1.5,u))
    S.shader(SRC,un,opacity=op)
_r=np.random.default_rng(40); NS=90; SB=np.sort(1.45+1.6*_r.uniform(0,1,NS)**.62); SA=np.arange(NS)*2.39996+_r.uniform(-.3,.3,NS); SR=_r.uniform(.34,1.25,NS); SP=_r.uniform(-1,1,(NS,3)); SZ=_r.uniform(.75,1.25,NS)
def shards(S,u):
    """panes torn loose fly out of the middle past us, each one tumbling, far ones first: true perspective (place / distance)"""
    L=[]
    for i in range(NS):
        z=1.-(u-SB[i])/.62      # 1 far away .. 0 at the lens
        if .045<z<1.: L.append((z,i))
    for z,i in sorted(L,reverse=True):
        q=.17/z; a=SA[i]+math.radians(-spin(u))*.75; r=540*SR[i]*q*2.1; h=540*.46*SZ[i]*q; w=u-SB[i]; fl=.30+.70*abs(math.cos(3.2*SP[i,0]+w*5*(.6+abs(SP[i,1])))); k=ss(1.,.80,z) if z>.8 else 1.
        S.sprite(S._sh[i%15],r*math.cos(a),r*math.sin(a),h=h*k+1e-3,rot=360*SP[i,2]+w*200*SP[i,1],sx=fl,bright=1.0+.55*fl,screen=True)
def draw(S,t):
    u=t-T0; n=1 if u<.35 else int(min(12,4+V(u)*1.2)); sh=(.42+.20*ss(2.,2.8,u))/24
    for i in range(n):
        w=u+sh*((i+.5)/n-.5) if n>1 else u
        with S.group(opacity=1./(i+1)): nest(S,w,dt=sh/n if n>1 else 0.,i0=i)
    shards(S,u)
