"""One-off: turns the scene.py of the first film into version 2 (24 Dec, after Solomon's critique). Kept as a record; not needed again."""
import re
f='scenes/s06/scene.py'; s=open(f,encoding='utf-8').read()
def sub(a,b,n=1):
    global s
    if s.count(a)<1: raise SystemExit('NOT FOUND: '+a[:90])
    s=s.replace(a,b) if n==0 else s.replace(a,b,n)
def block(start,end,new):
    global s
    i=s.index(start); j=s.index(end,i); s=s[:i]+new+s[j:]
block('DUR=19.375','B=.625','DUR=21.5; ')
block('CUTM,CUT1,CUTP,CUT2=','VP=dict(','''# ---- the clock of version 2, film seconds. Three gestures, each the same: (raise, strike, the land obeys)
G1,G2,G3=(1.125,1.625,1.875),(3.25,3.75,4.0),(5.5,6.0,6.25)
CB,SQ,POP=7.75,8.25,9.25                      # he takes the crooked house between the legs of the Compass; squeezes; it pops flat
CC,HATCH,HAT1=9.75,10.125,11.0                # closer: the hatch, the hat
CD,HATS,WALL=11.75,12.5,13.0                  # the people: all hats at once; the wall of portraits
CE,EYES,STROKE,TEAR=14.0,14.75,15.125,15.625  # the painter and her poppy
CF,COME,GRAB,PULL,SNAP=16.625,17.125,17.625,18.125,18.375      # the last flower
SAD,BLANK,OPEN,FREE,LIES=18.5,20.0,20.375,20.625,20.875; LINE,NIGHT=LIES+.045,LIES+.185
''')
sub("S.comp=Puppet(S,'assets/cut/fool/compass')","S.comp=Puppet(S,'assets/cut/fool/compass')")
sub("TPOP=[3.125+.125*i for i in range(9)]","TPOP=[G2[2]+.125*i for i in (1,2,2,3,4,4,5,6,6)]")
sub("HB=[5.0,5.25,5.5,5.625]","HB=[G3[2]+.125*i for i in range(4)]")
# the crooked house
block("def crooked(S,t,p,L):","    if q:\n",'''def ckstate(p):
    """the crooked house until it is flat: still; then squeezed in seven poses, and held so"""
    x,y,w=CK0; h=w*838/1098
    if p<SQ: return dict(x=x,y=y,w=w,h=h,lean=.16,bow=9,flatb=0.)
    i=int(round((p-SQ)*8)); u=[.16,.32,.50,.66,.82,.94,1.][min(i,6)]
    return dict(x=lerp(x,CK1[0],u),y=lerp(y,CK1[1]+12,u),w=lerp(w,CKW,u),h=h*(1+.30*u),lean=.16*(1-u)+(.04*(-1)**i if i<6 else 0),bow=lerp(9,-3,u)+6*(i in(1,3,5)),flatb=u)
def crooked(S,t,p,L):
    f=P6+'v_house_done.png'; x,y,w=CK0; q=ckstate(p) if p<POP else None
''')
block("        L.append((y-10 if p<9.6","    else:\n        i=int(round((p-10.625)*8))","        L.append((y-10 if p<SQ+.2 else CK1[1]+6,d))\n")
sub("i=int(round((p-10.625)*8)); kx","i=int(round((p-POP)*8)); kx"); sub("v=step(S.rt)-7.5\n","v=p-POP\n")
sub("i=int(round((p-10.875)*8))\n","i=int(round((p-HATCH)*8))\n"); sub("tb=11.25; u=p-tb; on=u>=0; fc='blink' if i==0 or u==0 else 'order' if u>=.12 else ('scared' if i==1 else 'shock')","tb=HAT1; u=p-tb; on=u>=0; fc='blink' if u==0 else 'order' if on else 'shock'")
sub("'look_up' if i>=2 and not on else 'stand'","'look_up' if -.4<u<0 else 'stand'"); sub("fl=-1 if i==1 else 1","fl=1")
# side figures: one feeling each
block("        x1,y1,s1=gp(c*TS,k+.42); tb=4.375+.125*k","        L.append((y,lambda S,n=n,x=x,y=y,h=h,li=li,a=a",'''        x1,y1,s1=gp(c*TS,k+.42); tb=G2[2]+.125*k; u=p-tb; tr,li,sq=hop(u,60); x,y=lerp(x0,x1,tr),lerp(y0,y1,tr); h=172*lerp((y0+150)/690,s1,tr)*sq
        a,fc=('stand','calm') if p<G1[2] else ('look_up','shock') if tr<.5 else ('stand','shock' if p>=POP else 'scared')
''')
sub("tb=4.375+.0625*k+.04","tb=G2[2]+.0625*k+.04")
block("TOWN=[(5.0,308)","      # clear gaps","TOWN=[(G3[2]+.5,sg*x) for x in(308,682,1056) for sg in(1,-1)]")
sub("drop=0 if p<4.875 else [40,150,420,900][min(3,int((p-4.875)*8))]","drop=0 if p<G3[2]+.125 else [40,150,420,900][min(3,int((p-G3[2]-.125)*8))]")
block("    u=p-5.625\n","def gstate(p):",'''    u=p-G3[2]-.75
    if u>=-.26:
        dy=-150 if u<-.13 else -60 if u<0 else 0; S.sprite(C+'castle.png',0,-66+dy,h=(318 if u!=0 else 288),anchor=(.5,1),z=2200,flat=.05,flatcol=valley.HAZE,shadow=.3,shadow_blur=8,shadow_off=(5,5))
''')
sub("    if t<4.25: return\n    r=(t-4.375)/.0625","    if t<G2[2]-.125: return\n    r=(t-G2[2])/.0625"); sub("if t>=CUTM: S.sprite(P6+'order2.png'","if t>=CB: S.sprite(P6+'order2.png'")
# the Fool in the wide shot
block("BACK='right'; MARX=","def marotte_hill",'''MARX=(-822,506); FX_,FY_,FH_=-520,352,700      # where he stands on the hill, and how tall
A=A_
WIDE=[dict(t=0.,pose=A.LAND['pose'],soft=.4),
      dict(t=G1[0],pose=A.RAISE['pose'],mv=3),dict(t=G1[1],pose=A.STRIKE['pose'],mv=2),      # the river
      dict(t=G2[0],pose=A.RAISE['pose'],mv=3),dict(t=G2[1],pose=A.STRIKE['pose'],mv=2),      # trees and fields
      dict(t=G3[0],pose=A.RAISE['pose'],mv=3),dict(t=G3[1],pose=A.STRIKE['pose'],mv=2)]      # the houses
''')
block("    i=int(round(p*8)); f=[q for q in((0,'sad')","    x,y=MARX;","    i=int(round(p*8)); f=pick(p,[(0,'sad'),(G1[2],'shock'),(G2[2],'worry')])\n")
block("    b=1.5*sin(p*2.1); lean=","HOLD=6",'''    lean=-9 if p<G1[2] else 6; k=6 if i==int(G1[2]*8) else 0
    S.mar.draw(x,y-k,375,t=t,pose=dict(root=(lean,0,0),head=-lean*.7,earL=-10-(12 if G1[2]<=p<G2[2] else 0),earR=10+(12 if G1[2]<=p<G2[2] else 0),crest=0),face=f,**FX)
''')
block("def stamp(S,x,y,j):","def front(p,t0,t1)",'''def fool_wide(S,t,p):
    """scene 5's last pose; one leap towards us on to the hill; then raise, strike, hold, three times"""
    i=int(round(p*8)); FX=dict(flip=True,seed=4,rim=.15,shadow=.42,shadow_blur=9,shadow_off=(5,8),face='power',swap={'mouth':'smirk'},show=('compass','crown'),parts_fx={'eyes':dict(emit=.3)})
    if i<7:         # exactly as scene 5 leaves him (LAST in its scene.py), compass high in his right hand, fist on the hip
        ground(S,-560,182,130,18,.5)
        S.fool.draw(-560,180,520,t=t,pose=add(dict(armL=30,foreL=-88,armR=-112,foreR=-4,h_compass=44,head=5,torso=-6,crest=8,legL=31,shinL=-30,legR=-13,shinR=4),dangle(15.95+p,.7)),**FX); return None
    if i==7: x,y,h=-545,205,610; a=dict(A.LEAP['pose'])
    else: x,y,h=FX_,FY_,FH_; a=dict(beats(t,WIDE,seed=4)['pose'])
    st=min(abs(a['legL']),abs(a['legR'])); dy=.51*h*(1-math.cos(math.radians(st))) if i>7 else 0; ck=1.12; a['h_compass']=(a['h_compass'],0,0,ck,ck)
    if i>7: ground(S,x+6,y+3,230,22,.5)
    M=S.fool.draw(x,y+dy,h,t=t,pose=a,squash=.90 if i==8 else 1.,**FX)
    tips=[S.fool.point(M,'h_compass',*q) for q in((870,1160),(6,1160))]; return max(tips,key=lambda q:q[0])
def pincer(S,t,p):
    """close: his face, his fist, and the crooked house between the two legs of the Compass"""
    q=ckstate(min(p,POP-.01)); k=S.cammat(VZ); zm=k[0,0]; c=k@np.array([q['x'],q['y']-q['h']*.42,1.]); hw=q['w']*zm/2; S.camera()
    AX,AY=PIN; D=math.hypot(c[0]-AX,c[1]-AY); tau=math.degrees(math.atan2(-(c[0]-AX),c[1]-AY)); al=math.degrees(math.atan2(hw+14,D)); s=PINL/2652
    pose=dict(torso=-6,head=-9,armL=14,foreL=20,crest=-6,earL=0,earR=0); ox,oy=lens(S.fool,'head',573,900,*PHEAD,PH_,pose=pose,flip=True,jitter=0)
    if not hasattr(S,'pinik'):      # two joints reach for one point
        v=np.array(PIK,float); f=lambda v:np.array(S.fool.point(S.fool.solve(ox,oy,PH_,pose=dict(pose,armR=v[0],foreR=v[1]),flip=True,jitter=0),'foreR',*S.fool.parts['handR']['at']))
        for _ in range(30): e=np.array(PIN)-f(v); J=np.stack([f(v+[1,0])-f(v),f(v+[0,1])-f(v)],1); v=v+np.clip(np.linalg.lstsq(J+np.eye(2)*1e-3,e,rcond=None)[0],-12,12)
        S.pinik=(v,f(v)); print('pincer arm',v,'fist',f(v),'wanted',PIN)
    v,(AX,AY)=S.pinik; pose=dict(pose,armR=v[0],foreR=v[1],handR=PHAND); jump=1 if POP<=p<POP+.12 else 0
    FX=dict(t=t,flip=True,jitter=0,face='concentrate',swap={'eyes':'gold'},shadow=.55,shadow_blur=34,shadow_off=(26,26),parts_fx={'eyes':dict(emit=.3)})
    pose=add(pose,dangle(t,.35)); S.fool.draw(ox,oy,PH_,pose=pose,show=('crown',),hide=('handR',),**FX)
    MA=mat(AX,AY,tau+al-18.9,s,s,871,52); MB=MA@mat(871,52,38.1-2*al,1,1,78,-52); G=dict(shadow=.5,shadow_blur=14,shadow_off=(14,16),bright=1.12); d='assets/cut/fool/compass/'
    S.sprite_m(d+'legA.png',MA,**G); S.sprite_m(d+'legB.png',MB,**G); S.sprite_m(d+'joint.png',MA@mat(871,52,0,1,1,144,129),**G)
    S.fool.draw(ox,oy,PH_,pose=pose,hide=tuple(k for k in S.fool.parts if k!='handR'),**{**FX,'shadow':.35,'shadow_blur':8,'shadow_off':(5,8)})
PIN=(130,-300); PINL=860; PHEAD=(-470,-60); PH_=3000; PIK=(120,20); PHAND=0
''')
block("    def run(X,t0,w=9.,fade=.30,far=3):","    return out\nRISE",'''    def run(X,t0,w=9.,fade=.30,far=3,d=.5,lead=True):
        nonlocal out
        if t0<=t<t0+d+fade: u=front(t,t0,t0+d)**.8; a=1-ramp(t,t0+d,t0+d+fade); y=lerp(545,YH+far,u); a0=np.array([X/690*(545-YH),545.]); b0=np.array([X/690*(y-YH),y]); gold(S,a0,b0,w,max(2.2,w*(y-YH)/690),glow=1.7 if u<1 else 2.2,opacity=a); out=b0 if u<1 and lead else out
    run(0,G1[1]+.125,12)                                                        # the first strike: one line, for the river
    for c in range(-7,9): run((c-.5)*TS,G2[1]+.125,6,far=30,lead=c==2)          # the second: the furrows of all the fields
    t0=G3[1]+.125
    if t0<=t<t0+.9: u=front(t,t0,t0+.5); a=1-ramp(t,t0+.5,t0+.9); gold(S,(-1100,-74),(lerp(-1100,1100,u),-74),7,7,glow=1.8,opacity=a); out=np.array([lerp(-1100,1100,u),-74.]) if u<1 else out      # the third: the horizon, for the towns
''')
block("    med=t>=CUTM;","    cam=lambda z=0",'''    med=t>=CB; cy=0
    for g in(G1,G2,G3): cy+={0:-6.,1:3.}.get(i8-int(g[2]*8),0.)      # a small shake when a blow lands
    if t>=CC: u=smooth((t-CC)/2.); cx,cy,zm=lerp(700,690,u),lerp(446,468,u),lerp(2.42,2.62,u)      # closer: only the flat house
    elif med: cx,cy,zm=PCAM; cy+={0:-8,1:4}.get(i8-int(POP*8),0)
''')
sub("def wide(S,t):","PCAM=(400,205,1.75)\ndef wide(S,t):")
sub("cx=keys(t,[(.7,-560),(1.35,-60),(1.7,0),(11.25,0)])","cx=keys(t,[(.6,-560),(1.3,-60),(1.65,0)])")
block("    if med: return\n","    r=np.random.RandomState(3)","    if t>=CC: return\n    if med: pincer(S,t,p); return\n    # the hill he stands on\n    cam()\n    S.sprite(P6+'hill2.png',330,142,scale=.62,anchor=(1,0),z=0,shadow=.4,shadow_blur=24,shadow_off=(10,-2))\n    if t<1.9: S.sprite(P6+'hill2.png',-1094,142,scale=.62,anchor=(0,0),flip=True)\n")
sub("    if i8>=8: flowers(0,MARX[1]); ground(S,-566,FEET+2,190,16,.34); marotte_hill(S,t,p); flowers(MARX[1],2000)","    if i8>=8: flowers(0,FY_); tip=fool_wide(S,t,p); flowers(FY_,MARX[1]); marotte_hill(S,t,p); flowers(MARX[1],2000)")
# the people
block("FRONT=[('ploughman'","FY=470","FRONT=[('ploughman',-3,HATS),('poet',-2,HATS),('builder1',-1,HATS),('builder2',1,HATS),('painter',2,HATS)]      # all at once\n")
block("PLAY={0:(5,0","def oncanvas","PLAY={0:(5,0,.262,.462),2:(7,1,.242,.474),4:(6,1,.268,.458),6:(-8,-1,.272,.432),7:(-12,-2,.278,.440),9:(9,1,.306,.436),10:(10,2,.104,.384),11:(12,2,.312,.580),12:(12,2,.330,.600)}\n")
sub("u=p-tb; on=u>=0; i=int(math.floor(u*8+1e-4)); sm=u-.3125","u=p-tb; on=u>=0; i=int(math.floor(u*8+1e-4)); sm=u-.25")
block("        b=int(round(((p-11.25)%B)*8))%5;","        if n=='painter':\n            pose=dict(foreR","        nod=0; up=0; still=p>=CE; pose=dict(torso={'poet':-2,'builder1':-2}.get(n,0),head={'ploughman':-6,'poet':-9,'builder1':-4,'builder2':-2}.get(n,0),legL=0,legR=0)\n")
sub("pose=dict(foreR=-9+(13 if int((p-tb)*8/2.5)%2 else -6)*(not still),head=nod*.8)","pose=dict(foreR=-9,head=0)"); sub("int(round((p-15.)*8))","int(round((p-CE)*8))")
sub("('brush.png' if p<15.625 else 'brush2.png')","('brush.png' if p<STROKE else 'brush2.png')")
sub("if n=='painter' and p>=15.875:","if n=='painter' and p>=TEAR:"); sub("v=clamp((p-16.125)/.625); z_=.215*min(1,.55+2.*(p-15.875))","v=clamp((p-TEAR-.25)/.625); z_=.215*min(1,.55+2.*(p-TEAR))")
block("TF=[13.125","QF=1.12","")
sub("    if p>=13.: \n","    if p>=WALL-.25: \n"); sub("m=.22 if p<13.125 else 1.","m=.22 if p<WALL-.125 else 1."); sub("q=q if m<1 or p>=13.25 else","q=q if m<1 or p>=WALL else"); sub("('port0.png' if p<15.625 else 'portl.png'),q","('port0.png' if p<EYES else 'portl.png'),q")
sub("    if p>=CUTP:\n        on_=","    if p>=CE:\n        on_="); sub("i=int(round((p-CUTP)*8))\n        if i<12:","i=int(round((p-STROKE)*8))\n        if i<2:"); sub("if i>=10: on_(f'pat{min(3,i-9)}.png'","if i>=0: on_(f'pat{min(3,i+1)}.png'")
block("tj=math.floor(TF[int(","i=int(round((p-tj)*8))","tj=WALL+.125*(j//8); ")
block("        if j==21 and i>=0:","        S.sprite(C+('port0.png' if p<15.625","")
sub("('port0.png' if p<15.625 else 'portr.png'","('port0.png' if p<EYES else 'portr.png'"); sub("(1. if t<CUTP else .74)","(1. if t<CE else .74)"); sub("(1. if t<CUTP else .80)","(1. if t<CE else .80)")
sub("L=[]; tb=12.5; u=p-tb;","L=[]; tb=HATS; u=p-tb;"); sub("'march' if i>=2 else 'stand','order' if u>=.3 else 'blink',False,12.75","'stand','order' if u>=.25 else 'blink',False,0")
block("    if t<CUTP: S.camera(zoom=1.+","    bgrow(S);","""    if t<CE: S.camera(zoom=1.+.010*(t-CD))
    else: u=smooth((t-STROKE-.375)/.75); S.camera(x=lerp(643,657,u),y=lerp(99,78,u),zoom=lerp(3.25,4.25,u))      # only her, and him, and him, and him. When the poppy is gone we go to her face, and stay
""")
sub("if n=='builder2' and t>=CUTP: continue","if n=='builder2' and t>=CE: continue"); sub("(('swan1',4,512,124,13.75,-26,-118,.33),('lamb1',-452,536,104,14.375,-44,-88,.30))","(('swan1',4,512,124,HATS,-26,-118,.33),('lamb1',-452,536,104,HATS,-44,-88,.30))")
# the flower
block("# the end, in close()'s own time","FINGERS=(2,3,4)","")
sub("S.camera(zoom=1.+.02*smooth((t-15.625)/3.))","S.camera()")
block("    BEND=[(15.375,1.)","    for a,b in BEND:","    BEND=[(CF,1.),(PULL,.62),(PULL+.125,.12)]; g=1.; bend=1.\n")
sub("sway=0 if p>=16.7 or g<1 else .07*sin((p-16.1)*7); snap=p>=17.5;","sway=0 if p>=GRAB else .05*sin((p-CF)*5); snap=p>=SNAP;")
sub("off=0.; i=int(round((p-16.125)*8))","off=0.; i=int(round((p-COME)*8))")
block("    if p>=16.125:       # the Fool, very large","        ox,oy=lens(S.fool,'head',573,900,650+off",'''    if p>=COME:       # the Fool, very large. Three feelings, one after the other: annoyed (the Compass has him) | his own eyes, sorry | the gold comes back, nothing
        off=[1150,740,300,-30,0][i] if i<5 else 0; hh=4300; fc,sw=pick(p,[(0,('angry',{'eyes':'gold'})),(SAD,('sad',{'eyes':'left'})),(BLANK,('blank',{'eyes':'goldwide','brows':'flat','mouth':'flat'}))]); hd,cr,ea=pick(p,[(0,(4,-14,6)),(PULL,(8,-10,6)),(SNAP,(5,-10,0)),(SAD,(-5,-30,-10)),(BLANK,(4,16,0))])
        pose=dict(head=hd,torso=-6,crest=cr,earL=ea,earR=10 if ea==-10 else 0,armR=-30,armL=-20,tasL=0,tasR=0)
''')
sub("S.fool.draw(ox,oy,hh,t=t,pose=pose,rot=-8,jitter=0 if p>=17.375 else .5,","S.fool.draw(ox,oy,hh,t=t,pose=pose,rot=-8,jitter=0 if p>=COME+.5 else .5,"); sub("emit=.15 if p<18.75 else .5","emit=0 if SAD<=p<BLANK else .4")
sub("j=int(round((p-16.375)*8)); ha=","j=int(round((p-GRAB+.25)*8)); ha="); sub("if p>=16.375: arm(S,*ha,**far)","if p>=GRAB-.25: arm(S,*ha,**far)"); sub("if p>=16.375: arm(S,*ha,front=True,**far)","if p>=GRAB-.25: arm(S,*ha,front=True,**far)")
sub("i=int(round((p-17.5)*8)); P,th=stem(LEN,0.)","i=int(round((p-SNAP)*8)); P,th=stem(LEN,0.)")
block("                for q,(t0,x_,y_) in enumerate(((17.5,","                    v=p-t0\n","                for q,(t0,x_,y_) in enumerate(((SAD,-250,FB+40),)):     # one petal, slowly\n")
sub("e=min(1,v/((.75+.25*q) if q<3 else .25))","e=min(1,v/.875)")
sub("dk=smooth((t-NIGHT)/.29)","dk=smooth((t-NIGHT)/.32)")
i=s.index("def draw(S,t):"); s=s[:i]+'''def draw(S,t):
    k=smooth((t-2)/5.5); j=smooth((t-.45)/1.2)      # j: from scene 5's print to this one
    S.post.update(paper=lerp(.34,.28,j),vig=lerp(.32,.26,j),sat=lerp(1.06,1.07,j),contrast=lerp(1.11,1.05,j),expo=lerp(1.,1.05,j),bloom=lerp(.35,.55,j),gain=(1+.035*k,1.,1-.10*k))
    if t<CD: wide(S,t)
    elif t<CF: S.post.update(gain=(1.045,1.,.90),vig=.28,expo=1.07); parade(S,t)
    else: n=smooth((t-NIGHT)/.32); S.post.update(gain=(1.04,.98,.90),expo=1.05,vig=.50*(1-n)+.05,paper=.30*(1-.8*n)); close(S,t)
'''
s=s.replace("(S.rt-1.7)","(t-1.7)")
sub("from kit.hands import fists","from kit.hands import fists; from kit.acting import beats")
open(f,'w',encoding='utf-8').write(s)
