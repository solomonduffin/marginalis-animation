import re
f='scenes/s11/scene.py'; s=open(f,encoding='utf-8').read()
def cut(a,b,new):
    """replace from the line that starts with a up to (not including) the line that starts with b"""
    global s
    i=s.index('\n'+a)+1; j=s.index('\n'+b,i)+1; s=s[:i]+new.rstrip('\n')+'\n'+s[j:]
s=s.replace("All positions are given as seen in the last, wide frame (camera 0,0, zoom 1).","""All positions are given as seen in the last, wide frame (camera 0,0, zoom 1).
Two clocks: t is the scene's own second; TT(t) is the older, longer clock on which the gags were first timed. The shell, the insert with the Fool and the Marotte in the wide shot use t, everything else TT(t).""")
s=s.replace("DUR=17.0;","DUR=16.5;")
s=s.replace("hh=_mod('s11_hh','scenes/t_heavenhell/moves.py')","hh=_mod('s11_hh','scenes/t_heavenhell/moves.py')\nCUT0,CUT1=13.25,14.875      # the insert: the Fool on his tower\nTW=[(0,.5),(5.5,6.),(6.25,7.),(10.75,11.5),(13.25,14.),(14.875,14.375),(16.5,16.75)]\ndef TT(t):\n    if t<CUT1 and t>=CUT0: return 14.\n    return keys(t,TW,lambda u:u) if t<CUT0 else lerp(14.375,16.75,(t-CUT1)/(16.5-CUT1))",1)
s=s.replace("for f in('easel_back','easel_A','easel_B','babel','splat',","S.w10=None\n    for f in('easel_back','easel_A','easel_B','ftower_front','ftower_back','pcity','bushA','bushB','splat',")
s=s.replace("(8.6,(562,152,1.58)),(11.55,(568,158,1.68)),(12.6,(0,0,1.)),(17,(0,0,1.))]","(8.6,(562,152,1.58)),(11.55,(568,158,1.68)),(12.6,(0,0,1.)),(13.0,(0,0,1.)),(14.,(-30,-4,1.05)),(14.375,(-30,-4,1.05)),(16.3,(0,0,1.)),(17,(0,0,1.))]")
s=s.replace("(4.4,(-560,163,1.68)),(5.15,(-545,-62,1.74)),(7.5,(-582,-92,2.0)),(7.95,(-582,-92,2.02))","(4.4,(-560,163,1.68)),(5.15,(-535,-104,1.66)),(7.5,(-566,-128,1.86)),(7.95,(-566,-128,1.88))")
s=s.replace("(12.9,(40,-60,900)),(13.4,(-60,330,430)),(14.2,(-60,330,430)),(15,(0,-60,1500))","(12.9,(40,-60,900)),(13.3,(60,370,330)),(14.4,(40,330,330)),(15,(0,-60,1500))")
s=s.replace("(12.6,.25),(13.0,.3),(13.4,.75),(14.0,.75),(14.6,0)","(12.6,.25),(12.8,.3),(13.3,.85),(14.4,.75),(14.9,0)")
s=s.replace("uniform float k; uniform float d;\nvec4 image(vec2 p){ vec2 q=(p-c)/vec2(1.25,1.); float a=smoothstep(r*1.35,r*.45,length(q)+.10*(fbm(p*2.2)-.5));","uniform float k; uniform float d; uniform vec2 c2; uniform float r2;\nvec4 image(vec2 p){ vec2 q=(p-c)/vec2(1.25,1.); float n=.10*(fbm(p*2.2)-.5); float a=smoothstep(r*1.35,r*.45,length(q)+n); a=max(a,smoothstep(r2*1.35,r2*.45,length(p-c2)+n));")
s=s.replace("px,py=S.project(x,y,150);","px,py=S.project(x,y,150); qx,qy=S.project(FX_,FY_-70,3000); r2=250*ramp(t,12.9,13.4)*(1-ramp(t,14.4,14.9))+.01;").replace("r=r*S.cam[3]/540,k=k,","r=r*S.cam[3]/540,c2=(qx/540,-qy/540),r2=r2*S.cam[3]/540,k=k,")
# the far tower
cut('def babel(S,t):','def sunrise',r'''
FX_,FY_,FK=-252,-262,.275      # middle of the red wheel on top of the Fool's round tower, and its scale
def ftower(S,p,x,y,k,z,fx,ffx,pose,face,flip,hf=1.12,back='ftower_back',front='ftower_front',d=None,**fk):
    d=d or C; S.sprite(d+back+'.png',x,y-150*k,w=660*k,anchor=(.5,0),z=z,**fx)
    M=S.fool.draw(x-10*k,y+16*k,480*k*hf,t=p,z=z,flip=flip,seed=2,pose=pose,face=face,show=('robe','crown','compass'),**{**ffx,**fk})
    S.sprite(d+front+'.png',x,y-150*k,w=660*k,anchor=(.5,0),z=z,**fx); return M
def far_pose(R):
    """R: the scene's own second. He waves the Compass at the town; after the insert he has turned away"""
    if R<CUT1: q=(R*1.1)%1; w=18*sin(2*pi*q); return dict(root=(3*sin(2*pi*q),0,0),armR=-118+w,foreR=-24+.6*w,h_compass=20,armL=42-w,foreL=20,head=-6),'delight',True
    return dict(torso=7,head=15,crest=20,armR=-12,foreR=-10,h_compass=66,armL=8,foreL=4),'sad',False
def babel(S,t):
    """the Fool's tower, round, the red wheel on top, him with crown and Compass, and the tear still open beside him"""
    d=dusk(t); x,y,k_=FX_,FY_,FK; hz=ramp(t,4.4,4.9)*(1-ramp(t,8.1,8.5)); w=1-ramp(t,11.6,12.3); fl=.16+.22*w+.22*hz; f=dict(flat=lerp(fl,.92,d),flatcol=(lerp(.46,.17,d),lerp(.60,.04,d),lerp(.78,.075,d))); R=S.R_; p=step(R); q,fc,fp=far_pose(p)
    flare=(1+1.3*prog(p,12.0,12.125)*(1-prog(p,12.75,13.2))); kk=(1-.45*d)*(1-.9*hz); k=flare*kk*(.62+.20*sin(p*7.3)+.14*sin(p*13.1)); X,Y=x+62,y-96
    S.points([[X-20,Y+20]],[[330*flare**.4,330*flare**.4]],(.62,.42,1.,.46*k),z=3000,blend='add'); S.points([[X,Y],[X,Y],[X+3,Y+4]],[[74,190],[15,150],[6,96]],[(.80,.45,1.25,.75*k),(1.5,1.25,1.7,k),(1.8,1.8,1.9,k)],rot=9,z=3000,blend='add')
    ftower(S,R,x,y,k_,3000,f,dict(flat=lerp(.05+.4*w,.94,d),flatcol=f['flatcol']),add(dangle(R,1.3,1.5),q),fc,fp)
''')
# gag 2: people on the wall with things in their hands
cut('def knights(S,t):','# ------------------------------------------------ gag 1',r'''
def ease_(p,K): return keys(p,K,lambda u:u)
#          x    y   h    first pose, hand (part,px,py), arm keys by pose of a throw: take, show, wind up, wind up, let go, follow
CREW=[('vil_overseer',-392,-60,244,5.0,('foreL',318,62),[dict(armL=30,foreL=20),dict(armL=-38,foreL=-20),dict(armL=-96,foreL=-46,torso=-9,head=-6),dict(armL=-34,foreL=-8,torso=9,head=4),dict(armL=6,foreL=14,torso=13,head=8),dict(armL=24,foreL=22,torso=4)]),
      ('sol_green',-334,-52,236,5.25,('armR',165,560),[dict(armR=-10),dict(armR=-78),dict(armR=-176,torso=-8,head=-6),dict(armR=-104,torso=8,head=4),dict(armR=-48,torso=12,head=6),dict(armR=-14,torso=3)]),
      ('vil_yellow',-452,-60,246,4.875,('foreL',382,186),[dict(armL=40,foreL=30),dict(armL=-22,foreL=-42),dict(armL=-88,foreL=-66,torso=-10,head=-7),dict(armL=-42,foreL=-22,torso=9,head=4),dict(armL=6,foreL=8,torso=13,head=8),dict(armL=30,foreL=24,torso=4)]),
      ('sol_red',-506,-52,236,5.125,('foreL',74,288),[dict(armL=8,foreL=0),dict(armL=-40,foreL=-66),dict(armL=-112,foreL=-70,torso=-7,head=-5),dict(armL=-58,foreL=-66,torso=8,head=4),dict(armL=-20,foreL=-50,torso=11,head=6),dict(armL=4,foreL=-10,torso=3)])]
HAT0=6.375      # pose at which the hats come off
HATS={0:('hat_grey',62,0),1:('hat_straw',104,0),2:('hat_mauve',64,0)}
def crew_pose(i,p):
    """(pose, thing in the hand: None | 'flower' | 'hat', number of the throw)"""
    n_,x,y,h,t0,hand,K=CREW[i]; o=add(vm.TREMBLE({},p) if 0 else {},{}); h0=HAT0+.125*(i%2)
    if i in HATS and p>=h0-.125:
        j=int((p-h0)*8+1e-6) if p>=h0 else -1
        if j<0: return dict(K[2],torso=0,head=4),None,9       # the hand goes up to the hat
        if j==0: return dict(K[1],torso=-2),'hat',9
        if j==1: return K[2],'hat',9
        if j<=3: return K[j+1],None,9
        if j<9: return K[5],None,9
        return dict(K[5],torso=5,head=7),None,9
    a=p-t0
    if a<0 or a>=1.5: return (dict(K[1],torso=2) if -.25<=a<0 else dict(K[5])),('flower' if -.25<=a<0 else None),0
    c=int(a/.75); j=int((a-c*.75)*8+1e-6); order=(2,3,4,5,0,1); m=order[j]; return K[m],('flower' if m in(1,2) else None),c+(1 if m in(0,1) else 0)
def crew_solve(S,i,p):
    n_,x,y,h,t0,hand,K=CREW[i]; P_=getattr(S,n_); q,_,_=crew_pose(i,p); M=P_.solve(x,y,h,pose=q,flip=True,seed=20+i,t=p); return P_.point(M,*hand)
def release(S,i,c):
    """when and from where flower number c of person i leaves the hand"""
    t0=CREW[i][4]+.75*c+.125; return t0,crew_solve(S,i,t0)
def bunch(i,c): return [FLOW[(i*2+c+j*3)%len(FLOW)] for j in(0,1)]
def knights(S,t):
    p=step(t); z=262; S.held=[]
    for i in(1,3,0,2):
        n_,x,y,h,t0,hand,K=CREW[i]; P_=getattr(S,n_); turn=p>14.4+.125*i; q,has,c=crew_pose(i,p); idle=p<4.5 or p>8.25; hatoff=i in(0,2) and p>=HAT0+.125*(i%2)
        face='shock' if (p<4.875 or 7.1<p<8.6 or turn) else 'angry' if p<7.1 else 'scared'
        if turn: q=dict(head=-8,torso=-3)
        hi=(('hat',) if hatoff else ())+(('spear',) if i==1 else ()); M=P_.draw(x,y+2*sin(p*9+i)*(p<8.4),h,t=t,pose=q if not idle else add(q if turn else {},vm.TREMBLE(P_,p) if p<4.875 else {}),face=face,flip=not turn,hide=hi,z=z,seed=20+i,**FX(t,.95,shadow=.25,shadow_blur=6,shadow_off=(3,4)))
        if has and not idle and p>=4.5: S.held.append((i,has,c,P_.point(M,*hand)))
def missiles(S,t):
    """flowers, then hats. Everything is seen in a hand first and leaves from that hand; three flowers stay on the snail"""
    p=step(t); r=np.random.RandomState(7); d=dusk(t); rows=[]; W=[]
    if p<4.5: return
    sh=dict(z=235,**FX(t,.95,shadow=.3,shadow_blur=6,shadow_off=(3,4)))
    for i,has,c,(hx,hy) in getattr(S,'held',[]):
        if has=='flower': b=bunch(i,c); rows+=[(b[0],hx-7,hy-12,-24,54),(b[1],hx+9,hy-10,22,50)]
        else: n_,w,_=HATS[i]; S.sprite(K+n_+'.png',hx-4,hy-6,w=w,rot=-24,**sh)
    for i in range(4):
        for c in(0,1):
            t0,(x0,y0)=release(S,i,c)
            for j,nm in enumerate(bunch(i,c)):
                tx,ty=-600+r.uniform(-85,20),r.uniform(-140,70); L=52-2*j; sp=r.uniform(-420,-160); fx=r.uniform(20,100); u=(p-t0)/.5
                if u<0: continue
                if u<1: x,y=lerp(x0,tx,u),lerp(y0-8*j,ty,u*u)-56*sin(pi*u)
                else: v=p-t0-.5; x,y=tx-fx*min(v,.9),ty-90*v+560*v*v; gy=236+((i*7+c*3+j*5)*37%30); y=min(y,gy)
                rows.append((nm,x,y,(-24 if j==0 else 22)+sp*min(u,1.6),L))
    if rows:
        if p>5.4 and hasattr(S,'M_snail'):
            for i,(pt,a,b,an) in enumerate((('shell',180,60,-150),('neck',150,120,-120),('shell',420,120,-60))):
                if p>5.4+.25*i: q=S.snail.point(S.M_snail,pt,a,b); rows.append((FLOW[(i*2+1)%6],q[0],q[1],an+6*sin(p*4+i),46))
        leaves(S,rows,z=235,shadow=.3,off=(3,5),blur=5,glint=.2,tint=tuple(lerp(1,v,d) for v in(.10,.04,.06)))
    for i,(tx,ty) in((2,(-655,-60)),(0,(-690,60)),(1,(-690,-250))):
        t0=HAT0+.125*(i%2)+.25; h,w,_=HATS[i]; u=(p-t0)/.5
        if u<0 or (i==1 and p>=7.125): continue
        x0,y0=crew_solve(S,i,t0)
        if i==1: tx,ty=S.eyetop
        if u<1: x,y=lerp(x0,tx,u),lerp(y0,ty,u*u if i!=1 else u)-(60 if i!=1 else 74)*sin(pi*u); ro=-24+(460*u if i!=1 else 379*u)
        else: v=p-t0-.5; x,y=tx-60*min(v,.7),min(240+8*i,ty-80*v+560*v*v); ro=436+70*min(v,1)
        S.sprite(K+h+'.png',x,y,w=w,rot=ro,**sh)
    if p>=7.125: x,y=S.snail.point(S.M_snail,'eyeL',20,20); S.sprite(K+'hat_straw.png',x,y+3,w=104,rot=-5+4*sin(p*5),anchor=(.5,.74),z=235,**FX(t,.95,shadow=.35,shadow_blur=6,shadow_off=(3,4)))   # the straw hat stays on
''')
s=s.replace("S.M_snail=S.snail.draw(","S.eyetop=(-690,-232); S.M_snail=S.snail.draw(")
open(f,'w',encoding='utf-8').write(s)
