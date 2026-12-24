"""s03 THE DARK WOOD. A paper theatre of 18 depths cut from Gerard David's two forest panels (Mauritshuis), with trunks, plants and a stag from Antwerp, Bening and Phebus.
Everything is placed as it looks with the camera at rest; the camera only moves forward."""
from kit import *
import numpy as np, math, skia, cv2
import sys; sys.path.insert(0,'scenes/t_drolleries')
from moves import snail_crawl, snail_x as _snx
from scipy.interpolate import PchipInterpolator as PCH
DUR=10.5
F=1600.; C='assets/cut/s03/'
TR=['t_spin','t_spin1','t_main','t_dl','t_dl2','t_ivy','t_left2','t_two','t_thin','t_beh','t_r','t_trunk']
LV=['t_giant','t_birch','t_pale','t_twigL','t_twigR','f_big','f_hang','f_hang2','f_crown','f_wallA','f_wallB','f_wallC','f_low','f_low2','w_far','g_slope8','g_flat','g_flat2','g_tuss1','g_tuss2','g_tuss0','p_dock','p_blue','p_stump2','p_mush','p_stag','p_stag_shut','g_blades8','g_fringe','p_lamp2','f_top','b_a','b_b','b_c']
MIST=(.150,.315,.300); GOLD=(1.0,.60,.20); COOL=(.26,.58,.54)
GX,GY,GZ=185,-12,8200.; GXW,GYW=GX*(GZ+F)/F,GY*(GZ+F)/F; ZEND=6500.
# ------------------------------------------------------------------ camera, light
# in, the trick, near him for the quarrel, back to let him run, and after him into the light
_cz=PCH([0,.8,1.6,2.3,3.2,4.8,5.45,6.15,7.65,8.15,8.55,8.95,9.27,9.67,10.12,10.44],[-950,-430,110,418,478,502,520,1090,1130,860,610,650,1180,2850,5300,ZEND]); _cx=PCH([0,1.2,2.4,4.7,5.4,6.15,7.6,8.35,8.9,9.65,10.44],[-190,-235,-272,-278,-250,-214,-206,-60,5,410,GXW]); _cy=PCH([0,1.6,2.4,4.8,5.4,6.15,7.6,8.4,8.9,9.5,10.44],[-40,62,90,100,106,98,96,70,60,70,GYW+40*(GZ+F-ZEND)/F])
CX0,CY0,CZ0=-275.,95.,480.      # the camera while the wood plays its trick (2.3 to 4.9 s)
def at(px,py,z):
    '''where to put a thing so that it stands at screen point px,py during the trick; and how much larger it looks there'''
    d=(F+z-CZ0)/F; r=F/(F+z); return (px*d+CX0)*r,(py*d+CY0)*r,1/(d*r)
def cam(t):      # arrives just before the last frame (10.458), so that the glint sits exactly where s04 begins
    t=min(t,10.44); return float(_cx(t)),float(_cy(t)),float(_cz(t))
def gold(t): return keys(t,[(0,0),(4.80,0),(4.95,.10),(5.12,1.35),(5.5,.75),(6.3,1.),(7.0,1.02),(7.18,.52),(7.52,.42),(7.68,1.30),(7.95,1.05),(8.2,1.),(9.4,1.1),(10.5,.95)])
def hop(t): return 30*max(0.,math.sin(math.pi*prog(t,7.58,7.86)))+16*max(0.,math.sin(math.pi*prog(t,7.86,8.06)))-9*smooth(prog(t,7.05,7.3))*(1-smooth(prog(t,7.5,7.6)))      # it sinks with his courage, and then it jumps: come!
_dk=PCH([0,1.4,8.6,9.3,9.5,9.65,9.8,10.0,10.2,10.35,10.44],[.55,1.,1.,.95,.70,.60,.51,.385,.26,.155,.05])      # the end: from 9.3 on evenly down to the lone glint (measured: a straight line in screen brightness)
def dark(t): return float(_dk(min(t,10.44)))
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
CAST='''uniform sampler2D tx; uniform vec2 ft; uniform float a,b,k,siz; vec4 image(vec2 p){ if(p.y>ft.y+.02) return vec4(0); float hh=(ft.y-p.y)/b; float s=0.; float j=hash12(gl_FragCoord.xy)*6.283; float r0=(.006+.05*hh/siz)*siz;
 for(int i=0;i<18;i++){ float q=sqrt((float(i)+.5)/18.)*r0; float an=float(i)*2.39996+j; vec2 o=vec2(cos(an),sin(an))*q; vec2 c=vec2(p.x+a*hh+o.x,ft.y+hh+o.y); vec2 u=vec2(c.x*R.y/R.x,c.y)*.5+.5; s+=texture(tx,u).a; } s/=18.; return vec4(0.,.012,.018,s*k*(1.-.55*smoothstep(0.,siz*1.1,hh))); }'''
# ------------------------------------------------------------------ the Fool: every pose of the scene, feet locked to the ground
H0=385.; YG=372.
HOOT,TURN,LOOK,BACK,AWAY=18,21,24,31,34      # pose numbers: the owl; HE turns round; he dares to look; HE turns back; two poses later every eye is open
SHUT=LOOK        # the body turns first, the head stays turned away: he does not dare. On the pose his head comes round every eye is shut: nobody is ever caught
GO,BROW,OVER=65,69,73      # he sets off; he stands on the brow of the hill before the light; he is over it
def turned(n): return TURN<=n<BACK      # the whole paper Fool is turned over on his toe: he faces left, the way he came
FWD=(0,0,0,-1,1); EDGE=.40      # how broad the paper figure looks on the one pose in which it is seen nearly edge on
STK=1.14; PL=590.; PQ=470.      # his stick, a hand longer than in the rig, so that it stands on the ground while he holds it
# Arms are given the way one sees them: angles from hanging straight down, 90 = level in front of him, 180 = up.  far=(upper, fore) of the far arm, whose shoulder is hidden behind the chest;
# grip=('carry',hx,hy,w): the near fist at hx,hy of the torso picture, the stick leaning w (minus = forward);  grip=('plant',d,w): the stick stands on the ground d in front of him
def _leg(s,a,b,c,d,wa=0,wb=0): o='R' if s=='L' else 'L'; return {f'leg{s}':a,f'shin{s}':b,f'leg{o}':c,f'shin{o}':d,f'shoe{s}':wa,f'shoe{o}':wb}
def _step(s,k):      # s swings through, the other carries. shoe: angle of the sole to the ground, minus = toe down
    return [dict(_leg(s,52,-84,-4,-5,-22,0),torso=-7),dict(_leg(s,40,-20,-13,-9,20,0),torso=-10),dict(_leg(s,24,-8,-21,-24,0,-30),torso=-8),dict(_leg(s,5,-9,-24,-44,0,-52),torso=-6)][k]
def lean(d,kn=0): return dict(legL=9-d+kn,shinL=-5-2*kn,legR=-9-d+kn,shinR=-6-1.9*kn,shoeL=0,shoeR=0)      # hips d degrees forward over the feet, knees bent by kn
STD=dict(legL=9,shinL=-5,legR=-9,shinR=-6,shoeL=0,shoeR=0)      # both soles flat, weight on both legs
def film():
    """(pose, face, swap, mface, mswap, stance) for each pose number 0..84"""
    R=[]
    for n in range(85):
        q=dict(STD); f='concentrate'; m='worry'; sw={}; st='R'; far=(20,40); grip=('carry',70,400,-30); mh=(0,1); hd=0; cr=FWD
        if n<HOOT:
            u=n+2; k=u%4; i=u//4; s='LR'[i%2]; q=_step(s,k); st=s if k==3 else ('R' if s=='L' else 'L')
            hd=[-2,3,-3,0][k]; f='curious' if (n//6)%2 else 'concentrate'; far=[(58,96),(66,108),(52,92),(44,80)][k]; grip=('carry',70,400+[0,8,-6,4][k],-30+[0,3,-2,1][k])
        elif n<38:   # GRANDMOTHER'S FOOTSTEPS. Caught on one foot, the other one up behind him
            up=[(-34,-66),(-33,-62),(-35,-68)][n%3]; q=dict(legL=5,shinL=-7,legR=up[0],shinR=up[1],shoeL=0,shoeR=-96); st='L'
            if n<TURN:       # the hoot: he stops dead, arm in the air; the cock looks round first
                q['torso']=-9 if n<TURN-1 else -5; far=(112,146); hd=4 if n<TURN-1 else -4; f=m='shock' if n<TURN-1 else 'worry'; cr=FWD if n<TURN-1 else (-14,0,0,1,1); sw={} if n<TURN-1 else {'eyes':'right'}
            elif n<BACK:     # he turns round: first edge on, then with his eyes screwed up; then he dares to look, hand over his brow, and there is nobody
                f='worry'; m='worry'; q['torso']=-6
                if n==TURN: q['torso']=0; q['root']=(0,0,0,EDGE,1.02); sw={'eyes':'tight'}; far=(90,140)
                elif n<LOOK: q['torso']=6; hd=(-4,0,0,-1,1); sw={'eyes':'tight'}; far=(84,152)
                else:
                    q['torso']=-14 if n<LOOK+2 else -11; far=(98,163) if n<LOOK+5 else (70,120); hd=[8,8,3,3,-5,-5,-1][n-LOOK]; sw={'eyes':['wide','wide','left','left','right','right','fwd'][n-LOOK]}; f='worry' if n<LOOK+6 else 'calm'; cr=(6 if n%2 else 0,0,0,-1,1)
            else:            # he turns away, much relieved; and then: everybody. Only the Marotte sees them
                q['torso']=-3; far=(28,62); hd=-2; f='calm'; sw={'mouth':'smile'}
                if n==BACK: q['root']=(0,0,0,EDGE,1.02); q['torso']=0; m='worry'
                elif n<AWAY: hd=[5,-3][n-BACK-1]; m='calm'; sw={'mouth':'smile','eyes':'happy'}
                else: m='shock'; mh=(-6 if n%2 else 4,-1.12); f='calm' if n<AWAY+3 else 'curious'; sw={'mouth':'smile'} if n<AWAY+3 else {}
        elif n<40:   # puts the foot down again, very quietly, and feels something on the back of his neck
            q=dict(_leg('L',6,-7,-20,-32,0,-30) if n<39 else STD); q['torso']=-3; far=(30,58); st='L'; f='worry'; sw={'eyes':'up'} if n<39 else {'eyes':'right'}; cr=(8,0,0,-1,1); hd=3; m='shock'; mh=(5 if n%2 else -5,-1.12); grip=('carry',70,420,-24) if n<39 else ('plant',PL,3)
        elif n<48:   # the glint. He throws his arm up against it; then it sinks, and he leans towards the light with his whole body
            i=n-40; q=lean([-3,-3,-2,0,1,3,4,5][i],[5,4,2,0,0,0,0,0][i]); q['torso']=[9,8,6,1,-4,-8,-11,-12][i]; hd=[8,7,5,0,-1,1,2,2][i]; f='shock' if n<43 else 'wonder'; far=[(112,186),(116,182),(114,178),(104,158),(86,124),(72,104),(66,96),(66,94)][i]; m='shock' if n<44 else 'worry'; grip=('plant',[PL,PL,PL,PL-30,PL-60,PL-90,PQ,PQ][i],[7,7,6,4,1,-2,-4,-5][i]); cr=(-26,0,-10,-1,1.12) if n<43 else (-12,0,0,-1,1.06)
        elif n<61:   # the quarrel, near enough to read, told with the whole body: lean, look down, show, sag
            i=n-48; q=lean([5,5,1,0,0,1,6,7,6,2,-3,-5,-5][i],[0,0,0,0,0,0,0,0,0,3,9,12,12][i]); q['torso']=[-13,-13,-7,-4,-4,-5,-14,-16,-14,-5,-6,-9,-9][i]; hd=[2,2,-8,-13,-13,-11,3,4,3,-6,-14,-18,-18][i]; f=['wonder']*2+['curious']*4+['delight']*3+['worry']+['sad']*3; f=f[i]; cr=(-12,0,0,-1,1.06) if i<2 or 6<=i<9 else (4,0,0,-1,1) if i<9 else (12,0,0,-1,.96)
            far=[(68,96),(68,96),(58,88),(50,76),(48,74),(50,78),(84,104),(92,112),(86,104),(60,76),(30,42),(13,22),(12,20)][i]; m='worry' if i<2 else 'blink' if i<6 else 'stare' if i<9 else 'angry'; sw={'eyes':'down'} if 2<=i<6 or i>9 else {'eyes':'fwd'} if i==9 else {}
            mh={2:(8,1),3:(-8,-1),4:(8,1),5:(-6,-1),9:(13,1),10:(-13,-1),11:(13,1),12:(-9,-1)}.get(i,(0,-1)); mh=(mh[0],1.18*mh[1]); grip=('plant',PQ,-5)      # its head is still, but for the two noes: one shake on each bell
        elif n<GO:   # the light jumps up again: he sees it, he straightens, he draws back for a run
            i=n-61; q=lean([-1,2,-5,-6][i],[5,0,9,12][i]); q['torso']=[-3,-3,10,12][i]; hd=[4,3,5,6][i]; f=['wonder','happy','delight','delight'][i]; sw={}; cr=(-22,0,-6,-1,1.1); m='stare'; mh=(0,-1.18); far=[(40,66),(62,96),(66,124),(58,126)][i]; grip=('plant',PQ,[-5,-5,3,5][i])
        elif n<BROW or n>=OVER:        # ...and goes anyway: big strides up the path
            k=[1,2,3,1][(n-GO)%4]; i=(n-GO+1)//4 if n<BROW else (n-OVER)//4; i=0 if n<GO+3 else 1 if n<BROW else i; s='LR'[i%2]; q=_step(s,k); q['torso']-=7; st=s if k==3 else ('R' if s=='L' else 'L'); f='delight'; cr=(-12,0,0,-1,1.08); m='shock'; mh=(-6,-1.18); far=(92,100) if k==1 else (84,92); grip=('carry',40,380,-34); hd=4
        else:        # on the brow, black against the light: he lands, flings his arm up to greet it, and leans out after it
            i=n-BROW; q=[dict(legL=30,shinL=-40,legR=-8,shinR=-34,shoeL=0,shoeR=-24),dict(legL=13,shinL=-7,legR=-15,shinR=-6,shoeL=0,shoeR=-10),dict(legL=12,shinL=-5,legR=-15,shinR=-4,shoeL=0,shoeR=-14),dict(legL=34,shinL=-34,legR=-14,shinR=-20,shoeL=0,shoeR=-30)][i]; q['torso']=[-13,3,5,-15][i]; far=[(58,72),(104,122),(110,132),(82,92)][i]; hd=[2,9,10,6][i]; f='delight'; cr=[(6,0,0,-1,1),(-24,0,-6,-1,1.12),(-26,0,-6,-1,1.12),(-12,0,0,-1,1.05)][i]; m='shock'; mh=(-4,-1.18); grip=('carry',60,400,[-24,-12,-10,-26][i]); st='L'
        q['head']=hd; q['crest']=cr; q['m_head']=(mh[0],0,0,mh[1],abs(mh[1])/STK); q['_far']=far; q['_grip']=grip; R.append((q,f,sw,m,st))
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
        q1={k:v for k,v in limbs(P,q).items() if k!='root'}; M=P.solve(0,0,H0,q1,flip=not turned(n),jitter=0); ft={k:np.array(P.point(M,'shoe'+k,*MID)) for k in 'LR'}; low=max(P.point(M,'shoe'+k,*c)[1] for k in 'LR' for c in SOLE)
        if plant is None: x=0.
        elif st!=ps: x=prev[0]+prev[1][st][0]-ft[st][0]      # new standing foot: it stays where it came down
        else: x=plant-ft[st][0]
        plant=x+ft[st][0]; ps=st; prev=(x,ft); out.append([x,-low,plant]); R[n]=(limbs(P,q,low=low*s),f,sw,m,st)
    return np.array(out)
STAND=-318.   # where he stops
HILL=[(-252,347,38),(-180,306,96),(-116,256,166),(-62,202,230),(-18,150,288)]      # GO..BROW: his way up the path (true units)
_wz=PCH([73,74,75,76,77,78,80,82,84,86],[335,520,1080,1950,2950,4050,6100,7450,8000,8150]); _wy=PCH([72.9,73,74,75,76,84,86],[232,238,322,378,388,388,388])
def way(n,t=0.):
    '''where he is in the wood: true x, y, depth. Up the path, a moment on the brow; then down behind it (knee, hip, chest) and on before us between the trees until the light has him. From there his place moves with the camera, only his limbs move in poses'''
    if n<GO: return None
    if n<OVER: return HILL[min(n-GO,len(HILL)-1)]
    u=max(73.,t*8); z=float(_wz(u)); return -18+1056*(z-288)/7900,float(_wy(u)),z
def newparts(S,P):
    '''ONE body (bake_r8.py): a doublet with a waist, near arm from the near shoulder over the chest, far arm from behind it, one pen line everywhere, the new fist round the stick, an open palm. In memory only; the shared rig stays as it is'''
    U='../../s03/'; Q=P.parts; J=__import__('os').path.join; img={'torso':'p_torso8','hips':'p_hips8','armR':'p_armN8','foreR':'p_foreN8','armL':'p_armF8','foreLo':'p_foreF8','legL':'p_leg8','head':'p_head8','shinL':'p_hoseL','shinR':'p_hoseR'}
    for k in [*img.values(),'p_palm8','p_shoe','p_pin']: S.tex(J(P.dir,U+k+'.png'))
    for k,v in img.items(): Q[k]['img']=U+v+'.png'
    Q['armR'].update(pivot=[150.,95.],at=[500.,186.],z=8.); Q['foreR'].update(pivot=[220.,70.],at=[150.,445.],z=9.); Q['m_stick']['at']=[236.,470.]
    Q['handR'].update(img='handL_v4.png',pivot=[478.,516.],at=[236.,470.],scale=.262); Q['armL'].update(at=[92.,196.],z=-2.); Q['foreLo'].update(z=-1.); Q['palm']=dict(img=U+'p_palm8.png',pivot=[300.,44.],parent='foreLo',at=[200.,388.],z=-1.5,scale=.292)
    for s,z in(('L',2.5),('R',.5)): Q['shoe'+s]=dict(img=U+'p_shoe.png',pivot=[380.,110.],parent='shin'+s,at=[150.,850.],z=z)
    Q['pinN']=dict(img=U+'p_pin.png',pivot=[132,132],parent='armR',at=[150.,92.],z=8.25,scale=.36,fx=dict(edge=0,rim=0)); return P
GONE=('foreL','tasA','tasB')
pins=newparts
def keyparts(S,P):
    '''the same figure once more, painted only with where the light falls on each part (bake_r8.py masks)'''
    import os; hide=set(GONE)
    for n,q in P.parts.items():
        st=os.path.basename(q['img'])[:-4]; f='k_fist8.png' if n=='handR' else f'k_{st}.png' if st.startswith('p_') else f'k_{n}.png'; q.pop('faces',None)
        if os.path.exists(C+f): q['img']='../../s03/'+f; q['fx']=dict(edge=0,rim=0,shadow=0); S.tex(os.path.join(P.dir,q['img']))
        else: hide.add(n)
    P.hide_=tuple(hide); return P
def setup(S):
    S.tx={n:S.tex(C+n+'.png') for n in TR+LV}; S.lt={}
    for n in TR:
        for k in('_l','_r'): S.lt[n+k]=S.tex(C+n+k+'.png')
    for n in LV: S.lt[n+'_g']=S.tex(C+n+'_g.png')
    for k in('owl_body','owl_head','owl_shut'): S.tx['p_'+k]=S.tex(C+'p_'+k+'.png'); S.lt['p_'+k+'_g']=S.tex(C+'p_'+k+'_g.png')
    for k in FOX: S.tx[k]=S.tex(C+k+'.png'); S.lt[k+'_g']=S.tex(C+k+'_g.png')
    S.fool=newparts(S,Puppet(S,'assets/cut/fool/motley')); S.keyf=keyparts(S,newparts(S,Puppet(S,'assets/cut/fool/motley'))); S.snail=Puppet(S,'assets/cut/cast/snail'); S.film=film(); S.path=lock(S.fool,S.film); S.path[:,[0,2]]+=STAND-S.path[44,0]
def draw(S,t):
    v=abs(cam(t+.02)[2]-cam(t-.02)[2])/.04
    K=1 if v<830 else 20
    if K==1: return paint(S,t)
    sh_=.012*(.35+.65*smooth(prog(t,9.1,9.7)))      # while he is near in the picture the shutter is quicker, so that he stays a clear cut-out
    for i in range(K):
        n0=len(S._stack)
        with S.group(keep=True) as G: paint(S,min(DUR,t+(i/K-.5+.5/K)*sh_),t)
        S.shader('uniform sampler2D tx; vec4 image(vec2 p){ return vec4(texture(tx,v).rgb,1.); }',dict(tx=G['tex']),opacity=1./(i+1))
        while len(S._stack)>n0: S._pool.append(S._stack.pop())      # hand the layers back at once, or twelve sub-frames would eat the memory
def paint(S,t,T0=None):
    S.ft=t if T0 is None else T0; p=step(S.ft); n=int(round(p*8)); cx,cy,cz=cam(t); S.camera(cx,cy,cz); g=gold(t); dk=dark(t)
    gx,gy=S.project(GX,GY-hop(t),GZ); gn=(gx/540,-gy/540)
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
    def mist(seed,amt,base=-.12,wid=.30): S.shader(MISTSH,dict(seed=float(seed),amt=float(amt),base=base,wid=wid,mc=tuple(m*dk for m in MIST),gc=tuple(c*dk for c in GOLD),gp=gn,gg=float(g*.5*(1-.95*smooth(prog(t,9.5,10.42))))),res=.25)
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
    fool(S,t,n,g,dk,gx,gy,7300,99999)
    row(7300,84,((-900,'t_r',860,0),(-560,'t_left2',880,0),(-330,'t_thin',860,1),(-165,'t_two',880,1),(20,'t_beh',860,1),(330,'t_thin',860,1),(445,'t_two',880,0),(640,'t_r',860,0),(960,'t_left2',880,1)))
    row(7100,122,((-900,'f_low2',190,1),(-420,'f_low',170,0),(40,'f_low2',150,0),(520,'f_low',170,1),(960,'f_low2',190,1)))
    ground(7000,72,280,[(-980,0,0),(900,1,8),(60,0,0)],.85)
    mist(3,.36)
    fool(S,t,n,g,dk,gx,gy,5000,7300)
    row(5000,-190,((-640,'f_crown',560,0),(140,'f_crown',470,1),(860,'f_crown',560,1)))
    row(4800,150,((-880,'b_b',330,0),(-560,'b_a',300,1),(-215,'b_b',250,1),(610,'b_a',290,0),(930,'b_b',340,1)))
    row(4600,112,((-1080,'t_dl2',1200,0),(-720,'t_thin',1100,1),(-430,'t_r',1120,1),(-110,'t_left2',1100,0),(480,'t_dl2',1200,1),(760,'t_beh',1100,1),(1080,'t_two',1100,0)))
    row(4400,170,((-820,'f_low',240,0),(-260,'f_low2',220,1),(440,'f_low2',200,0),(900,'f_low',250,1)))
    ground(4300,104,380,[(1050,0,0),(-960,2,10),(120,1,0)],.80)
    mist(4,.30)
    fool(S,t,n,g,dk,gx,gy,2990,5000)
    # ---- the middle wood
    row(3000,-150,((-300,'f_wallA',520,1),(470,'f_wallB',470,0)))
    row(2850,215,((-760,'b_a',420,0),(-215,'b_b',250,1),(-232,'f_low2',150,0),(-160,'f_low',120,1),(840,'b_b',430,0),(1180,'b_a',430,1)))
    row(2700,176,((-900,'t_ivy',1500,0),(-457,'t_dl',1600,1),(650,'t_pale',860,0),(1010,'t_ivy',1500,1)))
    row(2500,262,((-1050,'f_low',330,0),(-420,'f_low',300,1),(380,'f_low2',240,1),(980,'f_low',360,1)))
    pc('p_stag_shut' if SHUT<=n<AWAY or n in(12,45,71) else 'p_stag',548,249,2450,312,flip=True,br=1.25); pc('f_low',700,322,2380,190,flip=True); pc('f_low2',560,274,2402,165,br=1.05); pc('f_low2',538,246,2400,158,flip=True,br=1.05); pc('f_low',-640,275,2380,250,flip=True)
    ground(2330,156,560,[(-1250,0,20),(1350,2,10),(60,0,0)],.80)
    row(2300,-120,((-900,'f_wallC',760,1),(980,'f_wallC',760,0)))
    mist(5,.24,-.30,.22)
    if g>0: rays(S,t,n,g,.20)      # a little of it lies on trunks and leaves
    fool(S,t,n,g,dk,gx,gy,1200,2990)
    row(1200,300,((-700,'t_main',1700,0),(860,'t_left2',1500,1)))
    row(1000,330,((600,'f_low',250,0),(-560,'g_tuss2',210,0),(860,'f_low2',220,1),(-960,'f_low',300,1)))
    fool(S,t,n,g,dk,gx,gy,900,1200)
    # ---- the stage
    ground(900,214,680,[(-1700,1,0),(1800,0,0),(80,1,0)],.75)
    row(560,225,((-590,'f_low',215,0),(-250,'f_low',170,1),(-60,'f_low2',150,0),(300,'f_low',175,1)))
    fool(S,t,n,g,dk,gx,gy,300,900)
    for gx_,fl in((0,False),(-2246,True),(2246,True)): pc('g_slope8',gx_,1050,300,1000,flip=fl,sh=0 if fl else .6,gk=1.25,br=.70,lx=0,sx=1.3)      # one meadow, continued in mirror image left and right
    for gx_,fl in((0,False),(-2246,True))[:2 if t<2.6 else 1]: pc('g_blades8',gx_,1050-1000*(1-1186/(1276*1.55)),300,1000*1186/(1276*1.55),flip=fl,sh=0,gk=1.25,br=.78,lx=0,sx=1.3)      # drawn grass on the very same slope
    row(280,190,((-470,'f_low',120,0),(520,'f_low',150,1)))
    row(260,372,((610,'g_tuss2',250,0),(-760,'g_tuss1',330,1),(-1130,'f_low',330,0)))
    ba=keys(t,[(.8,0),(2.1,1.),(4.8,1.),(5.4,.50),(8.1,.30),(8.7,0)])
    if ba>0: bx,by=S.project(-300,150,120); S.shader(BANK,dict(c=(bx/540,-by/540),amt=float(.88*ba),mc=tuple(m*dk for m in(.265,.480,.440))),res=.25)      # pale mist behind him: he stands out as one clean cut-out
    pc('p_stump2',-640,388,420,330,flip=True,br=.86); owl(S,n,pc); eyes(S,t,n,g,dk)
    fox(S,n,pc,dk)
    for a,b,z,h,ro,fl in LAMPS[:1]: X,Y,k=at(a,b,z); pc('p_lamp2',X,Y,z,h/k,flip=fl,rot=ro,ax=.03,ay=.75,hz=.06,br=.78,sh=.5,gk=.6,sat=.88); pc('g_tuss0',X,Y+16/k,z-5,44/k,br=.95)
    fool(S,t,n,g,dk,gx,gy)
    if t<8.9: pc('g_fringe',STAND-28,YG+25,-6,66,br=.92,sh=0,hz=0,gk=.8,op_=max(0,1-max(0,t-8.6)/.3))      # a few blades stand before his feet
    if BROW-1<=n<OVER: w_=way(n); r_=F/(F+w_[2]); [pc('g_fringe',w_[0]*r_+o_,w_[1]*r_+7,w_[2]-3,h_,br=.62,sh=0,hz=.10,gk=.35,flip=f_) for o_,h_,f_ in((-28,25,False),(34,22,True),(70,24,False))]      # his soles stand in the grass of the brow
    row(-60,540,((770,'g_tuss2',330,1),(-880,'g_tuss1',380,0),(470,'g_tuss0',150,0)))
    row(-120,585,((610,'g_tuss2',200,0),(-420,'g_tuss0',130,1)))
    pc('p_blue',560,520,-110,130,flip=True)
    for a,b,z,h,ro,fl in LAMPS[1:]: X,Y,k=at(a,b,z); pc('p_lamp2',X,Y,z,h/k,flip=fl,rot=ro,ax=.03,ay=.75,hz=0,br=.70,sh=.5,gk=.6,sat=.88); pc('g_tuss0',X,Y+26/k,z-5,74/k,br=.85)
    mist(6,.10,-.75,.25)
    if t>9.3: r=keys(t,[(9.3,0),(10.35,1)]); S.points([[GX,GY]]*2,[[50,50],[21,21]],[(GOLD[0]*.34*r,GOLD[1]*.36*r,GOLD[2]*.40*r,1.),(1.5*r,1.1*r,.52*r,1.)],z=GZ,blend='add')      # the last thing left is the glint
    # ---- near and dark
    row(-250,-190,((-700,'f_hang',760,1),(900,'f_big',900,0)),br=.8)
    pc('t_giant',-900,900,-420,1700,ax=.30,br=1.25); pc('t_spin',985,960,-440,2000,flip=True,br=.9)
    if t<2.6: pc('f_top',-900,-788,-420,340,ax=.30,br=1.1,sh=0)      # the giant's crown goes on above the edge of the scan
    row(-560,640,((-720,'p_dock',470,0),(640,'p_blue',280,0),(980,'p_dock',470,1)),br=.8)
    if t<3: curtain(S,t,dk)
    if t<1.15: S.sprite(C+'in_trunk.png',-1060-(1150*t+1250*t*t),0,h=1290,anchor=(0,.5),screen=True,shadow=.8,shadow_blur=60,shadow_off=(10,6),shadow_col=(0,.012,.012))      # the trunk that closed s02 slides on
FOX=['p_fox_'+k for k in('open_m4','open_2','wide_m16','wide_m14','wide_m11','wide_m10','wide_10','shut_24','shut_34','open_m4_w','open_2_w','wide_m11_w','wide_10_w')]
LAMPS=[(915,268,700,92,18,True),(640,600,-150,132,-52,False)]      # lantern berries: screen point of the stem, depth, height, turn
def fox(S,n,pc,dk):
    '''the one right behind him. Creeps when he creeps, sleeps when he looks, stares when he does not'''
    z=50; X,Y,k=at(-432,392,z); s=.385/k; dx=(-(HOOT-n)*41. if n<HOOT else 0 if n<AWAY+3 else 9. if n<AWAY+5 else 17. if n<44 else 17.-38*(n-43)); walk_=n<HOOT or n in(AWAY+3,AWAY+5) or n>43
    if n>52: dx=-46.+[0,-3][n%2]; walk_=False      # out of the picture while the two quarrel; when we draw back it has crept out again and stares after him
    if n>OVER+1: return
    rb=(1.0 if n%2 else -.8) if walk_ else 0; dy=(-3. if n%2 else 0) if walk_ else 0
    nm,rh='p_fox_open',[-4,2][(n//4)%2]
    if HOOT<=n<SHUT: nm,rh='p_fox_wide',-10
    elif SHUT<=n<AWAY: nm,rh='p_fox_shut',34 if n>SHUT else 24
    elif AWAY<=n<AWAY+4: nm,rh='p_fox_wide',-16 if n==AWAY else -11
    elif n>=40: nm,rh='p_fox_wide',-14 if n<44 else 10
    jx,jy=X+dx,Y-435*s+dy; w=(F+z)/F
    S.points([[X+dx-640*s,Y+2],[X+dx-60*s,Y-46*s]],[[760*s,40*s],[560*s,34*s]],(0.,.012,.016,.62),z=z); 
    st='_w' if walk_ and n%2 and f'{nm}_{rh}_w'.replace('-','m') in FOX else ''
    pc(f'{nm}_{rh}{st}'.replace('-','m'),jx,jy,z,1000*s,ax=1440/1900,ay=525/1000,rot=rb,hz=.10,br=.82,sh=.45,gk=.7,sat=.92)      # one piece: bake_r4.py bends the neck
def owl(S,n,pc):
    '''sits behind him. It is the sound. When he looks, it is asleep.'''
    if n<9: return      # behind the Fool his head would sit on the Fool's shoulders
    x,y,z,h=-662,176,430,205; k=h/654.; hy=y-h+211*k       # bottom of the head picture
    shut=(SHUT<=n<AWAY) or n in(11,44,62); fl=-1 if (n in(6,7,8,9) or 41<=n<56 or n>=70) else 1; bob={HOOT-1:-4,HOOT:5,HOOT+1:4,HOOT+2:2}.get(n,0)
    pc('p_owl_body',x,y,z,h,br=1.0); nm='p_owl_shut' if shut else 'p_owl_head'
    # head turns about the neck (u=.71 of the picture)
    hk=dict(h=211*k,ax=.71 if fl>0 else .71); pc(nm,x+(.71-.5)*302*k,hy+bob,z,211*k,flip=fl<0,ax=.71,rot=[0,-6,5,0][min(3,max(0,n-HOOT+1))] if HOOT-1<=n<HOOT+3 else 0,sh=.2)
def snail_x(p): return _snx(p,1.1,10)
def glint(S,t,g,dk):
    k=.82+.18*math.sin(t*5.1)*math.sin(t*3.3); g=g*(1-smooth(prog(t,9.5,10.4)))
    if g<=0: return
    GY=globals()['GY']-hop(t); S.points([[GX,GY]],[[190,190]],(GOLD[0]*.8*g,GOLD[1]*.82*g,GOLD[2]*1.0*g,.5*g),z=GZ,blend='add'); S.points([[GX,GY]],[[36,36]],(2.4*g*k,1.8*g*k,.95*g*k,1.),z=GZ,blend='add')
def rays(S,t,n,g,f=1.):
    '''the painters' way of drawing holy light: fine gold lines, one straight, one waved, behind the trunks'''
    k=keys(t,[(4.95,0),(5.08,1.),(5.7,.62),(6.6,.42),(7.02,.42),(7.2,.14),(7.52,.12),(7.66,.80),(8.1,.46),(8.6,.42),(9.5,0)])
    if k<=.01: return
    S.sprite(raytex(S,n%2),GX,GY-hop(t),h=760*(1.08 if t<5.2 else 1.),z=GZ,tint=(1.9*k*f,1.45*k*f,.72*k*f),blend='add')
def raytex(S,v):
    if ('rays',v) not in S._texs:
        N=1400; a=np.zeros((N,N,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.translate(N/2,N/2); q=np.random.default_rng(5); M=44
        for i in range(M):
            L=min(690,(640 if i%4==0 else 500 if i%2==0 else 390)*(1+.20*q.normal())); an=(i+.18*q.normal()+(.5 if v else 0)*.35)*360/M; c.save(); c.rotate(an); P=skia.Path(); r0=62; w=(2.6 if i%4==0 else 1.5 if i%2==0 else 1.1)*float(np.clip(1+.35*q.normal(),.5,1.7)); X=np.linspace(r0,L,40); wv=np.zeros(40) if i%2==0 else 6.5*np.sin((X-r0)/(L-r0)*6.283*3.5+v*1.2)*np.linspace(.3,1,40); hw=w*(1-(X-r0)/(L-r0))**.7+.25
            P.moveTo(float(X[0]),float(wv[0]-hw[0])); [P.lineTo(float(x),float(y-h)) for x,y,h in zip(X[1:],wv[1:],hw[1:])]; [P.lineTo(float(x),float(y+h)) for x,y,h in zip(X[::-1],wv[::-1],hw[::-1])]; P.close(); c.drawPath(P,skia.Paint(Color=skia.Color(255,255,255),AntiAlias=True)); c.restore()
        s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; al=a[...,3].astype(np.float32)/255; Y,X=np.mgrid[0:N,0:N]; r=np.hypot(X-N/2,Y-N/2)/(N/2); al*=np.clip(1.05-r,0,1)**1.1*np.clip((r-.085)/.09,0,1); o=np.dstack([np.full((N,N,3),255,np.uint8),(al*255).astype(np.uint8)]); S.tex(o,key=('rays',v))
    return S._texs[('rays',v)]
def beast(c,kind,shut):
    '''whose eyes they are: a dark head in the dark, with ears, brow and muzzle, drawn with short strokes of the pen'''
    r=np.random.default_rng(dict(owl=3,cat=17,dog=31,sly=47)[kind]); H=dict(owl=[(-39,-14),(-37,-40),(-22,-29),(0,-32),(22,-29),(37,-40),(39,-14),(41,6),(26,20),(0,23),(-26,20),(-41,6)],cat=[(-38,-10),(-38,-46),(-20,-26),(0,-28),(20,-26),(38,-46),(38,-10),(36,8),(18,19),(0,23),(-18,19),(-36,8)],dog=[(-34,-20),(-20,-28),(0,-30),(20,-28),(34,-20),(47,-6),(44,18),(35,7),(17,20),(0,24),(-17,20),(-35,7),(-44,18),(-47,-6)],sly=[(-40,-8),(-44,-32),(-24,-20),(0,-21),(24,-20),(44,-32),(40,-8),(27,8),(10,21),(0,24),(-10,21),(-27,8)])[kind]
    P=skia.Path(); n=len(H); mid=lambda a,b:((a[0]+b[0])/2,(a[1]+b[1])/2); P.moveTo(*mid(H[-1],H[0])); [P.quadTo(*H[i],*mid(H[i],H[(i+1)%n])) for i in range(n)]; P.close(); c.drawPath(P,skia.Paint(Color=skia.Color(7,21,25,205),AntiAlias=True)); ln=lambda x,y,X,Y,w,col:c.drawLine(x,y,X,Y,skia.Paint(Color=skia.Color(*col),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)); fur=(74,104,90,150); pale=(118,138,108,170)
    for i in range(n):
        a,b=H[i],H[(i+1)%n]
        for t in np.arange(.08,1,.17): x,y=a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t; x,y=x*.93,y*.90; k=3.5+3*r.uniform(); nn=math.hypot(x,y)+1e-6; ln(x,y,x+x/nn*k+r.normal()*.8,y+y/nn*k+1.2,.9,fur)
    for s in(-1,1):
        for j in range(5): u=j/4; ln(s*(7+24*u),-13-5*math.sin(u*3)+(4 if kind in('cat','sly') else 0)*(1-u),s*(11+25*u),-17-5*math.sin(u*3),1.2,pale)      # brow
        if kind=='owl': [ln(s*(20+15*math.cos(u)),15*math.sin(u),s*(20+19*math.cos(u)),19*math.sin(u),.9,fur) for u in np.arange(-.9,3.6,.4)]
        else: ln(s*2,13,s*8,17,1.3,pale)
    [ln(-4+2*j,10+abs(j-2),-2+j,15,1.4,pale) for j in range(5)]
def eye(c,kind,shut,lx,ly):
    ink=skia.Paint(Color=skia.Color(10,14,16),AntiAlias=True); W=lambda w,col:skia.Paint(Color=skia.Color(*col),AntiAlias=True,Style=skia.Paint.kStroke_Style,StrokeWidth=w,StrokeCap=skia.Paint.kRound_Cap)
    for s in(-1,1):
        c.save(); c.translate(s*20,0); c.scale(s,1); w,h,tl={'owl':(12,12,0),'cat':(14,8.5,-14),'dog':(12,8,10),'sly':(14,5.5,-8)}[kind]; c.rotate(tl); P=skia.Path()
        if kind=='owl': P.addOval(skia.Rect.MakeXYWH(-w,-h,2*w,2*h))
        else: P.moveTo(-w,0); P.quadTo(-w*.2,-h*1.75,w,-h*.1); P.quadTo(w*.1,h*1.45,-w,0)
        if shut: c.drawPath(P,skia.Paint(Color=skia.Color(40,56,50),AntiAlias=True)); q=skia.Path(); q.moveTo(-w,0); q.quadTo(0,h*.9,w,0); c.drawPath(q,W(2.6,(16,24,24))); q=skia.Path(); q.moveTo(-w*.8,-h*.45); q.quadTo(0,h*.42,w*.8,-h*.4); c.drawPath(q,W(1.5,(134,150,112)))
        else:
            c.drawPath(P,skia.Paint(Color=skia.Color(226,214,150),AntiAlias=True)); c.save(); c.clipPath(P,True); px,py=(lx*s*w*.34,ly*h*.30); r=h*(.82 if kind!='sly' else 1.1)
            c.drawCircle(px,py,r,skia.Paint(Color=skia.Color(196,140,44),AntiAlias=True)); c.drawCircle(px,py,r,W(1.4,(92,58,20)))
            if kind=='cat': c.drawOval(skia.Rect.MakeXYWH(px-1.9,py-r*.95,3.8,r*1.9),ink)
            else: c.drawCircle(px,py,r*.50,ink)
            [c.drawLine(px+r*.55*math.cos(u),py+r*.55*math.sin(u),px+r*.93*math.cos(u),py+r*.93*math.sin(u),W(.55,(104,62,20))) for u in np.arange(0,6.28,.42)]; c.drawCircle(px-r*.3*s,py-r*.35,1.1,skia.Paint(Color=skia.Color(236,222,176),AntiAlias=True)); q=skia.Path(); q.moveTo(-w,1.5); q.quadTo(-w*.2,-h*1.4,w,h*.2); c.drawPath(q,W(3.2,(60,60,30,120))); c.restore(); c.drawPath(P,W(2.,(12,16,16)))
        c.restore()
EYES=[(-725,-300,2350,104,'cat',9),(-398,-392,2200,82,'owl',99),(-722,-98,1500,92,'sly',4),(345,-425,2350,96,'owl',99),(-128,-438,2100,76,'dog',2),(808,-196,2000,114,'cat',99),(598,-118,3300,64,'dog',0),(-402,-128,2300,70,'dog',6),(700,-262,2300,84,'sly',7),(535,50,780,62,'owl',3),(890,176,1700,98,'cat',10)]      # where they are on the screen during the trick, depth, width of the pair, and how long after the light has come they slip away (99 = they stay)
def eyes(S,t,n,g,dk):
    '''everybody. Open while he does not look, shut on the very pose he turns round, open again on the pose he turns back'''
    trick=HOOT-3<=n<40
    for i,(px,py,z,w,kind,go) in enumerate(EYES):
        if F+z-cam(t)[2]<350: continue
        x,y,k=at(px,py,z); s=w/(204*k)*3/1.05; b=int((n+rnd('ph',i)*30)%(17+int(rnd('per',i)*14)))
        if n<4+int(rnd('open',i)*9) or n>45+go: continue
        shut=(SHUT<=n<AWAY) or n==45+go or (not trick and (b==0 or (b==3 and i%3==0))); pop=1.26 if n==AWAY else 1.14 if AWAY<n<40 else 1.
        tx,ty=(GX,GY) if 39<=n<56 else (-318,170); a=math.atan2(ty-y,tx-x); q=round(a/(math.pi/4)); lx,ly=math.cos(q*math.pi/4),math.sin(q*math.pi/4); far=z>2600
        S.points([[x,y]],[[(120 if shut else 150)*s,(56 if shut else 84)*s]],(.004,.022,.028,.30),z=z)
        S.sprite(eyetex(S,kind,shut,q%8,lx,ly),x,y,scale=s/3.*1.05*pop,z=z,bright=(1.12 if not shut else .72)*dk*(.86 if far else 1.),flat=(.05 if not shut else .22)+.10*far,flatcol=MIST)
def byhand(a,seed,shut):
    '''drawn by a pen, not by a compass: the line wobbles, the paint is thin, streaky and a little dirty'''
    r=np.random.default_rng(seed); h,w=a.shape[:2]; N=lambda sx,sy:(lambda n:n/n.std())(cv2.GaussianBlur(r.normal(size=(h,w)).astype(np.float32),(0,0),sigmaX=sx,sigmaY=sy)); Y,X=np.mgrid[0:h,0:w].astype(np.float32)
    f=a.astype(np.float32)/255; f[...,:3]*=f[...,3:]; o=cv2.remap(f,X+N(11,11)*2.3+N(3,3)*.5,Y+N(11,11)*2.0+N(3,3)*.5,cv2.INTER_LINEAR); al=o[...,3:]; c=o[...,:3]/(al+1e-4)
    if not shut: st=N(1.1,4.5)*.075+N(2.2,2.2)*.05+N(14,9)*.06; c=c*(1+st)[...,None]*np.array([.93,.90,.84],np.float32); L=c@np.array([.3,.59,.11],np.float32); c=L[...,None]+(c-L[...,None])*.88
    return np.ascontiguousarray((np.dstack([c.clip(0,1),al.clip(0,1)])*255).astype(np.uint8))
def eyetex(S,kind,shut,q,lx,ly):
    k=('eye',kind,shut,0 if shut else q)
    if k not in S._texs:
        a=np.zeros((300,320,4),np.uint8); s=skia.Surface(a); c=s.getCanvas(); c.translate(160,225); c.scale(3,3); beast(c,kind,shut); eye(c,kind,shut,lx,ly); s.flushAndSubmit() if hasattr(s,'flushAndSubmit') else None; a=np.ascontiguousarray(a)
        if skia.kN32_ColorType==skia.kBGRA_8888_ColorType: a=a[...,[2,1,0,3]].copy()
        al=a[...,3:4].astype(np.float32); a=np.concatenate([np.where(al>0,np.clip(a[...,:3]*255./np.maximum(al,1),0,255),0),al],-1).astype(np.uint8); S.tex(byhand(a,(dict(owl=3,cat=17,dog=31,sly=47)[kind]+q),shut),key=k)
    return S._texs[k]
def fool(S,t,n,g,dk,gx,gy,lo=-1,hi=300):
    q,f,sw,m,st=S.film[n]; x,dy,pl=S.path[n]; ft_=x if not turned(n) and n!=BACK else pl+(S.path[HOOT,0]-S.path[HOOT,2]); z=0; W=way(n,S.ft)
    if W: r=F/(F+W[2]); x,yg,z=W[0]*r,W[1]*r,W[2]; ft_=x; dy*=r
    else: yg=YG; r=1.
    if not lo<=z<hi: return
    y=yg+dy; h=H0*r; far=F+z-S.cam[2]; fd=1-smooth(prog(t,10.0,10.38))
    if far<130 or fd<=0: return
    tt=n/8+1e-4; lift=keys(t,[(0,1.),(4.85,1.),(5.08,.5),(5.4,.42)]); sh_=keys(t,[(4.8,1.),(5.1,0)])      # sub-frames of one picture share one pose. lift: how solid he is before the mist
    if z==0: snail(S,n,tt,g,dk,gx,gy)
    with S.group(keep=True) as G:
        S.fool.draw(x,y,h,t=tt,pose=add(q,{k:v*.6 for k,v in dangle(tt).items() if k!='crest'}),face=f,swap=sw,show=('marotte','openL'),hide=GONE,mface=m,flip=not turned(n),seed=3,z=z)
    kk=0. if W and z>300 else min(1.,max(0.,g)*1.6)*(1. if n<GO else max(0.,1-(n-GO+1)/4.)); KT=G
    if kk>0 and not turned(n):
        with S.group(keep=True) as KT: S.keyf.draw(x,y,h,t=tt,pose=add(q,{k:v*.6 for k,v in dangle(tt).items() if k!='crest'}),show=('marotte','openL'),hide=S.keyf.hide_,flip=True,seed=3,z=z)
    sx,sy=S.project(x,y-h*.5,z); s=S.cammat(z); k=s[0,0]/S.ss; dx,dy_=gx-sx,gy-sy; nn=math.hypot(dx,dy_); d=(dx/nn,-dy_/nn)
    fx,fy=S.project(ft_+6*r,yg+2,z); vis=min(1.,(far-130)/260)
    S.points([[ft_+5*r,yg+3*r]],[[230*r,34*r]],(0.,.010,.014,.80*vis),z=z)
    S.shader(CAST,dict(tx=G['tex'],ft=(fx/540,-fy/540),a=float(dx/nn*1.15),b=.30,k=float((.20+.42*min(1,g))*vis*(1. if z<295 else 0.)),siz=float(h*k/540)))
    if sh_>.01: S.shader(BACKSH,dict(tx=G['tex'],k=.55*sh_,of=(-7.,11.),bl=26.))
    bk=min(1.,g*1.2)*(1. if n<GO else 1.+.5*min(1.,(n-GO)/4.))      # how much the light is behind him: his front in cool shade, his edge hot; on the brow almost black
    warm=lambda a,b:tuple(x+(y-x)*lift for x,y in zip(a,b))
    S.shader(LIT,dict(km=KT['tex'],kk=float(kk),wk=float(1. if n<GO else max(.10,1-(n-GO+1)*.3)),so=float(lift),ol=float(max(.35,lift)*.92),tx=G['tex'],dir=d,ctr=(sx/540,-sy/540),siz=h*k*.55/540,bk=float(bk),sc=float(min(2.2,max(.5,h*k/640))*(1. if n<GO else .55)),gk=float(g*.58),ck=.42*dk,dk=(1.14+.06*lift)*dk,gc=GOLD,cc=warm((.66,.86,.84),(.90,.90,.84))),opacity=fd*min(1.,(far-130)/260))
def snail(S,n,tt,g,dk,gx,gy):
    if not 8<n<OVER+3: return
    x,y=-600+snail_x(n/8),YG+26; S.points([[x+8,y+1]],[[118,17]],(0.,.010,.014,.75),z=-40)
    with S.group(keep=True) as G: S.snail.draw(x,y,46,t=tt,pose=snail_crawl(n/8,1.1),face='asleep' if SHUT<=n<AWAY else 'calm' if n<41 else 'us' if n<50 else 'calm',flip=True,seed=8,z=-40)
    sx,sy=S.project(x,y-20,-40); k=S.cammat(-40)[0,0]/S.ss; nn=math.hypot(gx-sx,gy-sy); b=min(1.,g*1.2)
    S.shader(LIT,dict(km=G['tex'],kk=0.,wk=1.,so=.3,ol=.4,bk=float(b),sc=.6,tx=G['tex'],dir=((gx-sx)/nn,-(gy-sy)/nn),ctr=(sx/540,-sy/540),siz=60*k/540,gk=float(g*.40),ck=.42*dk,dk=.95*dk,gc=GOLD,cc=(.72,.84,.80)))
    pc_=S.tx['g_fringe']; S.sprite(pc_,x+6,y+11,h=34,anchor=(.5,1),z=-44,bright=.80*dk); S.sprite(pc_,x-46,y+13,h=30,anchor=(.5,1),z=-46,flip=True,bright=.74*dk)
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
