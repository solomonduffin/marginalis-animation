"""s03 THE DARK WOOD. A paper theatre of 18 depths cut from Gerard David's two forest panels (Mauritshuis), with trunks and plants from Antwerp, Bening and Phebus.
Everything is placed as it looks with the camera at rest; the camera only moves forward."""
from kit import *
import numpy as np, math, skia, cv2
from scipy.interpolate import PchipInterpolator as PCH
DUR=14.5
F=1600.; C='assets/cut/s03/'
TR=['t_spin','t_spin1','t_main','t_dl','t_dl2','t_ivy','t_left2','t_two','t_thin','t_beh','t_r','t_trunk']
LV=['t_giant','t_birch','t_pale','t_twigL','t_twigR','f_big','f_hang','f_hang2','f_crown','f_wallA','f_wallB','f_wallC','f_low','f_low2','w_far','g_slope8','g_flat','g_flat2','g_tuss1','g_tuss2','g_tuss0','p_dock','p_blue','p_stump9','p_mush','g_blades8','g_fringe','p_lamp2','f_top','b_a','b_b','b_c']
MIST=(.150,.315,.300); GOLD=(1.0,.60,.20); COOL=(.26,.58,.54)
GX,GY,GZ=185,-12,8200.; GXW,GYW=GX*(GZ+F)/F,GY*(GZ+F)/F; ZEND=6500.
# ------------------------------------------------------------------ camera, light
# VERSION 4 (round 2 of repairs). Through the trunks; stands while the eyes open; to him (knees up) and stands; nearer, to the two heads, while the light begins, and stands for all that is played there; back to let him go; and on past him, over the brow, into the light
FLY=13.0; TE=14.44
_cz=PCH([0,.8,1.6,2.4,3.2,4.0,5.55,6.2,11.55,12.0,12.6,FLY,FLY+.25,FLY+.50,FLY+.72,FLY+.92,FLY+1.12,TE],[-950,-430,-20,70,112,1100,1108,1325,1335,1160,850,710,770,1060,1720,3200,5400,ZEND]); _cx=PCH([0,1.2,2.4,3.2,4.0,5.55,6.2,11.55,12.0,12.6,FLY,FLY+.50,FLY+.72,FLY+.92,TE],[-190,-225,-255,-280,-312,-312,-300,-298,-190,-55,30,140,430,760,GXW]); _cy=PCH([0,1.6,2.4,3.2,4.0,5.55,6.2,11.55,12.0,12.6,FLY,FLY+.50,FLY+.92,TE],[-40,40,60,70,76,76,72,72,40,-22,-62,-84,-60,GYW+40*(GZ+F-ZEND)/F])
CX0,CY0,CZ0=-275.,95.,480.      # the camera of version 1, for which the berries were placed (at)
def at(px,py,z):
    '''where to put a thing so that it stands at screen point px,py during the trick; and how much larger it looks there'''
    d=(F+z-CZ0)/F; r=F/(F+z); return (px*d+CX0)*r,(py*d+CY0)*r,1/(d*r)
def cam(t):      # arrives just before the last frame (17.958), so that the glint sits exactly where s04 begins
    t=min(t,TE); return float(_cx(t)),float(_cy(t)),float(_cz(t))
def gold(t): return keys(t,[(0,0),(5.625,0),(6.6,.42),(8.4,.80),(11.,.98),(13.,1.10),(14.5,1.15)],ease=lambda u:u)      # it only grows
_dk=PCH([0,1.4,FLY,FLY+.66,FLY+.82,FLY+.93,FLY+1.01,FLY+1.08,FLY+1.14,TE],[.55,1.,1.,.96,.76,.50,.30,.15,.07,.05])      # the end: down to the lone glint
def dark(t): return float(_dk(min(t,TE)))
MISTSH='''uniform float seed,amt,base,wid; uniform vec3 mc,gc; uniform vec2 gp; uniform float gg;
vec4 image(vec2 p){ vec2 q=p*vec2(1.1,2.6)+vec2(seed*3.7+CAM.x*.0004,seed*1.9); float n=fbm(q+vec2(T*.03,0.)+.6*fbm(q*2.+seed)); float f=fbm(p*vec2(7.,19.)+seed); n=smoothstep(.22,.82,n*.8+f*.2);
 float g=exp(-pow((p.y-base)/wid,2.)); vec2 w=(p-gp)*vec2(.62,1.); float c=exp(-dot(w,w)*2.2); float a=amt*(.25+.95*n)*(g*.7+c*.75);
 float d=length((p-gp)*vec2(1.,1.15)); vec3 col=mc*(.55+.95*c)+gc*gg*(exp(-d*3.4)*.9+exp(-d*10.)*1.1); return vec4(col,clamp(a,0.,.92)); }'''
# so (0..1): how solid he stands before the pale mist. Ink round the whole cut-out, blue cloth without white holes, darks darker, lights lighter and in their own colour instead of the colour of the wood
LIT='''uniform sampler2D tx,km; uniform float kk,wk; uniform vec2 dir,ctr; uniform float gk,ck,dk,siz,so,ol,bk,sc; uniform vec3 gc,cc;
vec4 image(vec2 p){ vec2 u=v; vec4 c=texture(tx,u); vec2 px=1./R; float s=R.y/1080.;
 float o1=0.,o2=0.; if(ol>0.&&c.a<.98){ for(int i=0;i<12;i++){ float a=float(i)*.5236; vec2 k=vec2(cos(a),sin(a))*px*s; o1=max(o1,texture(tx,u+k*.9).a); o2=max(o2,texture(tx,u+k*2.0).a); } } float ink=max(o1,o2*.6)*ol; vec3 inkc=vec3(.010,.020,.026)*dk;
 if(c.a<.002) return vec4(inkc,ink); vec3 r=c.rgb/c.a;
 if(so>0.){ vec4 m=vec4(0); for(int i=0;i<16;i++){ float q=sqrt((float(i)+.5)/16.)*7.5; float a=float(i)*2.39996; m+=texture(tx,u+vec2(cos(a),sin(a))*q*px*s); } vec3 av=m.rgb/max(m.a,.01); float bl=smoothstep(-.02,.10,av.b-av.r); float pl=smoothstep(.02,-.25,r.b-r.r-.16); 
  r=mix(r,r*vec3(.42,.70,1.00),so*bl*(.35+.60*pl)); float y=dot(r,vec3(.3,.59,.11)); float y2=mix(y,smoothstep(.03,1.12,y)*1.05,.85*so); r*=(y2+.004)/(y+.004); r=mix(vec3(y2),r,1.+.08*so); r=max(r,0.); }
 float l=dot(r,vec3(.3,.59,.11)); float e=0.; for(int i=1;i<=3;i++) e+=c.a-texture(tx,u+dir*px*s*float(i)*(1.5+.9*bk)*sc).a; e=clamp(e/3.,0.,1.); float wr=0.; if(bk>0.){ for(int i=1;i<=8;i++) wr+=(1.-texture(tx,u+dir*px*s*sc*float(i)*4.2).a)*(1.-float(i)/10.); wr=clamp(wr/3.,0.,1.); wr*=wr; }
 float mn=1.; for(int i=0;i<8;i++){ float a=float(i)*.785398; mn=min(mn,texture(tx,u+vec2(cos(a),sin(a))*px*s*(i%2==0?3.4:2.0)).a); } float ed=c.a*(1.-mn); float f=smoothstep(-.9,1.,dot((p-ctr)/siz,dir)); vec3 o=mix(vec3(l),r,.86)*mix(cc,cc*vec3(.80,.96,1.04),bk)*(.60+.55*f*(1.-.6*min(bk,1.)))*dk*(1.-.80*ed*(1.-.80*f))*max(.20,1.-.24*bk-max(0.,bk-1.)*.95); o+=r*gc*gk*(.10+1.1*f*f)*(1.-.86*min(bk,1.)); e*=mix(smoothstep(.34,.60,fbm(p*vec2(31.,37.)+3.)),1.,wk); o+=r*gc*gk*wr*bk*1.55*wk*(1.-.7*kk); o+=(gc*gk*(1.1-.15*bk)+vec3(.35,.62,.6)*ck*(1.-.75*so))*e*(.35+.65*l+.3*f)*(1.+1.1*max(0.,bk-1.)); if(kk>0.){ vec4 kq=texture(km,u); float m=clamp(kq.r/max(c.a,.05),0.,1.); o*=mix(vec3(1.),mix(vec3(.50,.66,.74),vec3(1.05,1.0,.92),m),kk); o+=(r*.80+.20*vec3(l))*vec3(1.,.63,.27)*gk*kk*m*1.12; } float A=c.a+ink*(1.-c.a); return vec4((o*c.a+inkc*ink*(1.-c.a))/max(A,.001),A); }'''
# his own soft shadow on the mist right behind him, as every sheet of this paper wood throws one
BACKSH='''uniform sampler2D tx; uniform float k; uniform vec2 of; uniform float bl; vec4 image(vec2 p){ float s=0.,j=hash12(gl_FragCoord.xy)*6.283; for(int i=0;i<24;i++){ float q=sqrt((float(i)+.5)/24.)*bl; float a=float(i)*2.39996+j; s+=texture(tx,v+(of+vec2(cos(a),sin(a))*q)/vec2(R.x/R.y*1080.,1080.)).a; } return vec4(.004,.030,.036,s/24.*k); }'''
BANK='''uniform vec2 c; uniform float amt; uniform vec3 mc; vec4 image(vec2 p){ vec2 q=p*vec2(1.3,3.1)+vec2(CAM.x*.0006,0.); float n=fbm(q+vec2(T*.05,1.7)+.7*fbm(q*1.9+3.)); n=smoothstep(.18,.80,n*.85+.15*fbm(p*vec2(6.,17.)));
 vec2 w=(p-c)*vec2(.80,1.02); float g=exp(-dot(w,w)*2.6); float low=exp(-pow((p.y-c.y+.62)/.20,2.))*exp(-pow((p.x-c.x)*.62,2.)); return vec4(mc*(.80+.35*n),clamp(amt*(g*(.50+.62*n)+low*.42*n),0.,.88)); }'''
ROAD='''uniform vec2 a,b; uniform float fr; vec4 image(vec2 p){ vec2 d=b-a; float u=dot(p-a,d)/dot(d,d); vec2 n=normalize(vec2(-d.y,d.x)); float q=dot(p-a,n); float uy=(a.y-p.y)/max(a.y-b.y,.01); vec2 c=mix(a,b,uy); float w=.09+1.15*min(uy,.3)+.30*uy; float x=(p.x-c.x)/w+.18*(fbm(vec2(p.x*3.,uy*9.))-.5);
 float m=exp(-x*x*2.6)*smoothstep(-.02,.05,uy)*(1.-smoothstep(fr*.45,fr*1.02+.001,uy*(1.+.5*(fbm(p*7.)-.5)))); return vec4(1.,1.,1.,m*(.95-.35*uy)); }'''
CAST='''uniform sampler2D tx; uniform vec2 ft; uniform float a,b,k,siz; vec4 image(vec2 p){ if(p.y>ft.y+.02) return vec4(0); float hh=(ft.y-p.y)/b; float s=0.; float j=hash12(gl_FragCoord.xy)*6.283; float r0=(.006+.05*hh/siz)*siz;
 for(int i=0;i<18;i++){ float q=sqrt((float(i)+.5)/18.)*r0; float an=float(i)*2.39996+j; vec2 o=vec2(cos(an),sin(an))*q; vec2 c=vec2(p.x+a*hh+o.x,ft.y+hh+o.y); vec2 u=vec2(c.x*R.y/R.x,c.y)*.5+.5; s+=texture(tx,u).a; } s/=18.; return vec4(0.,.012,.018,s*k*(1.-.55*smoothstep(0.,siz*1.1,hh))); }'''
# ------------------------------------------------------------------ the Fool: every pose of the scene, feet locked to the ground
H0=385.; YG=372.
# VERSION 2 (docs/ACTING.md): few poses, held. Pose numbers, 8 a second
STEP0,SLEN=0,6                  # he steps every 0.75 s: pass, knee up, reach, put down, wait, wait
STOP=27                         # 3.375 the foot comes down and stays there: he feels it
UP=35                           # 4.375 he lifts his head and looks up, in two poses
SHUT=36                         # 4.5   on the pose his eyes arrive up there: lids half way, 4.625 down, all of them at once
LIGHT=45                        # 5.625 the light begins; from here on it only grows
COCK=46                         # 5.75  the cock on his cap lifts its head to it first
OPEN=51                         # 6.375 his face opens: wonder
NO=66                           # 8.25  the Marotte turns to him and shakes her head
DOWN=79                         # 9.875 he looks down at her
BACK=88                         # 11.0 and back to the light, his hand goes out to it
GO,BROW=94,106                  # 11.75 he goes, and does not stop again; 13.25 he is on the brow and goes on over it
NP=118
CRW=((0,0,0,.45,1.05),(3,0,-5,-.45,1.1),(6,0,-10,-1,1.13),(6,0,-8,-1,1.08)); FWD=(0,0,0,-1,1); REAR=(0,0,0,1,1)      # which way the cock on his cap looks
STK=1.14; PL=590.; PQ=470.      # his stick, a hand longer than in the rig, so that it stands on the ground while he holds it
# Arms are given the way one sees them: angles from hanging straight down, 90 = level in front of him, 180 = up.  far=(upper, fore) of the far arm, whose shoulder is hidden behind the chest;
# grip=('carry',hx,hy,w): the near fist at hx,hy of the torso picture, the stick leaning w (minus = forward);  grip=('plant',d,w): the stick stands on the ground d in front of him
def _leg(s,a,b,c,d,wa=0,wb=0): o='R' if s=='L' else 'L'; return {f'leg{s}':a,f'shin{s}':b,f'leg{o}':c,f'shin{o}':d,f'shoe{s}':wa,f'shoe{o}':wb}
def lean(d,kn=0): return dict(legL=9-d+kn,shinL=-5-2*kn,legR=-9-d+kn,shinR=-6-1.9*kn,shoeL=0,shoeR=0)      # hips d degrees forward over the feet, knees bent by kn
def _creep(s,k):      # one careful step; s swings through, the other carries
    return [dict(_leg(s,-5,-46,2,-7,-34,0)),dict(_leg(s,38,-72,-2,-6,-20,0)),dict(_leg(s,25,-14,-8,-8,13,0)),dict(_leg(s,17,-11,-12,-16,0,-18))][min(k,3)]
def _stride(s,k):     # a large step up the hill
    return [dict(_leg(s,42,-70,-4,-8,-20,0)),dict(_leg(s,31,-18,-11,-8,14,0)),dict(_leg(s,20,-9,-17,-20,0,-24))][k]
NEAR=('carry',14,424,-11)      # the Marotte held close, her head at his cheek
SHOW=('carry',-128,452,-3)      # held a little away from him, so that we see them both
LOW=('carry',-114,566,4); REACH=(58,82)      # he goes to the light: she is still in his fist, but lower, under his eyes; his free hand goes out past her
from kit.acting import beats
LEGS1=_creep('LR'[((STOP-STEP0)//SLEN)%2],3)      # frozen in the middle of a step, both feet on the ground
FREE=(34,92)                   # his free hand, open before him, feeling its way
ACT=[dict(t=0,pose=dict(LEGS1,torso=-5,head=-5,_far=FREE,_grip=NEAR),face='worry',mface='worry'),
     dict(t=UP/8,mv=2,ant=False,fs=2,pose=dict(LEGS1,torso=7,head=17,_far=(16,112),_grip=NEAR),face='worry',swap={'eyes':'up'},mface='worry'),      # the eyes arrive up there on the very pose the lids begin to fall
     dict(t=(OPEN-1)/8,mv=4,ant=False,fs=2,pose=dict(LEGS1,torso=-5,head=7,_far=(36,78),_grip=SHOW),face='wonder',swap={'eyes':'left'},mface='worry'),
     dict(t=DOWN/8,mv=3,ant=False,fs=1,pose=dict(LEGS1,torso=0,head=-20,_far=(28,62),_grip=('carry',-160,462,-2)),face='curious',swap={'eyes':'left'},mface='worry'),
     dict(t=BACK/8,mv=4,ant=False,fs=1,pose=dict(LEGS1,torso=-11,head=12,_far=REACH,_grip=LOW),face='wonder',swap={'eyes':'left'},mface='worry')]
# her head: (turn -2 to him .. 2 away from him, tilt, eyes, brows, mouth) from pose NO on. She turns to him and looks at him; then one clear shake of the head, away, to him, away, to him, and her eyes never leave him
_N=lambda y,r:(y,r,'left','angry','frown')
SHAKE=[(-1,3,'left','sad','wobble')]+[(-2,5,'left','sad','wobble')]*2+[_N(0,0)]+[_N(2,-7)]*2+[_N(0,0)]+[_N(-2,7)]*2+[_N(0,0)]+[_N(2,-7)]*2+[_N(0,0)]+[(-2,5,'left','sad','frown')]
def film():
    """(pose, face, swap, mface, stance) for each pose number"""
    R=[]; yl=0.
    for n in range(NP):
        cr=REAR; her=(1,-2,'right','sad','wobble') if n>=OPEN else (0,0,'right','sad','wobble')
        if n<=STOP:
            i,k=divmod(n-STEP0,SLEN); s='LR'[i%2]; o='R' if s=='L' else 'L'; q=dict(ACT[0]['pose']); q.update(_creep(s,k)); st=o
            q['torso']=[-4,-3,-6,-7,-6,-5][k]; q['head']=[-4,-2,-3,-7,-6,-5][k]; f,sw,m='worry',{},'worry'
        elif n<GO:
            a=beats(n/8+1e-4,ACT,soft=0); q=dict(a['pose']); f,sw,m=a['face'],a['swap'],a['mface']; st='LR'[((STOP-STEP0)//SLEN)%2]
            if n>=COCK: cr=CRW[min(n-COCK,3)]      # it has looked back over his shoulder all the time; now it turns round to the light, edge on in between, and stretches its neck
            if n>=NO: her=SHAKE[min(n-NO,len(SHAKE)-1)]
        else:      # he goes, and does not stop again
            i,k=divmod(n-GO,4); s='RL'[i%2]; o='R' if s=='L' else 'L'; q=_stride(s,min(k,2)); st=o; q.update(torso=-11,head=11,_far=REACH,_grip=LOW); f,sw,m='wonder',{'eyes':'left'},'worry'; cr=CRW[-1]; her=SHAKE[-1]
        y,r,e,b,mo=her; sx=(1.,.94,.82)[abs(y)]; dx=52.*y; sw={**sw,'m_head':f'y{y}','m_eyes':e,'m_brows':b,'m_mouth':mo}      # the face slides round inside the hood (bake_r9.py)
        q.update(crest=cr,m_head=(r,0,0,-1.18,1.18/STK),m_eyes=(0,dx,0,sx,1.12),m_brows=(0,dx,-6,sx,1.12),m_mouth=(0,dx*.95,0,sx,1.1),m_earL=(-9*(y-yl)+2*y,6*y,0),m_earR=(-9*(y-yl)+2*y,-4*y,0),m_crest=(-4*(y-yl)-2*y,0,0)); yl=yl+.5*(y-yl)
        R.append((q,f,sw,m,st))
    return R
def limbs(P,q,x0=0,xb=0,low=0,fl=1):
    """turns far and grip into joint angles, and sets the soles to the ground"""
    q=dict(q); far=q.pop('_far'); g=q.pop('_grip'); num=lambda k:(q.get(k,0)[0] if isinstance(q.get(k,0),tuple) else q.get(k,0))
    for s in 'LR': q['shoe'+s]=num('shoe'+s)-num('leg'+s)-num('shin'+s)
    q0={k:v for k,v in q.items() if k!='root'}; M=P.solve(0,0,P.h,q0,jitter=0); T=num('torso'); q['armL']=far[0]-T-24.5; q['foreLo']=far[1]-far[0]+24.5
    sh=np.array(P.point(M,'torso',*P.parts['armR']['at'])); L1,L2=350.,400.3; w=g[-1]; r=math.radians(w); R=np.array([[math.cos(r),-math.sin(r)],[math.sin(r),math.cos(r)]])
    if g[0]=='carry': h=np.array(P.point(M,'torso',g[1],g[2]))
    else: h=np.array([-g[1]-(x0-xb)*-fl*P.h/H0*0,low])-R@np.array([4.,1640*STK])
    v=h-sh; d=min(np.hypot(*v),(L1+L2)*.995); a=math.degrees(math.atan2(-v[0],v[1])); c=math.degrees(math.acos((L1*L1+d*d-L2*L2)/(2*L1*d))); U=a-c; e=sh+L1*np.array([-math.sin(math.radians(U)),math.cos(math.radians(U))]); vv=sh+v/np.hypot(*v)*d-e; V=math.degrees(math.atan2(-vv[0],vv[1]))
    q['armR']=U-T; q['foreR']=V-U-2.3+0; q['handR']=w-V+2.3; q['m_stick']=(w-V+2.3,0,0,1,STK); return q
SOLE=((110,366),(430,364)); MID=(300,370)
def lock(P,R):
    """slide the body so that the standing foot never moves; keep the lowest sole on the ground; then hang the arms on"""
    out=[]; plant=None; ps=None; s=P.h/H0
    for n,(q,f,sw,m,st) in enumerate(R):
        q1={k:v for k,v in limbs(P,q).items() if k!='root'}; M=P.solve(0,0,H0,q1,flip=True,jitter=0); ft={k:np.array(P.point(M,'shoe'+k,*MID)) for k in 'LR'}; low=max(P.point(M,'shoe'+k,*c)[1] for k in 'LR' for c in SOLE)
        if plant is None: x=0.
        elif st!=ps: x=prev[0]+prev[1][st][0]-ft[st][0]      # new standing foot: it stays where it came down
        else: x=plant-ft[st][0]
        plant=x+ft[st][0]; ps=st; prev=(x,ft); out.append([x,-low,plant]); R[n]=(limbs(P,q,low=low*s),f,sw,m,st)
    return np.array(out)
STAND=-372.   # where he stops
HILL=np.array([(-372,372,0),(-300,360,18),(-252,347,38),(-180,306,96),(-116,256,166),(-62,202,230),(-18,150,288),(40,150,316),(110,190,430),(300,268,760)],float)      # his way up the path (true x, y, depth)
def climb(path):
    """true x for every pose from GO on: it follows his own strides, so that no foot slides, and stands on the brow at BROW and goes on over it"""
    d=path[:,0]-path[GO-1,0]; return STAND+d*(-18-STAND)/d[BROW]
def way(S,n):
    if n<GO: return None
    x=float(S.climb[n]); return x,float(np.interp(x,HILL[:,0],HILL[:,1])),float(np.interp(x,HILL[:,0],HILL[:,2]))
def newparts(S,P):
    '''ONE body (bake_r8.py): a doublet with a waist, near arm from the near shoulder over the chest, far arm from behind it, one pen line everywhere, the new fist round the stick, an open palm. In memory only; the shared rig stays as it is'''
    U='../../s03/'; Q=P.parts; J=__import__('os').path.join; img={'torso':'p_torso8','hips':'p_hips8','armR':'p_armN8','foreR':'p_foreN8','armL':'p_armF9','foreLo':'p_foreF9','legL':'p_leg8','head':'p_head8','shinL':'p_hoseL','shinR':'p_hoseR'}
    for k in [*img.values(),'p_palm8','p_shoe','p_pin']: S.tex(J(P.dir,U+k+'.png'))
    for k,v in img.items(): Q[k]['img']=U+v+'.png'
    Q['armR'].update(pivot=[150.,95.],at=[500.,186.],z=8.); Q['foreR'].update(pivot=[220.,70.],at=[150.,445.],z=9.); Q['m_stick']['at']=[236.,470.]
    Q['handR'].update(img='handL_v4.png',pivot=[478.,516.],at=[236.,470.],scale=.262); Q['armL'].update(at=[84.,158.],z=-2.); Q['foreLo'].update(z=-1.); Q['palm']=dict(img=U+'p_palm8.png',pivot=[300.,44.],parent='foreLo',at=[200.,388.],z=-1.5,scale=.292)
    for k in 'crest earL earR tasL tasR tasC tasD m_crest m_earL m_earR'.split(): Q[k]['img']=U+f'p_t9_{k}.png'; S.tex(J(P.dir,Q[k]['img']))      # without their pale paper rim (bake_r9.py)
    Q['m_head'].update(img=U+'p_t9_m_head_0.png',faces={f'y{i}':U+f'p_t9_m_head_{i}.png' for i in range(-2,3)}); [S.tex(J(P.dir,v)) for v in Q['m_head']['faces'].values()]
    Q['crest']['z']=14.6      # the cock's head lies before the hood, so that one always sees its face
    Q['tasR']['z']=9.9      # his tassel hangs behind the Marotte, never over her face
    for s,z in(('L',2.5),('R',.5)): Q['shoe'+s]=dict(img=U+'p_shoe.png',pivot=[380.,110.],parent='shin'+s,at=[150.,850.],z=z)
    Q['pinN']=dict(img=U+'p_pin.png',pivot=[132,132],parent='armR',at=[150.,92.],z=8.25,scale=.36,fx=dict(edge=0,rim=0)); return P
GONE=('foreL','tasA','tasB')
pins=newparts
def keyparts(S,P):
    '''the same figure once more, painted only with where the light falls on each part (bake_r8.py masks)'''
    import os; hide=set(GONE)
    for n,q in P.parts.items():
        st=os.path.basename(q['img'])[:-4]; f='k_fist8.png' if n=='handR' else 'k_t9_m_head.png' if n=='m_head' else 'k_p_head9.png' if n=='head' else 'k_crest9.png' if n=='crest' else f'k_{st}.png' if st.startswith('p_') and not st.startswith('p_t9') else f'k_{n}.png'; q.pop('faces',None)
        if os.path.exists(C+f): q['img']='../../s03/'+f; q['fx']=dict(edge=0,rim=0,shadow=0); S.tex(os.path.join(P.dir,q['img']))
        else: hide.add(n)
    P.hide_=tuple(hide); return P
def setup(S):
    S.tx={n:S.tex(C+n+'.png') for n in TR+LV}; S.lt={}
    for n in TR:
        for k in('_l','_r'): S.lt[n+k]=S.tex(C+n+k+'.png')
    for n in LV: S.lt[n+'_g']=S.tex(C+n+'_g.png')
    S.fool=newparts(S,Puppet(S,'assets/cut/fool/motley')); S.keyf=keyparts(S,newparts(S,Puppet(S,'assets/cut/fool/motley'))); S.film=film(); S.path=lock(S.fool,S.film); S.path[:,[0,2]]+=STAND-S.path[STOP,0]; S.climb=climb(S.path)
def draw(S,t):
    v=abs(cam(t+.02)[2]-cam(t-.02)[2])/.04
    K=1 if v<830 else 20
    if K==1: return paint(S,t)
    sh_=.012*(.15+.85*smooth(prog(t,FLY+.72,FLY+.95)))      # while he is near in the picture the shutter is quicker, so that he stays a clear cut-out
    for i in range(K):
        n0=len(S._stack)
        with S.group(keep=True) as G: paint(S,min(DUR,t+(i/K-.5+.5/K)*sh_),t)
        S.shader('uniform sampler2D tx; vec4 image(vec2 p){ return vec4(texture(tx,v).rgb,1.); }',dict(tx=G['tex']),opacity=1./(i+1))
        while len(S._stack)>n0: S._pool.append(S._stack.pop())      # hand the layers back at once, or twelve sub-frames would eat the memory
def paint(S,t,T0=None):
    S.ft=t if T0 is None else T0; p=step(S.ft); n=int(round(p*8)); cx,cy,cz=cam(t); S.camera(cx,cy,cz); g=gold(t); dk=dark(t)
    gx,gy=S.project(GX,GY,GZ); gn=(gx/540,-gy/540)
    S.post.update(paper=.40,vig=.34,vcol=(.26,.30,.36),bloom=.5,grain=.024,contrast=1.05,expo=1.02)
    def pc(n,x,y,z,h,flip=False,ax=.5,ay=1.,hz=None,rot=0,sh=.42,rim=1.,gk=1.,br=1.,lx=None,op_=1.,**fx):
        d=F+z-cz
        if d<90: return
        r=F/(F+z); hk=1-math.exp(-max(0.,d-1300)/5600.) if hz is None else hz; op=op_*(1. if d>190 else (d-90)/100.)
        nl=.52 if z<=0 else .78; near=1. if d>1500 else nl+(1-nl)*smooth((d-300)/1200); soft=0. if d>1000 else min(2.4,(1000-d)/300)
        sx,sy=S.project(x if lx is None else lx,y-h*.5*ay,z); edge=1-.42*smooth(abs(sx-gx*.5)/1150); b=dk*br*near*edge; mc=tuple(m*dk*(.55+.45*edge) for m in MIST)
        kw=dict(h=h,flip=flip,anchor=(ax,ay),z=z,rot=rot,sharp=soft-.5,opacity=op)
        S.sprite(S.tx[n],x,y,bright=b*1.08,flat=hk*.92,flatcol=mc,shadow=sh*(1-hk)*op,shadow_blur=30*r,shadow_off=(-9*r,10*r),shadow_col=(.0,.025,.035),**kw,**fx)
        if n in TR: s=sx<gx; k=n+('_r' if s!=flip else '_l')
        else: k=n+'_g'
        dd=math.hypot(sx-gx,(sy-gy)*.5); back=1. if d<GZ+F-cz else .4
        ga=g*gk*dk**1.0*math.exp(-dd/560)*back*(1-hk*.45)*rim*(1.05 if n in TR else .50)*near; ca=(1-hk)*.40*dk*math.exp(-dd/1000)*rim*(1. if n in TR else .22)*near
        tint=tuple(GOLD[i]*ga+COOL[i]*ca for i in range(3))
        if max(tint)>.012: S.sprite(S.lt[k],x,y,tint=tint,blend='add',**kw,**{k:v for k,v in fx.items() if k in('wave','wave_pin','crop','sx')})
    def ground(z,top,h,xs,br):
        for i,(x,fl,up) in enumerate(xs): pc('g_flat2' if fl else 'g_flat',x,top+h-up,z,h,flip=fl==2,br=br,gk=1.,sh=.3)
    def mist(seed,amt,base=-.12,wid=.30): S.shader(MISTSH,dict(seed=float(seed),amt=float(amt),base=base,wid=wid,mc=tuple(m*dk for m in MIST),gc=tuple(c*dk for c in GOLD),gp=gn,gg=float(g*.5*(1-.95*smooth(prog(t,FLY+.82,FLY+1.12))))),res=.25)
    def row(z,y,L,**k):
        for a in L: pc(a[1],a[0],y,z,a[2],flip=bool(a[3]),**k)
    # ---- the far wood: 15500 to 6000 away
    row(15500,135,((-1560,'w_far',800,0),(-520,'w_far',800,1),(520,'w_far',800,0),(1560,'w_far',800,1)),hz=.62,sh=0,rim=.4)
    mist(1,.42,-.08,.4)
    row(11500,58,((-820,'t_two',600,0),(-640,'t_thin',620,1),(-415,'t_beh',620,0),(-250,'t_r',620,0),(-95,'t_two',620,1),(45,'t_thin',640,0),(118,'t_beh',620,1),(268,'t_thin',640,0),(350,'t_left2',640,1),(505,'t_r',640,1),(690,'t_two',640,0),(880,'t_beh',640,0)),sh=.2)
    row(11300,84,((-480,'b_a',150,0),(420,'b_b',140,1),(640,'b_a',170,0),(-900,'b_b',180,1),(-760,'f_low2',150,0),(-250,'f_low2',150,1),(260,'f_low2',140,0),(760,'f_low2',150,1)))
    ground(11200,46,190,[(-900,1,6),(860,0,4),(-60,2,0)],.85)
    if g>0: rays(S,t,n,g); glint(S,t,g,dk)
    mist(2,.44)
    row(7300,84,((-900,'t_r',860,0),(-560,'t_left2',880,0),(-330,'t_thin',860,1),(-165,'t_two',880,1),(20,'t_beh',860,1),(330,'t_thin',860,1),(445,'t_two',880,0),(640,'t_r',860,0),(960,'t_left2',880,1)))
    row(7100,122,((-900,'f_low2',190,1),(-420,'f_low',170,0),(40,'f_low2',150,0),(520,'f_low',170,1),(960,'f_low2',190,1)))
    ground(7000,72,280,[(-980,0,0),(900,1,8),(60,0,0)],.85)
    mist(3,.36)
    row(5000,-190,((-640,'f_crown',560,0),(140,'f_crown',470,1),(860,'f_crown',560,1)))
    row(4800,150,((-880,'b_b',330,0),(-560,'b_a',300,1),(-215,'b_b',250,1),(610,'b_a',290,0),(930,'b_b',340,1)))
    row(4600,112,((-1080,'t_dl2',1200,0),(-720,'t_thin',1100,1),(-430,'t_r',1120,1),(-110,'t_left2',1100,0),(480,'t_dl2',1200,1),(760,'t_beh',1100,1),(1080,'t_two',1100,0)))
    row(4400,170,((-820,'f_low',240,0),(-260,'f_low2',220,1),(440,'f_low2',200,0),(900,'f_low',250,1)))
    ground(4300,104,380,[(1050,0,0),(-960,2,10),(120,1,0)],.80)
    mist(4,.30)
    # ---- the middle wood
    row(3000,-150,((-300,'f_wallA',520,1),(470,'f_wallB',470,0)))
    row(2850,215,((-760,'b_a',420,0),(-215,'b_b',250,1),(-232,'f_low2',150,0),(-160,'f_low',120,1),(840,'b_b',430,0),(1180,'b_a',430,1)))
    row(2700,176,((-900,'t_ivy',1500,0),(-457,'t_dl',1600,1),(650,'t_pale',860,0),(1010,'t_ivy',1500,1)))
    row(2500,262,((-1050,'f_low',330,0),(-420,'f_low',300,1),(380,'f_low2',240,1),(980,'f_low',360,1)))
    pc('f_low',700,322,2380,190,flip=True); pc('f_low2',560,274,2402,165,br=1.05); pc('f_low2',538,246,2400,158,flip=True,br=1.05); pc('f_low',-640,275,2380,250,flip=True)
    ground(2330,156,560,[(-1250,0,20),(1350,2,10),(60,0,0)],.80)
    row(2300,-120,((-900,'f_wallC',760,1),(980,'f_wallC',760,0)))
    mist(5,.24,-.30,.22)
    if g>0: rays(S,t,n,g,.20)      # a little of it lies on trunks and leaves
    row(1200,300,((-700,'t_main',1700,0),(860,'t_left2',1500,1)))
    row(1000,330,((600,'f_low',250,0),(-560,'g_tuss2',210,0),(860,'f_low2',220,1),(-960,'f_low',300,1)))
    # ---- the stage
    ground(900,214,680,[(-1700,1,0),(1800,0,0),(80,1,0)],.75)
    row(560,225,((-590,'f_low',215,0),(-250,'f_low',170,1),(-60,'f_low2',150,0),(200+240*smooth(prog(t,FLY-.1,FLY+.5)),'f_low',185,1)))      # the last bush makes room for the camera
    fool(S,t,n,g,dk,gx,gy,299.9,2000)      # once he is over the brow the hill hides his feet
    for gx_,fl in((0,False),(-2246,True),(2246,True)): pc('g_slope8',gx_,1050,300,1000,flip=fl,sh=0 if fl else .6,gk=1.25,br=.70,lx=0,sx=1.3)      # one meadow, continued in mirror image left and right
    for gx_,fl in((0,False),(-2246,True))[:2 if t<4.0 else 1]: pc('g_blades8',gx_,1050-1000*(1-1186/(1276*1.55)),300,1000*1186/(1276*1.55),flip=fl,sh=0,gk=1.25,br=.78,lx=0,sx=1.3)      # drawn grass on the very same slope
    k_=keys(t,[(5.9,0),(7.4,.55),(11.,1.),(FLY,1.),(FLY+.7,0)])
    if k_>0:      # the light wants him: over the dark grass it comes creeping to his feet, a road of gold, wider the nearer it is; it only grows
        ay=S.project(0,110,300)[1]; ax=gx; bx,by=S.project(STAND+70,YG+30,0); fr=keys(t,[(5.9,0),(8.2,.13),(10.,.24),(11.2,.6),(12.,1.1)],ease=lambda u:u)
        with S.group(keep=True) as K_: S.shader(ROAD,dict(a=(ax/540,-ay/540),b=(bx/540,-by/540),fr=float(fr)))
        for nm_,y_,h_,kk_ in(('g_slope8',1050,1000,1.7),('g_blades8',1050-1000*(1-1186/(1276*1.55)),1000*1186/(1276*1.55),3.2)): S.sprite(S.tx[nm_],0,y_,h=h_,z=300,anchor=(.5,1.),sx=1.3,tint=tuple(c*kk_*k_*dk for c in(1.45,.52,.16)),blend='add',mask=K_['tex'],shadow=0)
    row(280,190,((-470,'f_low',120,0),(520,'f_low',150,1)))
    row(260,372,((610,'g_tuss2',250,0),(-760,'g_tuss1',330,1),(-1130,'f_low',330,0)))
    if t<5: pc('f_low',-1150,420,200,430,br=.55); pc('f_low2',-1105,452,196,230,flip=True,br=.6)      # hides the seam of the meadow at the left edge
    if t>11.7: S.points([[45,303]],[[1150,150]],(.004,.016,.018,.85*smooth(prog(t,11.7,12.5))),z=299)      # shade over the bare strip below the drawn grass
    ba=keys(t,[(.8,0),(2.1,1.),(5.625,1.),(6.6,.50),(11.6,.30),(12.7,0)])
    if ba>0: bx,by=S.project(-300,150,120); S.shader(BANK,dict(c=(bx/540,-by/540),amt=float(.88*ba),mc=tuple(m*dk for m in(.265,.480,.440))),res=.25)      # pale mist behind him: he stands out as one clean cut-out
    eyes(S,t,n,g,dk)
    fool(S,t,n,g,dk,gx,gy,-1,299.9)
    if 3.<t<12.2: pc('g_fringe',STAND-28,YG+25,-6,66,br=.92,sh=0,hz=0,gk=.8,op_=min(1,max(0,(t-3.)/.3),max(0,(12.2-t)/.3)))      # a few blades stand before his feet
    row(-60,604,((770,'g_tuss2',330,1),(-880,'g_tuss1',380,0),(470,'g_tuss0',150,0)))
    row(-120,640,((610,'g_tuss2',200,0),(-420,'g_tuss0',130,1)))
    pc('p_blue',560,520,-110,130,flip=True)
    mist(6,.10,-.75,.25)
    if t>FLY+.4: rays(S,t,n,g,.45*smooth(prog(t,FLY+.4,FLY+.8))); r=keys(t,[(FLY+.4,0),(FLY+1.08,1)]); S.points([[GX,GY]]*2,[[50,50],[21,21]],[(GOLD[0]*.34*r,GOLD[1]*.36*r,GOLD[2]*.40*r,1.),(1.5*r,1.1*r,.52*r,1.)],z=GZ,blend='add')      # the last thing left is the glint
    # ---- near and dark
    row(-250,-190,((-800,'f_hang',760,1),(900,'f_big',900,0)),br=.8)
    pc('t_giant',-925,900,-420,1700,ax=.30,br=.50); pc('t_spin',985,960,-440,2000,flip=True,br=.9)
    if t<5.0: pc('f_top',-1010,-788,-420,340,ax=.30,br=1.1,sh=0)      # the giant's crown goes on above the edge of the scan
    row(-560,640,((-1010,'p_dock',470,0),(640,'p_blue',280,0),(980,'p_dock',470,1)),br=.8)
    if t<3: curtain(S,t,dk)
    if t<.95: S.sprite(C+'in_trunk.png',-1060-(3300*t+900*t*t),0,h=1290,anchor=(0,.5),screen=True,shadow=.8,shadow_blur=60,shadow_off=(10,6),shadow_col=(0,.012,.012))      # the trunk that closed s02 slides on
def glint(S,t,g,dk):
    k=.86; g=g*(1-smooth(prog(t,FLY+.90,FLY+1.14))); u=prog(t,FLY,FLY+1.); w=190*(1+1.9*u*u)      # we fly into it: it grows until its glow has passed us, and in its heart remains the glint
    if g<=0: return
    S.points([[GX,GY]],[[w,w]],(GOLD[0]*.8*g,GOLD[1]*.82*g,GOLD[2]*1.0*g,.5*g),z=GZ,blend='add'); S.points([[GX,GY]],[[36,36]],(2.4*g*k,1.8*g*k,.95*g*k,1.),z=GZ,blend='add')
def rays(S,t,n,g,f=1.):
    '''the painters' way of drawing holy light: fine gold lines, one straight, one waved, behind the trunks'''
    k=keys(t,[(5.7,0),(6.6,.26),(8.4,.50),(11.,.66),(12.8,.72),(FLY,.72),(FLY+.62,.62),(FLY+.82,.40),(FLY+1.08,0)],ease=lambda u:u)
    if k<=.01: return
    S.sprite(raytex(S,n%2 if t<FLY else 0),GX,GY,h=760*keys(t,[(5.7,.55),(8.4,.86),(11.,1.),(12.8,1.05)])*(1+1.5*prog(t,FLY,TE-.10)**1.8),z=GZ,tint=(1.9*k*f,1.45*k*f,.72*k*f),blend='add')      # in the flight its rays stream out past us
def raytex(S,v):
    if ('rays',v) not in S._texs:
        N=1400; a=np.zeros((N,N,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.translate(N/2,N/2); q=np.random.default_rng(5); M=44
        for i in range(M):
            L=min(690,(640 if i%4==0 else 500 if i%2==0 else 390)*(1+.20*q.normal())); an=(i+.18*q.normal()+(.5 if v else 0)*.35)*360/M; c.save(); c.rotate(an); P=skia.Path(); r0=62; w=(2.6 if i%4==0 else 1.5 if i%2==0 else 1.1)*float(np.clip(1+.35*q.normal(),.5,1.7)); X=np.linspace(r0,L,40); wv=np.zeros(40) if i%2==0 else 6.5*np.sin((X-r0)/(L-r0)*6.283*3.5+v*1.2)*np.linspace(.3,1,40); hw=w*(1-(X-r0)/(L-r0))**.7+.25
            P.moveTo(float(X[0]),float(wv[0]-hw[0])); [P.lineTo(float(x),float(y-h)) for x,y,h in zip(X[1:],wv[1:],hw[1:])]; [P.lineTo(float(x),float(y+h)) for x,y,h in zip(X[::-1],wv[::-1],hw[::-1])]; P.close(); c.drawPath(P,skia.Paint(Color=skia.Color(255,255,255),AntiAlias=True)); c.restore()
        s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; al=a[...,3].astype(np.float32)/255; Y,X=np.mgrid[0:N,0:N]; r=np.hypot(X-N/2,Y-N/2)/(N/2); al*=np.clip(1.05-r,0,1)**1.1*np.clip((r-.085)/.09,0,1); o=np.dstack([np.full((N,N,3),255,np.uint8),(al*255).astype(np.uint8)]); S.tex(o,key=('rays',v))
    return S._texs[('rays',v)]
def beast(c,kind,shut):
    '''a hint of the beast round its eyes: a few short dark-green hairs of brow and cheek, that lie close to the lids'''
    P=skia.Paint(Color=skia.Color(84,110,92,78),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=1.1,StrokeCap=skia.Paint.kRound_Cap); up=dict(owl=15,cat=12,dog=12)[kind]
    for s in(-1,1):
        for j in range(7): u=j/6-.5; x=s*(20+26*u); y=-up+9*u*u*2-(3*u if kind in('cat','sly') else 0); c.drawLine(x,y,x+s*(3.2+2*u),y-1.6+2.2*u,P)
        for j in range(4): u=j/3; x=s*(13+15*u); y=up*.95+1.5-3*u; c.drawLine(x,y,x+s*2.6,y+1.4,P)
def eye(c,kind,shut,lx,ly):
    """shut: 0 open, 1 the lid half way down, 2 shut. The outline stays the same in all three, so that one sees: this is the same eye, and it closes"""
    ink=skia.Paint(Color=skia.Color(10,14,16),AntiAlias=True); W=lambda w,col:skia.Paint(Color=skia.Color(*col),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap); LID=(120,106,62); LIDS=(120,106,62)
    for s in(-1,1):
        c.save(); c.translate(s*20,0); c.scale(s,1); w,h,tl={'owl':(12,12,0),'cat':(14,9,-14),'dog':(12.5,9,10)}[kind]; c.rotate(tl); P=skia.Path()
        if kind=='owl': P.addOval(skia.Rect.MakeXYWH(-w,-h,2*w,2*h))
        else: P.moveTo(-w,0); P.quadTo(-w*.2,-h*1.75,w,-h*.1); P.quadTo(w*.1,h*1.45,-w,0)
        if shut<2:
            c.drawPath(P,skia.Paint(Color=skia.Color(226,214,150),AntiAlias=True)); c.save(); c.clipPath(P,True); px,py=(lx*s*w*.34,ly*h*.30); r=h*.82
            c.drawCircle(px,py,r,skia.Paint(Color=skia.Color(196,140,44),AntiAlias=True)); c.drawCircle(px,py,r,W(1.4,(92,58,20)))
            if kind=='cat': c.drawOval(skia.Rect.MakeXYWH(px-1.9,py-r*.95,3.8,r*1.9),ink)
            else: c.drawCircle(px,py,r*.50,ink)
            [c.drawLine(px+r*.55*math.cos(u),py+r*.55*math.sin(u),px+r*.93*math.cos(u),py+r*.93*math.sin(u),W(.55,(104,62,20))) for u in np.arange(0,6.28,.42)]; c.drawCircle(px-r*.3*s,py-r*.35,1.1,skia.Paint(Color=skia.Color(236,222,176),AntiAlias=True)); q=skia.Path(); q.moveTo(-w,1.5); q.quadTo(-w*.2,-h*1.4,w,h*.2); c.drawPath(q,W(3.2,(60,60,30,120)))
            if shut==1: q=skia.Path(); q.moveTo(-w-2,-h*2); q.lineTo(w+2,-h*2); q.lineTo(w+2,-1); q.quadTo(0,h*.50,-w-2,-1); q.close(); c.drawPath(q,skia.Paint(Color=skia.Color(*LID),AntiAlias=True)); c.drawPath(q,W(2.2,(10,14,14)))
            c.restore(); c.drawPath(P,W(2.,(12,16,16)))
        else:      # the lid is down: the same eye, covered by its lid from above; one dark line where the lids meet, low and round, and three short lashes at the outer corner
            if kind=='owl': f=lambda u:(w*u*.99,h*(.12+.50*(1-u*u)))
            else: f=lambda u:(w*u,-.05*h*(1+u)*.5+h*.70*(1-u*u))
            U=np.linspace(-1,1,40); P2=skia.Path(); P2.addPath(P); c.drawPath(P2,skia.Paint(Color=skia.Color(*LIDS),AntiAlias=True)); c.save(); c.clipPath(P2,True)
            q=skia.Path(); q.moveTo(-w*1.1,-h*.55); q.quadTo(0,-h*1.15,w*1.1,-h*.40); c.drawPath(q,W(1.5,(44,42,26))); q=skia.Path(); q.moveTo(-w*.7,-h*.1); q.quadTo(0,-h*.55,w*.7,-h*.05); c.drawPath(q,W(3.4,(176,158,98,120))); c.restore(); c.drawPath(P2,W(1.6,(14,18,16)))
            if kind=='owl': q=skia.Path(); q.moveTo(*f(-1)); [q.lineTo(*f(u)) for u in U]; q.quadTo(w*.8,h*1.2,0,h*1.2); q.quadTo(-w*.8,h*1.2,*f(-1)); q.close(); c.save(); c.clipPath(P2,True); c.drawPath(q,skia.Paint(Color=skia.Color(62,58,36),AntiAlias=True)); c.restore()      # the lower lid, darker
            q=skia.Path(); q.moveTo(*f(U[0])); [q.lineTo(*f(u)) for u in U]; c.drawPath(q,W(3.4,(8,12,12))); [c.drawLine(*f(u),f(u)[0]+2.5+3.*u,f(u)[1]+3.6,W(1.7,(8,12,12))) for u in(.35,.65,.92)]
        c.restore()
EYES=[(-470,-400,2350,156,'owl',1.25),(650,-330,2300,180,'cat',1.625),(-60,-430,2100,140,'dog',2.0),(376,-440,2350,156,'owl',2.375),(872,-215,2000,160,'cat',2.625),(-640,-110,2300,136,'dog',2.875),(646,-70,2300,140,'dog',3.125)]      # seen from the near camera (NEARCAM): screen place, depth, width of the pair, and when they open: one pair after another, the last before the camera moves
NEARCAM=(-312.,76.,1103.)
def eyes(S,t,n,g,dk):
    '''one pair after another they open and look at him; on the very pose he looks up all of them are shut, and stay shut'''
    gone=smooth(prog(t,5.35,5.95))      # when the light comes they are no longer there
    if gone>=1: return
    for i,(px,py,z,w,kind,op) in enumerate(EYES):
        m=n-round(op*8)
        if m<0: continue
        d=(F+z-NEARCAM[2])/F; r=F/(F+z); x,y=(px*d+NEARCAM[0])*r,(py*d+NEARCAM[1])*r; s=w*d*r/204*3/1.05; shut=min(2,n-SHUT+1) if n>=SHUT else 1 if m==0 else 0; pop=1.14 if m==1 else 1.
        fx=float(S.path[n,0]) if n<GO else STAND; a=math.atan2(60-y,fx-x); q=round(a/(math.pi/4)); lx,ly=math.cos(q*math.pi/4),math.sin(q*math.pi/4)
        S.points([[x,y]],[[122*s,64*s]],(.004,.022,.028,.60*(1-gone)),z=z)
        S.sprite(eyetex(S,kind,shut,q%8,lx,ly),x,y,scale=s/3.*1.05*pop,z=z,bright=(1.16 if shut<2 else 1.0)*dk,flat=.05,flatcol=MIST,opacity=1-gone)
def byhand(a,seed,shut):
    '''drawn by a pen, not by a compass: the line wobbles, the paint is thin, streaky and a little dirty'''
    r=np.random.default_rng(seed); h,w=a.shape[:2]; N=lambda sx,sy:(lambda n:n/n.std())(cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy)); Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    f=a.astype(np.float32)/255; f[...,:3]*=f[...,3:]; o=cv2.remap(f,X+N(11,11)*2.3+N(3,3)*.5,Y+N(11,11)*2.0+N(3,3)*.5,cv2.INTER_LINEAR); al=o[...,3:]; c=o[...,:3]/(al+1e-4)
    if not shut: st=N(1.1,4.5)*.075+N(2.2,2.2)*.05+N(14,9)*.06; c=c*(1+st)[...,None]*np.array([.93,.90,.84],np.float32); L=c@np.array([.3,.59,.11],np.float32); c=L[...,None]+(c-L[...,None])*.88
    return np.ascontiguousarray((np.dstack([c.clip(0,1),al.clip(0,1)])*255).astype(np.uint8))
def eyetex(S,kind,shut,q,lx,ly):
    k=('eye',kind,shut,0 if shut else q)
    if k not in S._texs:
        a=np.zeros((300,320,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.translate(160,150); c.scale(3,3); beast(c,kind,shut); eye(c,kind,shut,lx,ly); s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; a=np.ascontiguousarray(a)
        if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]].copy()
        al=a[...,3:4].astype(np.float32); a=np.concatenate([np.where(al>0,np.clip(a[...,:3]*255./np.maximum(al,1),0,255),0),al],-1).astype(np.uint8); S.tex(byhand(a,(dict(owl=3,cat=17,dog=31)[kind]+q),shut),key=k)
    return S._texs[k]
def fool(S,t,n,g,dk,gx,gy,lo=-1,hi=400):
    q,f,sw,m,st=S.film[n]; x,dy,pl=S.path[n]; ft_=x; z=0; W=way(S,n)
    if W: r=F/(F+W[2]); x,yg,z=W[0]*r,W[1]*r,W[2]; ft_=x; dy*=r
    else: yg=YG; r=1.
    if not lo<=z<hi: return
    y=yg+dy; h=H0*r; far=F+z-S.cam[2]; fd=1.
    if far<60: return
    tt=n/8+1e-4; lift=keys(t,[(0,1.),(5.625,1.),(6.6,.5),(8.4,.42)]); sh_=keys(t,[(5.625,1.),(6.6,0)]); fl=1.15*smooth(prog(n,GO,BROW+1)); still=0. if UP+2<=n<OPEN-1 else 1.      # sub-frames of one picture share one pose. lift: how solid he is before the mist
    with S.group(keep=True) as G:
        S.fool.draw(x,y,h,t=tt,pose=add(q,{k:v*.6*still for k,v in dangle(tt).items() if k!='crest'}),face=f,swap=sw,show=('marotte','openL'),hide=GONE,mface=m,flip=True,seed=3,jitter=still,z=z)
    kk=0. if W and z>300 else min(1.,max(0.,g)*1.6)*(1. if n<GO else max(0.,1-(n-GO)/9.)); KT=G
    if kk>0:
        with S.group(keep=True) as KT: S.keyf.draw(x,y,h,t=tt,pose=add(q,{k:v*.6*still for k,v in dangle(tt).items() if k!='crest'}),show=('marotte','openL'),hide=S.keyf.hide_,flip=True,seed=3,jitter=still,z=z)
    sx,sy=S.project(x,y-h*.5,z); s=S.cammat(z); k=s[0,0]/S.ss; dx,dy_=gx-sx,gy-sy; nn=math.hypot(dx,dy_); d=(dx/nn,-dy_/nn)
    fx,fy=S.project(ft_+6*r,yg+2,z); vis=min(1.,(far-60)/70)
    S.points([[ft_+5*r,yg+3*r]],[[230*r,34*r]],(0.,.010,.014,.80*vis),z=z)
    S.shader(CAST,dict(tx=G['tex'],ft=(fx/540,-fy/540),a=float(dx/nn*1.15),b=.30,k=float((.20+.42*min(1,g))*vis*(1. if z<295 else 0.)),siz=float(h*k/540)))
    if sh_>.01: S.shader(BACKSH,dict(tx=G['tex'],k=.55*sh_,of=(-7.,11.),bl=26.))
    bk=min(1.,g*1.2)*(1. if n<GO else 1.+.5*min(1.,(n-GO)/11.))      # how much the light is behind him: his front in cool shade, his edge hot; on the brow almost black
    warm=lambda a,b:tuple(x+(y-x)*lift for x,y in zip(a,b))
    S.shader(LIT,dict(km=KT['tex'],kk=float(kk),wk=float(1. if n<GO else max(.45,1-(n-GO)*.06)),so=float(lift),ol=float(max(.35,lift)*.92),tx=G['tex'],dir=d,ctr=(sx/540,-sy/540),siz=h*k*.55/540,bk=float(bk),sc=float(min(2.2,max(.5,h*k/640))*(1. if n<GO else .55)),gk=float(g*.58),ck=.42*dk,dk=(1.14+.06*lift)*dk*(1-.62*fl),gc=GOLD,cc=warm((.66,.86,.84),(.90,.90,.84))),opacity=min(1.,(far-60)/70))
CUR=[# behind
(-980,'t_beh',1700,1,.62,.90,.55),(-800,'t_r',1750,0,.55,.95,.55),(-585,'t_thin',1900,1,.46,1.0,.55),(-335,'t_two',1600,1,.34,1.1,.55),(-60,'t_r',1650,1,.22,1.2,.5),(300,'t_left2',1700,1,.30,1.1,.55),(560,'t_two',1600,0,.42,1.05,.55),(790,'t_beh',1700,0,.52,1.0,.55),(990,'t_thin',1900,0,.6,.95,.55),
# in front
(-880,'t_ivy',3000,0,.50,1.25,.85),(-665,'t_two',1500,1,.40,1.3,.9),(890,'t_ivy',2900,1,.46,1.25,.85),(660,'t_left2',1560,0,.36,1.3,.9),(-440,'t_dl',3500,1,.26,1.45,.95),(425,'t_dl2',2900,1,.22,1.45,.95),(-190,'t_main',2300,0,.12,1.65,1.),(150,'t_spin1',2700,1,.05,1.75,1.05)]
def curtain(S,t,dk):
    for x,nm,h,fl,t0,far,br in CUR:
        u=ease_io(prog(t,t0*.7+.04,t0*.7+1.75),2.2); s=1+.5*u; sg=1 if x>-70 else -1; ax,ay=(.5,.5)
        if u>=1: continue
        X=x+sg*u*1050*far; kw=dict(h=h*s,anchor=(ax,ay),flip=bool(fl),screen=True,sharp=.3+1.*u); k=nm+('_g' if nm not in TR else '_r' if (X<0)!=bool(fl) else '_l')
        S.sprite(S.tx[nm],X,50*u,bright=(.62-.2*u)*br,flat=.10,flatcol=(.03,.07,.075),shadow=.8,shadow_blur=46,shadow_off=(0,6),shadow_col=(0,.012,.018),**kw)
        S.sprite(S.lt[k],X,50*u,tint=tuple(c*.22*min(1,u*3) for c in COOL),blend='add',**kw)
