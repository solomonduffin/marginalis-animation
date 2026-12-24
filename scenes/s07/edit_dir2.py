"""one-off: the changes of the director's note of 23:38, applied to scene.py"""
import sys; f='scenes/s07/scene.py'; s=open('out/versions/s07_dir2/scene.py',encoding='utf-8').read()
def r(a,b,n=1):
    global s
    assert s.count(a)>=1,('missing',a[:70]); assert n==0 or s.count(a)==n,(s.count(a),a[:70]); s=s.replace(a,b)
r("T0=15.86                                     # the camera lets go","SN,OP,TR=15.125,16.375,16.625                 # the Compass snaps open | his hand opens | the Marotte drops\nT0=16.70                                     # the camera lets go")
r("YC+.5*948*u*u+60*u","YC+.5*1790*u*u+60*u")
i=s.index("def camera(t):"); j=s.index("BLUR='''"); s=s[:i]+'''def camera(t):
    """at the top it goes in to the two faces, the Fool and the Marotte, and stays there until the hand is open"""
    z=keys(t,[(0,1.),(9.6,1.),(12.1,1.),(12.9,1.),(14.4,1.95),(15.1,2.1),(15.9,2.15),(16.5,2.15),(17.15,1.15),(17.7,1.),(19,1.)]); x=keys(t,[(0,0),(12.6,0),(14.4,106),(15.1,112),(15.9,222),(16.5,226),(17.5,0),(19,0)]); dy=keys(t,[(0,0),(12.6,0),(14.4,-128),(15.1,-118),(15.9,-98),(16.5,-94),(17.3,0),(19,0)]); return x,camy(t)+dy,z
'''+s[j:]
r("S.crowd_hod=Crowd(S,['wrk_hod'],seed=1); ","")
r("from kit import *\nimport sys","from kit import *\nfrom kit.puppet import mat\nimport sys")
r("K=dict(shadow=.38,rim=.10)\n","K=dict(shadow=.38,rim=.10,edge=.85)\n")
# ---- the first second
r('''TS=18.36; TL=''','''DARK='uniform float a,g,r; vec4 image(vec2 p){ float x=abs(p.x)*540.; return vec4(.004,.004,.012,a*(1.-g*exp(-x*x/(r*r)))); }'
def slit(t): return keys(t,[(0,0),(.17,.50),(.55,.74),(1.2,1.)]),keys(t,[(0,70),(.25,250),(.6,470),(1.2,900),(1.7,1700)])
def lit(x,t):
    """how much of the light of the gold line falls on a thing at x: the slit opens like a door, and there is work going on behind it"""
    d=keys(t,[(0,0),(.10,.004),(.55,.12),(1.8,1)]); g,r=slit(t); l=.92*g*math.exp(-(x/r)**2); b=max(d,l); w=1-d; return dict(tint=(b,b*(1-.10*w),b*(1-.34*w)))
TS=18.36; TL=''')
r("dk=keys(t,[(0,0),(.10,.004),(.55,.12),(1.8,1)]); K=dict(shadow=.38,rim=.10*dk,tint=(dk,dk,min(1,dk*1.1)))","K=lambda x:dict(shadow=.38,rim=0,edge=.85,**lit(x,t))")
r("S.sprite(S.t_tub,700,505,h=300,anchor=(.5,1),**K)","S.sprite(S.t_tub,700,505,h=300,anchor=(.5,1),**K(700))")
r("S.sprite(S.t_heap,-420,520,w=270,anchor=(.5,1),**K)","S.sprite(S.t_heap,-420,520,w=270,anchor=(.5,1),**K(-420))")
r("face=pickf(t,'calm' if int(p*8)%17 else 'blink'),seed=2,**K)","face=pickf(t,'calm' if int(p*8)%17 else 'blink'),seed=2,**K(-640))")
i=s.index("    w=.60*340*1.25\n"); j=s.index("def climber("); s=s[:i]+'''    w=.60*340*1.25
    for i,kd in enumerate(('pile','tub','hod')):
        x=905-w*(p-.4)-i*225
        if x>-160: yy=470+max(0,x-300)*.09; foot(S,x,yy,150); carrier(S,kd,x,yy,(345,352,340)[i],t,ph=(0,2.2,4.1)[i],rate=1.25,flip=True,seed=5+i,face=pickf(t,'calm'),order=False,**K(x))
    if p<1.75:                                # one is crossing the light when the slit opens; the first stones jump out of the line behind his back
        q=clamp((p-.625)*8/3); x=66-300*p if p<.5 else -84-14*(p-.5)*8*(p<.625) if p<.625 else -98-150*ease_out(q)-(330*(p-1.0) if p>1.0 else 0); air=q>0 and q<1; yy=486; foot(S,x,yy,150,.45*min(1,lit(x,t)['tint'][0]*2))
        ps=VWALK(S.hod,p,345,rate=1.5 if p<.5 else 2.1,arms=0,amp=1.1) if not .5<=p<1.0 else dict(torso=-8 if p<.625 else 12,head=-14 if p<.625 else -4,legL=-34 if air else -10,legR=30 if air else 12,shinL=40 if air else 0,shinR=20 if air else 0,root=(0,0,-58*math.sin(math.pi*q)))
        S.hod.draw(x,yy,345,t=t,pose=ps,face='calm' if p<.5 else 'shock' if p<1.25 else 'scared',flip=not (.5<=p<.625),seed=15,**K(x))
'''+s[j:]
# ---- carriers
r("def cycle(p,per,off=0.)",'''def carrier(S,kd,x,y,h,t,ph=0.,rate=1.07,flip=False,seed=1,face='calm',order=False,look=0.,**fx):
    """five different people with different loads and hats. kd: hod (a stone, his white hood) pile (three stones, straw hat) beam (a plank on the shoulder) tub (a tub in both arms) gold (hat pushed back, a pail, he looks up)"""
    p=step(t); s=-1 if flip else 1; q=lambda P,**k:VWALK(P,p,h,rate=rate,ph=ph,**k); sh=('order',) if order else (); d=dict(t=t,face=face,flip=flip,seed=seed,show=sh); sf=dict(shadow=.3,shadow_off=(4,7),shadow_blur=8,edge=.85,tint=fx.get('tint',(1,1,1)))
    if kd in('hod','pile'):
        P=S.hod; ps=q(P,arms=0); ps={**ps,'torso':ps.get('torso',0)+(7 if kd=='pile' else 0),'head':ps.get('head',0)-(5 if kd=='pile' else 0)}; M=P.draw(x,y,h,pose=ps,**d,**fx)
        if kd=='pile':
            w=3*math.sin(p*rate*2*math.pi+ph-.8)
            for i in(1,2): S.sprite_m('assets/cut/cast/wrk_hod/load.png',M['torso']@mat(176-12*i+w*i*2.2,71-150*i,(-11,8)[i-1]+w*i,(.94,.84)[i-1],(.94,.84)[i-1],166,139),**{**sf,'shadow':.35})
            S.sprite_m('assets/cut/cast/hat_straw.png',M['head']@mat(118,46,9,.80,.80,232,128),**sf)
    elif kd=='beam':
        P=S.green; ps=q(P,arms=.3); ps={**ps,'armL':-104+3*math.sin(p*7),'foreL':-62,'torso':4,'head':ps.get('head',0)+5}; b=5*math.sin(p*rate*4*math.pi+ph); Y=y-h*.80; board(S,x-s*188,Y+4-b,x+s*196,Y-26+b,30,**{**sf,'shadow':.35}); P.draw(x,y,h,pose=ps,**d,**fx)
    elif kd=='tub':
        P=S.crank; ps=q(P,arms=0); ps={**ps,'armL':16,'armR':12,'torso':-7,'head':ps.get('head',0)+4}; M=P.draw(x,y,h,pose=ps,**d,**fx); X,Y=P.point(M,'armR',150,60); S.sprite(S.t_tub,x+s*h*.30,y-h*.33+3*math.sin(p*9+ph),h=h*.40,rot=s*(3+2*math.sin(p*9+ph)),flip=flip,anchor=(.45,1.),**sf)
    else:
        P=S.runner; u=look; ps=q(P,arms=.4); ps={**ps,'head':lerp(ps.get('head',0),-27+2*math.sin(p*3),u),'torso':-7*u,'hat':-20*u,'armL':lerp(ps.get('armL',0),P.rig['up']['armL']+34+4*math.sin(p*8),u),'foreL':lerp(0,P.rig['up']['foreL']-6,u),'armR':-16+3*math.sin(p*5)}
        M=P.solve(x,y,h,ps,flip,seed=seed,t=t); X,Y=P.point(M,'armR',95,215); S.sprite(S.t_tub,X,Y-6,w=h*.24,crop=(.18,0,.80,.36),anchor=(.42,.02),flip=flip,rot=s*5*math.sin(p*5),**sf); P.draw(x,y,h,pose=ps,**{**d,'face':('shock' if p%1.5<.6 else 'happy') if u>.5 and face=='calm' else face},**fx)
RING=[('tub',0),('hod',1),('pile',0),('beam',0),('beam',0),('hod',1),('gold',0),('tub',0),('pile',0),('hod',0),('beam',0)]
def cycle(p,per,off=0.)''')
i=s.index("def ring(S,t,back):"); j=s.index("def props4("); s=s[:i]+'''def ring(S,t,back):
    """carriers round and round the tower: five kinds of men, everybody with his own step. The sixth has seen the gold, looks up and falls behind"""
    p=step(t); n=11; out=[]
    for i in range(n):
        lag=.20*smooth(clamp((p-7.3)/1.1)) if i==6 else 0.; th=i/n*2*math.pi+p*.34-lag; x=606*math.sin(th); c=math.cos(th)
        if (c<0)==back: out.append((c,x,i))
    for c,x,i in sorted(out):
        kd,o=RING[i]; h=(306,326,318,312,330,322,334,316,322,330,320)[i]; d=dict(ph=2.4*i,seed=60+i,order=bool(o),face=pickf(t,'calm' if (int(p*8)+5*i)%23 else 'blink'),look=smooth(clamp((p-6.6)*3)) if i==6 else 0.)
        if back: carrier(S,kd,x,FL[3]-66+c*20,h*.93,t,flip=True,shadow=.3,edge=.85,tint=(.86,.82,.82),**d)
        else: y=floor(3,x,.62); foot(S,x,y,130); carrier(S,kd,x,y,h,t,**d,**K)
'''+s[j:]
# single sprites
r("w=1500*(.2+.8*q),anchor=(.5,0)); return","w=1500*(.2+.8*q),anchor=(.5,0)); return")
r("wave_pin='top',shadow=.55,shadow_off=(8,12),shadow_blur=22)","wave_pin='top',shadow=.55,shadow_off=(8,12),shadow_blur=22,edge=.7)")
r("w=70,rot=-20+tilt,shadow=.35,shadow_blur=6)","w=70,rot=-20+tilt,shadow=.35,shadow_blur=6,edge=.5)")
r("**{**dict(shadow=.3,shadow_off=(6,10),shadow_blur=10),**fx})\n    part(","**{**dict(shadow=.3,shadow_off=(6,10),shadow_blur=10,edge=.85),**fx})\n    part(")
r("shadow=.4,rim=.2,glint=.3,emit=.10)","shadow=.4,rim=.1,glint=.3,emit=.10,edge=.6)")
r("h,'kneel' if False else 'stand','calm',x>0,0.) for x,h in row],t,shadow=.4)","h,'stand','calm',x>0,0.) for x,h in row],t,shadow=.4,rim=.1,edge=.85)")
r("CH,t=t,pose=dict(legB=pick(p,[(0,29),(15.25,0),(15.375,12),(15.5,29)])),flip=True,rot=CR(p)+18.7-pick(p,[(0,0),(15.25,8),(15.375,4),(15.5,0)])","CH,t=t,pose=dict(legB=pick(p,[(0,29),(SN,0),(SN+.125,12),(SN+.25,29)])),flip=True,rot=CR(p)+18.7-pick(p,[(0,0),(SN,8),(SN+.125,4),(SN+.25,0)])")
# ---- the top
r("n=int(p*8)-int(max(0,min(p,15.25)-13.0)*8)","n=int(p*8)-int(max(0,min(p,SN)-13.0)*8)")
i=s.index("MH=640."); j=s.index("def lightF(p):"); s=s[:i]+'''MH=640.                                      # the Marotte beside the throne
LIN=lambda u:u
def mh(p): return keys(p,[(13.875,MH),(14.5,800),(15.25,812),(15.875,950),(19,950)],LIN)     # he brings it to his cheek, then holds it out towards us, over the edge: nearer to the lens, so larger
def poseF(p):
    """arm, head and body of the Fool on the stepped clock. From 12.875 to SN his head is turned to the Marotte (sx=-1). After SN he looks straight ahead and never at his hand"""
    A=[(0,-20),(13.25,-20),(13.375,-14),(13.5,-42),(13.625,-52),(13.875,-58),(14.0,-50),(14.125,-42),(14.25,-32),(14.5,-6),(15.0,-4),(SN,-6),(15.25,-2),(15.375,-9),(15.5,-15),(15.625,-21),(15.75,-26),(15.875,-30),(OP,-30),(OP+.125,-27),(19,-27)]
    F=[(0,106),(13.25,106),(13.375,112),(13.5,-32),(13.625,-44),(13.875,-30),(14.0,-62),(14.125,-86),(14.25,-106),(14.5,-124),(SN,-122),(15.25,-126),(15.375,-118),(15.5,-111),(15.625,-104),(15.75,-97),(15.875,-90),(OP,-90),(OP+.125,-85),(19,-85)]
    crest=pick(p,[(0,0),(12.5,-10),(12.625,28),(12.875,20),(14.25,12),(SN,0),(15.75,-6),(OP+.125,16),(TR,24)]); hd=pick(p,[(0,-3),(12.75,-7),(12.875,2),(13.0,7),(13.375,10),(14.0,4),(14.25,8),(14.5,13),(14.625,15),(14.75,17),(14.875,16),(15.0,12),(SN,2),(15.25,-3),(15.625,-5),(15.875,-6)]); fs=keys(p,[(13.875,1.),(14.5,1.14),(15.25,1.15),(15.875,1.36),(19,1.36)],LIN)
    return dict(armR=keys(p,A,LIN),foreR=(keys(p,F,LIN),0,0,fs,fs),crest=crest,head=(hd,0,0,-1 if TURN[0]<=p<TURN[1] else 1,1),torso=pick(p,[(0,0),(13.25,-3),(13.375,3),(13.625,7),(14.0,4),(14.25,2),(14.5,4),(SN,0)]),armL=pick(p,[(0,42),(14.0,38),(14.5,34),(SN,47),(SN+.125,42)]),foreL=pick(p,[(0,-196),(13.0,-192),(14.0,-178),(14.5,-168),(SN,-208),(SN+.125,-196)]))
TURN=(12.875,SN)
def faceF(p): return pick(p,[(0,'blank'),(12.75,'blink'),(12.875,'shock'),(13.25,'curious'),(13.5,'wonder'),(14.0,'delight'),(14.25,'calm'),(14.5,'happy'),(14.875,'sad'),(SN,'blank')])
def swapF(p): return pick(p,[(0,None),(12.875,dict(eyes='fwd')),(13.125,None),(13.25,dict(eyes='left')),(13.5,None),(14.25,dict(eyes='half',mouth='smile')),(14.5,None),(14.875,dict(eyes='half')),(SN,None)])
# the Marotte in his hand: laughing (14.5 to 15.375), puzzled (six poses), horrified (from 16.125, and all the way down)
def faceM(p): return pick(p,[(0,dict(eyes='wide',brows='up',mouth='laugh')),(14.25,dict(eyes='orig',brows='orig',mouth='smile')),(14.5,dict(eyes='happy',brows='up',mouth='smile')),(14.875,dict(eyes='happy',brows='up',mouth='laugh')),(15.375,dict(eyes='closed',brows='flat',mouth='smile')),(15.5,dict(eyes='left',brows='one',mouth='flat')),(15.875,dict(eyes='left',brows='one',mouth='smirk')),(16.125,dict(eyes='down',brows='up',mouth='o')),(16.25,dict(eyes='tiny',brows='wild',mouth='mad'))])
def poseM(p):
    """lean of the stick, and head, crest, ears"""
    k=1 if int(round(p*8))%2 else -1; h=16.25<=p; rot=pick(p,[(13.875,-15),(14.0,-14),(14.125,-20),(14.25,-24),(14.5,-29),(14.625,-31),(14.75,-34),(14.875,-30),(15.0,-33),(15.125,-29),(15.25,-31),(15.375,-20),(15.5,-13),(15.625,-9),(15.875,-17),(16.0,-18),(16.125,2),(16.25,7),(OP,9),(OP+.125,11)])
    return rot+(1.6*k if h else 0),dict(head=pick(p,[(13.875,0),(14.25,-8),(14.5,-14),(14.875,-6),(15.0,-14),(15.125,-6),(15.25,-13),(15.375,-4),(15.5,-15),(15.75,13),(15.875,-10),(16.125,12),(16.25,0)])+(4*k if h else 0),crest=pick(p,[(13.875,8*math.sin(p*9)),(15.375,0),(15.5,20),(15.75,-14),(15.875,16),(16.125,0),(16.25,-26)])+(5*k if h else 0),earL=pick(p,[(0,6*k),(15.5,24),(15.75,-8),(15.875,20),(16.25,44)])+(4*k if h else 0),earR=pick(p,[(0,-6*k),(15.5,10),(15.75,-24),(15.875,4),(16.25,-44)])-(4*k if h else 0),thread=8*math.sin(p*7))
'''+s[j:]
r("(12.875,0.),(15.25,1.5),(15.375,1.1),(15.5,.8),(15.75,.55)])","(12.875,0.),(SN,1.5),(SN+.125,1.1),(SN+.25,.8),(SN+.5,.55)])"); r("a blow of light at 15.25","a blow of light at SN")
r("held=14.0<=p<15.5; loose=p<14.0","held=13.875<=p<OP; loose=p<13.875")
r("(('open',) if p>=15.5 else ())","(('open',) if p>=OP else ())")
r("(13.5,-31+1.8*k),(13.75,-26),(13.875,-21)])","(13.375,-31+1.8*k),(13.625,-26),(13.75,-21)])"); r("(13.0,'wonder'),(13.625,'delight')]),rot=lean","(13.0,'wonder'),(13.5,'delight')]),rot=lean")
i=s.index("    if 14.0<=p<15.75:"); j=s.index("CH=470."); s=s[:i]+'''    if 13.875<=p<TR:
        rot,mp=poseM(p); r=math.radians(rot); H_=mh(p); d=H_*.66; cx,cyy=(hx,hy) if held else HOLD(S); S.mar.draw(cx-d*math.sin(r),cyy+d*math.cos(r),H_,t=t,pose=mp,face='calm',swap=faceM(p),rot=rot,seed=9,**{**K,'shadow':.45,'shadow_off':(9,16),'shadow_blur':18})
    if p<OP: S.sprite_m(C+'king/fist.png',M['handR'],**{**fx,'shadow':.25,'edge':.85})
'''+s[j:]
r("S.sprite_m(C+'king/fistL.png',M['handL'],**{**fx,'shadow':.25})","S.sprite_m(C+'king/fistL.png',M['handL'],**{**fx,'shadow':.25,'edge':.85})")
r("(13.0,-14),(14.125,-24),(14.625,-31),(15.25,-6),(15.375,-12)])","(13.0,-14),(14.0,-24),(14.5,-31),(SN,-6),(SN+.125,-12)])")
r("add(poseF(15.375),{k:v*.5 for k,v in dangle(15.4).items()}),jitter=.35,seed=7,t=15.4)","add(poseF(OP-.125),{k:v*.5 for k,v in dangle(OP-.1).items()}),jitter=.35,seed=7,t=OP-.1)")
i=s.index("    p=step(t); k=int(round((p-15.75)*8)); hx,hy=HOLD(S)"); j=s.index("    r=-6-48*k; H="); s=s[:i]+'''    p=step(t); k=int(round((p-15.75)*8)); hx,hy=HOLD(S); r0=math.radians(18); M0=mh(TR); xw,yw=hx-M0*.14*math.sin(r0),hy+M0*.14*math.cos(r0); c,cy,z=camera(TR); x0,y0=(xw-c)*z,(yw-cy)*z
    e=1; v=clamp((t-TR)/.9); x=keys(t,[(TR,x0),(17.1,455),(17.7,420),(18.75,0),(19,0)]); y=keys(t,[(TR,y0),(TR+.125,y0+30),(TR+.5,300),(17.45,120),(18.0,-60),(18.7,0),(19,0)]); w=(1-smooth(clamp((t-18.1)/.7)))*v; x+=26*math.sin(p*2.9)*w; y+=22*math.sin(p*3.7)*w
'''+s[j:]
r("H=keys(t,[(15.75,MH*z),(16.5,600),(17.6,430),(18.6,300),(19,300)]); f=pick(p,[(15.75,'shock'),(16.625,'cry'),(17.25,'shock'),(18.0,'worry'),(18.5,'shock')])","H=keys(t,[(TR,M0*z),(TR+.125,1800),(TR+.45,960),(17.4,600),(17.9,430),(18.6,300),(19,300)]); f=pick(p,[(TR,'shock'),(17.25,'cry'),(17.625,'shock'),(18.125,'worry'),(18.5,'shock')])")
r("face=f,rot=r,seed=9,screen=True","face=f,swap=faceM(17.) if p<17.25 else None,rot=r,seed=9,screen=True")
r("if t>=15.75: tumble(S,t)","if t>=TR: tumble(S,t)")
r("if t<1.9: S.draw2d(lambda c:c.clear(skia.Color(1,1,3)),key='dark',screen=True,opacity=keys(t,[(0,1.),(.10,.995),(.55,.88),(1.8,0)]))","if t<1.9: g,r_=slit(t); S.shader(DARK,dict(a=keys(t,[(0,1.),(.10,.995),(.55,.88),(1.8,0)]),g=g*.86,r=r_))")
open(f,'w',encoding='utf-8').write(s); print('ok')
